+++
name = "nixpkgs-man-hooks-npm-install-hook-npminstallhook-exclusive-variables"
description = "nixpkgs manual, hooks/npm-install-hook.section.md: `npmInstallHook` Exclusive Variables -- `dontNpmPrune` Whether to run {command}`npm prune` on the `node_modules` or not."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/npm-install-hook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#npm-install-hook-exclusive-variables

### `npmInstallHook` Exclusive Variables {#npm-install-hook-exclusive-variables}

#### `dontNpmPrune` {#npm-install-hook-dont-prune}

Whether to run {command}`npm prune` on the `node_modules` or not.
Defaults to `true`.

#### `npmInstallFlags` {#npm-install-hook-prune-flags}

Flags to pass to the {command}`npm prune` call for the `node_modules` of the package.
Defaults to `--omit=dev --no-save` which cannot be modified.

#### `dontNpmInstall` {#npm-install-hook-dont}

Controls whether `npmInstallHook` is enabled or not.
Defaults to `true`, so the hook will run.
