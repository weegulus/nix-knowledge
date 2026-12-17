---
source: cairns/fzakaria-method.md
tags: [method, debugging, epistemics, verification, negative-results, tooling, fzakaria]
type: feedback
status: migrated
verified: 2026-09-01
---

# fzakaria-method

> Working habits visible across Farid Zakaria's 146 blog posts: smallest reproducer first, read the source instead of guessing, publish the negative result, prove the claim with a machine-checkable audit artifact, render and read back, and prefer a small bespoke tool over a general one.

**Provenance: distilled from fzakaria.com posts read 2026-09-01. Claims are the AUTHOR'S, not verified against a running system or upstream source. A lead, not a finding -- re-verify before acting. URLs in [[fzakaria-blog-index]].** This one is a synthesis across the whole corpus rather than one post. The pattern was extracted across all 146 posts, and each habit below cites the posts it was observed in.

## Why it matters

The corpus is 146 instances of somebody checking their own work in public while debugging. It is useful as a model of method, not just as a source of Nix facts.

## 1. Smallest reproducer before any theory

The JNR SIGSEGV (/2020/11/12) was found by reducing a JRuby crash to `jruby -e "require 'macaddr'; puts Mac.addr"` and only then reaching for `LD_DEBUG=libs`. The author states it outright: the first challenge in any bug is the smallest reproducible failure. Same shape in the Bazel sandbox investigation (/2025/05/14) -- run `linux-sandbox /bin/true` directly, which is what Bazel itself does to probe, rather than reading build logs.

## 2. When the tool is vague, go read its source

- protoc recompiling: diff two execution logs, find `action_env` PATH, then read Bazel's Java source for `DEFAULT_PROTOC_LABEL` (/2024/10/23, /2024/11/28).
- `unused_deps`: read the Go, find the injected aspect and the `Target-Label` manifest convention (/2025/08/27).
- store path calculation: undocumented outside the C++ and the thesis, so the author reimplemented it in Go until it matched (/2025/03/28).
- `mkShellMinimal`: quotes the actual C++ string in nix that hardcodes `source $stdenv/setup` (/2021/08/05).

The counter-example is also the author's: for the Bazel sandbox failure the tool's own error (`"mount": Permission denied`) was useless and **`dmesg` had the real answer** (AppArmor). Look at the layer below the one complaining.

## 3. Publish the negative result

/2021/08/10 is a hypothesis (`max-jobs 0` serialises downloads), a designed experiment (synthetic 1GiB derivations, pushed to a cache, timed both ways), and a clean **"I can't seem to get a noticeable impact with my experiment"** -- then names the knob that probably is responsible and says the next step is auditing the source. The author did not quietly drop it or dress the guess up as a finding. The author also leaves explicitly-labelled open questions in posts (three of them in /2025/08/27) rather than papering over them.

## 4. Prove the claim with something machine-checkable

- **Guix by Nix** (/2026/07/29): "every executable byte comes from Guix" is easy to say and a VM where `ls` secretly came from nixpkgs boots identically. So the flake ships an audit derivation that classifies every path in the closure, unpacks the initrd because Nix's reference scanner cannot see inside archives, and **fails the build** on any unclassified path or non-Guix ELF. Output is a `status.json` of zeroed rejection counters.
- **stage0 in Bazel** (/2026/08/01): an aspect over every action in the graph asserting it only executes programs this repo built. The report is two lines and honestly lists the two escapes (the hex0 seed, and the genrule shell that is an absolute system path).
- **the runfiles fix** (/2024/03/03): "trust but verify" -- the author graphed `gh run list` output to confirm the CI fix actually landed rather than declaring victory.

## 5. Render the artifact and read it back

Nearly every post ends in `objdump -dr`, `readelf -r`, `patchelf --print-needed`, `nix derivation show`, `sqlite3`, `docker history`, or `strace -c`. The COMDAT post (/2026/02/03) is the sharpest case: the link SUCCEEDS both ways and only the disassembly reveals that link order chose the code model. **A thing that builds is not a thing that is correct.**

## 6. Small bespoke tool over a big general one

/2026/01/01 is the thesis: a general tool charges a 90% abstraction tax for the 10% used. Instances: `elfstamp`, about 200 lines of C, constant memory, replacing `objcopy --add-section` whose peak RSS is about 2x the file (/2026/08/25); a tiny opinionated linker instead of navigating lld's 13 ISAs; `nix-build` in 100 lines of Go to show what is actually essential. The author's conclusion: "don't be afraid to write a small tool to solve a specific problem."

The author is also open that an LLM was used for several of these, and says so in the post each time.

## 7. Teach by showing the end state first

/2024/07/05: every Nix talk starts with Eelco's 2003 thesis and eyes roll. Instead take one `what-is-my-ip` shell script through derivation -> dependency graph -> devshell -> `nix copy` to another host -> OCI image -> NixOS VM, **and point out the store hash is identical at every step**.

## 8. Willingness to be wrong in public

/2026/08/17 contains a flat "this is the part I got wrong" -- the author pattern-matched an interval problem to SAT, and it was polynomial-time activity selection. /2026/06/08 credits tomberek with seeing the larger generalisation of the author's own tool. /2025/05/20 has an update section correcting the depset advice after feedback. No defensiveness, no rewriting history.

## Related cairns

- [[fzakaria-blog-index]]
- [[fzakaria-guix-nix-interop]]
