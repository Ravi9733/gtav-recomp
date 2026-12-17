# Custom GTA V Android Bring-up Status

**User's target:** the user's own 349 MB Xbox 360 update package, on Android ARM64. Do not substitute the 126 MB reference package, stock TU27, or a generic Android shell APK.

## Verified repository state

- Working branch: `wip/termux-android-tu-work`
- Latest source/status commit before this note: `ef3a08a54b25e457bdca2157b88c2a43d654d0f7`
- `gtav/gtav_manifest.toml` currently describes TU27 build `0x00001B09`; it is not the user's custom update manifest.
- The custom TU38 manifest and its generated C++ source set are not yet present in this branch.
- The Android fullscreen workflow currently builds/packages the Android shell; that alone does not prove support for the user's update.

## Important update-package identity check

The user's 349 MB file has SHA-256:

```
641eb6952bd220cd6bce3148576a7d3faa742c8fc64d1c047c74ca10b3c6d673
```

A prior metadata inspection of this exact file identified a LIVE/XEX2 package for Title ID `545408A7`, matching GTA V TU9 / “Definitive Los Santos 1.6”. This conflicts with calling it TU38. The filename `tu00000009_00000000` also suggests TU9, but filenames alone are not authoritative. Treat the 349 MB package as the user's custom target; do not silently relabel it TU38 until the local manifest/build metadata proves that identity. Keep the 126 MB reference file separate and untouched.

## Known generated-code investigation

A previous custom generated-code run reported unresolved indirect-call target `0x83831578`. The correct fix is to identify the real function/thunk using the matching executable and generated metadata. Do not suppress the trap, redirect it to an unrelated function, or add a guessed no-op stub.

## Required source-only inputs

Import these from the user's local Termux/Ubuntu workspace:

1. `gtav_manifest.custom-tu-38-test.toml` (or the actual manifest used for the 349 MB target)
2. ReXGlue codegen diagnostics for unresolved branches/calls
3. Runtime log around `0x83831578`

Do not upload or commit XEX, ISO, title-update binaries, or other copyrighted game data. Manifest and text diagnostics are sufficient for source-level analysis.

## Completion gates

- [ ] Reconcile the 349 MB package's actual update/build identity with its manifest and expected-hash format.
- [ ] Preserve existing base/TU27 manifests; add a separate manifest for the verified custom target.
- [ ] Generate the matching source set with the compatible ReXGlue toolchain.
- [ ] Resolve missing functions, indirect calls, and branch targets from actual metadata.
- [ ] Add an Android ARM64 build path that compiles the target-specific generated sources.
- [ ] Pass ARM64 compile and link in CI.
- [ ] Produce an artifact labelled with the verified update identity (never relabel a generic/TU27 APK).
- [ ] Install on the user's device, pass local hash/setup validation, boot into gameplay, and inspect runtime logs.

**Status: NOT YET SUPPORTED / NOT YET DEVICE-VERIFIED.** A successful generic Android APK build is not proof of update support.
