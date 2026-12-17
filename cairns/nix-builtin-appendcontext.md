+++
name = "nix-builtin-appendcontext"
description = "builtins.appendContext -- Appends the attribute set `ctx` as a context to the string `s`, see `getContext` for details on the format of the context."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-appendcontext", "lib-appendcontext", "lib-strings-appendcontext"]
related = ["nix-reference", "nix-lib-strings-appendcontext"]
status = "active"
verified = "2026-12-08"
+++

# builtins.appendContext

`builtins.appendContext s ctx` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, undocumented (in `builtins`, not in the doc dump) |
| nix 2.36.0 | yes, undocumented (in `builtins`, not in the doc dump) |
| determinate 3.24.5-main.59ec5e4 | yes, undocumented (in `builtins`, not in the doc dump) |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes, undocumented (in `builtins`, not in the doc dump) |
| nixdram 2.36.0-4 | yes, undocumented (in `builtins`, not in the doc dump) |
| nixsuper 2.35.0pre-b327961 | yes, undocumented (in `builtins`, not in the doc dump) |

## doc (lix 2.95.4, lix 2.96.0)

Appends the attribute set `ctx` as a context to the string `s`, see [`getContext`](#builtins-getContext) for details on the format of the context.

## noogle

https://noogle.dev/f/builtins/appendContext/

aliases: `lib.appendContext`, `lib.strings.appendContext`
