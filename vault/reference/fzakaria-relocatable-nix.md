---
source: cairns/fzakaria-relocatable-nix.md
tags: [nix, relocatable, ORIGIN, RUNPATH, PT_INTERP, binfmt_misc, ebpf, nix-ld, envfs, fzakaria]
type: reference
status: migrated
verified: 2026-09-01
---

# fzakaria-relocatable-nix

> Why you cannot move /nix/store: the prefix is in the hash, so a different store prefix invalidates the graph down to gcc. $ORIGIN fixes RUNPATH but the kernel honours it in neither PT_INTERP nor shebangs, which led to an eBPF binfmt_misc proposal. Plus nix-ld, envfs, wrap-buddy and the libGL admission.

**Provenance: distilled from posts on fzakaria.com (2020-11 through 2026-07-20) read 2026-09-01. Claims are the post author's, not verified against a running system or upstream source. A lead, not a finding -- re-verify before acting. The kernel work was in flight as of 2026-07-20, headed for -next, NOT shipped; do not assume it is available. URLs in [[fzakaria-blog-index]].**

## The problem

Ref: /2026/06/21/nix-needs-relocatable-binaries

`nix build --store /tmp/x nixpkgs#hello` keeps the same hash, because it uses chroot + mount namespaces. But ask for a genuinely different **prefix** without namespacing and the hash changes:

```
/nix/store/zi2bj2hlavv8q743li2s9diqbcpmrf9b-hello-2.12.3   # normal
/tmp/fzakaria/store/qv3fhi1j9gh27fyds5n5b16yia8i6zn5-...   # different hash
```

The store prefix is part of the derivation and therefore part of every hash in the closure. So you cannot substitute anything, and you wait for GCC to compile in order to print Hello World. This blocks "rootless Nix" and blocks embedding Nix inside Bazel/Buck2, which already do their own namespacing and hit nested-userns restrictions.

## The fix and the wall

`RUNPATH` can use **`$ORIGIN`** (loader-supported, means "directory containing the executable"), so `$ORIGIN/../../<hash>-glibc/lib` would make the store movable with no hash change. The author landed nixpkgs PR#534339 improving RUNPATH generation to use it -- **no kernel support needed**.

The wall: before the loader reads RUNPATH, the KERNEL loads the loader, named in `PT_INTERP`, and the kernel does not honour `$ORIGIN` there. Same for `#!` shebangs.

## What happened at LKML

Ref: /2026/07/20/linux-kernel-will-support-origin-sort-of

The author proposed `$ORIGIN` support in the VFS, expecting hostility, and instead Christian Brauner engaged in good faith, asked for the rationale (John Ericson explained why a non-fixed interpreter matters to Nix, Buck and Bazel), and then, while on vacation, drafted a better solution: eBPF `struct_ops` in `binfmt_misc`, i.e. programmable interpreter selection. A ~15-line BPF program can match on ELF magic and set the interpreter from the binary's own path.

That is strictly more than was asked for: any file property can now pick an interpreter, including replacing the QEMU binfmt registration.

Also fixed there: classic `binfmt_misc` hand-off is **non-transparent** -- the registered interpreter becomes the process, so `argv[0]`, `/proc/<pid>/cmdline` and `/proc/self/exe` all name the interpreter, which breaks programs that locate themselves. The new **`L` (loader substitution) mode** executes the matched binary natively and merely overrides its `PT_INTERP`, so a stock `ld.so` works unchanged. The author's plan is a NixOS module gating on a new `PT_INTERP_NIX` segment so it is opt-in and backwards compatible.

## The pragmatic stopgaps

- **nix-ld** (Mic92): a fake interpreter at the well-known `/lib64/ld-linux-x86-64.so.2` that reads `NIX_LD_LIBRARY_PATH` and hands off to a real store loader. The idea originated in /2020/11/17, the tool is by Mic92.
- **envfs** (Mic92): a FUSE filesystem at `/bin` and `/usr/bin` that pretends every binary on your current `PATH` lives there. Note the consequence: **its contents change when you enter a nix shell.**
- The author's advice in /2025/02/26 is explicitly to stop being a purist and just enable both: "Nix is great but not at the cost of your sanity."
- **wrap-buddy** (Mic92) for pathological prebuilts where autoPatchelfHook breaks (/2026/06/22): copy the first ~416 bytes to a sidecar file, flip `PT_INTERP` to `PT_NULL` so the kernel treats it as static, and overwrite the entry point with a stub that finds a custom loader, restores the original bytes over itself in memory, synthesises a dynamic section with the right `DT_RUNPATH`, rewrites the auxv (`AT_BASE`, `AT_PHDR`, `AT_ENTRY`) to look kernel-loaded, and jumps into the real interpreter.

## The honest admission

Ref: /2026/03/07/nix-is-a-lie-and-that-s-ok

`/run/opengl-driver/lib` is a deliberately reintroduced FHS-style convention path. It has to be: `libGL.so` must match the host kernel module and GPU, no derivation can predict that, and bundling it per-derivation would rebuild the world and void the cache. Nix on non-NixOS distros has had the resulting `libGL.so.1` failure open since 2015 (issue#9415); workarounds are nixGL, hand-hacking `LD_LIBRARY_PATH`, or symlinking your own `/run/opengl-driver`.

## Related cairns

- [[fzakaria-blog-index]]
- [[fzakaria-elf-linking-cost]]
- [[fzakaria-nix-binary-cache]]
- [[fzakaria-guix-nix-interop]]
