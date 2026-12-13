#!/usr/bin/env python3
"""Verify (and optionally repair) local SHA-256 digests and byte sizes in an ODKN bundle.

Scans:
  1. Markdown concept frontmatter (`x-odkn.metadata[]`, `x-odkn.contracts[]`,
     `x-odkn.distributions[]`) for local `path` references declaring `sha256`
     and/or `byte_size`.
  2. Layer 3 governance hints (`.odkn/policy/**/*.policy.json`) for
     `odrl_policy_ref.{path, sha256}`.

Runs with Python 3.11+ stdlib only; uses PyYAML (`yaml.safe_load`) when installed
for full YAML frontmatter parsing (including flow-style mappings).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore[import-untyped]
except ImportError:
    yaml = None

SECTIONS = ("metadata", "contracts", "distributions")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
KEY_VAL_RE = re.compile(r"^(\s*)([A-Za-z0-9_-]+)\s*:\s*(.*)$")
LIST_ITEM_RE = re.compile(r"^(\s*)-\s*(.*)$")


@dataclass
class Issue:
    file: str
    section: str
    target_path: str
    field: str
    kind: str
    expected: str | int | None
    actual: str | int | None
    message: str


def sha256_and_size(path: Path) -> tuple[str, int]:
    data = path.read_bytes()
    return hashlib.sha256(data).hexdigest(), len(data)


def split_frontmatter(text: str) -> tuple[str | None, str]:
    """Return (frontmatter_body, rest_including_closing_delimiter) or (None, text)."""
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return None, normalized
    lines = normalized.splitlines(keepends=True)
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            fm = "".join(lines[1:idx])
            rest = "".join(lines[idx:])
            return fm, rest
    return None, normalized


def strip_yaml_scalar(raw: str) -> str:
    """Strip inline YAML comments (outside quotes) and surrounding quotes."""
    s = raw.strip()
    if not s:
        return ""
    if s[0] in ("'", '"'):
        quote = s[0]
        end = s.find(quote, 1)
        if end != -1:
            return s[1:end]
        return s.strip(quote)
    # Remove trailing comment preceded by whitespace
    comment_idx = s.find(" #")
    if comment_idx != -1:
        s = s[:comment_idx].rstrip()
    return s


def parse_xodkn_sections_fallback(fm: str) -> dict[str, list[dict[str, Any]]]:
    """Stdlib-only parser for block-style x-odkn.{metadata,contracts,distributions}."""
    result: dict[str, list[dict[str, Any]]] = {s: [] for s in SECTIONS}
    lines = fm.splitlines()
    in_xodkn = False
    xodkn_indent = -1
    current_section: str | None = None
    section_indent = -1
    current_item: dict[str, Any] | None = None
    item_indent = -1

    def flush_item() -> None:
        nonlocal current_item
        if current_section and current_item is not None:
            result[current_section].append(current_item)
            current_item = None

    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))

        if in_xodkn and indent <= xodkn_indent:
            flush_item()
            in_xodkn = False
            current_section = None

        if not in_xodkn:
            m = KEY_VAL_RE.match(line)
            if m and m.group(2) == "x-odkn" and indent == 0:
                in_xodkn = True
                xodkn_indent = indent
            continue

        if current_section is not None and indent <= section_indent:
            flush_item()
            current_section = None

        if current_section is None:
            m = KEY_VAL_RE.match(line)
            if m and m.group(2) in SECTIONS:
                current_section = m.group(2)
                section_indent = indent
            continue

        lm = LIST_ITEM_RE.match(line)
        if lm and (current_item is None or indent <= item_indent):
            flush_item()
            current_item = {}
            item_indent = indent
            remainder = lm.group(2).strip()
            if remainder:
                km = KEY_VAL_RE.match(remainder)
                if km:
                    key, val = km.group(2), strip_yaml_scalar(km.group(3))
                    current_item[key] = _coerce_scalar(key, val)
            continue

        if current_item is not None and indent > item_indent:
            km = KEY_VAL_RE.match(line)
            if km and indent <= item_indent + 4:
                key, val = km.group(2), strip_yaml_scalar(km.group(3))
                current_item[key] = _coerce_scalar(key, val)

    flush_item()
    return result


def _coerce_scalar(key: str, val: str) -> Any:
    if key == "byte_size":
        try:
            return int(val)
        except ValueError:
            return val
    return val


def parse_xodkn_sections(fm: str) -> dict[str, list[dict[str, Any]]]:
    if yaml is not None:
        loaded = yaml.safe_load(fm)
        if not isinstance(loaded, dict):
            return {s: [] for s in SECTIONS}
        xodkn = loaded.get("x-odkn")
        if not isinstance(xodkn, dict):
            return {s: [] for s in SECTIONS}
        out: dict[str, list[dict[str, Any]]] = {}
        for sec in SECTIONS:
            entries = xodkn.get(sec)
            out[sec] = [e for e in entries if isinstance(e, dict)] if isinstance(entries, list) else []
        return out
    return parse_xodkn_sections_fallback(fm)


def resolve_local_path(bundle_root: Path, md_file: Path, raw_path: str) -> Path | None:
    root_resolved = bundle_root.resolve()
    clean = raw_path.strip()
    if not clean:
        return None
    if clean.startswith("/"):
        candidate = (bundle_root / clean.lstrip("/")).resolve()
    else:
        candidate = (md_file.parent / clean).resolve()
    if not candidate.is_relative_to(root_resolved):
        return None
    return candidate


def format_scalar_replacement(line: str, key: str, new_value: str) -> str:
    """Replace the scalar value on a YAML `key: value` line while preserving formatting."""
    # Handle optional leading "- " for first item key on list line
    pattern = re.compile(rf"^(\s*(?:-\s+)?{re.escape(key)}\s*:\s*)(['\"]?)([^'\"#\r\n]+?)(\2)(\s*(?:#.*)?)$")
    m = pattern.match(line)
    if not m:
        return line
    prefix, quote, _old, end_quote, suffix = m.groups()
    return f"{prefix}{quote}{new_value}{end_quote}{suffix}"


def patch_frontmatter(
    fm: str,
    updates: dict[tuple[str, str], dict[str, str]],
) -> tuple[str, int]:
    """Patch `sha256` and `byte_size` in-place for matching (section, path) entries."""
    lines = fm.splitlines()
    in_xodkn = False
    xodkn_indent = -1
    current_section: str | None = None
    section_indent = -1
    item_indent = -1
    item_start_idx: int | None = None
    item_lines: list[int] = []
    item_path: str | None = None
    patched_count = 0

    def apply_item_patches() -> None:
        nonlocal patched_count
        if current_section is None or item_path is None:
            return
        patch = updates.get((current_section, item_path))
        if not patch:
            return
        for idx in item_lines:
            orig = lines[idx]
            for field, new_val in patch.items():
                updated = format_scalar_replacement(orig, field, new_val)
                if updated != orig:
                    lines[idx] = updated
                    orig = updated
                    patched_count += 1

    for idx, line in enumerate(lines):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))

        if in_xodkn and indent <= xodkn_indent:
            apply_item_patches()
            in_xodkn = False
            current_section = None
            item_start_idx = None
            item_lines = []
            item_path = None

        if not in_xodkn:
            m = KEY_VAL_RE.match(line)
            if m and m.group(2) == "x-odkn" and indent == 0:
                in_xodkn = True
                xodkn_indent = indent
            continue

        if current_section is not None and indent <= section_indent:
            apply_item_patches()
            current_section = None
            item_start_idx = None
            item_lines = []
            item_path = None

        if current_section is None:
            m = KEY_VAL_RE.match(line)
            if m and m.group(2) in SECTIONS:
                current_section = m.group(2)
                section_indent = indent
            continue

        lm = LIST_ITEM_RE.match(line)
        if lm and (item_start_idx is None or indent <= item_indent):
            apply_item_patches()
            item_start_idx = idx
            item_indent = indent
            item_lines = [idx]
            item_path = None
            remainder = lm.group(2).strip()
            if remainder:
                km = KEY_VAL_RE.match(remainder)
                if km and km.group(2) == "path":
                    item_path = strip_yaml_scalar(km.group(3))
            continue

        if item_start_idx is not None and indent > item_indent:
            item_lines.append(idx)
            km = KEY_VAL_RE.match(line)
            if km and indent <= item_indent + 4 and km.group(2) == "path":
                item_path = strip_yaml_scalar(km.group(3))

    apply_item_patches()
    return "\n".join(lines) + ("\n" if fm.endswith("\n") else ""), patched_count


def iter_markdown_files(bundle_root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(bundle_root.rglob("*.md")):
        rel_parts = path.relative_to(bundle_root).parts
        if any(part.startswith(".") or part in ("node_modules", "__pycache__") for part in rel_parts):
            continue
        files.append(path)
    return files


def check_markdown_files(
    bundle_root: Path,
    *,
    fix: bool,
) -> tuple[int, int, list[Issue]]:
    checked = 0
    fixed = 0
    issues: list[Issue] = []

    for md_file in iter_markdown_files(bundle_root):
        rel_md = md_file.relative_to(bundle_root).as_posix()
        raw_text = md_file.read_text(encoding="utf-8")
        fm, rest = split_frontmatter(raw_text)
        if fm is None:
            continue

        try:
            sections = parse_xodkn_sections(fm)
        except Exception as exc:
            issues.append(
                Issue(
                    file=rel_md,
                    section="frontmatter",
                    target_path=rel_md,
                    field="yaml",
                    kind="parse_error",
                    expected=None,
                    actual=None,
                    message=f"failed to parse YAML frontmatter: {exc}",
                )
            )
            continue

        pending_updates: dict[tuple[str, str], dict[str, str]] = {}

        for sec in SECTIONS:
            for entry in sections.get(sec, []):
                raw_path = entry.get("path")
                if not isinstance(raw_path, str) or not raw_path.strip():
                    continue
                target = resolve_local_path(bundle_root, md_file, raw_path)
                if target is None:
                    issues.append(
                        Issue(
                            file=rel_md,
                            section=f"x-odkn.{sec}",
                            target_path=raw_path,
                            field="path",
                            kind="path_escape",
                            expected=None,
                            actual=None,
                            message=f"local path {raw_path!r} escapes bundle root",
                        )
                    )
                    continue

                if not target.is_file():
                    issues.append(
                        Issue(
                            file=rel_md,
                            section=f"x-odkn.{sec}",
                            target_path=raw_path,
                            field="path",
                            kind="missing_file",
                            expected=None,
                            actual=None,
                            message=f"referenced local file {raw_path!r} not found",
                        )
                    )
                    continue

                actual_sha, actual_size = sha256_and_size(target)
                declared_sha = entry.get("sha256")
                declared_size = entry.get("byte_size")
                has_ref = isinstance(entry.get("ref"), str) and bool(entry["ref"].strip())

                if declared_sha is not None:
                    checked += 1
                    declared_str = str(declared_sha).strip()
                    if declared_str != actual_sha or not SHA256_RE.match(declared_str):
                        if fix:
                            pending_updates.setdefault((sec, raw_path), {})["sha256"] = actual_sha
                        else:
                            issues.append(
                                Issue(
                                    file=rel_md,
                                    section=f"x-odkn.{sec}",
                                    target_path=raw_path,
                                    field="sha256",
                                    kind="hash_mismatch",
                                    expected=declared_str,
                                    actual=actual_sha,
                                    message=(
                                        f"sha256 mismatch for {raw_path}: "
                                        f"declared {declared_str}, actual {actual_sha}"
                                    ),
                                )
                            )
                elif sec in ("metadata", "contracts") and has_ref:
                    issues.append(
                        Issue(
                            file=rel_md,
                            section=f"x-odkn.{sec}",
                            target_path=raw_path,
                            field="sha256",
                            kind="missing_hash",
                            expected="64-hex sha256",
                            actual=None,
                            message=(
                                f"x-odkn.{sec} entry with both path ({raw_path}) and ref "
                                "requires sha256 (ODKN-E005)"
                            ),
                        )
                    )

                if declared_size is not None:
                    checked += 1
                    if declared_size != actual_size:
                        if fix:
                            pending_updates.setdefault((sec, raw_path), {})["byte_size"] = str(actual_size)
                        else:
                            issues.append(
                                Issue(
                                    file=rel_md,
                                    section=f"x-odkn.{sec}",
                                    target_path=raw_path,
                                    field="byte_size",
                                    kind="size_mismatch",
                                    expected=declared_size,
                                    actual=actual_size,
                                    message=(
                                        f"byte_size mismatch for {raw_path}: "
                                        f"declared {declared_size}, actual {actual_size}"
                                    ),
                                )
                            )

        if fix and pending_updates:
            new_fm, count = patch_frontmatter(fm, pending_updates)
            if count > 0:
                md_file.write_bytes(f"---\n{new_fm}{rest}".encode("utf-8"))
                fixed += count

    return checked, fixed, issues


def check_policy_files(
    bundle_root: Path,
    *,
    fix: bool,
) -> tuple[int, int, list[Issue]]:
    checked = 0
    fixed = 0
    issues: list[Issue] = []

    policy_root = bundle_root / ".odkn" / "policy"
    if not policy_root.is_dir():
        return checked, fixed, issues

    policy_root_resolved = policy_root.resolve()
    for policy_file in sorted(policy_root.rglob("*.policy.json")):
        rel_policy = policy_file.relative_to(bundle_root).as_posix()
        try:
            doc = json.loads(policy_file.read_text(encoding="utf-8"))
        except Exception as exc:
            issues.append(
                Issue(
                    file=rel_policy,
                    section="odrl_policy_ref",
                    target_path=rel_policy,
                    field="json",
                    kind="parse_error",
                    expected=None,
                    actual=None,
                    message=f"invalid JSON: {exc}",
                )
            )
            continue

        odrl_ref = doc.get("odrl_policy_ref")
        if not isinstance(odrl_ref, dict):
            continue

        raw_path = str(odrl_ref.get("path") or "").strip()
        target = (bundle_root / raw_path.lstrip("/")).resolve()
        if not raw_path or not target.is_relative_to(policy_root_resolved):
            issues.append(
                Issue(
                    file=rel_policy,
                    section="odrl_policy_ref",
                    target_path=raw_path,
                    field="path",
                    kind="path_escape",
                    expected=None,
                    actual=None,
                    message=f"odrl_policy_ref.path {raw_path!r} must stay under .odkn/policy/",
                )
            )
            continue

        if not target.is_file():
            issues.append(
                Issue(
                    file=rel_policy,
                    section="odrl_policy_ref",
                    target_path=raw_path,
                    field="path",
                    kind="missing_file",
                    expected=None,
                    actual=None,
                    message=f"referenced ODRL policy {raw_path!r} not found",
                )
            )
            continue

        checked += 1
        actual_sha, _ = sha256_and_size(target)
        declared_sha = str(odrl_ref.get("sha256") or "").strip()
        if declared_sha != actual_sha or not SHA256_RE.match(declared_sha):
            if fix:
                odrl_ref["sha256"] = actual_sha
                policy_file.write_bytes(
                    (json.dumps(doc, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
                )
                fixed += 1
            else:
                issues.append(
                    Issue(
                        file=rel_policy,
                        section="odrl_policy_ref",
                        target_path=raw_path,
                        field="sha256",
                        kind="hash_mismatch",
                        expected=declared_sha,
                        actual=actual_sha,
                        message=(
                            f"odrl_policy_ref.sha256 mismatch for {raw_path}: "
                            f"declared {declared_sha}, actual {actual_sha}"
                        ),
                    )
                )

    return checked, fixed, issues


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Verify or fix declared local SHA-256 hashes and byte sizes in an ODKN bundle."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("."),
        help="Path to the ODKN bundle root (default: current directory).",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check",
        action="store_true",
        default=True,
        help="Verify hashes without modifying files (default).",
    )
    mode.add_argument(
        "--fix",
        action="store_true",
        help="Update mismatched sha256 and byte_size values in place.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit machine-readable JSON output.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    bundle_root = args.root.resolve()

    md_checked, md_fixed, md_issues = check_markdown_files(bundle_root, fix=args.fix)
    pol_checked, pol_fixed, pol_issues = check_policy_files(bundle_root, fix=args.fix)

    total_checked = md_checked + pol_checked
    total_fixed = md_fixed + pol_fixed
    issues = md_issues + pol_issues

    # If --fix updated files, run a final verification pass to ensure everything now matches.
    if args.fix and total_fixed > 0:
        md_checked_2, _, md_issues_2 = check_markdown_files(bundle_root, fix=False)
        pol_checked_2, _, pol_issues_2 = check_policy_files(bundle_root, fix=False)
        total_checked = md_checked_2 + pol_checked_2
        issues = md_issues_2 + pol_issues_2

    if args.as_json:
        payload = {
            "checked": total_checked,
            "fixed": total_fixed,
            "ok": len(issues) == 0,
            "issues": [asdict(i) for i in issues],
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        if total_fixed > 0:
            print(f"Updated {total_fixed} field(s) across ODKN bundle files.")
        if issues:
            for issue in issues:
                print(f"ERROR [{issue.file}] ({issue.section}): {issue.message}", file=sys.stderr)
            print(
                f"FAILED: {len(issues)} issue(s) found across {total_checked} checked field(s).",
                file=sys.stderr,
            )
        else:
            print(f"OK: {total_checked} declared hash/size field(s) verified.")

    return 0 if not issues else 1


if __name__ == "__main__":
    raise SystemExit(main())
