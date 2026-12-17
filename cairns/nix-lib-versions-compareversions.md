+++
name = "nix-lib-versions-compareversions"
description = "lib.versions.compareVersions -- compareVersions lib.versions.compareVersions Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 2 arguments s1, s2 Compare two strings representing versions and return `-1` i..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-versions-compareversions", "builtins-compareversions", "lib-compareversions", "lib-strings-compareversions"]
related = ["nix-reference", "nix-builtin-compareversions"]
status = "active"
verified = "2026-12-08"
+++

# lib.versions.compareVersions

source: https://noogle.dev/f/lib/versions/compareVersions/ (fetched 2026-12-08T03:55:04Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.compareVersions`, `lib.compareVersions`, `lib.strings.compareVersions`

### compareVersions

## lib.versions.compareVersions

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 2 arguments

s1, s2

Compare two strings representing versions and return `-1` if version s1 is older than version s2, `0` if they are the same, and `1` if s1 is newer than s2. The version comparison algorithm is the same as the one used by `nix-env -u`.

##### Noogle detected

### Aliases

- builtins.compareVersions
- lib.compareVersions
- lib.strings.compareVersions

Detected Type

```
compareVersions :: String -> String -> Int

```

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:5034`

```
static void prim_compareVersions(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    auto version1 = state.forceStringNoCtx(
        *args[0], noPos, "while evaluating the first argument passed to builtins.compareVersions");
    auto version2 = state.forceStringNoCtx(
        *args[1], noPos, "while evaluating the second argument passed to builtins.compareVersions");
    auto result = compareVersions(version1, version2);
    v.mkInt(result < 0 ? -1 : result > 0 ? 1 : 0);
}

```

### Implementation

The following is the current implementation of this function.

```
compareVersions

```
