---
source: cairns/fzakaria-elf-linking-cost.md
tags: [elf, runpath, dt_needed, relocations, dynamic-linker, shrinkwrap, performance, fzakaria]
type: reference
status: migrated
verified: 2026-09-01
---

# fzakaria-elf-linking-cost

> The measured cost of dynamic linking in a store-based system: RUNPATH search is a stat storm and symbol relocation is O(R + nr log s) with a strcmp per probe, plus four escalating fixes (shrinkwrap, absolute soname, memoized relocations, a JarIndex analogue).

**Provenance: distilled from posts on fzakaria.com (2022-03 through 2024-11) read 2026-09-01. Claims are the AUTHOR'S, not verified against a running system or upstream source. A lead, not a finding -- re-verify before acting. URLs in [[fzakaria-blog-index]].** Numbers are the author's benchmarks on the author's hardware; the mechanisms and the syscall-counting method are the transferable part. This is the author's PhD research area.

## Problem 1: RUNPATH is a stat storm

Ref: /2022/03/14/shrinkwrap-taming-dynamic-shared-objects (SuperComputing 2022 paper, "Mapping Out the HPC Dependency Chaos")

Store-based systems eschew the FHS and pin everything by absolute path, but they still express it via `RUNPATH`, which the linker SEARCHES. The example is an emacs binary with **36 RUNPATH directories** needing **103 libraries** resolved. Worst case that is about 3,600 `openat`/`stat` calls **every single process start**, on every machine, forever. Worse over NFS.

**shrinkwrap** freezes the resolution: rewrite `DT_NEEDED` to absolute store paths and lift the transitive list to the top-level binary. Measured with `strace -e openat,stat -c`: 1823 calls -> 104, and 0.034s -> 0.00095s. A 36x reduction.

Two constraints worth remembering: it relies on the loader deduplicating by basename/soname, which **glibc does and musl does not**; and the author raises a genuine LGPL question, since dynamic linking to an immutable content-addressed path blurs the static/dynamic distinction the licence turns on.

The deeper fix (/2022/09/12/making-runpath-redundant-for-nix): if a library's **soname** is set to its own absolute store path, GCC propagates that soname straight into the consumer's `DT_NEEDED`, so there is nothing to search and RUNPATH becomes unnecessary. Shipped as `nix-harden-needed`, a stdenv setup-hook calling patchelf; the deeper fix would be in `ld-wrapper`.

## Problem 2: relocations do not scale

Refs: /2024/05/03, /2024/07/21, /2024/07/24

Cost of symbol relocation is **O(R + nr log s)** -- R relative relocations, n shared libraries, r named relocations, s symbols -- and every probe is a `strcmp`, which is O(m) in symbol length. C++ name mangling makes prefixes common, so most of the string is usually compared. At 1M symbols the author measured **4.5 seconds** of relocation, over 60% of cycles in `find_sym`.

Prior art does not help: `prelink` is dead because of ASLR, and `DT_GNU_HASH`'s bloom filter only reduces the constant.

**The author's fix:** store-based systems have a FIXED, IMMUTABLE library set, so resolve every relocation once and cache the answer in a `.reloc.cache` section (`objcopy --add-section`). 4.5s -> about 600ms, 7.5x. Then the lookup itself was optimised: strcmp on DSO name (O(nm)) -> **index into the DSO list** -> a VLA table for O(1). The index is legitimate precisely because **loader load order must be deterministic or symbol interposition would vary between runs.** 18-22x on synthetic, 8x on LLNL's pynamic benchmark (26.1s -> 3.7s).

This explicitly inverts Drepper's advice: instead of shortening symbol names and exporting fewer symbols, let applications scale past a million relocations.

## The concept worth keeping: "management time"

Ref: /2024/07/24/management-time (term coined by the author's advisor, Prof. Andrew Quinn)

Once linking decisions are FROZEN into a file, they can be inspected and edited **between** compile time and runtime. Convert the binary blob to JSON or SQLite and:

- audit whether a CVE'd symbol is actually bound, as a query
- **validate an upgrade without running anything**: does the replacement library export every symbol the closure actually uses? That is a `LEFT JOIN ... WHERE es.symbol_name IS NULL`
- rewrite the bindings to change interposition order -- Solaris-style direct binding, done at management time
- targeted `LD_PRELOAD`-equivalents by injecting a library into the frozen format

## The same disease in the JVM

Ref: /2024/11/08/jvm-boot-optimization-via-javaindex

The author's generalisation: **everything in Linux is an O(n) or O(n^2) search over a colon-separated list** (`PATH`, `LD_LIBRARY_PATH`, `RUNPATH`), and the idiom bled into every language. The JVM linearly searches `CLASS_PATH` for every class load; services at the author's day job launch with 300+ JAR entries and large enterprise codebases exceed a thousand -- paid on every startup and during `javac`.

The JDK already solved this: **JarIndex** (`INDEX.LIST`), from the Java Applet era, gives constant-time lookup. It was deprecated and **removed in JDK22**. The author argues it fits Bazel/Nix/Spack perfectly, since those environments have the constrained JAR set that made it hard to support generally. The closing line is the theme of this whole cairn: we go out of our way to define inputs and model dependencies, then regress to the default search anyway.

## Related cairns

- [[fzakaria-blog-index]]
- [[fzakaria-relocatable-nix]]
- [[fzakaria-jvm-reproducibility]]
