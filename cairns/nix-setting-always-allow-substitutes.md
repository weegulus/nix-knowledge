+++
name = "nix-setting-always-allow-substitutes"
description = "nix.conf setting always-allow-substitutes -- If set to `true`, Nix ignores the `allowSubstitutes` attribute in derivations and always attempt to use available substituters."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-always-allow-substitutes"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: always-allow-substitutes

`always-allow-substitutes = ...` in nix.conf, `--always-allow-substitutes` / `--option always-allow-substitutes ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` |  |
| nix 2.36.0 | yes | `false` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `false` |  |
| lix 2.96.0 | yes | `false` |  |
| manix 2.37.0pre-5cc4538 | yes | `false` |  |
| nixdram 2.36.0-4 | yes | `false` |  |
| nixsuper 2.35.0pre-b327961 | yes | `false` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to `true`, Nix ignores the [`allowSubstitutes`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html) attribute in derivations and always attempt to use [available substituters](#conf-substituters).

## doc (lix 2.95.4, lix 2.96.0)

If set to `true`, Lix will ignore the `allowSubstitutes` attribute in
derivations and always attempt to use available substituters.
For more information on `allowSubstitutes`, see [the manual chapter on advanced attributes](../language/advanced-attributes.md).
