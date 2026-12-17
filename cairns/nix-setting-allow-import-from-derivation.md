+++
name = "nix-setting-allow-import-from-derivation"
description = "nix.conf setting allow-import-from-derivation -- By default, Nix allows Import from Derivation."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-allow-import-from-derivation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: allow-import-from-derivation

`allow-import-from-derivation = ...` in nix.conf, `--allow-import-from-derivation` / `--option allow-import-from-derivation ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `true` |  |
| nix 2.36.0 | yes | `true` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `true` |  |
| lix 2.95.4 | yes | `true` |  |
| lix 2.96.0 | yes | `true` |  |
| manix 2.37.0pre-5cc4538 | yes | `true` |  |
| nixdram 2.36.0-4 | yes | `true` |  |
| nixsuper 2.35.0pre-b327961 | yes | `true` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

By default, Nix allows [Import from Derivation](https://nix.dev/manual/nix/latest/language/import-from-derivation.html).

With this option set to `false`, Nix throws an error when evaluating an expression that uses this feature,
even when the required store object is readily available.
This ensures that evaluation doesn't require any builds to take place,
regardless of the state of the store.

## doc (lix 2.95.4, lix 2.96.0)

By default, Lix allows you to `import` from a derivation, allowing
building at evaluation time. With this option set to false, Lix will
throw an error when evaluating an expression that uses this feature,
allowing users to ensure their evaluation will not require any
builds to take place.
