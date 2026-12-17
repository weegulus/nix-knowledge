---
source: cairns/nixpkgs-man-languages-frameworks-nim-lockfiles.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-nim-lockfiles

> nixpkgs manual, languages-frameworks/nim.section.md: Lockfiles -- Nim lockfiles are created with the `nim_lk` utility.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/nim.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#nim-lockfiles

### Lockfiles {#nim-lockfiles}
Nim lockfiles are created with the `nim_lk` utility.
Run `nim_lk` with the source directory as an argument and it will print a lockfile to stdout.
```sh
$ cd nixpkgs
$ nix build -f . ttop.src
$ nix run -f . nim_lk ./result | jq --sort-keys > pkgs/by-name/tt/ttop/lock.json
```

## Related cairns

- [[nix-reference]]
