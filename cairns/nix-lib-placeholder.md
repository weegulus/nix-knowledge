+++
name = "nix-lib-placeholder"
description = "lib.placeholder -- placeholder lib.placeholder Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments output Return an output placeholder string for the specified output that will be su..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-placeholder", "builtins-placeholder"]
related = ["nix-reference", "nix-builtin-placeholder"]
status = "active"
verified = "2026-12-08"
+++

# lib.placeholder

source: https://noogle.dev/f/lib/placeholder/ (fetched 2026-12-08T03:45:08Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.placeholder`

### placeholder

## lib.placeholder

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

output

Return an output placeholder string for the specified output that will be substituted by the corresponding output path at build time.

Typical outputs would be `"out"`, `"bin"` or `"dev"`.

##### Noogle detected

### Aliases

- builtins.placeholder

Detected Type

```
placeholder :: String -> String

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:1951`

```
static void prim_placeholder(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    v.mkString(
        hashPlaceholder(state.forceStringNoCtx(
            *args[0], noPos, "while evaluating the first argument passed to builtins.placeholder")),
        state.mem);
}

```

### Implementation

The following is the current implementation of this function.

```
placeholder

```
