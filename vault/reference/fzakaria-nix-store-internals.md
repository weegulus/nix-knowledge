---
source: cairns/fzakaria-nix-store-internals.md
tags: [nix, store-path, derivation, aterm, fod, hashing, fzakaria]
type: reference
status: migrated
verified: 2026-09-01
---

# fzakaria-nix-store-internals

> How a /nix/store path is actually computed (it is not the hash of the .drv), what a derivation really is, and the 1:N derivation-to-output mapping that falls out of 'modulo fixed-output'. Includes realising a drv in ~100 lines and writing one by hand.

**Provenance: distilled from four posts on fzakaria.com read end to end 2026-09-01 (what-s-in-a-nix-store-path, nix-derivations-by-hand, nix-derivation-madness, nix-build-in-under-100-lines). Every claim here is the post author's, not verified against a running system or upstream source. A lead, not a finding -- re-verify before acting. Post URLs in [[fzakaria-blog-index]].**

## A derivation is a build plan, and realising it is nearly an exec

Refs: /2026/06/21/nix-build-in-under-100-lines, /2025/03/23/nix-derivations-by-hand

A `.drv` holds: a builder + args, an env, the output paths it must produce, and its inputDrvs. Realising one is four steps: recurse into inputDrvs first, scrub the env down to a fixed set, set `$out`, exec the builder, check `$out` exists. The author implemented that in under 100 lines of Go and it built `nixpkgs#hello`. Sandboxing, the SQLite db, and substitution are all real and all missing from those 100 lines -- but none of them are the part that turns a derivation into a path.

**Why this matters:** when a build behaves strangely the mental model should be "what env did the builder actually get", not "what did the daemon magically do".

Writing a drv by hand is possible via `nix derivation add` with JSON (the on-disk format is ATerm, which has poor tooling). Nix rejects each attempt and TELLS YOU the correct hash, so you converge by being corrected. `/bin/sh` is always present inside the sandbox for POSIX compliance -- which turns out to be load-bearing later, see [[fzakaria-nix-sandbox-hidden-input]].

## The store path algorithm (the part nobody documents)

Ref: /2025/03/28/what-s-in-a-nix-store-path

The naive model -- "the store path is the hash of the .drv" -- is WRONG. The actual steps:

1. blank the `outputs.out` path and the `env.out` variable
2. replace every `inputDrv` path with its **replacement**, not its path
3. sha256 that modified ATerm
4. build a second fingerprint `output:out:sha256:<that>:/nix/store:<name>`, hash it
5. **compressHash** that down to 20 bytes by XOR-folding (`h[i % 20] ^= hash[i]`)
6. nixbase32-encode the 20 bytes

For a fixed-output derivation the replacement is `sha256("fixed:out:sha256:<base16>:<store path>")`. That is what "modulo fixed-output derivations" means: the consumer's output path is deliberately made independent of the FOD's *derivation* path, so changing a comment in a `fetchurl` call does not rebuild the world. The author could not find this documented anywhere outside the C++ source and the PhD thesis, and used go-nix to reproduce it by hand.

Corollary demonstrated separately (/2025/03/27/nix-vanity-store-paths): store paths are 32 chars from a 32-symbol alphabet, so brute-forcing a vanity prefix costs 32^N. Inject a junk env var (`VANITY_SEED`) and re-hash. ~300k drv/s on 128 cores; 5 chars ~2 min, 6 chars ~1 hour.

## The consequence: one output, MANY derivations

Ref: /2025/10/29/nix-derivation-madness  <- the important one

Because paths are modulo-FOD, the mapping from derivation to output is **1:N**. Observable symptoms the author hit, all of which look like corruption and are not:

- `nix-store --query --deriver $(which ruby)` names a `.drv` that **does not exist** on the machine and **cannot be substituted** ("cannot build missing derivation"). The SQLite db at `/nix/var/nix/db/db.sqlite` and the narinfo on cache.nixos.org both agree on that deriver.
- `nix derivation show $(which ruby)` names a **completely different** `.drv` that does exist.
- Changing a FOD (even adding a junk attribute) produces a new `.drv` for it AND a new `.drv` for every dependent, while every OUTPUT path stays identical. So nixpkgs churns `.drv` files constantly and the cache's recorded deriver goes stale.
- You can take a drv's JSON, **delete an inputDrv entirely**, `nix derivation add` it, build it, and get the byte-identical output path.

**Apply:** if a `--deriver` lookup dead-ends, that is expected behaviour, not a broken store. Reach for `nix derivation show` instead. Never assume drv path identity implies output identity, or the reverse.

## Related cairns

- [[fzakaria-blog-index]]
- [[fzakaria-nix-eval-traps]]
- [[fzakaria-nix-binary-cache]]
- [[fzakaria-guix-nix-interop]]
- [[fzakaria-relocatable-nix]]
- [[fzakaria-nix-sandbox-hidden-input]]
