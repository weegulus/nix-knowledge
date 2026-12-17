---
source: cairns/fzakaria-nix-shell-closures.md
tags: [nix, nix-shell, closure, mkShell, ci, cachix, fzakaria]
type: reference
status: migrated
verified: 2026-09-01
---

# fzakaria-nix-shell-closures

> Shrinking and shipping a nix-shell closure: the references+realise+requisites trick, inputDerivation as the supported route, mkShellNoCC -> mkShellMinimal (268MiB -> 1.4KiB), and two nix-shell warts -- its bash comes from your channel, and --pure depends on the builder clearing PATH.

**Provenance: distilled from four posts on fzakaria.com (2020-2021) read 2026-09-01. Claims are the post author's, not verified against a running system or upstream source. A lead, not a finding. The numbers are the author's measurements on the author's machines in 2020-2021 and are certainly stale; the MECHANISMS are the durable part. URLs in [[fzakaria-blog-index]].**

## The closure-capture trick, and why the obvious command is wrong

Refs: /2020/08/11/caching-your-nix-shell, /2020/09/28/nix-copy-closure-your-nix-shell

The widely-copied incantation `nix-store -qR --include-outputs $(nix-instantiate shell.nix)` is not wrong so much as **10x too greedy**: calling `--requisites` on a `.drv` pulls the complete BUILD-time transitive closure of every input. For a shell with just chromium that was 2102 store paths.

What you actually want: the immediate build inputs of the shell, but only the RUNTIME deps of each. That is `--references` (immediate deps only) then realise to turn each `.drv` into an output path, then `--requisites` on those outputs. Same shell: **221 paths**.

Shortly after, Infinisil landed the supported answer: **`inputDerivation`**. It is an attribute on every derivation that is always buildable and whose runtime deps are the original's build deps -- exactly the thing `mkShell` cannot give you because `mkShell` refuses to be realised. Use `nix-build --no-out-link shell.nix -A inputDerivation` and then `nix-copy-closure` it. The author verified the shell then worked on a second machine inside a network namespace with no internet.

Caveat the author flags: **pin nixpkgs** or the two machines compute different hashes and the whole exercise is void.

## Closure golf

Refs: /2021/08/02/a-minimal-nix-shell, /2021/08/05/...-mkshellminimal

The motivation is real for CI: every CI job hydrates its own store from scratch, so closure size is wall-clock time.

- `mkShell` with **zero** buildInputs: ~268 MiB (stdenv drags in GCC).
- `mkShellNoCC`: ~53 MiB.
- `stdenvNoCC.override` stripped to coreutils only: ~35 MiB. Most of what remains is **glibc i18n and locales** (~17MiB of `share/i18n` alone).
- Floor for that approach is coreutils, because the generic builder needs `mkdir`.
- `mkShellMinimal`: **1.4 KiB**, by relying on `/bin/sh` and a builder that does nothing but `export > $out`. Dependencies only via `packages`.

## Two Nix warts surfaced along the way

Both worth knowing independently of closure size:

1. **`nix-shell`'s bash does not come from your derivation.** It parses and evaluates `(import <nixpkgs> {}).bashInteractive` from whatever your channel points at. So a `shellHook` can work for you and fail for a colleague on a different bash major version, in a tool whose whole pitch is hermeticity.
2. **`nix-shell --pure` is not enforced by the CLI.** Purity requires the BUILDER to unconditionally clear `$PATH` at the start. If your builder does not, `--pure` does not save you. Undocumented.

Also: `nix-shell` hardcodes `[ -e $stdenv/setup ] && source $stdenv/setup`, which is why escaping stdenv entirely takes a hack.

## Adjacent

For CI specifically the author later preferred overlaying the host store into the container rather than baking a fat image (/2021/09/10/using-an-overlay-filesystem-to-improve-nix-ci-builds): `mount -t overlay` with the container's `/nix/store` as lowerdir and the host's as upperdir gives near-native performance, and deletes show up as character-device tombstones in the upper dir.

## Related cairns

- [[fzakaria-blog-index]]
- [[fzakaria-nix-binary-cache]]
- [[fzakaria-nix-eval-traps]]
- [[fzakaria-elf-linking-cost]]
