---
source: cairns/nixpkgs-man-hooks-tauri-tauri-exclusive-variables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-tauri-tauri-exclusive-variables

> nixpkgs manual, hooks/tauri.section.md: Tauri Exclusive Variables -- `tauriBuildFlags` Controls the flags passed to `cargo tauri build`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/tauri.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#tauri-hook-exclusive-variables

### Tauri Exclusive Variables {#tauri-hook-exclusive-variables}

#### `tauriBuildFlags` {#tauri-build-flags}

Controls the flags passed to `cargo tauri build`.

#### `tauriBundleType` {#tauri-bundle-type}

The [bundle type](https://tauri.app/reference/javascript/api/namespaceapp/#bundletype) to build.

#### `dontTauriBuild` {#dont-tauri-build}

Disables using `tauriBuildHook`.

#### `dontTauriFixup` {#dont-tauri-fixup}

Disables the `tauriFixupHook` pre fixup phase.

#### `dontTauriInstall` {#dont-tauri-install}

Disables using `tauriInstallPostBuildHook` and `tauriInstallHook`.

## Related cairns

- [[nix-reference]]
