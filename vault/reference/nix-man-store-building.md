---
source: cairns/nix-man-store-building.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-building

> nix 2.35.6+jobserver (live) manual, store/building.md: Building -- As discussed in the main page on derivations: A derivation is a specification for running an executable on precisely defined input to produce one or more [st...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/building.md`
url: https://nix.dev/manual/nix/latest/store/building.html

# Building

As discussed in the [main page on derivations](./derivation/index.md):

> A derivation is a specification for running an executable on precisely defined input to produce one or more [store objects][store object].

This page describes *building* a derivation, which is to say following the instructions in the derivation to actually run the executable.
Some elements of derivations are self-explanatory.
For example, the arguments specified in the derivation really are the arguments passed to the executable.
In other cases, however, there is additional common steps performed by Nix for all derivations --- mostly for setting up the build environment and collecting the built outputs.

The chief design consideration for the building process is *determinism*.
Conventional operating systems are typically not designed with determinism in mind.
But determinism is needed to make Nix's build caching a transparent abstraction.

> **Explanation**
>
> For example, no one wants to slightly modify a derivation, and then find that it no longer builds for an unrelated reason, because the original derivation *also* doesn't build anymore, but the cache hit on the original derivation was hiding this.
> We want builds that succeed once to continue succeeding, to encourage fearless modification of old build recipes.
> Determinism is what enables things that once worked to keep working.

The life cycle of a build can be broken down into 3 parts:

1. Spawn the builder process with the proper environment, including the correct process arguments, environment variables, and file system state.

2. Wait for the builder process to exit and collect its exit status.
   Exit code 0 means success; anything else is a build failure.
   (Strictly speaking, Nix detects process exit by waiting for the standard output and error streams to close.
   If a builder explicitly closes these streams without exiting, Nix will kill it, and deem the build a failure.
   Processes should therefore exit *without* explicitly closing those standard streams, and let the exiting of the process close them implicitly.)

   Nix also logs the standard output and error of the process, but this is just for human convenience and does not influence the behavior of the system.
   (Builder processes have no idea what the consumer of their standard output and error does with the pseudo-terminal master, only that they are indeed consumed so buffers do not fill up etc. and writes to each output standard stream will continue to succeed.
   In practice, Nix will store the log in `/nix/var/log/nix`)

3. Processing the outputs after the builder has exited.

   The builder process on exit should have left behind files for each output the derivation is supposed to produce.
   The files must be processed to turn them into bona fide store objects.
   If the processing succeeds, those store objects are associated with the derivation as (the results of) a successful build.

Step (3) is done by Nix externally to the build itself, which is just steps (1) and (2).
In step (3), just inert data is processed, since the builder process has exited or been killed by then.
Step (1) however is best described not from Nix's perspective, but from the build process's perspective.

> **Explanation**
>
> Ultimately, what matters for determinism is what the build process can observe: what resources (files, networking, etc.) it can see, what syscalls succeed or fail, etc.
> Nix can achieve this through many different sandboxing strategies (namespaces, VMs, chroots, ...), but the process shouldn't be able to tell them apart.
> We therefore specify building from the process's perspective, not Nix's perspective, to focus on *what*, not *how*.

## Related cairns

- [[nix-reference]]
