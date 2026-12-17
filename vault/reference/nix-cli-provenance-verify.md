---
source: cairns/nix-cli-provenance-verify.md
tags: [nix-ref-generated, nix-ref-cli, nix-provenance-verify]
type: reference
status: active
verified: 2026-12-08
---

> nix provenance verify -- verify the provenance of store paths

# nix provenance verify

`nix provenance verify installables...`

verify the provenance of store paths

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
- `--no-rebuild` : Skip rebuilding derivations to verify reproducibility.
- `--stdin` : Read installables from the standard input. No default installable applied.

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Common flake-related options (`nix-cli-flags-common-flake-related-options`): `--commit-lock-file`, `--inputs-from`, `--no-registries`, `--no-update-lock-file`, `--no-write-lock-file`, `--output-lock-file`, `--override-input`, `--recreate-lock-file`, `--reference-lock-file`, `--update-input`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`
- Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables) (`nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2`): `--all`, `--derivation`, `--expr`, `--file`, `--recursive`

## doc (determinate 3.24.5-main.59ec5e4)

# Examples

* Verify the provenance of a store path:

  ```console
  # nix provenance verify /run/current-system
  ```

# Description

Verify the provenance of one or more store paths. This checks whether the store paths can be rebuilt from source. Specifically, it verifies the following:

* That source trees can be fetched.
* That flake evaluations result in the instantiation of the desired store paths (most commonly, store derivations).
* That derivations can be successfully rebuilt, producing identical outputs.

A non-zero exit code is returned if any of the verifications fail.

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-common-flake-related-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2]]
- [[nix-cli-provenance]]
