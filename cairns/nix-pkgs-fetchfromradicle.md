+++
name = "nix-pkgs-fetchfromradicle"
description = "pkgs.fetchFromRadicle -- fetchFromRadicle pkgs.fetchFromRadicle Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchfromradicle"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchFromRadicle

source: https://noogle.dev/f/pkgs/fetchFromRadicle/ (fetched 2026-12-08T04:02:46Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchFromRadicle

## pkgs.fetchFromRadicle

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
    seed,
    repo,
    node ? null,
    rev ? null,
    tag ? null,
    ...
  }@args:

  assert
    lib.xor (tag != null) (rev != null)
    || throw "fetchFromRadicle requires one of either `rev` or `tag` to be provided (not both).";

  let
    namespacePrefix = lib.optionalString (node != null) "refs/namespaces/${node}/";
    rev' = if tag != null then "refs/tags/${tag}" else rev;
  in

  fetchgit (
    {
      url = "https://${seed}/${repo}.git";
      rev = "${namespacePrefix}${rev'}";
    }
    // removeAttrs args [
      "seed"
      "repo"
      "node"
      "rev"
      "tag"
    ]
  )
  // {
    inherit
      seed
      repo
      node
      rev
      tag
      ;
  }

```
