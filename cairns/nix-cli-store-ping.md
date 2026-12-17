+++
name = "nix-cli-store-ping"
description = "nix store ping -- test whether a store can be accessed"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-store-ping"]
related = ["nix-reference", "nix-cli-store"]
status = "active"
verified = "2026-12-08"
+++

# nix store ping

`nix store ping `

test whether a store can be accessed

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | yes, needs `nix-command` |
| lix 2.96.0 | yes, needs `nix-command` |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## aliases

- `nix ping-store` (alias, lix 2.95.4)
- `nix ping-store` (alias, lix 2.96.0)

## flags

- `--json` : Produce output in JSON format, suitable for consumption by another program.

## doc (lix 2.95.4)

# Examples

* Test whether connecting to a remote Nix store via SSH works:

  ```console
  # nix store ping --store ssh://mac1
  ```

* Test whether a URL is a valid binary cache:

  ```console
  # nix store ping --store https://cache.nixos.org
  ```

* Test whether the Nix daemon is up and running:

  ```console
  # nix store ping --store daemon
  ```

# Description

This command tests whether a particular Nix store (specified by the
argument `--store` *url*) can be accessed. What this means is
dependent on the type of the store. For instance, for an SSH store it
means that Lix can connect to the specified machine.

If the command succeeds, Lix returns a exit code of 0 and does not
print any output.

## doc (lix 2.96.0)

# Examples

* Test whether connecting to a remote Nix store via SSH works:

  ```console
  # nix store ping --store ssh-ng://mac1
  ```

* Test whether a URL is a valid binary cache:

  ```console
  # nix store ping --store https://cache.nixos.org
  ```

* Test whether the Nix daemon is up and running:

  ```console
  # nix store ping --store daemon
  ```

# Description

This command tests whether a particular Nix store (specified by the
argument `--store` *url*) can be accessed. What this means is
dependent on the type of the store. For instance, for an SSH store it
means that Lix can connect to the specified machine.

If the command succeeds, Lix returns a exit code of 0 and does not
print any output.
