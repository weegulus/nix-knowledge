---
source: cairns/nix-man-command-ref-conf-file-prefix-command-line-flags.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-conf-file-prefix-command-line-flags

> nix 2.35.6+jobserver (live) manual, command-ref/conf-file-prefix.md: Command line flags -- Configuration options can be set on the command line, overriding the values set in the configuration file: - Every configuration setting has corresponding co...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/conf-file-prefix.md`
url: https://nix.dev/manual/nix/latest/command-ref/conf-file-prefix.html

## Command line flags

Configuration options can be set on the command line, overriding the values set in the [configuration file](#configuration-file):

- Every configuration setting has corresponding command line flag (e.g. `--max-jobs 16`).
  Boolean settings do not need an argument, and can be explicitly disabled with the `no-` prefix (e.g. `--keep-failed` and `--no-keep-failed`).

  Unknown option names are invalid flags (unless there is already a flag with that name), and are rejected with an error.

- The flag `--option <name> <value>` is interpreted exactly like a `<name> = <value>` in a setting file.

  Unknown option names are ignored with a warning.

The `extra-` prefix is supported for settings that take a list of items (e.g. `--extra-trusted users alice` or `--option extra-trusted-users alice`).

## Related cairns

- [[nix-reference]]
