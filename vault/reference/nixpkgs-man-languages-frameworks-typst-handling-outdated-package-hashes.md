---
source: cairns/nixpkgs-man-languages-frameworks-typst-handling-outdated-package-hashes.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-typst-handling-outdated-package-hashes

> nixpkgs manual, languages-frameworks/typst.section.md: Handling Outdated Package Hashes -- Since Typst Universe does not provide a way to fetch a package with a specific hash, the package hashes in `nixpkgs` can sometimes be outdated.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/typst.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#typst-handling-outdated-package-hashes

### Handling Outdated Package Hashes {#typst-handling-outdated-package-hashes}

Since **Typst Universe** does not provide a way to fetch a package with a specific hash, the package hashes in `nixpkgs` can sometimes be outdated. To resolve this issue, you can manually override the package source using the following approach:

```nix
typst.withPackages.override
  (old: {
    typstPackages = old.typstPackages.overrideScope (
      _: previous: {
        polylux_0_4_0 = previous.polylux_0_4_0.overrideAttrs (oldPolylux: {
          src = oldPolylux.src.overrideAttrs { outputHash = YourUpToDatePolyluxHash; };
        });
      }
    );
  })
  (
    p: with p; [
      polylux_0_4_0
      cetz_0_3_0
    ]
  )
```

## Related cairns

- [[nix-reference]]
