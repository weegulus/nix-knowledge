---
source: cairns/nixpkgs-man-build-helpers-trivial-build-helpers-using-finalattrs-in-a-build-helper.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-trivial-build-helpers-using-finalattrs-in-a-build-helper

> nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: Using `finalAttrs` in a build helper --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`

# Using `finalAttrs` in a build helper

```nix
runCommand "hi" (finalAttrs: { passthru.exe = lib.getExe' finalAttrs.finalPackage "hi"; }) ''
  mkdir -p $out/bin
  substitute ${./hi.foo} $out/bin/hi --replace-fail "@foo@" ${lib.getExe foo}
''
```

This creates a package with an executable script that's in the standard `bin/` directory,
but also convenient to interpolate without reliance on `$PATH`, e.g assuming the result of the above is in binding `hi`:
```nix
''
  echo START_GREETING
  ${hi.exe} --rude
  echo END_GREETING
''
```

:::

## Related cairns

- [[nix-reference]]
