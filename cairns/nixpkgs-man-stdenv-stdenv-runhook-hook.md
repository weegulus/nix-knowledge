+++
name = "nixpkgs-man-stdenv-stdenv-runhook-hook"
description = "nixpkgs manual, stdenv/stdenv.chapter.md: `runHook` \\<hook\\> -- Execute \\<hook\\> and the values in the array associated with it."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#fun-runHook

### `runHook` \<hook\> {#fun-runHook}

Execute \<hook\> and the values in the array associated with it. The array's name is determined by removing `Hook` from the end of \<hook\> and appending `Hooks`.

For example, `runHook postHook` would run the hook `postHook` and all of the values contained in the `postHooks` array, if it exists.
