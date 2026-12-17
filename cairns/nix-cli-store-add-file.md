+++
name = "nix-cli-store-add-file"
description = "nix store add-file -- Deprecated. Use `nix store add --mode flat` instead."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-store-add-file"]
related = ["nix-reference", "nix-cli-store"]
status = "active"
verified = "2026-12-08"
+++

# nix store add-file

`nix store add-file path`

Deprecated. Use `nix store add --mode flat` instead.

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
- `--hash-algo` *hash-algo*: Hash algorithm (`blake3`, `md5`, `sha1`, `sha256`, or `sha512`). [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--mode` *content-address-method*: How to compute the content-address of the store object. One of: - `nar` (the default): Serialises the input as a Nix Archive and passes that to the hash function. - `flat`: Assumes that the input is a single file and directly passes it to the hash function. - `text`: Like `flat`, but used for derivations serialized in store object and `builtins.toFile`. For advanced use-cases only; for regular usage prefer `nar` and `flat`. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--name` / `-n` *name*: Override the name component of the store path. It defaults to the base name of *path*.
- `--scan` : Scan for references. Only works within a `recursive-nix` derivation builder. [only: nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4]

## doc (lix 2.95.4, lix 2.96.0)

# Description

Copy the regular file *path* to the Nix store, and print the resulting
store path on standard output.

> **Warning**
>
> The resulting store path is not registered as a garbage
> collector root, so it could be deleted before you have a
> chance to register it.

# Examples

Add a regular file to the store:

```console
# echo foo > bar

# nix store add-file ./bar
/nix/store/cbv2s4bsvzjri77s2gb8g8bpcb6dpa8w-bar

# cat /nix/store/cbv2s4bsvzjri77s2gb8g8bpcb6dpa8w-bar
foo
```
