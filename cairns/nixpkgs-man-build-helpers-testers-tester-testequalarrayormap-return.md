+++
name = "nixpkgs-man-build-helpers-testers-tester-testequalarrayormap-return"
description = "nixpkgs manual, build-helpers/testers.chapter.md: Return value -- The tester produces an empty output and only succeeds when `expectedArray` and `expectedMap` match `actualArray` and `actualMap`, respectively, when non-null."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#tester-testEqualArrayOrMap-return

### Return value {#tester-testEqualArrayOrMap-return}

The tester produces an empty output and only succeeds when `expectedArray` and `expectedMap` match `actualArray` and `actualMap`, respectively, when non-null.
The build log will contain differences encountered.
