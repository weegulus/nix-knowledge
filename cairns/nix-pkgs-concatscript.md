+++
name = "nix-pkgs-concatscript"
description = "pkgs.concatScript -- Writes a text file to nix store and marks it as executable."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-concatscript"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.concatScript

source: https://noogle.dev/f/pkgs/concatScript/ (fetched 2026-12-08T03:59:01Z, noogle's nixpkgs master, not the pin this reference was generated from)

### concatScript

## pkgs.concatScript

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Writes a text file to nix store and marks it as executable.

### Example

Writes contents of files to `/nix/store/<store path>`:

```
concatScript "my-file" [ file1 file2 ]

```

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
concatScript =
    name: files:
    concatTextFile {
      inherit name files;
      executable = true;
    };

```
