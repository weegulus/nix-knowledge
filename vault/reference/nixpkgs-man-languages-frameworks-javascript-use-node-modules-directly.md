---
source: cairns/nixpkgs-man-languages-frameworks-javascript-use-node-modules-directly.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-javascript-use-node-modules-directly

> nixpkgs manual, languages-frameworks/javascript.section.md: Use `node_modules` directly -- Each tool has an abstraction to build the node_modules (dependencies) directory.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/javascript.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#javascript-using-node_modules

### Use `node_modules` directly {#javascript-using-node_modules}

Each tool has an abstraction to build the node_modules (dependencies) directory.
You can always use the `stdenv.mkDerivation` with the node_modules to build the package (symlink the node_modules directory and then use the package build command).
The `node_modules` abstraction can also be used to build some web framework frontends.
For an example of this, see how [plausible](https://github.com/NixOS/nixpkgs/blob/master/pkgs/by-name/pl/plausible/package.nix) is built.
Then, when building the frontend, you can symlink the `node_modules` directory.

## Related cairns

- [[nix-reference]]
