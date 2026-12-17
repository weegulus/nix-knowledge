---
source: cairns/fzakaria-nix-sandbox-hidden-input.md
tags: [nix, sandbox, reproducibility, binary-cache, hermeticity, trust, fzakaria]
type: reference
status: migrated
verified: 2026-09-01
---

# fzakaria-nix-sandbox-hidden-input

> sandbox-paths is a hidden input to every Nix build: it is not in the .drv, so the same derivation can produce different bytes under the same output hash, and the default /bin/sh is a compile-time property of the nix binary, not a constant.

**Provenance: distilled from /2026/07/30/the-nix-sandbox-is-a-hidden-input on fzakaria.com, read 2026-09-01. Claims are the post author's, not verified against a running system or upstream source. A lead, not a finding. The reproducer is ~6 lines and was not run by the distiller; run it before treating this as settled. URLs in [[fzakaria-blog-index]].**

## The claim

Nix's default model is input-addressed: the output hash comes from the RECIPE, not the bytes. For that to be sound the derivation must be a **complete** description of the build. `sandbox-paths` breaks that, because it is configured **outside** the recipe and appears nowhere in the `.drv`.

The author's reproducer: a derivation with no dependencies that reads `/truth` if it exists and otherwise falls back to a constant. Built honestly it says 4. Delete the output, rebuild with `--option extra-sandbox-paths "/truth=/tmp/truth"` where that file says 5, and you get **a different output under the identical store path**. Two people can evaluate a byte-identical `.drv`, run genuinely different builds, and Nix records the same hash.

Contrast with `__noChroot`, which IS a derivation attribute and therefore audited.

## Why this is worse than ordinary non-determinism

"A derivation could always have read `/dev/random` or `date`" -- true, but those are visible in the recipe. **Testing for the existence of a file is invisible.** And `--check` will happily tell you your build is bit-reproducible on YOUR machine while it is not on someone else's.

## The default is not a constant

`nix config show sandbox-paths` typically includes `/bin/sh=<some busybox>`. That default is a **compile-time** property of the Nix binary (`SANDBOX_SHELL` in `src/libstore/globals.cc`), not something in `nix.conf`. Two people whose `nix --version` agree can have different sandboxes before either touches a flag. Nix's own docs say the default "may be empty or provide /bin/sh"; nixpkgs builds it with busybox, not bash, so even the docs' description is off.

## How it bit the author for real

Building a source-bootstrapped OpenJDK through GuixPkgs (see [[fzakaria-guix-nix-interop]]): guix-daemon's container has **no `/bin` at all**, so Guix packages are written assuming `/bin/sh` does not exist. One OpenJDK build script had an unpatched shebang and was EXPECTED to fail; Guix tolerates the failure and moves on. Under Nix, `/bin/sh` exists, so the script RAN, the build took a different path, and produced a broken output. The author then uploaded that broken output to the author's binary cache -- and because the `.drv` and therefore the output hash were unchanged, the cache kept substituting the broken artifact even after diagnosing the cause.

## Is it a bug?

The author argues no, or at least not fixable: folding `sandbox-paths` into the hash would mean busybox paths differ between users, so the same derivation hashes differently on two machines, and cache sharing collapses. **The property that lets us share builds is the property that lets us poison them.** Since `sandbox-paths` is a trusted-user setting, a malicious or careless operator can sign a poisoned path with a valid key.

## Apply

- Any claim that a store path "came from" a given derivation is weaker than it looks.
- When a build differs between two machines and the `.drv` is identical, diff `nix config show sandbox-paths` **before** hunting the build script.
- Relevant to any binary cache you run or trust.

## Related cairns

- [[fzakaria-blog-index]]
- [[fzakaria-nix-store-internals]]
- [[fzakaria-guix-nix-interop]]
- [[fzakaria-nix-binary-cache]]
