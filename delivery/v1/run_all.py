#!/usr/bin/env python3
"""
run_all.py — Single-command deterministic rebuild for THE SAL VOLCANO.

MIT License. Python 3.11 standard library only. Relative paths only. Zero network calls.
No external code lifted.

Usage:
    python run_all.py
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from ash_audit import run_ash_audit
from eruption import build_eruption_html
from magma import BASE_DIR, run_magma


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def generate_manifest(root: Path = BASE_DIR) -> Path:
    """Generate MANIFEST.md listing every shipped file with byte size and SHA-256."""
    manifest_path = root / "MANIFEST.md"
    files = sorted(
        p
        for p in root.rglob("*")
        if p.is_file()
        and p.name != "MANIFEST.md"
        and "__pycache__" not in p.parts
        and not p.name.startswith(".")
    )

    lines = [
        "# MANIFEST.md — THE SAL VOLCANO Delivery Manifest",
        "",
        "Generated deterministically by `python run_all.py`. Lists every shipped file (excluding `MANIFEST.md` itself to avoid hash self-reference), with exact byte sizes and SHA-256 digests.",
        "",
        "| File | Size (bytes) | SHA-256 |",
        "| --- | ---: | --- |",
    ]

    for p in files:
        rel = p.relative_to(root).as_posix()
        size = p.stat().st_size
        digest = sha256_file(p)
        lines.append(f"| `{rel}` | {size} | `{digest}` |")

    lines.append("")
    manifest_path.write_text("\n".join(lines), encoding="utf-8")
    return manifest_path


def main() -> None:
    magma_data = run_magma()
    audit_data = run_ash_audit(magma_data)
    build_eruption_html(magma_data, audit_data)
    manifest_path = generate_manifest()

    print("=== THE SAL VOLCANO :: BUILD COMPLETE ===")
    print(f"Volcanic Index ('the Boom') [Sal Vulcano]: {magma_data['the_boom']}")
    print("Head-to-Head Magma v1:")
    for row in magma_data["subjects_ranked"]:
        print(f"  #{row['rank']} {row['name']}: {row['volcanic_index']}")
    print(f"Ash Audit Verdict: {audit_data['verdict_headline']}")
    print(f"Manifest written: {manifest_path.name}")


if __name__ == "__main__":
    main()
