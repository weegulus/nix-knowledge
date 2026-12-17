---
source: cairns/nixpkgs-man-hooks-npm-build-hook-npmbuildhook-exclusive-variables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-npm-build-hook-npmbuildhook-exclusive-variables

> nixpkgs manual, hooks/npm-build-hook.section.md: `npmBuildHook` Exclusive Variables -- `npmBuildScript` Controls the script ran to build the npm package within the `package.json` file.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/npm-build-hook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#npm-build-hook-exclusive-variables

### `npmBuildHook` Exclusive Variables {#npm-build-hook-exclusive-variables}

#### `npmBuildScript` {#npm-build-hook-script}

Controls the script ran to build the npm package within the `package.json` file.
Required to be set, usually to `build`, but can vary between packages.

#### `npmBuildFlags` {#npm-build-hook-flags}

Controls the arguments to the {command}`npm run $npmBuildScript` command.

#### `dontNpmBuild` {#npm-build-hook-dont}

Disables `npmBuildHook` when enabled

## Related cairns

- [[nix-reference]]
