---
source: cairns/nix-cli-store-build-trace-info.md
tags: [nix-ref-generated, nix-ref-cli, nix-store-build-trace-info]
type: reference
status: active
verified: 2026-12-08
---

> nix store build-trace info -- query information about one or several build traces

# nix store build-trace info

`nix store build-trace info installables...`

query information about one or several build traces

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
| nixsuper 2.35.0pre-b327961 | no |

## flags

- `--default-flake-schemas` *flake-ref*: The URL of the flake providing default flake schema definitions. [only: determinate 3.24.5-main.59ec5e4]
- `--json` : Produce output in JSON format, suitable for consumption by another program.
- `--no-pretty` : Print compact JSON output on a single line, even when the output is a terminal. Some commands may print multiple JSON objects on separate lines. See `--pretty`.
- `--pretty` : Print multi-line, indented JSON output for readability. Default: indent if output is to a terminal. This option is only effective when `--json` is also specified.
- `--stdin` : Read installables from the standard input. No default installable applied.

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Common flake-related options (`nix-cli-flags-common-flake-related-options`): `--commit-lock-file`, `--inputs-from`, `--no-registries`, `--no-update-lock-file`, `--no-write-lock-file`, `--output-lock-file`, `--override-input`, `--recreate-lock-file`, `--reference-lock-file`, `--update-input`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`
- Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables) (`nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2`): `--all`, `--derivation`, `--expr`, `--file`, `--recursive`

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

# Description

Display some information about the given build trace

# Examples

Show some information about the build trace of the `hello` package:

```console
$ nix store build-trace info nixpkgs#hello --json
[{"id":"sha256:3d382378a00588e064ee30be96dd0fa7e7df7cf3fbcace85a0e7b7dada1eef25!out","outPath":"fd3m7xawvrqcg98kgz5hc2vk3x9q0lh7-hello"}]
```

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-common-flake-related-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2]]
- [[nix-cli-store-build-trace]]
