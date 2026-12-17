+++
name = "nixpkgs-man-build-helpers-trivial-build-helpers-usage-3-of-writetextfile"
description = "nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: Usage 3 of `writeTextFile` -- Write an executable script `my-script` to `/nix/store/<store path>/bin/my-script`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`

# Usage 3 of `writeTextFile`

Write an executable script `my-script` to `/nix/store/<store path>/bin/my-script`.
See also the [](#trivial-builder-writeScriptBin) helper function.

```nix
writeTextFile {
  name = "my-script";
  text = ''
    echo "hi"
  '';
  executable = true;
  destination = "/bin/my-script";
}
```
:::
