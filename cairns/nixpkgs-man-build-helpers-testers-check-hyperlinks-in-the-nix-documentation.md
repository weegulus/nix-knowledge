+++
name = "nixpkgs-man-build-helpers-testers-check-hyperlinks-in-the-nix-documentation"
description = "nixpkgs manual, build-helpers/testers.chapter.md: Check hyperlinks in the `nix` documentation --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`

# Check hyperlinks in the `nix` documentation

```nix
testers.lycheeLinkCheck { site = nix.doc + "/share/doc/nix/manual"; }
```

:::
