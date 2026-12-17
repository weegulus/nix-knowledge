+++
name = "nixpkgs-man-build-helpers-special-makesetuphook-usage"
description = "nixpkgs manual, build-helpers/special/makesetuphook.section.md: Usage --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/makesetuphook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs.makeSetupHook-usage

## Usage {#sec-pkgs.makeSetupHook-usage}

```nix
pkgs.makeSetupHook {
  name = "something-hook";
  propagatedBuildInputs = [ pkgs.commandsomething ];
  depsTargetTargetPropagated = [ pkgs.libsomething ];
} ./script.sh
```
