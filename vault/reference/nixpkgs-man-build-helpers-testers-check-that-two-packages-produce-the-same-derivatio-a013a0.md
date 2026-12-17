---
source: cairns/nixpkgs-man-build-helpers-testers-check-that-two-packages-produce-the-same-derivatio-a013a0.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-check-that-two-packages-produce-the-same-derivatio-a013a0

> nixpkgs manual, build-helpers/testers.chapter.md: Check that two packages produce the same derivation --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`

# Check that two packages produce the same derivation

```nix
testers.testEqualDerivation "The hello package must stay the same when enabling checks." hello (
  hello.overrideAttrs (o: {
    doCheck = true;
  })
)
```

:::

## Related cairns

- [[nix-reference]]
