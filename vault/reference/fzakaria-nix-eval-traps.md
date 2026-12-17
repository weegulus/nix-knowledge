---
source: cairns/fzakaria-nix-eval-traps.md
tags: [nix, evaluation, ifd, laziness, rebuilds, fromJSON, fzakaria]
type: reference
status: migrated
verified: 2026-09-01
---

# fzakaria-nix-eval-traps

> Nix evaluation traps that silently cause mass rebuilds or slow evals: directory string-interpolation, IFD head-of-line blocking, eager fromJSON, trivial builders that refuse substitution, and the outPath coercion rule, plus the laziness facts that make good tricks possible.

**Provenance: distilled from posts on fzakaria.com read 2026-09-01. Claims are the post author's, not verified against a running system or upstream source. A lead, not a finding -- re-verify before acting. Every claim below is testable locally in one command and should be before it is relied on. URLs in [[fzakaria-blog-index]].**

## The rebuild amplifier: interpolating a directory

Ref: /2025/02/02/nix-string-interpolation-of-directories-gone-awry

These two are NOT equivalent:

```nix
a = ./directory + "/text";     # copies just the file  -> /nix/store/<h>-text
b = "${./directory}/text";     # copies the WHOLE DIR  -> /nix/store/<h>-directory/text
```

Form `b` sucks the entire directory into the store, so the store path changes when **any sibling file changes**, even though the file you read is untouched. Someone on Matrix had a derivation rebuilding constantly and this was why. The footgun cannot be removed because `src = ./directory` depends on the same whole-directory copy.

**Checkpoint: about to write `"${./some/dir}/file"` in a derivation -> use `./some/dir + "/file"`.**

## IFD does not just cost a build, it serialises your whole eval

Ref: /2020/10/20/nix-parallelism-import-from-derivation

`builtins.readFile someDrv` forces that derivation to BUILD during `nix-instantiate`. Evaluation is serial and single-locked; parallelism in Nix only exists during realisation. So an IFD is head-of-line blocking for everything downstream, not merely a local cost. This is why nixpkgs bans IFD and why the whole `lang2nix` tool genre exists. The escape is dynamic derivations, see [[fzakaria-nix-dynamic-derivations]].

Related eval-serialisation fact (/2022/01/05/computing-all-output-paths...): evaluation takes a global lock, so you cannot parallelise `nix eval` across attributes. Also: enumerating all of nixpkgs from inside the Nix language is a losing fight (broken/unfree/non-derivation attrs); `nix search --json` is the sanctioned route.

## fromJSON is eager: one lookup costs the whole file

Ref: /2026/08/19/three-ways-to-smuggle-sqlite-into-nix

There is no lazy or streaming JSON in Nix. Touch the result of `builtins.fromJSON` and you have parsed all of it and allocated every value on the Nix heap. Asking for one key out of a 5.3MB index costs the same as asking for all 305k of them (~0.29s flat).

The counter-intuitive result from that post: replacing the JSON with an equivalent **giant .nix file was SLOWER** -- roughly 2x the time and 1.7x the memory -- because Nix has to run it through the Bison grammar, build an AST for every entry, and intern every attribute name. Laziness never gets a chance; the parse is eager too. A format WITH a serialisation boundary beat the one without.

Escape hatches the author benchmarked, all gated behind `allow-unsafe-native-code-during-evaluation` except the last: `builtins.exec` (cheap to start, ~3.8ms/query, wins past ~80 queries), `builtins.importNative` (flat and nearly free, keeps SQLite handles warm across the eval), `builtins.wasm` (Determinate Systems, March 2026, sandboxed and deterministic -- but ~2.5s of Cranelift JIT before the first query). The author shipped none of them and kept JSON.

## Trivial builders quietly refuse to substitute

Refs: /2021/06/22/setting-up-a-nix-google-cloud-storage-gcs-binary-cache (addendum), /2025/07/02/nix-s3-multi-user-woes

The author burned an afternoon on a binary cache that "wasn't working" and the cache was fine: most trivial builders set `runLocal`, i.e. `preferLocalBuild = true` **and `allowSubstitutes = false`**, on the theory that the round trip costs more than rebuilding. So `pkgs.writeText` will NEVER come from your cache. To test a cache, use `writeTextFile { allowSubstitutes = true; preferLocalBuild = false; }`.

**Apply: never smoke-test a substituter with a trivial builder.** You will conclude the cache is broken when it is not.

## Laziness facts worth having

Ref: /2026/08/05/super-mario-derivations

- Only attributes you access are evaluated -- `{ hello = "hi"; broken = throw "never forced"; }.hello` is fine.
- nixpkgs attrsets are bottomless: `pkgs.pkgs.pkgs.hello` and `pkgs.python3Packages.pkgs.hello` resolve to the same store path.
- An attribute path is therefore not a NAME, it is a **program** -- a walk through a lazily generated tree. The author proved the point by making the attr path a sequence of NES controller inputs where each press is a derivation consuming the previous savestate.
- Limits when you abuse it: `max-call-depth` (default 10,000, ~4 nested calls per step) then the kernel's `MAX_ARG_STRLEN` of 131,072 bytes for a single argv element.

## Small one: the outPath coercion rule

Ref: /2020/09/02/nix-coercion-trick

Nix is strongly typed and will not coerce a set to a string -- **unless the set has an `outPath` attribute**, in which case it coerces to that. That single rule is why `"${sources.nixpkgs}"` and `"${pkgs.hello}"` work at all. `{ outPath = "Hello World"; }` interpolates to `Hello World`.

## Related cairns

- [[fzakaria-blog-index]]
- [[fzakaria-nix-store-internals]]
- [[fzakaria-nix-dynamic-derivations]]
- [[fzakaria-flakes-critique]]
- [[nixpkgs-multiverse]]
