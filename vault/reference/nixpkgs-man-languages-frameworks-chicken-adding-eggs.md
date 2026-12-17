---
source: cairns/nixpkgs-man-languages-frameworks-chicken-adding-eggs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-chicken-adding-eggs

> nixpkgs manual, languages-frameworks/chicken.section.md: Adding Eggs -- CHICKEN 4 predates the workflow above: its much smaller set is generated with egg2nix from a hand-written list of eggs, so eggs have to be added explicitly.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/chicken.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-chicken-adding-eggs

## Adding Eggs {#sec-chicken-adding-eggs}

CHICKEN 4 predates the workflow above: its much smaller set is generated with
[egg2nix](https://github.com/the-kenny/egg2nix) from a hand-written list of
eggs, so eggs have to be added explicitly. The list is
`pkgs/development/compilers/chicken/4/eggs.scm`; the first section lists eggs
which are required by `egg2nix` itself, all other eggs go into the second
section. After editing, regenerate the set:

```
$ nix-shell -p chickenPackages_4.egg2nix
$ cd pkgs/development/compilers/chicken/4/
$ egg2nix eggs.scm > eggs.nix
```

`egg2nix` resolves one collection of eggs with mutually-compatible versions, so
adding an egg may update existing ones. To keep those changes separate,
regenerate the set before adding more eggs.

## Related cairns

- [[nix-reference]]
