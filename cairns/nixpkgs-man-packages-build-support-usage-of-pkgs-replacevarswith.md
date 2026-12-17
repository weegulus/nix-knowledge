+++
name = "nixpkgs-man-packages-build-support-usage-of-pkgs-replacevarswith"
description = "nixpkgs manual, packages/build-support.md: Usage of `pkgs.replaceVarsWith` -- With the example file `say-goodbye.sh`, consider:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/build-support.md`

# Usage of `pkgs.replaceVarsWith`

With the example file `say-goodbye.sh`, consider:

```nix
{ replaceVarsWith }:
replaceVarsWith {
  src = ./say-goodbye.sh;

  replacements = {
    inherit bash hello;
    greeting = "goodbye";
    unchanged = null;
  };

  name = "say-goodbye";
  dir = "bin";
  isExecutable = true;
  meta.mainProgram = "say-goodbye";
}
```

This will make the resulting file executable, put it in `bin/say-goodbye` and set `meta` attributes respectively.
:::
