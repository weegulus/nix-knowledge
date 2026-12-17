+++
name = "nixpkgs-man-build-helpers-special-mkshell-usage"
description = "nixpkgs manual, build-helpers/special/mkshell.section.md: Usage -- Here is a common usage example:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/mkshell.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-mkShell-usage

## Usage {#sec-pkgs-mkShell-usage}

Here is a common usage example:

```nix
{
  pkgs ? import <nixpkgs> { },
}:
pkgs.mkShell {
  packages = [ pkgs.gnumake ];

  inputsFrom = [
    pkgs.hello
    pkgs.gnutar
  ];

  shellHook = ''
    export DEBUG=1
  '';
}
```
