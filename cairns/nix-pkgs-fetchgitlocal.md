+++
name = "nix-pkgs-fetchgitlocal"
description = "pkgs.fetchgitLocal -- fetchgitLocal pkgs.fetchgitLocal Functor Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchgitlocal"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchgitLocal

source: https://noogle.dev/f/pkgs/fetchgitLocal/ (fetched 2026-12-08T04:03:19Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchgitLocal

## pkgs.fetchgitLocal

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
src:

  let
    srcStr = toString src;

    # Adds the current directory (respecting ignored files) to the git store, and returns the hash
    gitHashFile =
      runCommand "put-in-git"
        {
          nativeBuildInputs = [ git ];
          dummy = builtins.currentTime; # impure, do every time
          preferLocalBuild = true;
        }
        ''
          cd ${srcStr}
          DOT_GIT=$(git rev-parse --resolve-git-dir .git) # path to repo

          cp $DOT_GIT/index $DOT_GIT/index-user # backup index
          git reset # reset index
          git add . # add current directory

          # hash of current directory
          # remove trailing newline
          git rev-parse $(git write-tree) \
            | tr -d '\n' > $out

          mv $DOT_GIT/index-user $DOT_GIT/index # restore index
        '';

    gitHash = builtins.readFile gitHashFile; # cache against git hash

    nixPath =
      runCommand "put-in-nix"
        {
          nativeBuildInputs = [ git ];
          preferLocalBuild = true;
        }
        ''
          mkdir $out

          # dump tar of *current directory* at given revision
          git -C ${srcStr} archive --format=tar ${gitHash} \
            | tar xf - -C $out
        '';

  in
  nixPath

```
