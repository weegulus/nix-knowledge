+++
name = "nix-builtin-path"
description = "builtins.path -- An enrichment of the built-in path type, based on the attributes present in *args*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-path"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.path

`builtins.path args` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

An enrichment of the built-in path type, based on the attributes
present in *args*. All are optional except `path`:

  - path\
    The underlying path.

  - name\
    The name of the path when added to the store. This can used to
    reference paths that have nix-illegal characters in their names,
    like `@`.

  - filter\
    A function of the type expected by [`builtins.filterSource`](#builtins-filterSource),
    with the same semantics.

  - recursive\
    When `false`, when `path` is added to the store it is with a
    [flat hash](https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-flat),
    rather than a hash of the
    [NAR serialization](https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive)
    of the file. Thus, `path` must refer to a regular file, not a
    directory. This allows similar behavior to `fetchurl`. Defaults
    to `true`.

  - sha256\
    When provided, this is the expected
    [content hash](https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html)
    of the path. Evaluation fails if the hash is incorrect,
    and providing a hash allows `builtins.path` to be used even
    when the `pure-eval` nix config option is on.

## doc (lix 2.95.4)

An enrichment of the built-in path type, based on the attributes
present in *args*. All are optional except `path`:

  - path\
    The underlying path.

  - name\
    The name of the path when added to the store. This can used to
    reference paths that have nix-illegal characters in their names,
    like `@`.

  - filter\
    A function of the type expected by `builtins.filterSource`,
    with the same semantics.

  - recursive\
    When `false`, when `path` is added to the store it is with a
    flat hash, rather than a hash of the NAR serialization of the
    file. Thus, `path` must refer to a regular file, not a
    directory. This allows similar behavior to `fetchurl`. Defaults
    to `true`.

  - sha256\
    When provided, this is the expected hash of the file at the
    path. Evaluation will fail if the hash is incorrect, and
    providing a hash allows `builtins.path` to be used even when the
    `pure-eval` nix config option is on.

## doc (lix 2.96.0)

An enrichment of the built-in path type, based on the attributes
present in *args*. All are optional except `path`:

  - path\
    The underlying path.

  - name\
    The name of the path when added to the store. This can used to
    reference paths that have
    [nix-illegal characters in their names](./derivations.md),
    like `@`.

  - filter\
    A function of the type expected by `builtins.filterSource`,
    with the same semantics.

  - recursive\
    When `false`, when `path` is added to the store it is with a
    flat hash, rather than a hash of the NAR serialization of the
    file. Thus, `path` must refer to a regular file, not a
    directory. This allows similar behavior to `fetchurl`. Defaults
    to `true`.

  - sha256\
    When provided, this is the expected hash of the file at the
    path. Evaluation will fail if the hash is incorrect, and
    providing a hash allows `builtins.path` to be used even when the
    `pure-eval` nix config option is on.

## noogle

https://noogle.dev/f/builtins/path/
