---
source: cairns/tauri-cross-build-nixos.md
tags: [tauri, nixos, cross-compile, windows, android, rust]
type: reference
status: migrated
verified: 2026-09-29
---

# tauri-cross-build-nixos

> Cross-building a Tauri v2 app to Windows and Android from NixOS: nixpkgs rustc ships std only for the host and a few bare targets, so rustup must do the cross-compiling; Tauri gates its bundlers on the host OS; Android needs a cdylib lib target, fully pinned SDK components and a signing step; and rustup, gradle and the emulator default to big caches that can exhaust a small filesystem.

Built, run and inspected 2026-09-29. Windows: exe produced by cargo-xwin, import table read with objdump, strings read with binutils, launched under wine 11.0 on a throwaway Xvfb display. Android: APK built by cargo-tauri 2.11.4, contents listed with unzip, manifest read with aapt2, signature checked with apksigner verify, then installed and launched on an x86_64 emulator with a screenshot pulled over adb.

## The one fact everything else follows from

```
$ ls $(rustc --print sysroot)/lib/rustlib/
bpfeb-unknown-none  bpfel-unknown-none  wasm32-unknown-unknown
wasm32v1-none       x86_64-unknown-linux-gnu
```

**nixpkgs' rustc has no Windows std and no Android std.** It is not a flag or a feature: the derivation does not ship them. So the compiler has to come from rustup while nixpkgs keeps supplying the SDKs, linkers and CLI around it. The rustup toolchain must be first on `PATH` or nixpkgs' rustc silently wins and the target fails to resolve.

## Tauri bundlers are gated on the host OS

```
$ cargo-tauri build --help     # on linux
-b, --bundles [<BUNDLES>...]   [possible values: deb, rpm, appimage]
```

The list is the same on `cargo-tauri bundle`. There is no nsis and no msi to ask for from Linux, so `--target x86_64-pc-windows-msvc` has to be paired with `--no-bundle` and the deliverable is the bare `<app>.exe`. That is fine for distribution (a single file, like the AppImage), but it means no installer and therefore no installer-driven WebView2 bootstrapper.

## The Windows exe needs WebView2, and says so itself

The import table is clean: ADVAPI32, kernel32, ole32, user32, the api-ms-win-crt stubs, nothing else. WebView2 is loaded at run time, not imported, so `objdump -p` will not warn you. The binary carries the answer instead:

```
Could not find the WebView2 Runtime.
Make sure it is installed or download it from
  https://developer.microsoft.com/en-us/microsoft-edge/webview2
```

Run it under wine (which has no WebView2) and you get exactly that dialog over the app's own window. That is the cheapest proof that the PE is valid and that the dependency is real. Whether a given Windows box already has the runtime is unknown and was not tested.

## Android: the crate shape is not optional

`cargo tauri android build` runs `cargo build --lib`, because Android has no `main()`: the Rust side is a `.so` that `TauriActivity` loads. A desktop-only crate answers `error: no library targets found in package` followed by the crate name.

The fix is the shape `tauri init` generates, which is worth copying rather than recalling. In `Cargo.toml`, a `[lib]` section with `name = "<crate>_lib"` and `crate-type = ["staticlib", "cdylib", "rlib"]`. In `lib.rs`, a `pub fn run()` annotated `#[cfg_attr(mobile, tauri::mobile_entry_point)]` that builds the app with `tauri::Builder::default().run(tauri::generate_context!())`. In `main.rs`, `fn main()` calls `<crate>_lib::run()`.

Scaffold a throwaway app with `cargo-tauri init --ci` and read it: the template is the source of truth and it costs one command.

## Every SDK component must be pinned, because /nix/store is read-only

Gradle's reflex when something is missing is to download it. Against a composed androidenv SDK that produces:

```
Failed to install the following SDK components:
      build-tools;35.0.0 Android SDK Build-Tools 35
  The SDK directory is not writable (/nix/store/...-androidsdk/libexec/android-sdk)
```

Two separate bites, both from tauri 2.11.4's generated gradle project:

```
platformVersions   "36"      app/build.gradle.kts sets compileSdk and targetSdk to 36
buildToolsVersions "35.0.0"  AGP 8.11.0 resolves R8 against 35.0.0 specifically, NOT 36
```

The version it demands is not the version you would guess from compileSdk. Read the error, add the exact string, rebuild.

## An unsigned APK installs nowhere

`tauri android build --apk` emits `app-universal-release-unsigned.apk`. The generated `build.gradle.kts` has no signingConfig block at all, so there is nothing to configure. Sign it afterwards instead, which also keeps the key out of the generated tree:

```
zipalign -p -f 4 unsigned.apk aligned.apk     # must happen BEFORE signing
apksigner sign --ks <keystore> --ks-key-alias <alias> --out signed.apk aligned.apk
apksigner verify --verbose signed.apk
```

Expect `v1 scheme (JAR signing): false` with v2 and v3 true. That is correct for a modern APK: there is no META-INF cert any more, so keytool cannot inspect a built APK and apksigner is the only tool that can.

The signing key cannot be regenerated: lose it and nobody who installed a build can ever take an update. Back it up and keep it out of version control.

## Default cache locations can exhaust a small filesystem

Three tools default into the home directory or `$TMPDIR`, and all three are large:

- rustup (toolchain plus 5 target stds) under `~/.rustup`: move it with `RUSTUP_HOME`.
- gradle (dists plus maven cache) under `~/.gradle`: move it with `GRADLE_USER_HOME`.
- the emulator AVD, which needs about 7.4 GB, under `$TMPDIR`: move it with `TMPDIR`.

The emulator one is the sneakiest, because `androidenv.emulateApp`'s runner overrides `ANDROID_AVD_HOME` unconditionally to `$TMPDIR/nix-android-user-home-XXXX/avd`. Setting `ANDROID_AVD_HOME` does nothing; only `TMPDIR` moves it. Two failure signatures, both far from the cause. If the filesystem is too small the emulator prints `FATAL | Not enough space to create userdata partition` and states the roughly 7.4 GB it needs. If the AVD dir does not exist at all, the emulator exits instantly and the runner hangs forever on `adb wait-for-device` with no error printed. A hang is the error message.

## Verify the artifact, not the exit code

Both of these ran, neither was assumed:

- wine on Xvfb: the app window plus an `Error` window, screenshotted.
- x86_64 emulator: `Success` install, `topResumedActivity=<package>/.MainActivity`, empty `logcat -b crash`, screenshot pulled with `adb shell screencap`.

The emulator screenshot is also where layout problems on a small (320dp) screen show up even when the app runs fine. Building for a platform is not the same as designing for it.

## Related cairns

- [[nix-vendored-source-traps]]
