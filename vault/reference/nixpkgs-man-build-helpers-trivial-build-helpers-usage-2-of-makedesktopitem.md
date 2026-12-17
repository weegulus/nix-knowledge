---
source: cairns/nixpkgs-man-build-helpers-trivial-build-helpers-usage-2-of-makedesktopitem.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-trivial-build-helpers-usage-2-of-makedesktopitem

> nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: Usage 2 of `makeDesktopItem` -- Override the `hello` package to add a desktop item.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`

# Usage 2 of `makeDesktopItem`

Override the `hello` package to add a desktop item.

```nix
{
  copyDesktopItems,
  hello,
  makeDesktopItem,
}:

hello.overrideAttrs {
  nativeBuildInputs = [ copyDesktopItems ];

  desktopItems = [
    (makeDesktopItem {
      name = "hello";
      desktopName = "Hello";
      exec = "hello";
    })
  ];
}
```

:::

## Related cairns

- [[nix-reference]]
