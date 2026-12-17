+++
name = "nix-release-nix-2-16"
description = "nix 2.35.6+jobserver (live) release notes 2.16 -- * Speed-up of downloads from binary caches."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "release-2-16"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# Release 2.16 (2023-05-31)

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/release-notes/rl-2.16.md`

# Release 2.16 (2023-05-31)

* Speed-up of downloads from binary caches.
  The number of parallel downloads (also known as substitutions) has been separated from the [`--max-jobs` setting](../command-ref/conf-file.md#conf-max-jobs).
  The new setting is called [`max-substitution-jobs`](../command-ref/conf-file.md#conf-max-substitution-jobs).
  The number of parallel downloads is now set to 16 by default (previously, the default was 1 due to the coupling to build jobs).

* The function [`builtins.replaceStrings`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-replaceStrings) is now lazy in the value of its second argument `to`. That is, `to` is only evaluated when its corresponding pattern in `from` is matched in the string `s`.
