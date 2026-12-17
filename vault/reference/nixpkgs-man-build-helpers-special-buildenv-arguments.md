---
source: cairns/nixpkgs-man-build-helpers-special-buildenv-arguments.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-buildenv-arguments

> nixpkgs manual, build-helpers/special/buildenv.section.md: Arguments -- `buildEnv` takes fixed-point arguments (`buildEnv (finalAttrs: { })`) as well as a plain attribute set.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/buildenv.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-buildEnv-arguments

## Arguments {#sec-buildEnv-arguments}

`buildEnv` takes [fixed-point arguments (`buildEnv (finalAttrs: { })`)](#chap-build-helpers-finalAttrs) as well as a plain attribute set.

Unless otherwise noted, arguments can be overridden directly using [`<pkg>.overrideAttrs`](#sec-pkg-overrideAttrs).

`buildEnv` enforces [structured attributes (`{ __structuredAttrs = true; }`)](https://nix.dev/manual/nix/2.18/language/advanced-attributes.html#adv-attr-structuredAttrs).

- `name` or `pname` and `version` (required):
    The name of the environment.

- `paths` (required):
    The derivations or store paths to symlink ("install").

    The elements can be any path-like object that string-interpolates to a store path.
    The priority of each path is taken from `<path>.meta.priority` and falls back to `lib.meta.defaultPriority` if not set.

    The argument `paths` is passed as attribute `passthru.paths` to prevent unexpected context pollution.
    `passthru.paths` can be overridden with `<pkg>.overrideAttrs`.

-   `extraOutputsToInstall` (default to `[ ]`):
    Package outputs to include in addition to what `meta.outputsToInstall` specifies.

-   `includeClosures` (default to `false`):
    Whether to include closures of all input paths.
    The list of the closure paths are constructed with `writeClosure`.
    They are installed with lower priority and with build-time exceptions silenced.

-   `extraPrefix` (default to `""`):
    Root the result in directory `"$out${extraPrefix}"`, e.g. `"/share"`.

-   `ignoreCollisions` (default: `false`):
    Don't fail the build upon content collisions.

-   `checkCollisionContents` (default: `true`):
    If there is a collision, check whether the contents and permissions match; and only if not, throw a collision error.

-   `ignoreSingleFileOutputs` (default: `false`):
    Don't fail the build upon single-file outputs.

-   `manifest` (default: `""`):
    The manifest file (if any). A symlink `$out/manifest` will be created to it.

-   `pathsToLink` (default: `[ "/" ]`):
    The paths (relative to each element of `paths`) that we want to symlink (e.g., `["/bin"]`).
    Any file outside the directories in this list won't be symlinked into the produced environment.

-   `postBuild` (default: `""`):
    Shell commands to run after building the symlink tree.

-   `passthru` and `meta` (default: `{ }`):
    `stdenv.mkDerivation`-supported attributes not passing down to `builtins.derivation`.

-   `derivationArgs` (default: `{ }`):
    Additional `stdenv.mkDerivation` arguments, such as `nativeBuildInputs`/`buildInputs` for `postBuild` dependencies and setup hooks.

    `derivationArgs` is not passed down to `stdenv.mkDerivation`.
    Override its attributes directly via `<pkg>.overrideAttrs` and reference directly via `finalAttrs`.

## Related cairns

- [[nix-reference]]
