+++
name = "nix-cli-nario-import"
description = "nix nario import -- import store paths from a nario file on standard input"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-nario-import"]
related = ["nix-reference", "nix-cli-nario"]
status = "active"
verified = "2026-12-08"
+++

# nix nario import

`nix nario import `

import store paths from a nario file on standard input

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## flags

- `--no-check-sigs` : Do not require that paths are signed by trusted keys.
- `--repair` : Replace store paths that are already valid but have a different NAR hash than in the nario, and add signatures from the nario that are missing from already valid store paths.

## doc (determinate 3.24.5-main.59ec5e4)

# Examples

* Import store paths from the file named `dump`:

  ```console
  # nix nario import < dump.nario
  ```

* Import store paths from `dump.nario`, replacing store paths that already exist with different contents, and adding the signatures from `dump.nario` to store paths that already exist:

  ```console
  # nix nario import --repair < dump.nario
  ```

# Description

This command reads from standard input a serialization of store paths produced by `nix nario export` and adds them to the Nix store.

By default, store paths in the nario that are already valid in the Nix store are skipped. With `--repair`, a store path that is already valid is replaced by the one in the nario if their NAR hashes differ. If the NAR hashes are the same, any signatures in the nario that the existing store path lacks are added to it.
