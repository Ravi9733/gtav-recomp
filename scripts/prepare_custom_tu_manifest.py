#!/usr/bin/env python3
"""Prepare a patched-XEX ReXGlue manifest from the checked-in base-v9 manifest.

This does not run codegen or claim that a title update is supported. It only stages
ReXGlue's patch_file_path/patched_file_path fields after verifying the supplied
Disc 2 default.xex against the SHA-256 recorded for the target local dump.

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
    if "patch_file_path" in manifest or "patched_file_path" in manifest:
        parser.error("base manifest already contains patch fields; refusing to rewrite it")
    anchor = 'file_path = "assets/default.xex"'
    if manifest.count(anchor) != 1:
        parser.error("base manifest does not contain the expected entrypoint file_path exactly once")

    replacement = (
        anchor + '\n'
        + 'patch_file_path = "assets/default.xexp"\n'
        + 'patched_file_path = "assets/default_patched.xex"'
    )
    output = manifest.replace(anchor, replacement, 1)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(output, encoding="utf-8", newline="\n")
    print(f"Prepared {args.output}")
    print(f"default.xex sha256: {actual}")
    print(f"default.xexp sha256: {actual_patch}")
    print("NOTE: manifest staging only; ReXGlue codegen and generated-code validation remain required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
