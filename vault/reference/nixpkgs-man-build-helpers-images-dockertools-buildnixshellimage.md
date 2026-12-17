---
source: cairns/nixpkgs-man-build-helpers-images-dockertools-buildnixshellimage.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-dockertools-buildnixshellimage

> nixpkgs manual, build-helpers/images/dockertools.section.md: buildNixShellImage -- `buildNixShellImage` uses `streamNixShellImage` underneath to build a compressed Docker-compatible repository tarball of an image that sets up an environment...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/dockertools.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-pkgs-dockerTools-buildNixShellImage

## buildNixShellImage {#ssec-pkgs-dockerTools-buildNixShellImage}

`buildNixShellImage` uses [`streamNixShellImage`](#ssec-pkgs-dockerTools-streamNixShellImage) underneath to build a compressed Docker-compatible repository tarball of an image that sets up an environment similar to that of running `nix-shell` on a derivation.
Basically, `buildNixShellImage` runs the script created by `streamNixShellImage` to save the compressed image in the Nix store.

`buildNixShellImage` supports the same options as `streamNixShellImage`, see [`streamNixShellImage`](#ssec-pkgs-dockerTools-streamNixShellImage) for details.

[]{#ssec-pkgs-dockerTools-buildNixShellImage-example}

## Related cairns

- [[nix-reference]]
