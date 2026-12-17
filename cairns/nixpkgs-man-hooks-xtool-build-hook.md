+++
name = "nixpkgs-man-hooks-xtool-build-hook"
description = "nixpkgs manual, hooks/xtool-build-hook.section.md: `xtoolBuildHook` -- Build iOS apps from SwiftPM packages with xtool."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/xtool-build-hook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#xtool-build-hook

# `xtoolBuildHook` {#xtool-build-hook}

Build iOS apps from SwiftPM packages with [xtool](https://xtool.sh).
It links the Darwin SDK from `xtool.sdk` into the build environment, runs {command}`xtool dev build`, and copies the resulting `.app` (or `.ipa`) into `$out`.

The hook only works on Linux.
The SDK needs Xcode, which must be added to the Nix store manually.

The hook provides Swift, so only `swiftpm` needs to be added.
List `xtoolBuildHook` before `swiftpm` in `nativeBuildInputs`, since the SwiftPM hook would otherwise set the build and install phases.
