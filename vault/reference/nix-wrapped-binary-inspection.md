---
source: cairns/nix-wrapped-binary-inspection.md
tags: [nix, nixos, wrapper, makeCWrapper, strings, binary, inspection, verification]
type: reference
status: migrated
verified: 2026-08-26
---

# nix-wrapped-binary-inspection

> `bin/<name>` in a nix output is often a makeCWrapper shim, a real ELF of about 20KB that execs the actual program at `bin/.<name>-wrapped`. Every inspection run against it (strings, nm, ldd, objdump) is a fact about the shim and nothing else.

Measured on 2026-08-26 against a Qt application packaged with `makeCWrapper`: `strings` on `bin/<name>` returned a few hundred strings and zero hits for a needle known to be present; the same search on `bin/.<name>-wrapped` found it.

A nix `bin/<name>` is frequently **not the program**. `makeCWrapper` compiles a small C shim that sets env vars and `exec`s the real binary, which is installed alongside it as **`bin/.<name>-wrapped`**.

This is nastier than a shell wrapper. A shell wrapper is obviously a script the moment you look at it. A C wrapper is a genuine ELF: `file` says ELF, it runs, it has a `.dynstr`, and `strings` produces plausible-looking output. It just has none of the program in it.

In the store path, `bin/<name>` is about 20KB with a few hundred strings, and `bin/.<name>-wrapped` next to it is the real one.

## How it announces itself

The wrapper carries the exact command that generated it, in plain text at the end of the file: a `makeCWrapper` line naming the `bin/.<name>-wrapped` store path as its target, followed by flags such as `--inherit-argv0` and `--prefix 'QT_PLUGIN_PATH'`.

So `tail` on the file names its own target. Two other tells: the size is tiny and uniform regardless of what it wraps, and the only libs in its dynamic section are libc.

Finding the real one, without guessing at the name:

```
find <storepath> -type f -size +1M
```

## Why a known-present needle matters

**The size is not what catches it.** 20KB is not obviously wrong for a small utility, and there is no reason to check the size of a binary you are about to search.

What catches it is running a needle known to be present. Searching a binary for a feature string and getting zero hits is believable, since the program might genuinely not implement the feature. Searching the same file for a string the program demonstrably contains (a config file name it reads, say) and **also** getting zero is not believable, and that is the signal. `strings -a bin/<name>` piped to `grep -c` for the needle gives 0, so the search is broken. The same `strings -a` and `grep -c` on `bin/.<name>-wrapped` gives 1, so the search works.

Without the needle, "the program has no such feature" gets reported as a finding and the whole investigation turns down a road that does not exist. See [[empty-grep-is-not-absence]]: this is that rule paying off, and the needle is the reason.

## How to apply

- **Never inspect `bin/<name>` in a store path without checking it is the program.** `tail` it, or `find -size +1M`, or go straight to `bin/.<name>-wrapped` and confirm it exists.
- Any empty result from a store binary is suspect until a known-present needle proves the search worked.
- This applies to every tool that reads the file, not just `strings`: `nm`, `ldd`, `objdump`, and any version or capability probe that greps a binary.

## Related cairns

- [[empty-grep-is-not-absence]]
