#!/usr/bin/env python3
"""
Generate cwsutil-aligned technical documentation from templates.

Usage:
    python3 init_cws_docs.py --project "your-service" --out "spec" --all
    python3 init_cws_docs.py --project "your-service" --artifact domain-rules --artifact usecases
"""
from __future__ import annotations

import argparse
import datetime as _dt
from pathlib import Path


def _read_text(path: Path) -> str:
    """Read text file with UTF-8 encoding."""
    return path.read_text(encoding="utf-8")


def _write_text(path: Path, content: str, *, force: bool) -> None:
    """Write text file, creating parent directories as needed."""
    if path.exists() and not force:
        raise FileExistsError(f"Refusing to overwrite existing file: {path} (use --force)")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _render(template: str, *, project: str, date: str) -> str:
    """Replace template placeholders with actual values."""
    return template.replace("{{PROJECT}}", project).replace("{{DATE}}", date)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate cwsutil-aligned technical documentation from templates."
    )
    parser.add_argument(
        "--project",
        required=True,
        help="Project slug/name for document headers"
    )
    parser.add_argument(
        "--out",
        default="spec",
        help="Output directory (default: spec)"
    )
    parser.add_argument(
        "--artifact",
        action="append",
        choices=["domain-rules", "usecases", "er-model", "rest-api"],
        help="Artifact to generate (repeatable); omit to use --all",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Generate all artifacts"
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing files"
    )
    args = parser.parse_args()

    artifacts = args.artifact or []
    if args.all or not artifacts:
        artifacts = ["domain-rules", "usecases", "er-model", "rest-api"]

    skill_root = Path(__file__).resolve().parents[1]
    refs = skill_root / "references"
    today = _dt.date.today().isoformat()

    # Template filename -> Output filename mapping
    mapping: dict[str, tuple[str, str]] = {
        "domain-rules": ("template-domain-rules.md", "domain-rules.md"),
        "usecases": ("template-usecases.md", "usecases.md"),
        "er-model": ("template-entity-relationship-model.md", "entity-relationship-model.md"),
        "rest-api": ("template-rest-api-interface.md", "rest-api-interface.md"),
    }

    out_dir = Path(args.out)
    written: list[Path] = []

    for artifact in artifacts:
        template_name, out_name = mapping[artifact]
        template_path = refs / template_name

        if not template_path.exists():
            print(f"[WARN] Template not found: {template_path}")
            continue

        template = _read_text(template_path)
        content = _render(template, project=args.project, date=today)
        out_path = out_dir / args.project / out_name

        try:
            _write_text(out_path, content, force=args.force)
            written.append(out_path)
        except FileExistsError as e:
            print(f"[SKIP] {e}")

    for path in written:
        print(f"[OK] Wrote {path}")

    if not written:
        print("[INFO] No files written. Use --force to overwrite existing files.")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
