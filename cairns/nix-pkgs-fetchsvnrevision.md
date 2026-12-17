+++
name = "nix-pkgs-fetchsvnrevision"
description = "pkgs.fetchsvnrevision -- fetchsvnrevision pkgs.fetchsvnrevision Docs pulled from | This Revision | 16 minutes ago Applied 2 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchsvnrevision"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchsvnrevision

source: https://noogle.dev/f/pkgs/fetchsvnrevision/ (fetched 2026-12-08T04:03:32Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchsvnrevision

## pkgs.fetchsvnrevision

Docs pulled from | This Revision | 16 minutes ago

###### Applied 2 times

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

-

Improve position tracking

Contribute to Noogle

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
repository:
import (
  runCommand "head-revision"
    {
      nativeBuildInputs = [ subversion ];
      dummy = builtins.currentTime;
    }
    ''
      rev=$(echo p | svn ls -v --depth empty  ${repository} |awk '{ print $1 }')
      echo "[ \"$rev\" ]" > $out
      echo Latest revision is $rev
    ''
)

```
