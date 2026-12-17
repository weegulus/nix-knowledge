+++
name = "nix-pkgs-testers-testversion"
description = "pkgs.testers.testVersion -- or doc/build-helpers/testers.chapter.md Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-testers-testversion"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.testers.testVersion

source: https://noogle.dev/f/pkgs/testers/testVersion/ (fetched 2026-12-08T04:10:24Z, noogle's nixpkgs master, not the pin this reference was generated from)

### testVersion

## pkgs.testers.testVersion

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

or doc/build-helpers/testers.chapter.md

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
testVersion =
    {
      package,
      command ? "${package.meta.mainProgram or package.pname or package.name} --version",
      version ? package.version,
    }:
    runCommand "${package.name}-test-version"
      {
        nativeBuildInputs = [ package ];
        meta.timeout = 60;
      }
      ''
        if output=$(${command} 2>&1 | sed -e 's|${builtins.storeDir}/[^/ ]*/|{{storeDir}}/|g'); then
          if grep -Fw -- "${version}" - <<< "$output"; then
            touch $out
          else
            echo "Version string '${version}' not found!" >&2
            echo "The output was:" >&2
            echo "$output" >&2
            exit 1
          fi
        else
          echo -n ${lib.escapeShellArg command} >&2
          echo " returned a non-zero exit code." >&2
          echo "$output" >&2
          exit 1
        fi
      '';

```
