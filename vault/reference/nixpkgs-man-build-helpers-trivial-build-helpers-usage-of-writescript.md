---
source: cairns/nixpkgs-man-build-helpers-trivial-build-helpers-usage-of-writescript.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-trivial-build-helpers-usage-of-writescript

> nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: Usage of `writeScript` -- Write the string `Contents of File` to `/nix/store/<store path>` and make the file executable.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`

# Usage of `writeScript`

Write the string `Contents of File` to `/nix/store/<store path>` and make the file executable.

```nix
writeScript "my-file" ''
  Contents of File
''
```

This is equivalent to:

```nix
writeTextFile {
  name = "my-file";
  text = ''
    Contents of File
  '';
  executable = true;
}
```
:::

## Related cairns

- [[nix-reference]]
