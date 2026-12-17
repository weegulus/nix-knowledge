+++
name = "nix-setting-eval-system"
description = "nix.conf setting eval-system -- This option defines `builtins.currentSystem` in the Nix language if it is set as a non-empty string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-eval-system"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: eval-system

`eval-system = ...` in nix.conf, `--eval-system` / `--option eval-system ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `""` |  |
| nix 2.36.0 | yes | `""` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `""` |  |
| lix 2.95.4 | yes | `""` |  |
| lix 2.96.0 | yes | `""` |  |
| manix 2.37.0pre-5cc4538 | yes | `""` |  |
| nixdram 2.36.0-4 | yes | `""` |  |
| nixsuper 2.35.0pre-b327961 | yes | `""` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

This option defines
[`builtins.currentSystem`](https://nix.dev/manual/nix/latest/language/builtins.html#builtins-currentSystem)
in the Nix language if it is set as a non-empty string.
Otherwise, if it is defined as the empty string (the default), the value of the
[`system` ](#conf-system)
configuration setting is used instead.

Unlike `system`, this setting does not change what kind of derivations can be built locally.
This is useful for evaluating Nix code on one system to produce derivations to be built on another type of system.
