+++
name = "nix-pkgs-makesetuphook"
description = "pkgs.makeSetupHook -- See https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs.makeSetupHook Noogle detected Implementation The following is the current implementation of this function."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-makesetuphook"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.makeSetupHook

source: https://noogle.dev/f/pkgs/makeSetupHook/ (fetched 2026-12-08T04:06:25Z, noogle's nixpkgs master, not the pin this reference was generated from)

### makeSetupHook

## pkgs.makeSetupHook

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

See https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs.makeSetupHook

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
makeSetupHook =
    {
      name ? lib.warn "calling makeSetupHook without passing a name is deprecated." "hook",
      # hooks go in nativeBuildInputs so these will be nativeBuildInputs
      propagatedBuildInputs ? [ ],
      propagatedNativeBuildInputs ? [ ],
      # these will be buildInputs
      depsTargetTargetPropagated ? [ ],
      meta ? { },
      passthru ? { },
      substitutions ? { },
    }@args:
    script:
    runCommand name
      (
        substitutions
        // {
          # Make the position of the derivation accurate.
          # Since not having `name` is deprecated, this should be fairly accurate.
          pos = lib.unsafeGetAttrPos "name" args;
          pname = name;
          version = "26.05pre-git";
          inherit meta;
          inherit depsTargetTargetPropagated;
          inherit propagatedBuildInputs;
          inherit propagatedNativeBuildInputs;
          inherit passthru;
          strictDeps = true;
          __structuredAttrs = true;
        }
      )
      (
        ''
          mkdir -p $out/nix-support
          cp ${script} $out/nix-support/setup-hook
          recordPropagatedDependencies
        ''
        + lib.optionalString (substitutions != { }) ''
          substitute ${script} $out/nix-support/setup-hook ${
            lib.concatMapAttrsStringSep " " (name: _: "--subst-var ${name}") substitutions
          }
        ''
      );

```
