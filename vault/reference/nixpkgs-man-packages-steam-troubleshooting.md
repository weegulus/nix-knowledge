---
source: cairns/nixpkgs-man-packages-steam-troubleshooting.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-steam-troubleshooting

> nixpkgs manual, packages/steam.section.md: Troubleshooting -- - Steam fails to start.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/steam.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-steam-troub

## Troubleshooting {#sec-steam-troub}

- **Steam fails to start. What do I do?**

  Try to run

  ```ShellSession
  strace steam
  ```

  to see what is causing steam to fail.

- **Using the FOSS Radeon or nouveau (nvidia) drivers**

  - Steam ships statically linked with a version of `libcrypto` that conflicts with the one dynamically loaded by radeonsi_dri.so. If you get the error:

    ```
    steam.sh: line 713: 7842 Segmentation fault (core dumped)
    ```

    have a look at [this pull request](https://github.com/NixOS/nixpkgs/pull/20269).

## Related cairns

- [[nix-reference]]
