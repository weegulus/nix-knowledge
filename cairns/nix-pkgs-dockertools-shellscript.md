+++
name = "nix-pkgs-dockertools-shellscript"
description = "pkgs.dockerTools.shellScript -- things like `ls` or `echo` will be missing."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-dockertools-shellscript"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.dockerTools.shellScript

source: https://noogle.dev/f/pkgs/dockerTools/shellScript/ (fetched 2026-12-08T03:59:59Z, noogle's nixpkgs master, not the pin this reference was generated from)

### shellScript

## pkgs.dockerTools.shellScript

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

things like `ls` or `echo` will be missing.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
shellScript =
    name: text:
    writeScript name ''
      #!${runtimeShell}
      set -e
      export PATH=${coreutils}/bin:/bin
      ${text}
    '';

```
