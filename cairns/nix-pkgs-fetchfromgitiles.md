+++
name = "nix-pkgs-fetchfromgitiles"
description = "pkgs.fetchFromGitiles -- fetchFromGitiles pkgs.fetchFromGitiles Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchfromgitiles"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchFromGitiles

source: https://noogle.dev/f/pkgs/fetchFromGitiles/ (fetched 2026-12-08T04:02:44Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchFromGitiles

## pkgs.fetchFromGitiles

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
    url,
    rev ? null,
    tag ? null,
    name ? repoRevToNameMaybe url (lib.revOrTag rev tag) "gitiles",
    ...
  }@args:

  assert (
    lib.xor (tag == null) (rev == null)
    || throw "fetchFromGitiles requires one of either `rev` or `tag` to be provided (not both)."
  );

  let
    realrev = (if tag != null then "refs/tags/" + tag else rev);
  in

  fetchzip (
    {
      inherit name;
      url = "${url}/+archive/${realrev}.tar.gz";
      stripRoot = false;
      meta.homepage = url;
    }
    // removeAttrs args [
      "url"
      "tag"
      "rev"
    ]
  )
  // {
    inherit rev tag;
  }

```
