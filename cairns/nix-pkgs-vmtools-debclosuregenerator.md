+++
name = "nix-pkgs-vmtools-debclosuregenerator"
description = "pkgs.vmTools.debClosureGenerator -- Like `rpmClosureGenerator', but now for Debian/Ubuntu releases (i.e."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-vmtools-debclosuregenerator"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.vmTools.debClosureGenerator

source: https://noogle.dev/f/pkgs/vmTools/debClosureGenerator/ (fetched 2026-12-08T04:10:37Z, noogle's nixpkgs master, not the pin this reference was generated from)

### debClosureGenerator

## pkgs.vmTools.debClosureGenerator

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Like `rpmClosureGenerator', but now for Debian/Ubuntu releases (i.e. generate a closure from a Packages.bz2 file).

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
debClosureGenerator =
    {
      name,
      packagesLists,
      urlPrefix,
      packages,
    }:

    runCommand "${name}.nix"
      {
        nativeBuildInputs = [
          buildPackages.perl
          buildPackages.dpkg
          buildPackages.nixfmt
        ];
      }
      ''
        for i in ${toString packagesLists}; do
          echo "adding $i..."
          case $i in
            *.xz | *.lzma)
              xz -d < $i >> ./Packages
              ;;
            *.bz2)
              bunzip2 < $i >> ./Packages
              ;;
            *.gz)
              gzip -dc < $i >> ./Packages
              ;;
          esac
        done

        perl -w ${./deb/deb-closure.pl} \
          ./Packages ${urlPrefix} ${toString packages} > $out
        nixfmt $out
      '';

```
