---
source: cairns/nixpkgs-man-build-helpers-special-mkprotonbinderivation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-mkprotonbinderivation

> nixpkgs manual, build-helpers/special/mkprotonbinderivation.section.md: pkgs.mkProtonBinDerivation -- `pkgs.mkProtonBinDerivation` packages a prebuilt release of Proton, or of another Steam compatibility tool, for use with the NixOS option `programs.steam.ext...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/mkprotonbinderivation.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-mkProtonBinDerivation

# pkgs.mkProtonBinDerivation {#sec-pkgs-mkProtonBinDerivation}

`pkgs.mkProtonBinDerivation` packages a prebuilt release of Proton, or of another Steam compatibility tool, for use with the NixOS option [`programs.steam.extraCompatPackages`](https://search.nixos.org/options?show=programs.steam.extraCompatPackages).

The tool is installed into the `steamcompattool` output, which is what `programs.steam.extraCompatPackages` adds to Steam.
The release for the host system is symlinked into it, except for `compatibilitytool.vdf`, which is copied so the name of the tool can be replaced with `steamDisplayName`.
If the release has a `proton` script, `mkProtonBinDerivation` copies and patches it.
The patched script makes Wine re-apply `wine.inf` when Proton upgrades a prefix to a new version, for example to register new services.
Without the patch, Wine skips `wine.inf` on upgrades, because every file in the Nix store has the same modification time.

`mkProtonBinDerivation` supports [fixed-point arguments](#chap-build-helpers-finalAttrs), and accepts all the attributes of `stdenvNoCC.mkDerivation`.

## Related cairns

- [[nix-reference]]
