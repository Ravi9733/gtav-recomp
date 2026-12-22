# Android TU9 widescreen and trainer port

This branch is based on `wip/termux-android-tu-work` and keeps the TU9 work isolated.

## Compatibility rules

- Do not import the TU27 trainer command table as-is. Trainer actions call GTA script commands; TU9 must be checked against its own script-command set before any action is enabled.
- Do not change generated TU9 code, game binaries, shaders, title-update files, or APK assets in this source-only port.
- Keep the existing Android native renderer and SDL input path intact.
- A playable APK still needs the locally generated TU9 game libraries and local game assets. GitHub Actions may validate/build the open source shell, but must not package or publish Rockstar-derived game content.

## Port sequence

1. **Widescreen:** add a TU9-safe aspect-ratio path only after tracing the TU9 camera/HUD aspect handling. The current branch letterboxes to 16:9 in `gtav/src/native/renderer.cpp`; changing only the final Vulkan viewport would stretch/crop the picture and would not correctly widen the game camera or HUD.
2. **Menu:** adapt the phone-sized Settings/Trainer tab layout and styling without replacing TU9-specific menu settings or input handling.
3. **Trainer:** add the UI and queue first; enable individual actions only after confirming each command exists in TU9. Keep unverified actions disabled.
4. **Build:** run source/Android CI checks. The final playable APK is assembled locally with the user's private TU9 libraries/assets.

## Initial inspection

- Existing Android menu and controller/touch input are already present.
- The current presentation path uses a centred 16:9 viewport with black bars on wider phone screens.
- The reference Android fork's trainer is script-command driven and was documented/tested against a different TU build. Its commands are not assumed compatible with TU9.
