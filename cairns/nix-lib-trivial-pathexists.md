+++
name = "nix-lib-trivial-pathexists"
description = "lib.trivial.pathExists -- pathExists lib.trivial.pathExists Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments path Return `true` if the path path exists at evaluation time, and `false` ot..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-pathexists", "builtins-pathexists", "lib-pathexists"]
related = ["nix-reference", "nix-builtin-pathexists"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.pathExists

source: https://noogle.dev/f/lib/trivial/pathExists/ (fetched 2026-12-08T03:53:35Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.pathExists`, `lib.pathExists`

### pathExists

## lib.trivial.pathExists

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

path

Return `true` if the path path exists at evaluation time, and `false` otherwise.

##### Noogle detected

### Aliases

- builtins.pathExists
- lib.pathExists

Detected Type

```
pathExists :: Path -> Bool

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:2051`

```
static void prim_pathExists(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    auto & arg = *args[0];

    /* SourcePath doesn't know about trailing slash. */
    state.forceValue(arg, noPos);
    auto mustBeDir = arg.type() == nString && (arg.string_view().ends_with("/") || arg.string_view().ends_with("/."));

    auto path = state.realisePath(noPos, arg, std::nullopt);

    try {
        auto symlinkResolution = mustBeDir ? SymlinkResolution::Full : SymlinkResolution::Ancestors;
        path = path.resolveSymlinks(symlinkResolution);

        auto st = path.maybeLstat();
        auto exists = st && (!mustBeDir || st->type == SourceAccessor::tDirectory);
        v.mkBool(exists);
    } catch (RestrictedPathError & e) {
        v.mkBool(false);
    }
}

```

### Implementation

The following is the current implementation of this function.

```
pathExists

```
