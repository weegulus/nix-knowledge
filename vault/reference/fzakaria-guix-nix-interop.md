---
source: cairns/fzakaria-guix-nix-interop.md
tags: [nix, guix, derivation, bootstrap, stage0, openjdk, guixpkgs, fzakaria]
type: reference
status: migrated
verified: 2026-09-01
---

# fzakaria-guix-nix-interop

> guix-transfer: a .drv does not know which language emitted it, so rewriting /gnu/store to /nix/store and swapping builtin:download for builtin:fetchurl lets nix-daemon build Guix's whole graph; yields GuixPkgs, a bootable Guix-by-Nix VM and a source-bootstrapped OpenJDK.

**Provenance: distilled from five posts on fzakaria.com (2026-06-05 through 2026-07-30) read 2026-09-01. Claims are the AUTHOR'S, not verified against a running system or upstream source. A lead, not a finding -- re-verify before acting. URLs in [[fzakaria-blog-index]].** Nothing here was run locally, and the GuixPkgs builds are hours-long from source unless the Cachix cache is used.

## The core insight

Ref: /2026/06/05/the-guix-nix-abomination-leveraging-guix-derivations-in-nix

Guix forked the Nix daemon early and **shares the ATerm derivation format**. A `.drv` is a recipe: builder, args, env, outputs, inputDrvs. It does not know whether Nix or Guile produced it.

So a bottom-up translation is all that stands between the two ecosystems. `guix-transfer` walks a Guix drv graph in post-order and for each node: swaps `builtin:download` for `builtin:fetchurl`, adds sources to the Nix store rewriting embedded `/gnu/store` paths, rewrites every `/gnu/store` reference (input drvs, builder path, args, env vars), blanks the outputs so Nix recomputes them via `hashDerivationModulo`, serialises to JSON, and registers with `nix derivation add`.

**No Nix expressions are generated. No stdenv. No mapping of Guix packages to nixpkgs equivalents.** The leaves are the bootstrap seeds, and since none of them depend on the prefix being `/gnu/store`, the chain builds identically under Nix.

## The generalisation (tomberek)

Ref: /2026/06/08/relocatable-derivations

The tool is not really about Guix. It is **"transfer derivations between realms."** Give alpha, beta and prod each their own store prefix (`/beta/store`, `/prod/store`) and they are naturally segregated; promoting a build between them is a relocation, not a re-evaluation.

The argument underneath: **the derivations are the source of truth, not the .nix files.** Re-evaluating requires the full source tree, the right nixpkgs, the overlays, and is slow and exposed to eval-time impurity. Relocating at the derivation level turns evaluation-based deployment into **plan-based deployment**, where the build graph is a portable artifact.

## What it produced

- **GuixPkgs** (/2026/06/25): the entire Guix package set as a Nix flake, so `pkgs.git` and `guixPkgs.hello` can be mixed in one shell. Pins a Guix commit via `guix time-machine` so the result does not depend on the host's guix-daemon version. A Cachix cache is provided because a cold build recompiles Guix's full source bootstrap (hours per closure).
- **Guix by Nix** (/2026/07/29): a bootable VM where the kernel is Guix's linux-libre, the userland is translated Guix, and PID 1 is GNU Shepherd. No systemd, no D-Bus, and **no nix or guix binary in the guest**.
- **Source-bootstrapped OpenJDK** (/2026/07/30): nixpkgs builds openjdk from a 135MB prebuilt temurin tarball (2 derivations attributable to the JDK bootstrap). Guix goes jikes -> GNU Classpath -> JamVM -> Ant/ecj -> IcedTea 2.6 -> IcedTea 3.19 -> OpenJDK 9, then 9 builds 10, 10 builds 11, up to 25. **Nineteen complete JDK builds** and 876 attributable derivations. The author notes nixpkgs exposes this honestly via `meta.sourceProvenance`.

## The pattern worth keeping: prove the claim

"Every executable byte comes from Guix" is trivially fudged, and a VM where `ls` secretly came from nixpkgs boots identically. So the flake ships an **audit derivation** that classifies every store path in the closure by provenance, unpacks the compressed initrd (Nix's reference scanner cannot see inside archives), inspects every executable payload, and **fails the build** if anything is unclassified, any ELF or script interpreter does not trace to a translated Guix output, any `/gnu/store` reference survived, or anything systemd-shaped appears. Output is a `status.json` of zeroed rejection counters. Same pattern as the author's stage0 Bazel trust report. See [[fzakaria-method]].

## Where it bit the author

The hidden-input bug in [[fzakaria-nix-sandbox-hidden-input]] came directly out of this work: guix-daemon's container has no `/bin` at all, Nix's has `/bin/sh`, and an OpenJDK build script that was supposed to fail instead ran.

## Related cairns

- [[fzakaria-blog-index]]
- [[fzakaria-nix-store-internals]]
- [[fzakaria-nix-sandbox-hidden-input]]
- [[fzakaria-method]]
- [[fzakaria-relocatable-nix]]
