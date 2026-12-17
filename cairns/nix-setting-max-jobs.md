+++
name = "nix-setting-max-jobs"
description = "nix.conf setting max-jobs -- Maximum number of jobs that Nix tries to build locally in parallel."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-max-jobs", "build-max-jobs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: max-jobs

`max-jobs = ...` in nix.conf, `--max-jobs` / `--option max-jobs ...` on the command line.

aliases: `build-max-jobs`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `1` |  |
| nix 2.36.0 | yes | `1` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `1` |  |
| lix 2.95.4 | yes | `1` |  |
| lix 2.96.0 | yes | `1` |  |
| manix 2.37.0pre-5cc4538 | yes | `1` |  |
| nixdram 2.36.0-4 | yes | `1` |  |
| nixsuper 2.35.0pre-b327961 | yes | `1` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Maximum number of jobs that Nix tries to build locally in parallel.

The special value `auto` causes Nix to use the number of CPUs in your system.
Use `0` to disable local builds and directly use the remote machines specified in [`builders`](#conf-builders).
This doesn't affect derivations that have [`preferLocalBuild = true`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-preferLocalBuild), which are always built locally.

> **Note**
>
> The number of CPU cores to use for each build job is independently determined by the [`cores`](#conf-cores) setting.

<!-- TODO(@fricklerhandwerk): would be good to have those shorthands for common options as part of the specification -->
The setting can be overridden using the `--max-jobs` (`-j`) command line switch.

## doc (lix 2.95.4, lix 2.96.0)

This option defines the maximum number of jobs that Lix will try to
build in parallel. The default is `1`. The special value `auto`
causes Lix to use the number of CPUs in your system. `0` is useful
when using remote builders to prevent any local builds (except for
`preferLocalBuild` derivation attribute which executes locally
regardless). It can be overridden using the `--max-jobs` (`-j`)
command line switch.
