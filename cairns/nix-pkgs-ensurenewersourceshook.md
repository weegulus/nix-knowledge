+++
name = "nix-pkgs-ensurenewersourceshook"
description = "pkgs.ensureNewerSourcesHook -- ensureNewerSourcesHook pkgs.ensureNewerSourcesHook Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-ensurenewersourceshook"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.ensureNewerSourcesHook

source: https://noogle.dev/f/pkgs/ensureNewerSourcesHook/ (fetched 2026-12-08T04:02:25Z, noogle's nixpkgs master, not the pin this reference was generated from)

### ensureNewerSourcesHook

## pkgs.ensureNewerSourcesHook

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
{ year }:
    makeSetupHook
      {
        name = "ensure-newer-sources-hook";
        meta.license = lib.licenses.mit;
      }
      (
        writeScript "ensure-newer-sources-hook.sh" ''
          postUnpackHooks+=(_ensureNewerSources)
          _ensureNewerSources() {
            local r=$sourceRoot
            # Avoid passing option-looking directory to find. The example is diffoscope-269:
            #   https://salsa.debian.org/reproducible-builds/diffoscope/-/issues/378
            [[ $r == -* ]] && r="./$r"
            '${findutils}/bin/find' "$r" \
              '!' -newermt '${year}-01-01' -exec touch -h -d '${year}-01-02' '{}' '+'
          }
        ''
      )

```
