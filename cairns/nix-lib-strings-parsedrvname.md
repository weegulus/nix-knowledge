+++
name = "nix-lib-strings-parsedrvname"
description = "lib.strings.parseDrvName -- parseDrvName lib.strings.parseDrvName Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments s Split the string s into a package name and version."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-parsedrvname", "builtins-parsedrvname", "lib-parsedrvname"]
related = ["nix-reference", "nix-builtin-parsedrvname"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.parseDrvName

source: https://noogle.dev/f/lib/strings/parseDrvName/ (fetched 2026-12-08T03:48:13Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.parseDrvName`, `lib.parseDrvName`

### parseDrvName

## lib.strings.parseDrvName

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

s

Split the string s into a package name and version. The package name is everything up to but not including the first dash not followed by a letter, and the version is everything following that dash. The result is returned in a set `{ name, version }`. Thus, `builtins.parseDrvName "nix-0.12pre12876"` returns `{ name = "nix"; version = "0.12pre12876"; }`.

##### Noogle detected

### Aliases

- builtins.parseDrvName
- lib.parseDrvName

Detected Type

```
parseDrvName :: String -> { name :: String; version :: String }

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:5009`

```
static void prim_parseDrvName(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    auto name =
        state.forceStringNoCtx(*args[0], noPos, "while evaluating the first argument passed to builtins.parseDrvName");
    DrvName parsed(name);
    auto attrs = state.buildBindings(2);
    attrs.alloc(state.s.name).mkString(parsed.name, state.mem);
    attrs.alloc("version").mkString(parsed.version, state.mem);
    v.mkAttrs(attrs);
}

```

### Implementation

The following is the current implementation of this function.

```
parseDrvName

```
