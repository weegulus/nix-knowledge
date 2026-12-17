+++
name = "nix-lib-filesystem-basenameof"
description = "lib.filesystem.baseNameOf -- baseNameOf lib.filesystem.baseNameOf Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments x Return the base name of either a path value x or a string x, depending o..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-filesystem-basenameof", "builtins-basenameof", "lib-basenameof"]
related = ["nix-reference", "nix-builtin-basenameof"]
status = "active"
verified = "2026-12-08"
+++

# lib.filesystem.baseNameOf

source: https://noogle.dev/f/lib/filesystem/baseNameOf/ (fetched 2026-12-08T03:33:24Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.baseNameOf`, `lib.baseNameOf`

### baseNameOf

## lib.filesystem.baseNameOf

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

x

Return the base name of either a path value x or a string x, depending on which type is passed, and according to the following rules.

For a path value, the base name is considered to be the part of the path after the last directory separator, including any file extensions. This is the simple case, as path values don't have trailing slashes.

When the argument is a string, a more involved logic applies. If the string ends with a `/`, only this one final slash is removed.

After this, the base name is returned as previously described, assuming `/` as the directory separator. (Note that evaluation must be platform independent.)

This is somewhat similar to the GNU `basename` command, but GNU `basename` strips any number of trailing slashes.

##### Noogle detected

### Aliases

- builtins.baseNameOf
- lib.baseNameOf

Detected Type

```
baseNameOf :: String -> String

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:2105`

```
static void prim_baseNameOf(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    NixStringContext context;
    v.mkString(
        legacyBaseNameOf(*state.coerceToString(
            noPos,
            *args[0],
            context,
            "while evaluating the first argument passed to builtins.baseNameOf",
            false,
            false)),
        context,
        state.mem);
}

```

### Implementation

The following is the current implementation of this function.

```
baseNameOf

```
