---
source: cairns/nixpkgs-man-packages-vcpkg-nix-specific-environment-variables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-vcpkg-nix-specific-environment-variables

> nixpkgs manual, packages/vcpkg.section.md: Nix specific environment variables -- The wrapper also provides some new nix-specific environment variables that let you control some of the wrapper functionality.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/vcpkg.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-vcpkg-nix-envvars

## Nix specific environment variables {#sec-vcpkg-nix-envvars}

The wrapper also provides some new nix-specific environment variables that let you control some of the wrapper functionality.

- `NIX_VCPKG_WRITABLE_PATH = <path>`

   Set this environment variable to specify the path where `vcpkg` will store buildtime artifacts.
   This will become the base path for all of the other paths.

- `NIX_VCPKG_DEBUG_PRINT_ENVVARS = true | false`

   Set this to `true` for the wrapper to print the corresponding environment variables for the arguments that will be provided to the unwrapped executable.
   The list of variables will be printed right before invoking `vcpkg`.
   This can be useful if you suspect that the wrapper for some reason was unable to prioritize user-provided cli args over its default ones, or for fixing other issues like typos or unexpanded environment variables.

## Related cairns

- [[nix-reference]]
