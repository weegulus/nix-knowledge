---
source: cairns/nixpkgs-man-hooks-npm-config-hook-npmconfighook-exclusive-variables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-npm-config-hook-npmconfighook-exclusive-variables

> nixpkgs manual, hooks/npm-config-hook.section.md: `npmConfigHook` Exclusive Variables -- `npmDeps` Derivation that contains the npm package dependencies.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/npm-config-hook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#npm-config-hook-exclusive-variables

### `npmConfigHook` Exclusive Variables {#npm-config-hook-exclusive-variables}

#### `npmDeps` {#npm-config-hook-deps}

Derivation that contains the npm package dependencies.
Usually built with `fetchNpmDeps`.
This attribute is required or the hook will abort the build.

#### `makeCacheWritable` {#npm-config-hook-writable-cache}

Whether to make the dependency cache writable prior to installing the dependencies.
Don't set this unless npm tries to write to the cache directory.

#### `npmInstallFlags` {#npm-config-hook-install-flags}

Flags to pass to the {command}`npm ci` call for installing the dependencies to the build environment.
Defaults to `--ignore-scripts`, which cannot be removed.
This does not control anything with the `npmInstallHook`.

#### `npmRebuildFlags` {#npm-config-hook-rebuild-flags}

Flags to pass to the {command}`npm rebuild` command after the dependencies are installed to the environment.

## Related cairns

- [[nix-reference]]
