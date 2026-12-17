+++
name = "nix-pkgs-fetchradiclepatch"
description = "pkgs.fetchRadiclePatch -- fetchRadiclePatch pkgs.fetchRadiclePatch Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchradiclepatch"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchRadiclePatch

source: https://noogle.dev/f/pkgs/fetchRadiclePatch/ (fetched 2026-12-08T04:03:05Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchRadiclePatch

## pkgs.fetchRadiclePatch

Functor

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
{
    revision,
    postFetch ? "",
    nativeBuildInputs ? [ ],
    ...
  }@args:

  assert
    (!args ? rev && !args ? tag) || throw "fetchRadiclePatch does not accept `rev` or `tag` arguments.";

  fetchFromRadicle (
    {
      nativeBuildInputs = [ jq ] ++ nativeBuildInputs;
      rev = revision;
      leaveDotGit = true;
      postFetch = ''
        { read -r head; read -r base; } < <(jq -r '.oid, .base' $out/0)
        git -C $out fetch --depth=1 "$url" "$base" "$head"
        git -C $out diff "$base" "$head" > patch
        rm -r $out
        mv patch $out
        ${postFetch}
      '';
    }
    // removeAttrs args [
      "revision"
      "postFetch"
      "nativeBuildInputs"
      "leaveDotGit"
    ]
  )
  // {
    inherit revision;
  }

```
