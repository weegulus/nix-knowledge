+++
name = "nixpkgs-man-languages-frameworks-javascript-outside-nixpkgs"
description = "nixpkgs manual, languages-frameworks/javascript.section.md: Outside Nixpkgs -- There are some other tools available, which are written in the Nix language."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/javascript.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#javascript-outside-nixpkgs

## Outside Nixpkgs {#javascript-outside-nixpkgs}

There are some other tools available, which are written in the Nix language.
These can't be used inside Nixpkgs because they require [Import From Derivation](#ssec-import-from-derivation), which is not allowed in Nixpkgs.

If you are packaging something outside Nixpkgs, consider the following:
