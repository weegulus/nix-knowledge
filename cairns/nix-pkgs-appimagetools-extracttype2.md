+++
name = "nix-pkgs-appimagetools-extracttype2"
description = "pkgs.appimageTools.extractType2 -- extractType2 pkgs.appimageTools.extractType2 Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-appimagetools-extracttype2", "pkgs-appimagetools-extract", "pkgs-appimagetools-extracttype1"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.appimageTools.extractType2

source: https://noogle.dev/f/pkgs/appimageTools/extractType2/ (fetched 2026-12-08T03:55:57Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `pkgs.appimageTools.extract`, `pkgs.appimageTools.extractType1`

### extractType2

## pkgs.appimageTools.extractType2

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- pkgs.appimageTools.extract
- pkgs.appimageTools.extractType1

### Implementation

The following is the current implementation of this function.

```
args@{
      pname,
      version,
      name ? null,
      postExtract ? "",
      src,
      ...
    }:
    assert
      name == null
      || throw "The `name` argument is deprecated. Use `pname` and `version` instead to construct the name.";
    runCommand "${pname}-${version}-extracted"
      {
        nativeBuildInputs = [ appimage-exec ];
        strictDeps = true;
      }
      ''
        appimage-exec.sh -x $out ${src}
        ${postExtract}
      ''

```
