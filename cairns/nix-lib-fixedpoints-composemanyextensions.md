+++
name = "nix-lib-fixedpoints-composemanyextensions"
description = "lib.fixedPoints.composeManyExtensions -- Composes a list of `overlays` and returns a single overlay function that combines them."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fixedpoints-composemanyextensions", "lib-composemanyextensions"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fixedPoints.composeManyExtensions

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fixed-points.nix:411` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.composeManyExtensions`

noogle: https://noogle.dev/f/lib/fixedPoints/composeManyExtensions/

Composes a list of [`overlays`](#chap-overlays) and returns a single overlay function that combines them.

:::{.note}
The result is produced by using the update operator `//`.
This means nested values of previous overlays are not merged recursively.
In other words, previously defined attributes are replaced, ignoring the previous value, unless referenced by the overlay; for example `final: prev: { foo = final.foo + 1; }`.
:::

# Inputs

`extensions`

: A list of overlay functions
  :::{.note}
  The order of the overlays in the list is important.
  :::

: Each overlay function takes two arguments, by convention `final` and `prev`, and returns an attribute set.
  - `final` is the result of the fixed-point function, with all overlays applied.
  - `prev` is the result of the previous overlay function(s).

# Type

```
# Pseudo code
let
  #               final      prev
  #                 ↓          ↓
  OverlayFn = { ... } -> { ... } -> { ... };
in
composeManyExtensions :: [OverlayFn] -> OverlayFn
```

# Examples
:::{.example}
## `lib.fixedPoints.composeManyExtensions` usage example

```nix
let
  # The "original function" that is extended by the overlays.
  # Note that it doesn't have prev: as argument since no overlay function precedes it.
  original = final: { a = 1; };

  # Each overlay function has 'final' and 'prev' as arguments.
  overlayA = final: prev: { b = final.c; c = 3; };
  overlayB = final: prev: { c = 10; x = prev.c or 5; };

  extensions = composeManyExtensions [ overlayA overlayB ];

  # Calculate the fixed point of all composed overlays.
  fixedpoint = lib.fix (lib.extends extensions original );

in fixedpoint
=>
{
  a = 1;
  b = 10;
  c = 10;
  x = 3;
}
```
:::
