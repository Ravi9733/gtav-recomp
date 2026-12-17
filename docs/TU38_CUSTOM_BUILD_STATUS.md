# Custom TU38 Android Bring-up Status

**Target:** the user's own GTA V Xbox 360 TU38 build on Android ARM64.  
**Not the target:** stock/original TU27, the upstream v0.5.0 APK, or a generic Android shell build.

## Verified repository state

- Working branch: `wip/termux-android-tu-work`
- Baseline HEAD inspected: `2cb9ba6d4c92e7ff370b84771538ce590482c038`
- `gtav/gtav_manifest.toml` explicitly describes its entrypoint additions as TU27 build `0x00001B09`.
- The checked-in manifest includes TU27 pointer targets `0x838355B8` and `0x838355D0`.
- The branch tree does not contain the local `gtav_manifest.custom-tu-38-test.toml` or the generated custom TU38 source directory.
- The current Android fullscreen workflow imports the v0.5.0 Android toolchain APK and packages the Android shell. It does not, by itself, generate or select the user's TU38 code.

## Known TU38 runtime investigation

A previously observed custom TU38 unresolved indirect-call target is `0x83831578`. The correct fix is to identify the real TU38 function/thunk and register or generate it from the matching TU38 metadata. Do not suppress the unresolved-call trap, redirect it to an unrelated function, or add a guessed no-op stub.

## Required next input

The custom TU38 manifest and text diagnostics are in the user's local Termux/Ubuntu workspace and are not currently in this repository branch. To proceed safely, import:

1. `gtav_manifest.custom-tu-38-test.toml`
2. The latest ReXGlue codegen output identifying unresolved branches/calls.
3. The latest runtime log around unresolved target `0x83831578`.

Do **not** upload or commit XEX, game archives, title updates, or other copyrighted game data. The manifest and text diagnostics are sufficient for source-level analysis.

## Completion gates

- [ ] Confirm TU38 build/update identity and expected-hash format using local metadata.
- [ ] Preserve the existing base/TU27 manifests; add a separate TU38 manifest.
- [ ] Generate the TU38 source set with the matching ReXGlue toolchain.
- [ ] Resolve all TU38 missing functions, indirect calls, and branch targets from actual metadata.
- [ ] Add a TU38-specific Android build configuration that compiles the TU38-generated sources.
- [ ] Pass Android ARM64 compile and link in CI.
- [ ] Produce an artifact explicitly labelled TU38 (never relabel a generic/TU27 APK).
- [ ] Install on the target device, pass local game hash/setup validation, boot into gameplay, and inspect runtime logs.

**Status: NOT YET TU38-SUPPORTED.** A successful generic Android APK build is not proof of TU38 support.