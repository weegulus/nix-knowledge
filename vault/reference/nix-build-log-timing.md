---
source: cairns/nix-build-log-timing.md
tags: [nix, measurement, performance, logs, estimation, compile, build-time, duration, substituted]
type: reference
status: migrated
verified: 2026-09-02
---

# nix-build-log-timing

> How long does this take to compile, without compiling it. /nix/var/log/nix/drvs only holds logs for local builds, so a log's existence proves a path was not substituted, and the mtime delta between a drv and its immediate dependency is the build duration. Includes the check that proves mtime is the end time.

Method checked end to end 2026-09-02 on repeated builds of the same derivation pair, with mtime-is-end-time proven by a few-second gap between a slow derivation and a trivial wrapper over it.

## The trick

`/nix/var/log/nix/drvs/<2-char>/<rest-of-hash>-<name>.drv.bz2`. **Nix writes a log only for a build it actually ran.** A substituted path has no log. So:

- a log EXISTS -> that path was built locally on this machine
- no log -> it came from a cache (or was never realised)

That alone answers "am I compiling this or downloading it" for anything in the past, with zero cost and no rebuild.

## Getting a duration out of it

The logs carry no timestamps inside. The **file mtime** does. For a build whose immediate dependency is a distinct derivation, the delta between the two log mtimes is the build. List the log files for the two derivations with `find` under `/nix/var/log/nix/drvs`, print each file's `stat -c '%y'` mtime next to its name, and `sort` the result.

Note the basename offset: the first 2 hash characters are the DIRECTORY, so the file name starts with the remaining 30 hash characters and a dash, which is why a name has to be cut from character 32 (`cut -c32-`). Getting that wrong silently matches nothing, and an empty result looks like "no logs exist." See [[empty-grep-is-not-absence]].

## Prove mtime is the END time before you trust any of it

This is the step that makes the method defensible rather than a guess. Find a trivial derivation that DEPENDS on a slow one and compare their gap to the slow one's known cost. A wrapper derivation over a slow build has a log mtime a few seconds after the slow one's. If mtime were the build START, that few-second gap would have to contain the whole slow build, which takes minutes. It does not. **mtime is when the last log line was written, i.e. build completion.** The same reasoning kills the other reading: if mtime were the start, a long build "taking" tens of minutes between two derivations would be absurd.

## Agreement between samples is the evidence

Several clean builds of the same pair, taken at different times, agreeing within a few percent is itself evidence the method works -- independent samples should not agree that closely by accident. The absolute durations depend entirely on the hardware; the agreement between samples is the point.

## What it is good for

- pricing a change you cannot test directly (a rebuild, a kernel, anything destructive)
- proving whether a package has been coming from cache or not, historically
- recovering the date something changed: the last date a local build log exists for a package marks when builds there stopped being local and started coming from a cache

## Caveats

- It ASSUMES the dependency ran immediately before with nothing substantial interleaved. The agreement across samples is the evidence, not instrumentation.
- It cannot see builds whose logs have been GC'd.
- Not every sample will make sense: a big package whose log is timestamped only seconds after its dependency's is impossible for a real build, cause UNKNOWN. Check each sample before averaging it in.

## Related cairns

- [[nix-eval-profiler]]
- [[empty-grep-is-not-absence]]
