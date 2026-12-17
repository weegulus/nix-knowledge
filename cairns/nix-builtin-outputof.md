+++
name = "nix-builtin-outputof"
description = "builtins.outputOf -- Return the output path of a derivation, literally or using an input placeholder string if needed."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-outputof"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.outputOf

`builtins.outputOf derivation-reference output-name` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | experimental, needs `dynamic-derivations` |
| nix 2.36.0 | experimental, needs `dynamic-derivations` |
| determinate 3.24.5-main.59ec5e4 | experimental, needs `dynamic-derivations` |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | experimental, needs `dynamic-derivations` |
| nixdram 2.36.0-4 | experimental, needs `dynamic-derivations` |
| nixsuper 2.35.0pre-b327961 | experimental, needs `dynamic-derivations` |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Return the output path of a derivation, literally or using an
[input placeholder string](https://nix.dev/manual/nix/latest/store/derivation/index.html#input-placeholder)
if needed.

If the derivation has a statically-known output path (i.e. the derivation output is input-addressed, or fixed content-addressed), the output path is returned.
But if the derivation is content-addressed or if the derivation is itself not-statically produced (i.e. is the output of another derivation), an input placeholder is returned instead.

*`derivation reference`* must be a string that may contain a regular store path to a derivation, or may be an input placeholder reference.
If the derivation is produced by a derivation, you must explicitly select `drv.outPath`.
This primop can be chained arbitrarily deeply.
For instance,

```nix
builtins.outputOf
  (builtins.outputOf myDrv "out")
  "out"
```

returns an input placeholder for the output of the output of `myDrv`.

This primop corresponds to the `^` sigil for [deriving paths](https://nix.dev/manual/nix/latest/glossary.html#gloss-deriving-path), e.g. as part of installable syntax on the command line.
