+++
name = "nix-pkgs-writeshellscriptbin"
description = "pkgs.writeShellScriptBin -- or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-writeshellscriptbin"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.writeShellScriptBin

source: https://noogle.dev/f/pkgs/writeShellScriptBin/ (fetched 2026-12-08T04:12:29Z, noogle's nixpkgs master, not the pin this reference was generated from)

### writeShellScriptBin

## pkgs.writeShellScriptBin

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

or https://nixos.org/manual/nixpkgs/unstable/#trivial-builder-text-writing

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
writeShellScriptBin =
    name: text:
    writeTextFile {
      inherit name;
      executable = true;
      destination = "/bin/${name}";
      text = ''
        #!${runtimeShell}
        ${text}
      '';
      checkPhase = ''
        ${stdenv.shellDryRun} "$target"
      '';
      meta.mainProgram = name;
    };

```
