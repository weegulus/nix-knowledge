---
source: cairns/nixpkgs-man-languages-frameworks-idris-starting-idris-with-library-support.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-idris-starting-idris-with-library-support

> nixpkgs manual, languages-frameworks/idris.section.md: Starting Idris with library support -- To have access to these libraries in idris, call it with an argument `-p <library name>` for each library:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/idris.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#starting-idris-with-library-support

## Starting Idris with library support {#starting-idris-with-library-support}

To have access to these libraries in idris, call it with an argument `-p <library name>` for each library:

```ShellSession
$ nix-shell -p 'idrisPackages.with-packages (with idrisPackages; [ contrib pruviloj ])'
[nix-shell:~]$ idris -p contrib -p pruviloj
```

A listing of all available packages the Idris binary has access to is available via `--listlibs`:

```ShellSession
$ idris --listlibs
00prelude-idx.ibc
pruviloj
base
contrib
prelude
00pruviloj-idx.ibc
00base-idx.ibc
00contrib-idx.ibc
```

## Related cairns

- [[nix-reference]]
