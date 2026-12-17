# Android 0.5.0 — custom TU compatibility work

Status: bring-up started; not yet supported or gameplay-verified.

## Target
- Base: GTA V Xbox 360, Title ID 545408A7.
- Target update: user's 349 MB file named `tu00000009_00000000`.
- Target SHA-256: `641eb6952bd220cd6bce3148576a7d3faa742c8fc64d1c047c74ca10b3c6d673`.
- The separate 126 MB file under `0C48794E/` is the original/reference update and is not the target.
- Do not commit game binaries, XEX, ISO, title-update payloads, or extracted copyrighted assets.

## Compatibility gates
1. Identify the exact TU/XEX2 metadata and confirm the executable image/version from the user's local file; filename/size alone is not proof of TU identity.
2. Generate a TU-specific ReXGlue manifest and codegen output from the matching executable + patch. Do not reuse the repository's TU27 manifest or the v9 baseline manifest as if they were equivalent.
3. Resolve all codegen gaps/indirect-call targets from the matching binary. Never hide unresolved-function traps or substitute guessed stubs.
4. Build the ARM64 Android game library and pack from that exact generated output. Generate expected hashes from the matching disc/TU files and bind the pack to the correct shell/runtime version.
5. Keep the Android 0.5.0 shell, SDL/GameActivity, Vulkan/Adreno path and fullscreen/touch UI compatible; verify APK/pack installation and capture startup logs.
6. Test actual boot and sustained gameplay on device. A successful compile or APK packaging alone is not acceptance.

## Current repository findings
- The public upstream 0.5.0 Android APK workflow imports the 0.5.0 toolchain APK and builds the Android runtime/shell; it does not, by itself, regenerate game code for this custom TU.
- The repository manifest currently identifies the TU27 build (update build value `0x00001B09`). It must not be silently reused for the custom update.
- Existing Android pack format uses a shell hash plus `expected.txt`; the pack's native game library and expected file hashes must come from the same TU-specific build.

## Acceptance
Only mark this target supported when the exact target hash is validated, the generated game library and pack are reproducible, wrong/reference TUs are rejected, the APK installs, the game boots past initialization, and gameplay is verified on the target Android device.
