#!/usr/bin/env python3
"""Validate TU9 inputs and stage the checked-in base-v9 ReXGlue manifest.

ReXGlue detects an adjacent default.xexp automatically at codegen time. This helper
validates the local executable and patch hashes, then copies the base-v9 manifest;
it does not run codegen or claim that all game functions are supported.

Example:
  python3 scripts/prepare_custom_tu_manifest.py \
    --base-manifest gtav/gtav_manifest.base_v9.toml \
    --default-xex /path/to/default.xex \
    --xexp /path/to/default.xexp \
    --expected-xex-sha256 f0ca93fbe6b3dfbf50c026e0d77a71e8294b13a5a775af1b6a64f07b0fc10a3d \
    --output gtav/gtav_manifest.custom_tu9.toml

The caller must still run the pinned ReXGlue codegen against the actual files,
inspect unresolved branches/calls, and generate matching expected hashes.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import re
import sys


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-manifest", type=Path, required=True)
    parser.add_argument("--default-xex", type=Path, required=True)
    parser.add_argument("--xexp", type=Path, required=True)
    parser.add_argument("--expected-xex-sha256", required=True)
    parser.add_argument("--expected-xexp-sha256", default="626d9171c7b24dc822f8d9e66b4f1f2cba741f7121482d60e529b2633d714f55")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    expected = args.expected_xex_sha256.lower()
    if not re.fullmatch(r"[0-9a-f]{64}", expected):
        parser.error("--expected-xex-sha256 must be 64 hexadecimal characters")
    for path in (args.base_manifest, args.default_xex, args.xexp):
        if not path.is_file():
            parser.error(f"required input does not exist: {path}")

    expected_patch = args.expected_xexp_sha256.lower()
    if not re.fullmatch(r"[0-9a-f]{64}", expected_patch):
        parser.error("--expected-xexp-sha256 must be 64 hexadecimal characters")
    actual = sha256(args.default_xex)
    if actual != expected:
        print(f"XEX SHA-256 mismatch: expected {expected}, got {actual}", file=sys.stderr)
        return 2
    actual_patch = sha256(args.xexp)
    if actual_patch != expected_patch:
        print(f"XEXP SHA-256 mismatch: expected {expected_patch}, got {actual_patch}", file=sys.stderr)
        return 2

    manifest = args.base_manifest.read_text(encoding="utf-8")
    if 'file_path = "assets/default.xex"' not in manifest:
        parser.error("base manifest does not target assets/default.xex")
    output = manifest
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(output, encoding="utf-8", newline="\n")
    print(f"Prepared {args.output}")
    print(f"default.xex sha256: {actual}")
    print(f"default.xexp sha256: {actual_patch}")
    print("ReXGlue will auto-detect assets/default.xexp beside assets/default.xex during codegen.")
    print("NOTE: manifest staging only; codegen and generated-code validation remain required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
