+++
name = "nix-cli-store-add-path"
description = "nix store add-path -- Deprecated alias to `nix store add`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-store-add-path"]
related = ["nix-reference", "nix-cli-store"]
status = "active"
verified = "2026-12-08"
+++

# nix store add-path

`nix store add-path path`

Deprecated alias to `nix store add`.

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

- `nix add-to-store` (Deprecated, nix 2.35.6+jobserver (live))
- `nix add-to-store` (Deprecated, nix 2.36.0)
- `nix add-to-store` (Deprecated, determinate 3.24.5-main.59ec5e4)
- `nix add-to-store` (alias, lix 2.95.4)
- `nix add-to-store` (alias, lix 2.96.0)
- `nix add-to-store` (Deprecated, manix 2.37.0pre-5cc4538)
- `nix add-to-store` (Deprecated, nixsuper 2.35.0pre-b327961)

## flags

- `--dry-run` : Show what this command would do without doing it.
- `--hash-algo` *hash-algo*: Hash algorithm (`blake3`, `md5`, `sha1`, `sha256`, or `sha512`). [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--mode` *content-address-method*: How to compute the content-address of the store object. One of: - `nar` (the default): Serialises the input as a Nix Archive and passes that to the hash function. - `flat`: Assumes that the input is a single file and directly passes it to the hash function. - `text`: Like `flat`, but used for derivations serialized in store object and `builtins.toFile`. For advanced use-cases only; for regular usage prefer `nar` and `flat`. [only: nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961]
- `--name` / `-n` *name*: Override the name component of the store path. It defaults to the base name of *path*.
- `--references-list-json` *file*: File containing a JSON list of references of the to-be-added store path [only: lix 2.95.4, lix 2.96.0]
- `--scan` : Scan for references. Only works within a `recursive-nix` derivation builder. [only: nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4]

## doc (lix 2.95.4, lix 2.96.0)

# Description

Copy *path* to the Nix store, and print the resulting store path on
standard output.

> **Warning**
>
> The resulting store path is not registered as a garbage
> collector root, so it could be deleted before you have a
> chance to register it.

# Examples

Add a directory to the store:

```console
# mkdir dir
# echo foo > dir/bar

# nix store add-path ./dir
/nix/store/6pmjx56pm94n66n4qw1nff0y1crm8nqg-dir

# cat /nix/store/6pmjx56pm94n66n4qw1nff0y1crm8nqg-dir/bar
foo
```
