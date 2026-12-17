---
source: cairns/nixpkgs-man-build-helpers-trivial-build-helpers-usage-of-writeshellapplication.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-trivial-build-helpers-usage-of-writeshellapplication

> nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: Usage of `writeShellApplication` -- The following shell application can refer to `curl` directly, rather than needing to write `${lib.getExe curl}`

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

## Related cairns

- [[nix-reference]]
