+++
name = "nix-setting-keep-env-derivations"
description = "nix.conf setting keep-env-derivations -- If `false` (default), derivations are not stored in Nix user environments."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-keep-env-derivations", "env-keep-derivations"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: keep-env-derivations

`keep-env-derivations = ...` in nix.conf, `--keep-env-derivations` / `--option keep-env-derivations ...` on the command line.

aliases: `env-keep-derivations`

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

If `false` (default), derivations are not stored in Nix user
environments. That is, the derivations of any build-time-only
dependencies may be garbage-collected.

If `true`, when you add a Nix derivation to a user environment, the
path of the derivation is stored in the user environment. Thus, the
derivation isn't garbage-collected until the user environment
generation is deleted (`nix-env --delete-generations`). To prevent
build-time-only dependencies from being collected, you should also
turn on `keep-outputs`.

The difference between this option and `keep-derivations` is that
this one is "sticky": it applies to any user environment created
while this option was enabled, while `keep-derivations` only applies
at the moment the garbage collector is run.

## doc (lix 2.95.4, lix 2.96.0)

If `false` (default), derivations are not stored in Nix user
environments. That is, the derivations of any build-time-only
dependencies may be garbage-collected.

If `true`, when you add a Nix derivation to a user environment, the
path of the derivation is stored in the user environment. Thus, the
derivation will not be garbage-collected until the user environment
generation is deleted (`nix-env --delete-generations`). To prevent
build-time-only dependencies from being collected, you should also
turn on `keep-outputs`.

The difference between this option and `keep-derivations` is that
this one is “sticky”: it applies to any user environment created
while this option was enabled, while `keep-derivations` only applies
at the moment the garbage collector is run.
