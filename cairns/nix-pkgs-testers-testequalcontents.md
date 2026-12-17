+++
name = "nix-pkgs-testers-testequalcontents"
description = "pkgs.testers.testEqualContents -- or doc/build-helpers/testers.chapter.md Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-testers-testequalcontents"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.testers.testEqualContents

source: https://noogle.dev/f/pkgs/testers/testEqualContents/ (fetched 2026-12-08T04:10:17Z, noogle's nixpkgs master, not the pin this reference was generated from)

### testEqualContents

## pkgs.testers.testEqualContents

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

or doc/build-helpers/testers.chapter.md

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
testEqualContents =
    {
      assertion,
      actual,
      expected,
      postFailureMessage ? null,
      checkMetadata ? true,
    }:
    runCommand "equal-contents-${lib.strings.toLower assertion}"
      {
        inherit
          assertion
          actual
          expected
          postFailureMessage
          ;
        excludeMetadata = if checkMetadata then "no" else "yes";
        nativeBuildInputs = [ diffoscopeMinimal ];
      }
      ''
        echo "Checking:"
        printf '%s\n' "$assertion"
        if ! diffoscope --no-progress --text-color=always --exclude-directory-metadata="$excludeMetadata" -- "$actual" "$expected"
        then
          echo
          echo 'Contents must be equal, but were not!'
          if [[ -n "''${postFailureMessage:-}" ]]; then
            echo
            echo "$postFailureMessage"
          fi
          echo
          echo "+: expected,   at $expected"
          echo "-: unexpected, at $actual"
          false
        else
          echo "expected $expected and actual $actual match."
          echo OK
          touch -- "$out"
        fi
      '';

```
