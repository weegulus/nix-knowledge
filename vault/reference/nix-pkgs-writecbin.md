---
source: cairns/nix-pkgs-writecbin.md
tags: [nix-ref-generated, nix-ref-noogle, pkgs-writecbin]
type: reference
status: active
verified: 2026-12-08
---

> pkgs.writeCBin -- TODO: add to writers?

# pkgs.writeCBin

source: https://noogle.dev/f/pkgs/writeCBin/ (fetched 2026-12-08T04:12:19Z, noogle's nixpkgs master, not the pin this reference was generated from)

### writeCBin

## pkgs.writeCBin

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

TODO: add to writers? pkgs/build-support/writers

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
writeCBin =
    pname: code:
    runCommandCC pname
      {
        inherit pname code;
        executable = true;
        # Pointless to do this on a remote machine.
        preferLocalBuild = true;
        allowSubstitutes = false;
        __structuredAttrs = true;
        meta = {
          mainProgram = pname;
        };
      }
      ''
        n=$out/bin/${pname}
        mkdir -p "$(dirname "$n")"
        printf "%s" "$code" > code.c
        $CC -x c code.c -o "$n"
      '';

```

## Related cairns

- [[nix-reference]]
