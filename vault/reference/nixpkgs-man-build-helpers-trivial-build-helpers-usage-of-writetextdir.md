---
source: cairns/nixpkgs-man-build-helpers-trivial-build-helpers-usage-of-writetextdir.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-trivial-build-helpers-usage-of-writetextdir

> nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: Usage of `writeTextDir` -- Write the string `Contents of File` to `/nix/store/<store path>/share/my-file`:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`

# Usage of `writeTextDir`

Write the string `Contents of File` to `/nix/store/<store path>/share/my-file`:

```nix
writeTextDir "share/my-file" ''
  Contents of File
''
```
:::

This is equivalent to:

```nix
writeTextFile {
  name = "my-file";
  text = ''
    Contents of File
  '';
  destination = "/share/my-file";
}
```

## Related cairns

- [[nix-reference]]
