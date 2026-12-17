+++
name = "nix-pkgs-writedirectreferencestofile"
description = "pkgs.writeDirectReferencesToFile -- See https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-writeDirectReferencesToFile Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-writedirectreferencestofile"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.writeDirectReferencesToFile

source: https://noogle.dev/f/pkgs/writeDirectReferencesToFile/ (fetched 2026-12-08T04:12:23Z, noogle's nixpkgs master, not the pin this reference was generated from)

### writeDirectReferencesToFile

## pkgs.writeDirectReferencesToFile

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

See https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-writeDirectReferencesToFile

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
writeDirectReferencesToFile =
    path:
    runCommand "runtime-references"
      {
        exportReferencesGraph = [
          "graph"
          path
        ];
        inherit path;
      }
      ''
        touch ./references
        while read p; do
          read dummy
          read nrRefs
          if [[ $p == $path ]]; then
            for ((i = 0; i < nrRefs; i++)); do
              read ref;
              echo $ref >>./references
            done
          else
            for ((i = 0; i < nrRefs; i++)); do
              read ref;
            done
          fi
        done < graph
        sort ./references >$out
      '';

```
