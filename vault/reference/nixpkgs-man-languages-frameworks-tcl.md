---
source: cairns/nixpkgs-man-languages-frameworks-tcl.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-tcl

> nixpkgs manual, languages-frameworks/tcl.section.md: User guide -- Tcl interpreters are available under the `tcl` and `tcl-X_Y` attributes, where `X_Y` is the Tcl version.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/tcl.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-language-tcl-user-guide

## User guide {#sec-language-tcl-user-guide}

Tcl interpreters are available under the `tcl` and `tcl-X_Y` attributes, where `X_Y` is the Tcl version.

Tcl libraries are available in the `tcl8Packages` and `tcl9Packages` attribute sets.
They are only guaranteed to work with the corresponding Tcl version,
but will probably also work if just the major version is the same (eg. 9.0 and 9.1) thanks to the [stubs mechanism](https://wiki.tcl-lang.org/page/Stubs).
If the Tcl version isn't important, use `tclPackages` instead,
which defaults to the version of the top-level `tcl`.

## Related cairns

- [[nix-reference]]
