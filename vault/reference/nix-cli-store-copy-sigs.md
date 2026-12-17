---
source: cairns/nix-cli-store-copy-sigs.md
tags: [nix-ref-generated, nix-ref-cli, nix-store-copy-sigs]
type: reference
status: active
verified: 2026-12-08
---

> nix store copy-sigs -- copy store path signatures from substituters

# nix store copy-sigs

`nix store copy-sigs installables...`

copy store path signatures from substituters

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, needs `nix-command` |
| nix 2.36.0 | yes, needs `nix-command` |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes, needs `nix-command` |
| lix 2.96.0 | yes, needs `nix-command` |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | yes, needs `nix-command` |
| nixsuper 2.35.0pre-b327961 | yes, needs `nix-command` |

## aliases

- `nix copy-sigs` (Deprecated, nix 2.35.6+jobserver (live))
- `nix copy-sigs` (Deprecated, nix 2.36.0)
- `nix copy-sigs` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix copy-sigs` (alias, lix 2.95.4)
- `nix copy-sigs` (alias, lix 2.96.0)
- `nix copy-sigs` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix copy-sigs` (Deprecated, nixsuper 2.35.0pre-b327961)

## flags

- `--default-flake-schemas` *flake-ref*: The URL of the flake providing default flake schema definitions. [only: determinate 3.24.5-main.59ec5e4]
- `--stdin` : Read installables from the standard input. No default installable applied.
- `--substituter` / `-s` *store-uri*: Copy signatures from the specified store.

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Common flake-related options (`nix-cli-flags-common-flake-related-options`): `--commit-lock-file`, `--inputs-from`, `--no-registries`, `--no-update-lock-file`, `--no-write-lock-file`, `--output-lock-file`, `--override-input`, `--recreate-lock-file`, `--reference-lock-file`, `--update-input`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`
- Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables) (`nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2`): `--all`, `--apply-to-installable`, `--call-package`, `--derivation`, `--expr`, `--file`, `--override`, `--override-attrs`, `--override-from`, `--override-pkg`, `--recursive`, `--with`

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* To copy signatures from a binary cache to the local store:

  ```console
  # nix store copy-sigs --substituter https://cache.nixos.org \
      --recursive /nix/store/q833p12cmm9qknyp1walqih941msnb9z-hello-2.12.1
  ```

* To copy signatures from one binary cache to another:

  ```console
  # nix store copy-sigs --substituter https://cache.nixos.org \
      --store file:///tmp/binary-cache \
      --recursive -v \
      /nix/store/q833p12cmm9qknyp1walqih941msnb9z-hello-2.12.1
  imported 2 signatures
  ```

# Description

`nix store copy-sigs` copies store path signatures from one store to another.

It is not advised to copy signatures to binary cache stores. Binary cache signatures are stored in `.narinfo` files. Since these are cached aggressively, clients may not see the new signatures quickly. It is therefore better to set any required signatures when the paths are first uploaded to the binary cache.

Store paths are processed in parallel. The amount of parallelism is controlled by the [`http-connections`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-http-connections) settings.

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-common-flake-related-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2]]
- [[nix-cli-store]]
