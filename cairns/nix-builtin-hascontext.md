+++
name = "nix-builtin-hascontext"
description = "builtins.hasContext -- Return `true` if string *s* has a non-empty context."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-hascontext", "lib-hascontext", "lib-pathhascontext", "lib-sources-pathhascontext"]
related = ["nix-reference", "nix-lib-sources-pathhascontext"]
status = "active"
verified = "2026-12-08"
+++

# builtins.hasContext

`builtins.hasContext s` -- function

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

Return `true` if string *s* has a non-empty context.
The context can be obtained with
[`getContext`](#builtins-getContext).

> **Example**
>
> Many operations require a string context to be empty because they are intended only to work with "regular" strings, and also to help users avoid unintentionally loosing track of string context elements.
> `builtins.hasContext` can help create better domain-specific errors in those case.
>
> ```nix
> name: meta:
>
> if builtins.hasContext name
> then throw "package name cannot contain string context"
> else { ${name} = meta; }
> ```

## doc (lix 2.95.4, lix 2.96.0)

Return `true` if string *s* has a non-empty context.
The context can be obtained with
[`getContext`](#builtins-getContext).

> **Example**
>
> Many operations require a string context to be empty because they are intended only to work with "regular" strings, and also to help users avoid unintentionally losing track of string context elements.
> `builtins.hasContext` can help create better domain-specific errors in those case.
>
> ```nix
> name: meta:
>
> if builtins.hasContext name
> then throw "package name cannot contain string context"
> else { ${name} = meta; }
> ```

## noogle

https://noogle.dev/f/builtins/hasContext/

aliases: `lib.hasContext`, `lib.pathHasContext`, `lib.sources.pathHasContext`
