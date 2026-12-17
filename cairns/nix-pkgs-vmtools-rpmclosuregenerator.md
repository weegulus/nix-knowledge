+++
name = "nix-pkgs-vmtools-rpmclosuregenerator"
description = "pkgs.vmTools.rpmClosureGenerator -- Generate a Nix expression containing fetchurl calls for the closure of a set of top-level RPM packages from the `primary.xml.gz' file of a Fedora or openSUSE distribution."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-vmtools-rpmclosuregenerator"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.vmTools.rpmClosureGenerator

source: https://noogle.dev/f/pkgs/vmTools/rpmClosureGenerator/ (fetched 2026-12-08T04:11:37Z, noogle's nixpkgs master, not the pin this reference was generated from)

### rpmClosureGenerator

## pkgs.vmTools.rpmClosureGenerator

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Generate a Nix expression containing fetchurl calls for the closure of a set of top-level RPM packages from the `primary.xml.gz' file of a Fedora or openSUSE distribution.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
rpmClosureGenerator =
    {
      name,
      packagesLists,
      urlPrefixes,
      packages,
      archs ? [ ],
    }:
    assert (builtins.length packagesLists) == (builtins.length urlPrefixes);
    runCommand "${name}.nix"
      {
        nativeBuildInputs = [
          buildPackages.perl
          buildPackages.perlPackages.URI
          buildPackages.perlPackages.XMLSimple
          buildPackages.zstd
        ];
        inherit archs;
      }
      ''
        ${lib.concatImapStrings (i: pl: ''
          echo "decompressing ${pl}..."
          case ${pl} in
            *.zst)
              zstd -d < ${pl} > ./packages_${toString i}.xml
              ;;
            *.xz | *.lzma)
              xz -d < ${pl} > ./packages_${toString i}.xml
              ;;
            *.bz2)
              bunzip2 < ${pl} > ./packages_${toString i}.xml
              ;;
            *.gz)
              gunzip < ${pl} > ./packages_${toString i}.xml
              ;;
            *)
              cp ${pl} ./packages_${toString i}.xml
              ;;
          esac
        '') packagesLists}
        perl -w ${./rpm/rpm-closure.pl} \
          ${
            lib.concatImapStrings (i: pl: "./packages_${toString i}.xml ${pl.snd} ") (
              lib.zipLists packagesLists urlPrefixes
            )
          } \
          ${toString packages} > $out
      '';

```
