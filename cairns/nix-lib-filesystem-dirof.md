+++
name = "nix-lib-filesystem-dirof"
description = "lib.filesystem.dirOf -- dirOf lib.filesystem.dirOf Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments s Return the directory part of the string s, that is, everything before the final sl..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-filesystem-dirof", "builtins-dirof", "lib-dirof"]
related = ["nix-reference", "nix-builtin-dirof"]
status = "active"
verified = "2026-12-08"
+++

# lib.filesystem.dirOf

source: https://noogle.dev/f/lib/filesystem/dirOf/ (fetched 2026-12-08T03:33:25Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.dirOf`, `lib.dirOf`

### dirOf

## lib.filesystem.dirOf

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

s

Return the directory part of the string s, that is, everything before the final slash in the string. This is similar to the GNU `dirname` command.

##### Noogle detected

### Aliases

- builtins.dirOf
- lib.dirOf

Detected Type

```
dirOf :: String -> String

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:2141`

```
static void prim_dirOf(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceValue(*args[0], noPos);
    if (args[0]->type() == nPath) {
        auto path = args[0]->path();
        v.mkPath(path.path.isRoot() ? path : path.parent(), state.mem);
    } else {
        NixStringContext context;
        auto path = state.coerceToString(
            noPos, *args[0], context, "while evaluating the first argument passed to 'builtins.dirOf'", false, false);
        auto pos = path->rfind('/');
        if (pos == path->npos)
            v.mkStringMove("."_sds, context, state.mem);
        else if (pos == 0)
            v.mkStringMove("/"_sds, context, state.mem);
        else
            v.mkString(path->substr(0, pos), context, state.mem);
    }
}

```

### Implementation

The following is the current implementation of this function.

```
dirOf

```
