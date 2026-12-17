---
source: cairns/nixpkgs-man-build-helpers-testers-check-a-program-version-using-all-the-default-valu-e3ad76.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-check-a-program-version-using-all-the-default-valu-e3ad76

> nixpkgs manual, build-helpers/testers.chapter.md: Check a program version using all the default values -- This example will run the command `hello --version`, and then check that the version of the `hello` package is in the output of the command.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`

# Check a program version using all the default values

This example will run the command `hello --version`, and then check that the version of the `hello` package is in the output of the command.

```nix
{ passthru.tests.version = testers.testVersion { package = hello; }; }
```

:::

:::{.example #ex-testversion-different-commandversion}

## Related cairns

- [[nix-reference]]
