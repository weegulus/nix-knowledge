+++
name = "nixpkgs-man-languages-frameworks-python-how-to-solve-circular-dependencies"
description = "nixpkgs manual, languages-frameworks/python.section.md: How to solve circular dependencies? -- Consider the packages `A` and `B` that depend on each other."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/python.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#how-to-solve-circular-dependencies

### How to solve circular dependencies? {#how-to-solve-circular-dependencies}

Consider the packages `A` and `B` that depend on each other. When packaging `B`,
a solution is to override package `A` not to depend on `B` as an input. The same
should also be done when packaging `A`.
