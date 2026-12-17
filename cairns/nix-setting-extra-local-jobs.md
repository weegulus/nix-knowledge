+++
name = "nix-setting-extra-local-jobs"
description = "nix.conf setting extra-local-jobs -- This option defines an additional amount of slots for local jobs."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-extra-local-jobs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: extra-local-jobs

`extra-local-jobs = ...` in nix.conf, `--extra-local-jobs` / `--option extra-local-jobs ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | yes | `null` |  |
| lix 2.96.0 | yes | `null` |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (lix 2.95.4, lix 2.96.0)

This option defines an additional amount of slots for local jobs.
`preferLocalBuild` derivations will prioritize acquiring from the local job pool first,
then fall back to a `max-jobs` pool.

By default, `extra-local-jobs` is empty except if `max-jobs = 0`, in which
case, Lix will automatically set this value to `1` to allow local jobs to
progress as they are usually trivial.

This option can be overridden using the `--extra-local-jobs` flag.
