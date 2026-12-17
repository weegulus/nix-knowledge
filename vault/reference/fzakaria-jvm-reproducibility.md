---
source: cairns/fzakaria-jvm-reproducibility.md
tags: [java, jvm, maven, nix, reproducible-builds, jar, classloader, fzakaria]
type: reference
status: migrated
verified: 2026-09-01
---

# fzakaria-jvm-reproducibility

> Getting the JVM to behave under Nix: JARs are ZIPs so they are not bit-reproducible, the JVM hardcodes /usr/lib64 into java.library.path when unset, JAVA_TOOL_OPTIONS is the right lever (LD_LIBRARY_PATH is not), and packaging Maven means a fixed-output double invocation.

**Provenance: distilled from posts on fzakaria.com (2020-07 through 2025-09) read 2026-09-01. Claims are the AUTHOR'S, not verified against a running system or upstream source. A lead, not a finding -- re-verify before acting. URLs in [[fzakaria-blog-index]].** The nixpkgs Maven docs the author upstreamed have almost certainly evolved; treat the mechanisms as durable and the snippets as dated.

## Packaging Maven: the fixed-output double invocation

Refs: /2020/07/20/packaging-a-maven-application-with-nix, /2020/09/04/mvn2nix-...

A derivation cannot reach the network and has no `~/.m2`. The idiom that needs no third-party support: a **fixed-output derivation** (which IS allowed network access, precisely because it is content-addressed -- see [[fzakaria-nix-dynamic-derivations]]) runs `mvn package -Dmaven.repo.local=$out/.m2` to hydrate a repository into the store, then the real derivation runs `mvn package --offline -Dmaven.repo.local=${deps}/.m2`.

Two details that make it work: delete the ephemeral files (`.lastUpdated`, `resolver-status`, `_remote.repositories`) or the output hash drifts; and symlink the repo to `$out/lib` and set `maven-jar-plugin` to `addClasspath` with `classpathLayoutType=repository`, so the JAR's manifest resolves against the store.

Drawback the author names honestly: **all dependencies in one output derivation means no sharing across derivations.** That is what `mvn2nix` was for -- emit a lock file of the full transitive closure and `symlinkJoin` per-artifact derivations. The author's stated reason the wrapper-based tools all struggle: Maven's dependency resolution is complex and rationalising it from the outside is error-prone, so duplicate it through Maven's own APIs instead.

## JARs are not bit-reproducible

Ref: /2021/06/27/java-nix-reproducibility

A JAR is a ZIP, and ZIP records mtimes, so a JAR is non-deterministic by default. Nix's input-addressed model hides this -- the store path is stable regardless -- which is exactly why it goes unnoticed until checked. `nix-build --check --keep-failed` surfaces it; `diffoscope` names the cause.

Fixes: `<project.build.outputTimestamp>` in the POM, or Debian's `strip-nondeterminism` in `postFixup`. Verify with `--option repeat 3 --option enforce-determinism true`.

The consequence beyond a single build, quoting Gradle's docs: **the same artifact version published to two repositories can have different checksums**, because it was built twice. So a Maven coordinate cannot be assumed to identify bytes.

## The impurity that eats a day: java.library.path

Refs: /2020/11/12/debugging-a-jnr-ffi-bug-in-nix, /2021/09/02/the-yak-shave-for-reproducibility

Symptom: `SIGSEGV` in JRuby, deep in `jnr-ffi`, from `UUID.generate`. Root cause: when neither `java.library.path` nor `LD_LIBRARY_PATH` is set, the **JVM hardcodes** a `DEFAULT_LIBPATH` of `/usr/lib64:/lib64:/lib:/usr/lib`, so it loaded the SYSTEM libc while the process was linked against a store glibc. Confirmed with `LD_DEBUG=libs`.

**The fix is `JAVA_TOOL_OPTIONS=-Djava.library.path=...`, NOT `LD_LIBRARY_PATH`**, because `LD_LIBRARY_PATH` poisons every binary run in that shell. (Better still, `makeWrapper` on java itself.) The author upstreamed a fix to the nixpkgs OpenJDK.

Two follow-on costs worth knowing before reaching for `JAVA_TOOL_OPTIONS`: JNR **also** hardcodes `/usr/local/lib`, `/usr/lib`, `/lib` separately; and the JDK prints "Picked up JAVA_TOOL_OPTIONS" **to stderr, non-configurably**, which breaks tools (IntelliJ) that treat any stderr output as failure. And developers who switch git branches get a `JAVA_TOOL_OPTIONS` pointing at one glibc while their IDE's SDK points at another, producing `UnsatisfiedLinkError: undefined symbol: _dl_catch_error_ptr`.

**Method lesson:** the debugging path was smallest-reproducible-case first (`jruby -e "require 'macaddr'; puts Mac.addr"`), then `LD_DEBUG`, then reading the JDK source. Not guessing.

## Two JVM facts worth carrying

- **CLASS_PATH is used at compile time AND runtime, and they need not agree** (/2020/11/10/isolation-using-java-s-classloader). One can compile against one implementation and run against another; that is the whole basis of the diamond dependency problem. A `URLClassLoader` per version gives real isolation and lets two versions coexist -- but only through a shared interface, because the cast must resolve at compile time.
- **A test asserting clean JVM shutdown will pass falsely under Bazel** (/2025/09/02). The JVM spec says the process exits when all non-daemon threads end **or** when something calls `System.exit`. Bazel's JUnit runner calls `System.exit` -- deliberately, because tests kept hanging on leaked threads -- so a leaked non-daemon thread is invisible to `java_test`. Use an `sh_test` around a `java_binary` and assert it exits within a timeout.

## Related cairns

- [[fzakaria-blog-index]]
- [[fzakaria-elf-linking-cost]]
- [[fzakaria-nix-store-internals]]
