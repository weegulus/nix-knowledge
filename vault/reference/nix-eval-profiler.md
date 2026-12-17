---
source: cairns/nix-eval-profiler.md
tags: [nix, performance, profiling, flamegraph, eval, measurement, gc, tuning]
type: reference
status: migrated
verified: 2026-09-02
---

# nix-eval-profiler

> nix 2.34.8 ships a built-in sampling eval profiler (`--eval-profiler flamegraph`) that emits flamegraph.pl-ready folded stacks. How to run it, how to read the output (self vs inclusive, and the derivationStrict names that tell you which package), and the tuning knobs measured: GC_INITIAL_HEAP_SIZE=4G is worth ~3% for free, the attrset-update threshold default is already optimal, no parallel eval to turn on. Measure CPU time, not wall.

Measured 2026-09-02 on nix 2.34.8 against a large NixOS configuration: `nix config show` for the settings, the shipped manual (`share/doc/nix/manual/advanced-topics/eval-profiler.html`), about 1900 samples collected over a 20s eval, rendered with `pkgs.flamegraph`. The GC and attrset-update sweeps were timed n=3 interleaved. Re-measured 2026-11-24 on nix 2.35.6 and 2026-12-09 (sections below). Every wall-clock figure here is softer than it reads, see the CPU-time section.

## The tool, and why the blog-era advice is stale

**nix 2.34.8 has a sampling eval profiler built in.** Confirmed off `nix config show`:

```
eval-profile-file = nix.profile
eval-profiler = disabled
eval-profiler-frequency = 99
```

The manual says it samples the nix function call stack at `eval-profiler-frequency` Hz and writes **folded format, one line per stack**, directly consumable by `flamegraph.pl`.

The fzakaria.com posts predate this and describe `trace-function-calls` piped through the nix source's `contrib/stack-collapse.py`. That still exists and is still what `nix config show` documents under `trace-function-calls`, but it traces EVERY call instead of sampling. Prefer the profiler.

**Measured overhead: about 5% on a 20s eval** (20.97s profiled vs 19.8-19.9s unprofiled). Negligible.

To run it, evaluate the system's `config.system.build.toplevel.drvPath` with `nix eval --raw ... --option eval-profiler flamegraph`. `eval-profile-file` defaults to `nix.profile` **in the cwd**, so it lands in the repo unless moved; move it out afterwards.

Render it with `pkgs.flamegraph` (provides `flamegraph.pl`). A package-name lookup can offer `perl5Packages.DevelNYTProf.out` before `flamegraph.out`, so a non-interactive pick would choose the wrong one -- build the attr directly (`pkgs.flamegraph`).

## How to read the output

A flamegraph x-axis is **not time**. It is alphabetical grouping. Width = number of samples with that frame anywhere on the stack. Stacked boxes = caller above callee.

The trap: a wide box only means the frame was ON the stack, not that it was doing work. In a NixOS eval `lib/modules.nix` is 99.9% wide and that fact is worthless -- everything happens under the module fixpoint.

- **self time** (frame is the TOP of the stack) answers *what is slow*
- **inclusive width** (frame anywhere on the stack) answers *who asked for it*

Read self first. Inclusive is for attribution only.

## The analysis that actually names the culprit

The folded lines carry frames like `«nix-internal»/derivation-internal.nix:37:12:primop derivationStrict:hello-2.12.1`. **That suffix is the derivation name.** Parsing `derivationStrict:` out of every stack turns an unreadable 10MB folded file into a ranked list of which packages cost what, which is the thing you actually want and which no flamegraph viewer shows you directly.

The shape of a NixOS system eval is **death by a thousand derivations**, not one hot spot: on the measured configuration the fattest single derivation was only a couple of percent of samples, and about 40% of self time was `make-derivation.nix` spread across everything. A package with a large dependency closure (for example one that builds an FHS rootfs) can show a large inclusive share because it pulls that closure in.

GC was a small share of runtime on the measured configuration (about 2%). Get the counters from `NIX_SHOW_STATS=1` plus `NIX_SHOW_STATS_PATH=<file>` for JSON. If someone tells you nix eval is GC-bound, measure it.

Evaluating `config.system.path.drvPath` alone separates the package side from the module system / systemd / etc / activation side; on the measured configuration packages were roughly 40% and the rest about 60%.

## Measurement discipline

**Intra-batch variance was tiny (+/-0.03s). Cross-batch drift was over a second within one session** (the control ran about 19.8s early and about 21s late, same command, same repo).

That means a before/after measured minutes apart is worthless at this scale. Measuring the variant and the control in separate batches can fake a multi-second win; interleaving control and variants in ONE batch, alternating, gave the real number. Always interleave, always report the spread, never hand over a single number.

Also: **running anything else concurrently poisons the run.** Parallel jobs produce pure contention that looks like real regressions (a few seconds on a 20s eval) until re-run clean.

### Measure CPU time, not wall

Interleaving and a quiet machine are necessary but not sufficient: a machine that runs services and a desktop never has "nothing else running". Across repeated runs of the same unchanged config, **user and sys time stayed nearly constant while wall time swung by several seconds** depending on load. The extra wall time is blocking.

Where the blocking lives: `time -v` showed essentially **zero major page faults** (the eval touches disk almost never) against **hundreds of thousands of voluntary context switches**. That is `nix-daemon` round-trips, one per derivation instantiation. Those return instantly on an idle machine and queue behind everything else on a busy one. It is the load-sensitive term, and it is invisible if you only look at wall.

**So: report `user + sys`. Quote wall only alongside the machine's state.** (But see 2026-11-24 below: CPU time was not load-invariant on every day.)

### Isolating a slowdown

When an unexplained slowdown appears, test each suspect with an interleaved toggle and keep the evidence:

1. **A system setting.** Toggle it at runtime and re-run interleaved. Voluntary context switches identical to within 0.5% across the toggle is the tell that it is not the variable: if the setting mattered, the count of blocking wakes would not be bit-stable.
2. **The configuration.** Copy the repo twice, revert one line in one copy (`diff -r` confirming exactly one line differs, and the two drvPaths differing so the A/B is real), then interleave.
3. **Machine load.** What is left when the first two are flat.

Two misreads to avoid: `/proc/pressure/io` showing a high `full avg10` looks like the eval is disk-bound, but with near-zero major page faults that pressure comes from other processes. And `/proc/pressure/cpu` at 0.00 does NOT mean a process is not CPU-bound -- one thread on a many-core machine never creates CPU pressure.

## What turned out NOT to matter

All measured, so they can stop being suspects:

- `documentation.enable = false` and `documentation.nixos.enable = false` -> about 0.3-0.5s on a 20s eval, near noise. `options.json` + `lazy-options.json` were 1.6% of samples combined.
- `documentation.man.cache.enable = false` -> no measurable change.
- Disabling an individual program module (`programs.<name>.enable = false`, which needs `lib.mkForce` if another module sets it) -> no win.
- GC. About 2% of runtime, 7 cycles, but small GC time is not the same as GC being free -- the heap growth around it is the cost. `GC_INITIAL_HEAP_SIZE=4G` bought slightly more than the measured `gc.time`. See the tuning section below.
- The configuration's own module code: under 1% self, about 2% inclusive. The configuration itself is nearly free; the cost is entirely nixpkgs instantiating the packages it asks for.

## The IFD check, and the grep that nearly hid it

`--option trace-import-from-derivation true` found **exactly one IFD** in the whole toplevel eval:

```
warning: built
  '/nix/store/538qsxbwzz0dfgny0hki5msg6h90y93z-source.drv^out'
  during evaluation due to an import from derivation
```

The cause was a `builtins.readFile "${pkgs.<tool>.src}/some-file"`. It costs ~nothing while the src is realised, but eval takes a global lock, so on a cold store that one line blocks the ENTIRE eval on a network fetch. Latency landmine, not a steady-state cost. See [[fzakaria-nix-eval-traps]].

**The message says "an import from derivation" with SPACES.** A grep for `import-from-derivation` with hyphens finds nothing and invites the false conclusion "you have no IFDs". The setting name is hyphenated; the warning text is not. See [[empty-grep-is-not-absence]].

## The tuning knobs, all measured 2026-09-02

Every result below is n=3 or n=4, interleaved inside ONE batch, nothing else running.

### `GC_INITIAL_HEAP_SIZE` is the only free win, and it is worth ~3%

Boehm starts with a small heap, grows it, and collects on the way. Hand it the whole thing up front and the GC work disappears. On a 17.4s eval, 2G gave about 2%, 4G gave about 3% and 8G or 12G gave essentially no more than 4G: **the knee is 4G.** Past it, max RSS pins at about 3 GB, which means boehm never wanted more than that, so a bigger number buys nothing. `NIX_SHOW_STATS` had reported `gc.time` of about 2.5% and the win was slightly larger than that, so this is not "less GC", it is *no* GC.

It is an env var, so the drv is untouched by construction. Two things worth checking before calling it free:

- **A wrapper that spawns `nix` (for example `nh`) may or may not forward its environment.** A shimmed `nix` on PATH that logged argv plus the var showed the variable set in the `nix build --file ...` invocation the wrapper spawned. Do not assume a wrapper passes env through -- shim it, it takes a minute.
- **It costs nothing on small evals.** `nix eval --expr '1+1'` is 0.02s / 30 MB unset and 0.02s / 34 MB at 4G. Boehm reserves address space; it does not touch the pages.

Scope it, do not globalise it. A system-wide `environment.variables` entry would hand a 4 GB initial heap to every libgc consumer on the machine, not just nix. Setting it only on the command that runs the eval is enough.

### `eval-attrset-update-layer-rhs-threshold` -- looked promising, is already optimal

`NIX_SHOW_STATS` showed tens of millions of `nrOpUpdateValuesCopied` across a few million `nrOpUpdates`, ~15 values copied per `//`, so this knob looked like the whole ballgame. It is not. Comparing thresholds 0 (optimisation off), 16 (default), 64 and 256: the default was the fastest by wall time, and raising the threshold only lowered max RSS (about 0.35s slower for about 110 MB less at 256).

The shipped doc says it straight: "larger values generally lead to less memory allocations, but may lead to worse evaluation performance." **The default is the time optimum.** Turning it up is a memory lever, not a speed one. Only reach for it if RAM is the constraint.

### No parallel eval to turn on

nix 2.34.8 has no `eval-cores` / eval thread setting at all. `nix config show` prints the complete settings list and there is nothing there, which is the evidence -- see [[empty-grep-is-not-absence]] for why that phrasing matters.

### What a dead `pkgs.extend` costs: nothing

`(pkgs.extend someOverlay).attr` where the overlay ignores `prev` looks like a wasted full nixpkgs fixpoint. It is not, because the fixpoint is lazy and nothing forces it beyond `final.stdenv`. Measured at 17.38 vs 17.47 over n=4 -- noise. Delete it for honesty, not for speed.

## 2026-11-24: extra nixpkgs trees, and two things learned re-measuring

On nix 2.35.6 a toplevel measured much slower than in September despite FEWER function calls. The cause was several extra nixpkgs trees pulled in by flake inputs that did not follow the main nixpkgs.

1. **CPU time is not always load-invariant.** Same config, interleaved, user time swung by about 25% as machine load rose (frequency or SMT contention, ASSUMED). Use the `NIX_SHOW_STATS` counters (`nrFunctionCalls`, `nrThunks`, `gc.heapSize`) for A/Bs: they repeated to the call across runs, and they are the only numbers here that do not care what the machine is doing.
2. **Owning a sample to a nixpkgs tree:** the self-time prefix `/nix/store/<hash>-source` splits by tree, and the frame just before a stack first enters a tree names who called it. Map hashes to pins with `nix eval` over the flake inputs' `.inputs.nixpkgs.outPath`. Trees that are only in the git cache are NOT in `/nix/store`, so `ls` on the hash fails; that is not a sign the hash is wrong.

Passing one shared `pkgs` into `nixosSystem` changes nothing for a single host (identical drv, call counts equal to within 0.01%). With several hosts it cuts the call count, but only when the shared `pkgs` is built once per system: calling a `pkgsFor system` helper inside the per-host constructor imports nixpkgs again per host and shares nothing.

## 2026-12-09: making every flake input follow nixpkgs

Measured n=3 interleaved, `GC_INITIAL_HEAP_SIZE=4G`, eval-cache off, `--read-only`, CPU = user+sys: a tree with extra nixpkgs copies versus the same tree with every input following the main nixpkgs **dropped from a mean of about 14.2s to about 7.9s, -44.5%**. Profile bucketed by the store root of the top frame: the one main nixpkgs accounted for about 93% of samples afterwards.

An eval-time `readFile` of a package's `src` is an IFD; moving the read into a build script (`install -Dm755 ${pkgs.<tool>.src}/some-file`) removes it. A `trace-import-from-derivation` run CANNOT confirm that removal when the store already holds the source: the same trace on the old tree was also silent, so that control cannot flip.

A benchmark trap: evaluating an old commit off-location can die early on an absolute path baked into that commit, which makes the baseline look 2x faster. Check the drv you timed is the drv you meant.

## Related cairns

- [[fzakaria-nix-eval-traps]]
- [[empty-grep-is-not-absence]]
