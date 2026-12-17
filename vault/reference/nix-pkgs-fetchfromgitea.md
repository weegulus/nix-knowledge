---
source: cairns/nix-pkgs-fetchfromgitea.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-fetchfromgitea]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.fetchFromGitea -- fetchFromGitea pkgs.fetchFromGitea Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!

# pkgs.fetchFromGitea

source: https://noogle.dev/f/pkgs/fetchFromGitea/ (fetched 2026-12-08T04:02:42Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchFromGitea

## pkgs.fetchFromGitea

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
    domain,
    functionName ? "fetchFromGitea",
    ...
  }@args:

  fetchFromGitHub (
    (removeAttrs args [
      "domain"
      "functionName"
    ])
    // {
      inherit functionName;
      githubBase = domain;
    }
  )

```

## Related cairns

- [[nix-reference]]
