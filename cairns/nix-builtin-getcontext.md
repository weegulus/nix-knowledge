+++
name = "nix-builtin-getcontext"
description = "builtins.getContext -- Return the string context of *s*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-getcontext", "lib-getcontext"]
related = ["nix-reference", "nix-lib-getcontext"]
status = "active"
verified = "2026-12-08"
+++

# builtins.getContext

`builtins.getContext s` -- function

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

Return the string context of *s*.

The string context tracks references to derivations within a string.
It is represented as an attribute set of [store derivation](https://nix.dev/manual/nix/latest/glossary.html#gloss-store-derivation) paths mapping to output names.

Using [string interpolation](https://nix.dev/manual/nix/latest/language/string-interpolation.html) on a derivation adds that derivation to the string context.
For example,

```nix
builtins.getContext "${derivation { name = "a"; builder = "b"; system = "c"; }}"
```

evaluates to

```
{ "/nix/store/arhvjaf6zmlyn8vh8fgn55rpwnxq0n7l-a.drv" = { outputs = [ "out" ]; }; }
```

## doc (lix 2.95.4, lix 2.96.0)

Return the string context of *s*.

The string context tracks references to derivations within a string.
It is represented as an attribute set of [store derivation](https://docs.lix.systems/manual/lix/stable/glossary.html#gloss-store-derivation) paths mapping to output names.

Using [string interpolation](https://docs.lix.systems/manual/lix/stable/language/string-interpolation.html) on a derivation will add that derivation to the string context.
For example,

```nix
builtins.getContext "${derivation { name = "a"; builder = "b"; system = "c"; }}"
```

evaluates to

```
{ "/nix/store/arhvjaf6zmlyn8vh8fgn55rpwnxq0n7l-a.drv" = { outputs = [ "out" ]; }; }
```

## noogle

https://noogle.dev/f/builtins/getContext/

aliases: `lib.getContext`
