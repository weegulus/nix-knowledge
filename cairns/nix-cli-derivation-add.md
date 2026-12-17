+++
name = "nix-cli-derivation-add"
description = "nix derivation add -- add a store derivation"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-derivation-add"]
related = ["nix-reference", "nix-cli-derivation"]
status = "active"
verified = "2026-12-08"
+++

# nix derivation add

`nix derivation add `

add a store derivation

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

## flags

- `--dry-run` : Show what this command would do without doing it.

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

# Description

This command reads from standard input a JSON representation of a
[store derivation].

Store derivations are used internally by Nix. They are store paths with
extension `.drv` that represent the build-time dependency graph to which
a Nix expression evaluates.


[store derivation]: https://nix.dev/manual/nix/latest/glossary.html#gloss-store-derivation

`nix derivation add` takes a single derivation in the JSON format.
See [the manual](https://nix.dev/manual/nix/latest/protocols/json/derivation/index.html) for a documentation of this format.

## doc (determinate 3.24.5-main.59ec5e4)

# Description

This command reads from standard input a JSON representation of a
[store derivation].

Store derivations are used internally by Nix. They are store paths with
extension `.drv` that represent the build-time dependency graph to which
a Nix expression evaluates.


[store derivation]: @docroot@/glossary.md#gloss-store-derivation

`nix derivation add` takes a single derivation in the JSON format.
See [the manual](@docroot@/protocols/json/derivation/index.md) for a documentation of this format.

## doc (lix 2.95.4, lix 2.96.0)

**Note:** this command's interface is based heavily around [*installables*](./nix.md#installables), which you may want to read about first (`nix --help`).

# Description

This command reads from standard input a JSON representation of a
[store derivation] to which an [*installable*](./nix.md#installables) evaluates.

Store derivations are used internally by Nix. They are store paths with
extension `.drv` that represent the build-time dependency graph to which
a Nix expression evaluates.

[store derivation]: ../../glossary.md#gloss-store-derivation

The JSON format is documented under the [`derivation show`] command.

[`derivation show`]: ./nix3-derivation-show.md
