---
source: cairns/nixpkgs-man-languages-frameworks-scheme-akku.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-scheme-akku

> nixpkgs manual, languages-frameworks/scheme.section.md: Akku -- About two hundred R6RS & R7RS libraries from Akku (which also mirrors snow-fort) are available inside the `akkuPackages` attrset, and the Akku executable its...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/scheme.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-scheme-package-management-akku

### Akku {#sec-scheme-package-management-akku}

About two hundred R6RS & R7RS libraries from [Akku](https://akkuscm.org/)
(which also mirrors [snow-fort](https://snow-fort.org/pkg))
are available inside the `akkuPackages` attrset, and the Akku executable
itself is at the top level as `akku`. The packages could be used
in a derivation's `buildInputs`, work inside of `nix-shell`, and
are tested using [Chez](https://www.scheme.com/) &
[Chibi](https://synthcode.com/wiki/chibi-scheme)
Scheme at build time.

Including a package as a build input is done in the typical Nix fashion.
For example, to include
[a bunch of SRFIs](https://akkuscm.org/packages/chez-srfi/)
primarily for Chez Scheme in a derivation, one might write:

```nix
{
  buildInputs = [
    chez
    akkuPackages.chez-srfi
  ];
}
```

The package index is located in `pkgs/tools/package-management/akku`
as `deps.toml`, and should be updated occasionally by running `./update.sh`
in the directory. Doing so will pull the source URLs for new packages and
more recent versions, then write them to the TOML.

## Related cairns

- [[nix-reference]]
