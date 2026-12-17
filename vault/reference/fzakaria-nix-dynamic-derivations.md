---
source: cairns/fzakaria-nix-dynamic-derivations.md
tags: [nix, ca-derivations, dynamic-derivations, ifd, lang2nix, incremental, experimental, fzakaria]
type: reference
status: migrated
verified: 2026-09-01
---

# fzakaria-nix-dynamic-derivations

> Content-addressed derivations give early cutoff; dynamic derivations (a derivation whose output is a .drv, reached via builtins.outputOf) give import-from-derivation's power without its eval stall. Experimental and brittle as of 2025.

**Provenance: distilled from posts on fzakaria.com read 2026-09-01. Claims are the post author's, not verified against a running system or upstream source. A lead, not a finding -- re-verify before acting. URLs in [[fzakaria-blog-index]].**

**Time-sensitive.** The author pinned an exact nix commit and four experimental features because the feature was still changing in March 2025. Check everything here against current nix before use.

## Content-addressed derivations = early cutoff

Ref: /2025/03/08/demystifying-nix-s-intensional-model

The default extensional (input-addressed) model is what the author calls **pessimistic hashing**: a comment added deep in the graph rebuilds every descendant, because the path is derived from the recipe regardless of whether the output bytes changed.

CA derivations (`__contentAddressed = true;`) make Nix compute the output hash from the output BYTES. The demo: parent and child each sleep 15s. Extensional, editing the child costs 30s (both rebuild) and both store paths change. Content-addressed, editing the child costs **15s** -- the child rebuilds, produces identical bytes, and the parent is skipped. Both paths unchanged.

You have probably already used a CA derivation: `fetchurl` with a `sha256` is one, and being content-addressed is exactly why it is allowed out of the network sandbox.

Downside the author is open about: if your software is NOT bit-reproducible, one derivation can have multiple valid CA paths, and you can end up rebuilding where the pessimistic model would not have. The author was not ready to turn it on globally.

## Dynamic derivations

Refs: /2025/03/10/an-early-look-at-nix-dynamic-derivations, then two practicums

Two new pieces:

1. A derivation whose output is itself a `.drv` file (needs `outputHashMode = "text"`). The author was surprised this was ever forbidden.
2. `builtins.outputOf`, which tells Nix to follow that chain.

The payoff: **build-time graph expansion with no evaluation stall and no recursive `nix build`**. That is what import-from-derivation (IFD) gives you and what IFD's cost forbids. In the author's emphasis: with dynamic derivations there is no recursive nix build.

Two worked demos, both ~70 lines of Go parser plus a wrapper derivation:

- **MakeNix** (/2025/03/11): run `gcc -MM` to get depfiles, parse them at BUILD time, emit one `mkDerivation` per object file, `nix-instantiate` that and set it as `$out`. Result: real incremental C builds in Nix -- edit `hello.c` and only `hello.o` rebuilds.
- **NpmNix** (/2025/03/12): same shape over `package-lock.json`. Every `node_module` is its own derivation (so one dep bump does not refetch the rest) and there is **no `npmDepHash`/`cargoHash` to maintain**, which is the real developer-experience win.

Gotchas the author hit, likely stale but indicative:
- needed `builtins.unsafeDiscardOutputDependency` on `.drvPath` or the build tries to build every `nativeBuildInput` including stdenv
- `nix-instantiate` does not work; needs the new CLI
- `requiredSystemFeatures = [ "recursive-nix" ]` for the generate-from-scratch variant
- had to pass `--store /tmp/...` to avoid the store daemon

**Why it matters:** it is the credible answer to "why is my Nix build all-or-nothing", and if it lands properly it removes a category of tooling (the lang2nix generators). Check its status before proposing it.

## Related cairns

- [[fzakaria-blog-index]]
- [[fzakaria-nix-eval-traps]]
- [[fzakaria-nix-store-internals]]
