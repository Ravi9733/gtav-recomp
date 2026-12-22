# Android TU9 widescreen and trainer port

This branch is based on `wip/termux-android-tu-work`. The TU9 work branch remains untouched.

## Implemented in this branch

- Phone-sized dark/green ImGui theme and touch-sized setting rows.
- Responsive phone menu frame with Settings and Trainer tabs.
- Trainer page is deliberately an inert compatibility placeholder; no unverified GTA script command is called.
- Controller shortcut: RB + Back opens Settings; RB + R3 opens the Trainer. The existing touch Menu button still opens Settings.
- CMake includes the new native menu style translation unit.

## Remaining work

### Widescreen
The current TU9 renderer presents a 16:9 image in a centred viewport. A real widescreen port must also update the game's camera projection and HUD layout. Merely widening the final Vulkan viewport would distort the image or leave the HUD/camera wrong. The reference fork's `gtav_widescreen` cvars and camera/HUD changes are not assumed TU9-compatible. Next step is to trace the TU9 camera/HUD functions and implement against the TU9 generated symbols, with 16:9 fallback.

### Trainer
The reference fork's trainer issues GTA script commands and was developed against another title-update build. TU27 command IDs are not copied into this TU9 branch. The trainer UI and action queue can be added, but each action stays disabled until its command ID and argument layout are verified against TU9. Save-mutating actions require particular care.

### Build and APK
No Android compile or device runtime test has been run from GitHub. The GitHub connector can commit source, but cannot access the user's local NDK/SDK build tree. A complete playable APK still requires the user's locally generated TU9 game library and local game assets; these must not be uploaded or published. GitHub CI must not package Rockstar-derived code, data, or shaders.

## Validation status

- Source edits are committed to this feature branch.
- Build validation: pending on the user's Android/Termux environment.
- Widescreen camera/HUD: pending TU9 symbol tracing.
- Trainer actions: intentionally disabled pending TU9 script-command verification.
