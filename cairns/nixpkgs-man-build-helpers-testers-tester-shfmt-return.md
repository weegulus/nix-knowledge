+++
name = "nixpkgs-man-build-helpers-testers-tester-shfmt-return"
description = "nixpkgs manual, build-helpers/testers.chapter.md: Return value -- A derivation that runs `shfmt` on the given script(s), producing an empty output upon success."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#tester-shfmt-return

### Return value {#tester-shfmt-return}

A derivation that runs `shfmt` on the given script(s), producing an empty output upon success.
The build will fail if `shfmt` reformats anything.
