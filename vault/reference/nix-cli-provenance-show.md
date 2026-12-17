---
source: cairns/nix-cli-provenance-show.md
tags: [nix-ref-generated, nix-ref-cli, nix-provenance-show]
type: reference
status: active
verified: 2026-12-08
---

> nix provenance show -- show the provenance chain of store paths

# nix provenance show

`nix provenance show installables...`

show the provenance chain of store paths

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

- `--default-flake-schemas` *flake-ref*: The URL of the flake providing default flake schema definitions.
- `--stdin` : Read installables from the standard input. No default installable applied.

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Common flake-related options (`nix-cli-flags-common-flake-related-options`): `--commit-lock-file`, `--inputs-from`, `--no-registries`, `--no-update-lock-file`, `--no-write-lock-file`, `--output-lock-file`, `--override-input`, `--recreate-lock-file`, `--reference-lock-file`, `--update-input`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`
- Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables) (`nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2`): `--all`, `--derivation`, `--expr`, `--file`, `--recursive`

## doc (determinate 3.24.5-main.59ec5e4)

# Examples

* Show the provenance of a store path:

  ```console
  # nix provenance show /run/current-system
  /nix/store/k145bdxhdb89i4fkvgdisdz1yh2wiymm-nixos-system-machine-25.05.20251210.d2b1213
  ← copied from cache.flakehub.com
  ← built from derivation /nix/store/w3p3xkminq61hs00kihd34w1dglpj5s9-nixos-system-machine-25.05.20251210.d2b1213.drv (output out) on build-machine for x86_64-linux
  ← instantiated from flake output github:my-org/my-repo/6b03eb949597fe96d536e956a2c14da9901dbd21?dir=machine#nixosConfigurations.machine.config.system.build.toplevel
  ```

# Description

Show the provenance chain of one or more store paths. For each store path, this displays where it came from: what binary cache it was copied from, what flake it was built from, and so on.

The provenance chain shows the history of how the store path came to exist, including:

- **Copied**: The path was copied from another Nix store, typically a binary cache.
- **Built**: The path was built from a derivation.
- **Flake evaluation**: The derivation was instantiated during the evaluation of a flake output.
- **Fetched**: The path was obtained by fetching a source tree.
- **Meta**: Metadata associated with the derivation.

Note: if you want provenance in JSON format, use the `provenance` field returned by `nix path-info --json`.

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-common-flake-related-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2]]
- [[nix-cli-provenance]]
