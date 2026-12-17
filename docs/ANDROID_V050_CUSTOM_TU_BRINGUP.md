# Android v0.5.0 custom TU bring-up

Status: development in progress; no playable APK is claimed.

## Fixed target
- Android app/toolchain baseline: upstream Android v0.5.0 toolchain APK, pinned by SHA-256 in the Android workflow.
- Target game package: Xbox 360 title ID 545408A7.
- User's target TU file SHA-256: 641eb6952bd220cd6bce3148576a7d3faa742c8fc64d1c047c74ca10b3c6d673 (reported size approximately 349 MB).
- Separate 126 MB reference TU is not the target and must remain untouched.

## Verified repository state
- The checked-in gtav/gtav_manifest.toml explicitly describes TU27 (0x00001B09), so it must not be reused as if it were the user's custom TU.
- The Android workflow builds the Android runtime and shell. By itself it does not regenerate game code or a game-specific ARM64 library from the target TU.
- The workflow was corrected to trigger on this branch. Its APK is a development shell build only until target-specific codegen, native library, pack hashes and runtime tests are complete.

## Required gates before a playable release
1. Identify the target TU format/version from locally extracted metadata and validate the target file hash.
2. Establish the exact matching default.xex/default.xexp and title update executable relationship. Do not infer a TU number from the filename alone.
3. Generate a separate manifest and ReXGlue output for that exact executable; retain generated logs and unresolved branch/call reports.
4. Resolve all required function entries from real binary evidence; never suppress InvalidFunctionTrap or guess a stub.
5. Build the game-specific Android ARM64 library against the v0.5.0 runtime/toolchain.
6. Generate expected.txt/pack metadata from the exact target game data and verify hashes.
7. Install and test on device through boot, menu, save/load and sustained gameplay. A successful compile or APK packaging is not gameplay verification.

## Data handling
Do not commit, upload, or publish copyrighted XEX, ISO, TU, RPF or game assets. Keep user-owned game data local. Commit only source, manifests, scripts, non-sensitive diagnostics and hashes needed for reproducible checks.

## Local TU inspection (no game data upload)

The repository now includes `scripts/stfs_extract.py inspect`. Run it against the target package on the user's device or PC; it prints only package metadata, the package SHA-256, and the internal file-name/size inventory. It does not extract or upload game data.

Termux example (from the existing clone):
```sh
python "$HOME/gtav-recomp-source/scripts/stfs_extract.py" inspect "$HOME/storage/shared/Download/Xbox 360/tu00000009_00000000"
```

The output must confirm the reported SHA-256
`641eb6952bd220cd6bce3148576a7d3faa742c8fc64d1c047c74ca10b3c6d673`.
Keep the 126 MB reference TU untouched. Share the text output only; do not upload the package or extracted files.

## Target TU payload hashes verified locally

The user's local inspection output confirms the package SHA-256 and title metadata above. The package contains two copies of `default.xexp` with identical SHA-256:
`626d9171c7b24dc822f8d9e66b4f1f2cba741f7121482d60e529b2633d714f55`.

The Disc 1 `update.rpf` SHA-256 is
`f39b23b381139ab17be910deecf33a788f170bd8887eb3a889be242f71a03243`.
The Disc 2 `update.rpf` SHA-256 is
`bd0b9cea078493729400c6c86faed54b39cdbafa06308fe06f8721443941a7d6`.

The existing local Android pack's expected TU entries (recorded in the bring-up notes) match the Disc 2 `default.xexp` and `update.rpf` hashes and sizes exactly. This validates those two TU payload entries against the custom TU package; it does not yet prove the pack's game library was generated from the correct matching base XEX, nor that the library boots.
