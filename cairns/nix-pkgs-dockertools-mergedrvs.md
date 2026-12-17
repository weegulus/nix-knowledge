+++
name = "nix-pkgs-dockertools-mergedrvs"
description = "pkgs.dockerTools.mergeDrvs -- buildEnv creates symlinks to dirs, which is hard to edit inside the overlay VM Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-dockertools-mergedrvs"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.dockerTools.mergeDrvs

source: https://noogle.dev/f/pkgs/dockerTools/mergeDrvs/ (fetched 2026-12-08T03:59:48Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mergeDrvs

## pkgs.dockerTools.mergeDrvs

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

buildEnv creates symlinks to dirs, which is hard to edit inside the overlay VM

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
mergeDrvs =
    {
      derivations,
      onlyDeps ? false,
    }:
    runCommand "merge-drvs"
      {
        inherit derivations onlyDeps;
      }
      ''
        if [[ -n "$onlyDeps" ]]; then
          echo $derivations > $out
          exit 0
        fi

        mkdir $out
        for derivation in $derivations; do
          echo "Merging $derivation..."
          if [[ -d "$derivation" ]]; then
            # If it's a directory, copy all of its contents into $out.
            cp -drf --preserve=mode -f $derivation/* $out/
          else
            # Otherwise treat the derivation as a tarball and extract it
            # into $out.
            tar -C $out -xpf $drv || true
          fi
        done
      '';

```
