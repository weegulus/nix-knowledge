+++
name = "nix-builtin-nixversion"
description = "builtins.nixVersion -- The version of Nix."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-nixversion"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.nixVersion

`builtins.nixVersion` -- constant

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes (string) |
| nix 2.36.0 | yes (string) |
| determinate 3.24.5-main.59ec5e4 | yes (string) |
| lix 2.95.4 | yes (string) |
| lix 2.96.0 | yes (string) |
| manix 2.37.0pre-5cc4538 | yes (string) |
| nixdram 2.36.0-4 | yes (string) |
| nixsuper 2.35.0pre-b327961 | yes (string) |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

The version of Nix.

For example, where the command line returns the current Nix version,

```shell-session
$ nix --version
nix (Nix) 2.16.0
```

the Nix language evaluator returns the same value:

```nix-repl
nix-repl> builtins.nixVersion
"2.16.0"
```

## doc (lix 2.95.4, lix 2.96.0)

Legacy version of Nix. Always returns "2.18.3-lix" on Lix.

Code in the Nix language should use other means of feature detection
like detecting the presence of builtins, rather than trying to find
the version of the Nix implementation, as there may be other Nix
implementations with different feature combinations.

If the feature you want to write compatibility code for cannot be
detected by any means, please file a Lix bug.
