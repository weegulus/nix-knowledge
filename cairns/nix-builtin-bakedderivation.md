+++
name = "nix-builtin-bakedderivation"
description = "builtins.bakedDerivation -- Create a *baked derivation*: a derivation that is never built, but whose outputs are obtained by substitution from a binary cache."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-bakedderivation"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.bakedDerivation

`builtins.bakedDerivation attrs` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | experimental, needs `baked-derivations` |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## doc (determinate 3.24.5-main.59ec5e4)

Create a *baked derivation*: a derivation that is never built, but
whose outputs are obtained by substitution from a binary cache.
This is what [`nix flake bake`](@docroot@/command-ref/new-cli/nix3-flake-bake.md)
uses to represent the pre-evaluated outputs of a flake.

The argument is an attribute set with the following attributes:

- `name`: The name of the derivation.

- `outputs`: An attribute set mapping output names to attribute
  sets with a single attribute `path`, the store path of that
  output.

The result has the same shape as the result of
`builtins.derivationStrict`: an attribute set containing `drvPath`
(the store path of the derivation) and one attribute per output
containing that output's store path. These strings carry
[string context](@docroot@/language/string-context.md), so the
outputs of a baked derivation can be used as inputs of other
derivations.

The resulting derivation uses the builder `builtin:substitute`
and has no inputs. Realising it does not run anything; instead,
Nix substitutes the given output paths. If they cannot be
substituted, the build fails.

Example:

```nix
builtins.bakedDerivation {
  name = "hello-2.12.1";
  outputs = {
    out.path = "/nix/store/1q8w6grh…-hello-2.12.1";
  };
}
```

evaluates to

```nix
{
  drvPath = "/nix/store/1jczli5n…-hello-2.12.1.drv";
  out = "/nix/store/1q8w6grh…-hello-2.12.1";
}
```
