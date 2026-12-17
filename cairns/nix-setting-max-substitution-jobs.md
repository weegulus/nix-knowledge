+++
name = "nix-setting-max-substitution-jobs"
description = "nix.conf setting max-substitution-jobs -- This option defines the maximum number of substitution jobs that Nix tries to run in parallel."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-max-substitution-jobs", "substitution-max-jobs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: max-substitution-jobs

`max-substitution-jobs = ...` in nix.conf, `--max-substitution-jobs` / `--option max-substitution-jobs ...` on the command line.

aliases: `substitution-max-jobs`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `16` |  |
| nix 2.36.0 | yes | `16` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `16` |  |
| lix 2.95.4 | yes | `16` |  |
| lix 2.96.0 | yes | `16` |  |
| manix 2.37.0pre-5cc4538 | yes | `16` |  |
| nixdram 2.36.0-4 | yes | `16` |  |
| nixsuper 2.35.0pre-b327961 | yes | `16` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

This option defines the maximum number of substitution jobs that Nix
tries to run in parallel. The default is `16`. The minimum value
one can choose is `1` and lower values are interpreted as `1`.

## doc (lix 2.95.4, lix 2.96.0)

This option defines the maximum number of substitution jobs that Nix
will try to run in parallel. The default is `16`. The minimum value
one can choose is `1` and lower values will be interpreted as `1`.
