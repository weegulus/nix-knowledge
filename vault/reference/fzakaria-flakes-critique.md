---
source: cairns/fzakaria-flakes-critique.md
tags: [nix, flakes, follows, flake.lock, nixos-modules, omniflake, fzakaria]
type: reference
status: migrated
verified: 2026-09-01
---

# fzakaria-flakes-critique

> What flake follows does (faster, less correct) and its measured cost: the median flake pins a nixpkgs 506 days stale today but only 17 days stale when written. Also flake laziness, the NixOS module import footgun, definitionsWithLocations, and omniflake.

**Provenance: distilled from posts on fzakaria.com read 2026-09-01, including the 2026-08-31 measurement post. Claims are the AUTHOR'S, not verified against a running system or upstream source. A lead, not a finding -- re-verify before acting. URLs in [[fzakaria-blog-index]].** Statistics are the author's, computed over the author's own omniflake index; not independently checked.

## follows: what it is actually doing

Refs: /2024/07/31/automatic-nix-flake-follows, /2026/08/31/how-safe-is-follows

`follows` is **not necessary**. It exists to shrink the input graph, which makes evaluation faster and the closure smaller. The cost is that it overrides the exact revision the flake's author tested against. In the author's words it is faster but **less correct**.

The author then measured how much less correct, using an own index of 11,936 flakes (10,754 of which lock a nixpkgs, naming 3,261 distinct revisions):

| | when the author chose it | as of 2026-08-31 |
|---|---|---|
| p25 | 3 days stale | 118 days |
| p50 | 17 days | **506 days** |
| p75 | 126 days | 1,000 days |
| p95 | 601 days | 1,768 days |

So: **nobody deliberately pins an old nixpkgs.** They run `nix flake update`, get whatever was current that week, and stop. The ecosystem's year-and-a-half median is a year and a half of neglect. Which means adding a `follows` line typically asks a flake to build against a nixpkgs about 18 months newer than anything its author ever ran, and one time in twenty across five years.

Mitigating: about 4 in 5 of those pinned revisions WERE real published channel bumps (checkable against the `nix-releases` S3 bucket), so they were Hydra-built and are substitutable. The author singles out `nix-darwin` as the scary one -- barely 5% of darwin-channel pins are under a year old.

The author's own tool `nix-auto-follow` (`all-follow.py flake.lock -i`) does this out of band by rewriting the lock so every duplicate node points at one node. The author's honest verdict on flakes generally (/2026/07/18): "meh" -- no gain felt over npins or niv, and evals feel slower.

## Flake inputs are lazy, and that is exploitable

Ref: /2026/08/28/one-flake-to-rule-them-all

The author proved laziness destructively: corrupt a revision in `flake.lock` to all zeros, and an output that does not touch that input still evaluates fine. Only forcing the poisoned input 404s. Adding a flake as an input copies its whole transitive graph into the lock as **metadata** -- nothing is fetched or evaluated.

That underpins **omniflake**: about 12,000 flakes behind one input. The trick is that they are NOT inputs -- it is a JSONL table of locked pins plus a small loader that replays what Nix itself does with a lock file (fetch the pin, read its own `flake.lock`, fetch each input, call `outputs`). Adding it costs about 1.5s and six lock nodes.

Bonus finding: the first attempt (every flake as a real input) was quadratic, because Nix resolves lock-node name collisions by restarting the `_2, _3, ...` search from scratch each time. 4,000 inputs meant about 8 million string formats. The author fixed it upstream (NixOS/nix#16387), about 21x faster, and the lock files it writes are byte-identical. **Nobody had written an absurdly large flake, so the cost was invisible.**

## The NixOS module footgun

Refs: /2024/07/28/nixos-option-inspection, /2024/07/29/import-but-don-t-import-your-nixos-modules

Question: "who set this option?" Answer: `options.<path>.definitionsWithLocations` in `nix repl` (or `.files` for just paths). File granularity only, no line numbers. The author found it after failing to work out what had enabled `services.fprintd`.

**But it silently returns `<unknown-file>` if a module is imported before being passed.**

```nix
modules = { greet = import ./greet.nix; };   # traceability DESTROYED
modules = { greet = ./greet.nix; };          # correct -- pass the PATH
```

The broken form still WORKS, which is why it is everywhere; flakes make it more common because `nixosModules.foo = import ./foo.nix` reads naturally. The author landed a one-line-per-entry patch on agenix (#277) doing exactly this. Any flake that exports modules is worth checking for it.

Rule: **don't import within an imports.**

## Related cairns

- [[fzakaria-blog-index]]
- [[fzakaria-nix-eval-traps]]
- [[nixpkgs-multiverse]]
- [[fzakaria-method]]
