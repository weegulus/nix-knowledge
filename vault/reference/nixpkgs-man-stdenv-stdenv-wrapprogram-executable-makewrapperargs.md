---
source: cairns/nixpkgs-man-stdenv-stdenv-wrapprogram-executable-makewrapperargs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-stdenv-stdenv-wrapprogram-executable-makewrapperargs

> nixpkgs manual, stdenv/stdenv.chapter.md: `wrapProgram` \<executable\> \<makeWrapperArgs\> -- Convenience function for `makeWrapper` that replaces `<executable>` with a wrapper that executes the original program.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/stdenv/stdenv.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#fun-wrapProgram

### `wrapProgram` \<executable\> \<makeWrapperArgs\> {#fun-wrapProgram}

Convenience function for `makeWrapper` that replaces `<executable>` with a wrapper that executes the original program. It takes all the same arguments as `makeWrapper`, except for `--inherit-argv0` (used by the `makeBinaryWrapper` implementation) and `--argv0` (used by both `makeWrapper` and `makeBinaryWrapper` wrapper implementations).

If you will apply it multiple times, it will overwrite the wrapper file and you will end up with double wrapping, which should be avoided.

## Related cairns

- [[nix-reference]]
