+++
name = "nix-cli-store-info"
description = "nix store info -- test whether a store can be accessed"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-store-info"]
related = ["nix-reference", "nix-cli-store"]
status = "active"
verified = "2026-12-08"
+++

# nix store info

`nix store info `

test whether a store can be accessed

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, needs `nix-command` |
| nix 2.36.0 | yes, needs `nix-command` |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | yes, needs `nix-command` |
| nixsuper 2.35.0pre-b327961 | yes, needs `nix-command` |

## aliases

- `nix ping-store` (Deprecated, nix 2.35.6+jobserver (live))
- `nix store ping` (Deprecated, nix 2.35.6+jobserver (live))
- `nix ping-store` (Deprecated, nix 2.36.0)
- `nix store ping` (Deprecated, nix 2.36.0)
- `nix ping-store` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix store ping` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix ping-store` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix store ping` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix ping-store` (Deprecated, nixsuper 2.35.0pre-b327961)
- `nix store ping` (Deprecated, nixsuper 2.35.0pre-b327961)

## flags

- `--json` : Produce output in JSON format, suitable for consumption by another program.
- `--no-pretty` : Print compact JSON output on a single line, even when the output is a terminal. Some commands may print multiple JSON objects on separate lines. See `--pretty`.
- `--pretty` : Print multi-line, indented JSON output for readability. Default: indent if output is to a terminal. This option is only effective when `--json` is also specified.

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* Test whether connecting to a remote Nix store via SSH works:

  ```console
  # nix store info --store ssh://mac1
  ```

* Test whether a URL is a valid binary cache:

  ```console
  # nix store info --store https://cache.nixos.org
  ```

* Test whether the Nix daemon is up and running:

  ```console
  # nix store info --store daemon
  ```

# Description

This command tests whether a particular Nix store (specified by the
argument `--store` *url*) can be accessed. What this means is
dependent on the type of the store. For instance, for an SSH store it
means that Nix can connect to the specified machine.

If the command succeeds, Nix returns a exit code of 0 and does not
print any output.
