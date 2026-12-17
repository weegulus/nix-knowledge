+++
name = "nixpkgs-man-build-helpers-trivial-build-helpers-usage-of-writeshellapplication"
description = "nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: Usage of `writeShellApplication` -- The following shell application can refer to `curl` directly, rather than needing to write `${lib.getExe curl}`"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`

# Usage of `writeShellApplication`

The following shell application can refer to `curl` directly, rather than needing to write `${lib.getExe curl}`

```nix
writeShellApplication {
  name = "show-nixos-org";

  runtimeInputs = [
    curl
    w3m
  ];

  text = ''
    curl -s 'https://nixos.org' | w3m -dump -T text/html
  '';
}
```
:::
