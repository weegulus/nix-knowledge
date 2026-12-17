---
source: cairns/nix-cli-store-dump-path.md
tags: [nix-ref-generated, nix-ref-cli, nix-store-dump-path]
type: reference
status: active
verified: 2026-12-08
---

> nix store dump-path -- serialise a store path to stdout in NAR format

# nix store dump-path

`nix store dump-path installables...`

serialise a store path to stdout in NAR format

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

- `nix dump-path` (Deprecated, nix 2.35.6+jobserver (live))
- `nix dump-path` (Deprecated, nix 2.36.0)
- `nix dump-path` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix dump-path` (alias, lix 2.95.4)
- `nix dump-path` (alias, lix 2.96.0)
- `nix dump-path` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix dump-path` (Deprecated, nixsuper 2.35.0pre-b327961)

## flags

- `--default-flake-schemas` *flake-ref*: The URL of the flake providing default flake schema definitions. [only: determinate 3.24.5-main.59ec5e4]
- `--stdin` : Read installables from the standard input. No default installable applied.

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Common flake-related options (`nix-cli-flags-common-flake-related-options`): `--commit-lock-file`, `--inputs-from`, `--no-registries`, `--no-update-lock-file`, `--no-write-lock-file`, `--output-lock-file`, `--override-input`, `--recreate-lock-file`, `--reference-lock-file`, `--update-input`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`
- Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables) (`nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2`): `--all`, `--apply-to-installable`, `--call-package`, `--derivation`, `--expr`, `--file`, `--override`, `--override-attrs`, `--override-from`, `--override-pkg`, `--recursive`, `--with`

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Examples

* To get a NAR containing the GNU Hello package:

  ```console
  # nix store dump-path nixpkgs#hello > hello.nar
  ```

* To get a NAR from the binary cache https://cache.nixos.org/:

  ```console
  # nix store dump-path --store https://cache.nixos.org/ \
      /nix/store/vyrnv99qi410q82qp7nw7lcl37zmzaxd-glibc-2.25 > glibc.nar
  ```

# Description

This command generates a [Nix Archive (NAR)][Nix Archive] file containing the serialisation of the
store path [*installable*](./nix.md#installables). The NAR is written to standard output.

[Nix Archive]: https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive

## doc (determinate 3.24.5-main.59ec5e4)

# Examples

* To get a NAR containing the GNU Hello package:

  ```console
  # nix store dump-path nixpkgs#hello > hello.nar
  ```

* To get a NAR from the binary cache https://cache.nixos.org/:

  ```console
  # nix store dump-path --store https://cache.nixos.org/ \
      /nix/store/vyrnv99qi410q82qp7nw7lcl37zmzaxd-glibc-2.25 > glibc.nar
  ```

# Description

This command generates a [Nix Archive (NAR)][Nix Archive] file containing the serialisation of the
store path [*installable*](./nix.md#installables). The NAR is written to standard output.

[Nix Archive]: @docroot@/store/file-system-object/content-address.md#serial-nix-archive

## doc (lix 2.95.4, lix 2.96.0)

# Examples

* To get a NAR containing the GNU Hello package:

  ```console
  # nix store dump-path nixpkgs#hello > hello.nar
  ```

* To get a NAR from the binary cache https://cache.nixos.org/:

  ```console
  # nix store dump-path --store https://cache.nixos.org/ \
      /nix/store/7crrmih8c52r8fbnqb933dxrsp44md93-glibc-2.25 > glibc.nar
  ```

# Description

This command generates a NAR file containing the serialisation of the
store path [*installable*](./nix.md#installables). The NAR is written to standard output.

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-common-flake-related-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2]]
- [[nix-cli-store]]
