---
source: cairns/fzakaria-blog-index.md
tags: [fzakaria, blog, index, nix, bazel, elf, linker, jvm, reading, provenance]
type: reference
status: migrated
verified: 2026-09-01
---

# fzakaria-blog-index

> Catalog of 146 posts on fzakaria.com (2020-03 to 2026-08) with a one-line lesson each and the exact URL, by Farid Zakaria (Nix/CppNix contributor, ELF and linker researcher).

**What this is.** The pointer layer for the posts on fzakaria.com: one line per post, in date order, with the exact URL. The author, Farid Zakaria, is described on the blog as a Nix/CppNix contributor and ELF and linker researcher (UCSC PhD, ex-Google, now Meta), and as the author of nixpkgs-multiverse, guix-transfer/GuixPkgs, omniflake, sqlelf, shrinkwrap and mvn2nix. The thematic `fzakaria-*` cairns carry the actual lessons and link back here.

**Provenance warning.** Every line below summarizes what the AUTHOR claims. None of it was verified against a running system, against nixpkgs, or against upstream source. Treat each entry as a lead, not a finding. If a line names a flag, attribute, path or version that is about to be relied on, confirm that it resolves in the current session first.

**How it was built.** On 2026-09-01 `https://fzakaria.com/sitemap.xml` was fetched live (HTTP 200, 268 `<loc>` entries). All 263 non-PDF post URLs were scraped to local HTML, the text was extracted, and all 146 current-era posts were read end to end. Every URL below is machine-derived from the scraped slug and diffed against the sitemap list: 146 of 146 matched, none invented, none missed.

**Scope.** The site also carries 117 posts under `/old_blog/` (2009-2012 WordPress archive). Those were deliberately excluded: the author banners every one of them as kept verbatim and no longer fully agreed with, and they are college-era Objective-C and Android material.

**Corpus shape (measured on 2026-09-01):** 146 posts, about 130k words. By year: 2020 (23), 2021 (10), 2022 (3), 2023 (2), 2024 (26), 2025 (42), 2026 (40). `feed.xml` exists but carries only the latest 10 entries, so re-scraping means walking `sitemap.xml`, not the feed.

## The catalog

### 2020

- Blog moved from WordPress to Jekyll on GitHub Pages. No lesson, context only.
  https://fzakaria.com/2020/03/31/new-blog-new-format
- Parallel topological walk: loop on graph sinks, submit each, mutex.wait until a node completes and removes itself.
  https://fzakaria.com/2020/04/02/parallel-task-execution
- eBPF helper calls are just an integer index; the verifier rewrites insn->imm to a real kernel function pointer in fixup_bpf_calls. Read the LLVM IR to see it.
  https://fzakaria.com/2020/04/12/bpf-helpers-and-you
- The kernel has no "container". Build one by hand: unshare --mount --pid --net, pivot_root, mount -t proc, veth pair onto docker0.
  https://fzakaria.com/2020/05/31/containers-from-first-principles
- redo as a build system worth grokking: tiny, shell primitives, any language, checksums targets not mtimes.
  https://fzakaria.com/2020/06/08/my-love-letter-to-redo
- Roll your own S3 binary cache: generate-binary-cache-key, sign-paths, nix copy --to s3://. Pain points are distributing keys and editing nix.conf.
  https://fzakaria.com/2020/07/15/setting-up-a-nix-s3-binary-cache
- bundlerEnv demystified: bundix turns Gemfile.lock into gemset.nix, each gem becomes a derivation, buildEnv symlinks them, a generated wrapper sets GEM_HOME.
  https://fzakaria.com/2020/07/18/what-is-bundlerenv-doing
- Double-invoke Maven: a fixed-output derivation (network allowed) hydrates .m2, then an offline build consumes it. Coarse -- no dependency sharing across derivations.
  https://fzakaria.com/2020/07/20/packaging-a-maven-application-with-nix
- The prevailing one-liner caches 10x too much. --requisites on a .drv pulls build-time closures; realise first, THEN requisites. 2102 paths -> 221.
  https://fzakaria.com/2020/08/11/caching-your-nix-shell
- An attrset with an outPath attribute coerces to a string. That is the whole mechanism behind "${sources.nixpkgs}".
  https://fzakaria.com/2020/09/02/nix-coercion-trick
- quassel + ACME on NixOS; the trick is an acme group with allowKeysForGroup so the service can read the cert.
  https://fzakaria.com/2020/09/02/quassel-core-on-nixos-with-let-s-encrypt
- mvn2nix emits a lockfile of the full transitive Maven closure; buildMavenRepositoryFromLockFile symlink-joins it. Runnable JAR via maven-jar-plugin classpathLayoutType=repository.
  https://fzakaria.com/2020/09/04/mvn2nix-welcoming-maven-into-nix-s-warm-embrace
- Rebuild anatomy pt1: the tool just nix-builds <nixpkgs/nixos> -A system. configuration.nix is only the NIXOS_CONFIG default. Bonus: -A vm.
  https://fzakaria.com/2020/09/06/nixos-what-s-in-a-rebuild
- Rebuild anatomy pt2: four steps -- build the system attr, copy the closure, nix-env -p /nix/var/nix/profiles/system --set, run switch-to-configuration.
  https://fzakaria.com/2020/09/08/nixos-what-s-in-a-rebuild-continued
- Tailscale on NixOS; the chicken-and-egg: a fresh switch disables ssh before Tailscale is registered. Use cloud security groups, not the NixOS firewall.
  https://fzakaria.com/2020/09/17/tailscale-is-magic-even-more-so-with-nixos
- A VPN is a tun device plus encapsulation. Includes the MTU arithmetic (1500-20-8=1472) and why UDP not TCP (TCP meltdown).
  https://fzakaria.com/2020/09/20/vpns-from-first-principles
- Route ALL traffic through the tunnel: ip_forward + rp_filter=0 + MASQUERADE, then either a source-IP routing table or a network namespace (for apps like Chrome that cannot pick a source IP).
  https://fzakaria.com/2020/09/23/vpns-continued
- inputDerivation is the supported way to get a shell's runtime closure -- always buildable, its runtime deps are the shell's build deps. Pin nixpkgs or hashes differ.
  https://fzakaria.com/2020/09/28/nix-copy-closure-your-nix-shell
- IFD explained: builtins.readFile on a derivation forces a BUILD during nix-instantiate, which is serial. It head-of-line blocks all subsequent parallel realisation.
  https://fzakaria.com/2020/10/20/nix-parallelism-import-from-derivation
- CLASS_PATH is used at compile AND runtime, and they need not match. URLClassLoader gives real isolation for the diamond-dependency problem -- but you must go through an interface.
  https://fzakaria.com/2020/11/10/isolation-using-java-s-classloader
- SIGSEGV chased to the JVM hardcoding DEFAULT_LIBPATH (/usr/lib64:/lib64:...) when java.library.path is unset. Fix with JAVA_TOOL_OPTIONS, NOT LD_LIBRARY_PATH (which poisons every binary in the shell).
  https://fzakaria.com/2020/11/12/debugging-a-jnr-ffi-bug-in-nix
- The nix-ld idea: put a fake interpreter at /lib64/ld-linux-x86-64.so.2 on NixOS and resolve libs on demand via nix-index.
  https://fzakaria.com/2020/11/17/on-demand-linked-libraries-for-nix
- The other half of nix-ld: pick matching /nix/store libs per NEEDED entry. Open problems -- gc roots, diamond glibc, fingerprint caching.
  https://fzakaria.com/2020/12/01/autopatchelf-what-it-can-look-like

### 2021

- Sorbet on JRuby: java_lang.rbi hand-curated because TracePoint never fires for java-native code; the org.foo.Bar call convention reads as method calls not modules.
  https://fzakaria.com/2021/03/13/jruby-and-sorbet
- GCS speaks the S3 API, so nix's native s3:// works with ?endpoint=. Addendum: trivial builders disable substitution, which wasted the author's afternoon.
  https://fzakaria.com/2021/06/22/setting-up-a-nix-google-cloud-storage-gcs-binary-cache
- JAR is ZIP, ZIP records mtimes, so JARs are not bit-reproducible. Fix with project.build.outputTimestamp or strip-nondeterminism. --check finds it.
  https://fzakaria.com/2021/06/27/java-nix-reproducibility
- nix eval for introspection: .home, .outPath, .drvPath, --raw, --json
  https://fzakaria.com/2021/07/31/eval-the-nix
- Closure golf: mkShell 268MiB -> mkShellNoCC 53MiB -> stdenvNoCC override 34MiB. Floor is coreutils (the builder needs mkdir) and glibc locales.
  https://fzakaria.com/2021/08/02/a-minimal-nix-shell
- mkShellMinimal: 1.4KiB. Two Nix warts found -- nix-shell hardcodes `source $stdenv/setup`, and its bash comes from the user's nixpkgs channel, not the derivation. --pure requires the builder to clear PATH itself.
  https://fzakaria.com/2021/08/05/the-search-for-a-minimal-nix-shell-continued-mkshellminimal
- Hypothesis that max-jobs 0 serialises downloads: TESTED and NOT REPRODUCED. http-connections is the real concurrency knob. The negative result was published.
  https://fzakaria.com/2021/08/10/investigating-hydration-times-with-nix
- The binary cache protocol reverse-engineered: <hash>.narinfo, nar/<filehash>.nar.xz, /nix-cache-info (StoreDir matters -- a custom store dir cannot use the public cache). Everything is base32.
  https://fzakaria.com/2021/08/12/a-nix-binary-cache-specification
- Impurity whack-a-mole: JNR hardcodes /usr/local/lib,/usr/lib,/lib. JAVA_TOOL_OPTIONS is emitted to stderr non-configurably, which breaks tools that treat stderr as failure.
  https://fzakaria.com/2021/09/02/the-yak-shave-for-reproducibility
- overlayfs the host /nix/store under the container's, instead of baking a fat docker image. Native performance; deletes become tombstones in upperdir.
  https://fzakaria.com/2021/09/10/using-an-overlay-filesystem-to-improve-nix-ci-builds

### 2022

- Enumerating all of nixpkgs in pure Nix is doomed; use nix search --json. Eval takes a global lock so it cannot be parallelised.
  https://fzakaria.com/2022/01/05/computing-all-output-paths-for-every-attribute-in-nixpkgs
- RUNPATH search is a stat storm -- emacs: 36 RUNPATH dirs x 103 deps = about 3600 syscalls per exec. shrinkwrap freezes absolute paths into DT_NEEDED. 36x fewer calls. glibc only, musl cannot dedup.
  https://fzakaria.com/2022/03/14/shrinkwrap-taming-dynamic-shared-objects
- Deeper fix than shrinkwrap: set a library's soname to its absolute store path and gcc propagates it into the consumer's DT_NEEDED. RUNPATH becomes unnecessary. Shipped as a stdenv setup-hook.
  https://fzakaria.com/2022/09/12/making-runpath-redundant-for-nix

### 2023

- readelf/objdump dump ASCII at you. sqlelf exposes ELF as SQLite virtual tables. "What if everything was a database?"
  https://fzakaria.com/2023/03/19/sqlelf-and-20-years-of-nix
- Two queries that beat the tooling: symbol resolution as a self-join on elf_symbols, and symbol SHADOWING as GROUP BY name HAVING count(*)>=2. Replaces trawling LD_DEBUG output.
  https://fzakaria.com/2023/09/11/quick-insights-using-sqlelf

### 2024

- PEP 503 only needs an index.html of links. GitHub's /releases/expanded_assets/<tag> is that page (the normal release page is JS-rendered and pip cannot read it).
  https://fzakaria.com/2024/01/14/abusing-github-as-a-pypi-server
- Adding a hermetic Python toolchain made CI 50x slower: 2458 symlinks per py_test, doubled by legacy external runfiles. Fix: --nobuild_runfile_links, --nolegacy_external_runfiles.
  https://fzakaria.com/2024/02/27/hermetic-but-at-what-cost
- Trust but verify: `gh run list --json startedAt,updatedAt` + plotnine to prove the runfiles fix actually landed.
  https://fzakaria.com/2024/03/03/visualizing-github-workflow-run-length-time
- Relocation cost is O(R + nr log s) and each probe is a strcmp. Store-based systems can memoize resolved relocations into a .reloc.cache section. 4.5s -> 600ms at 1M symbols.
  https://fzakaria.com/2024/05/03/speeding-up-elf-relocations-for-store-based-systems
- Bazel + language package managers reintroduces the exact diamond-dependency problem Bazel was built to kill. manylinux cannot save you: only one libfoo.so can load, and wheels record no soname version.
  https://fzakaria.com/2024/07/02/reproducibility-in-disguise
- The teaching arc that works: one shell script -> derivation -> dep graph -> devshell -> nix copy to another host -> OCI image -> NixOS VM. Same store hash the whole way.
  https://fzakaria.com/2024/07/05/learn-nix-the-fun-way
- Remote builds with a YubiKey: nix builds run as root, so root's ssh_config needs IdentityAgent pointed at the user's agent socket. Plus builders-use-substitutes.
  https://fzakaria.com/2024/07/10/nix-remote-building-with-yubikey
- agenix ELI5: age recipients (pubkeys) / identities (privkeys); encrypt to your key AND each host's /etc/ssh/ssh_host_ed25519_key.pub; secrets.nix is just a mapping and could be TOML.
  https://fzakaria.com/2024/07/12/nix-secrets-for-dummies
- Keep $SHELL=bash for the tools that assume it, exec into fish from .bashrc when interactive, guard the loop with an env var in a fish `bash` wrapper function.
  https://fzakaria.com/2024/07/17/fish-the-bash-way
- Optimizing the memo lookup: strcmp on DSO name -> index into the DSO list (safe because load order MUST be deterministic or interposition varies) -> VLA table. 18-22x.
  https://fzakaria.com/2024/07/21/scaling-past-1-million-elf-symbol-relocations
- "Management time" -- between compile time and runtime. Frozen relocations become auditable and modifiable: CVE queries in SQL, direct-binding-style rebinding, and upgrade validation as a LEFT JOIN.
  https://fzakaria.com/2024/07/24/management-time
- options.<path>.definitionsWithLocations answers "who set this option". File only, no line number. Flakes made this much worse by decentralising modules.
  https://fzakaria.com/2024/07/28/nixos-option-inspection
- THE footgun: `modules.greet = import ./greet.nix` destroys traceability (<unknown-file>). Pass the PATH, never the imported value. The author patched agenix for exactly this.
  https://fzakaria.com/2024/07/29/import-but-don-t-import-your-nixos-modules
- follows is not necessary -- it just shrinks the graph, and it is LESS correct than what the author pinned. nix-auto-follow rewrites flake.lock to point every duplicate at one node.
  https://fzakaria.com/2024/07/31/automatic-nix-flake-follows
- Pi 4 on NixOS via binfmt.emulatedSystems aarch64 (cross-compiling a full image defeated the author). Disable ZFS and compressImage; makeModulesClosure allowMissing overlay.
  https://fzakaria.com/2024/08/13/nixos-raspberry-pi-me
- Open-source BUILD files for a project that will not take them: a repository rule symlinks the overlay tree over a third_party checkout. Allows tracking upstream HEAD.
  https://fzakaria.com/2024/08/29/bazel-overlay-pattern
- WORKSPACE version selection is NOT first-wins or last-wins. It is: the LAST definition in the FIRST chunk (chunks split on `load`) that defines the repo. And `bazel query //external:x` LIES.
  https://fzakaria.com/2024/08/29/bazel-workspace-chunking
- A genrule output can be referenced by file name or by rule name; matching names warn but work.
  https://fzakaria.com/2024/09/23/bazel-knowledge-reference-targets-by-output-name
- //external is a real queryable package. Symlink $(bazel info output_base)/external into the repo to read third-party source while writing BUILD files.
  https://fzakaria.com/2024/09/25/bazel-knowledge-secret-external-directory
- Early cutoff: if an action re-runs but its output hash is unchanged, Bazel skips everything downstream. Genrules producing ZIPs kill this -- use the zipper tool or rules_pkg.
  https://fzakaria.com/2024/09/26/bazel-knowledge-reproducible-outputs
- Aspects build a shadow graph over the BUILD graph without building. Worked example: collect transitive compile jars into a classpath.txt for IDEs, exposed via OutputGroupInfo.
  https://fzakaria.com/2024/10/13/bazel-knowledge-aspects-to-generate-java-classpath
- Why protoc keeps recompiling: PATH is in the action env for toolchain-detecting actions, so any PATH change busts the action key. --incompatible_strict_action_env pins it.
  https://fzakaria.com/2024/10/23/bazel-knowledge-mind-your-path
- ijar/hjar is a header file for Java: strip method bodies, privates, debug info. Private-only changes then leave the hash unchanged. This is why Bazel is fast on the JVM.
  https://fzakaria.com/2024/10/29/bazel-knowledge-what-s-an-interface-jar
- Everything in Linux is an O(n) colon-separated search, and it bled into CLASS_PATH (300-1000+ entries). JarIndex (INDEX.LIST) made it constant-time -- and was removed in JDK22.
  https://fzakaria.com/2024/11/08/jvm-boot-optimization-via-javaindex
- Chasing where protoc comes from: rules_proto is deprecated -> protobuf repo -> a hardcoded @com_google_protobuf//:protoc alias inside Bazel's own source. That is why repo_name matters.
  https://fzakaria.com/2024/11/28/bazel-knowledge-protobuf-is-the-worst-when-it-should-be-the-best
- Docker has no API to ask which layers it has. Trick: upload the manifest with NO layer blobs, parse the "no such file" error, add that one layer, repeat. Dies if a single layer is huge.
  https://fzakaria.com/2024/12/18/faking-incremental-docker-loads

### 2025

- bwob (default in Bazel 7) means outputs assumed to be on disk are not. --remote_download_regex or make the file a real runfile via data= on a proper binary rule.
  https://fzakaria.com/2025/01/12/bazel-knowledge-be-mindful-of-build-without-the-bytes
- A client-side-only BEP viewer (visible.build). The point: a project with a reachable END STATE, and no server means no scale, cost or privacy problem.
  https://fzakaria.com/2025/01/28/bazel-build-event-protocol-viewer
- "${./dir}/text" copies the WHOLE directory to the store and rebuilds when any sibling changes. `./dir + "/text"` copies just the file. Silent rebuild amplifier.
  https://fzakaria.com/2025/02/02/nix-string-interpolation-of-directories-gone-awry
- Be pragmatic: programs.nix-ld + services.envfs. envfs is a FUSE /bin and /usr/bin that reflects the current PATH, so its contents change when entering a nix shell.
  https://fzakaria.com/2025/02/26/nix-pragmatism-nix-ld-and-envfs
- Drop a plugin dependency that needs network at build time; a 10-line Jekyll generator plus an env-var escape hatch makes the build hermetic for Nix.
  https://fzakaria.com/2025/02/28/jekyll-git-commit
- SSL_CERT_FILE and NIX_SSL_CERT_FILE both exist and it is unclear which package respects which. Just add cacert to nativeBuildInputs -- its setup-hook sets both.
  https://fzakaria.com/2025/02/28/nix-migraines-nix-ssl-cert-file
- Jekyll uses the LOCAL timezone for post dates and ignores the frontmatter timezone. Moving to GitHub Actions (UTC) silently re-dated pages into 404s.
  https://fzakaria.com/2025/03/03/404s-and-updated-css
- Content-addressed derivations = early cutoff: change the child, and if its output bytes are unchanged the parent is not rebuilt. Downside: non-bit-reproducible software gets multiple valid CA paths.
  https://fzakaria.com/2025/03/08/demystifying-nix-s-intensional-model
- Dynamic derivations: a derivation whose OUTPUT is a .drv, plus builtins.outputOf. This is IFD's benefit without IFD's evaluation stall.
  https://fzakaria.com/2025/03/10/an-early-look-at-nix-dynamic-derivations
- MakeNix: gcc -MM depfiles parsed at BUILD time into one derivation per .o. Incremental C builds in Nix, no lang2nix, no recursive nix build.
  https://fzakaria.com/2025/03/11/nix-dynamic-derivations-a-practical-application
- NpmNix: same trick over package-lock.json. Each node_module is its own derivation so one dependency bump does not refetch the rest, and there is no npmDepHash to maintain.
  https://fzakaria.com/2025/03/12/nix-dynamic-derivations-a-lang2nix-practicum
- Writing a .drv by hand via `nix derivation add` JSON. Nix errors tell you the correct hash each time. /bin/sh is always present in the sandbox for POSIX compliance.
  https://fzakaria.com/2025/03/23/nix-derivations-by-hand
- Store paths are 32 chars of a 32-symbol alphabet, so a vanity prefix costs 32^N. Inject a VANITY_SEED env var and brute force. About 300k drv/s on 128 cores; 6 chars is an hour.
  https://fzakaria.com/2025/03/27/nix-vanity-store-paths
- The real store-path algorithm: it is NOT sha of the .drv. Blank the outputs, replace each inputDrv path with its "modulo fixed-output" fingerprint, hash, then compressHash to 20 bytes and base32 it.
  https://fzakaria.com/2025/03/28/what-s-in-a-nix-store-path
- java_library/java_binary as about 40 lines of Nix. nixpkgs auto-adds any share/java JAR to CLASSPATH. A smaller API surface stops esoteric per-package setups creeping in.
  https://fzakaria.com/2025/04/02/nix-that-looks-like-bazel
- Nix daemons can be chained (--store unix:///socket). socat -v between them gives a protocol wire log.
  https://fzakaria.com/2025/05/07/chaining-nix-stores-for-fun
- Capping Bazel test memory with systemd-run: the gotcha is the Bazel SERVER is already running outside the cgroup. `bazel shutdown` first, and budget about 500MiB for the server.
  https://fzakaria.com/2025/05/08/bazel-cgroup-memory-investigation
- They were silently on processwrapper-sandbox, not linux-sandbox. Run $(bazel info install_base)/linux-sandbox /bin/true to diagnose; dmesg showed AppArmor denying unprivileged userns (Ubuntu 24 regression).
  https://fzakaria.com/2025/05/14/bazel-linux-sandbox-and-cgroups
- depset via a graphviz ruleset. The update matters more than the post: to_list() is O(N^2) if non-terminal targets call it -- bubble the fragment up instead.
  https://fzakaria.com/2025/05/20/bazel-knowledge-a-practical-guide-to-depset
- To test the layer that runs the tests, run Bazel inside Bazel in an sh_test. Tag no-cache/no-remote because the test asserts system state Bazel does not model.
  https://fzakaria.com/2025/05/22/bazel-knowledge-recursive-bazel-for-testing
- cgroup v2 as files: mkdir a group, `+memory` into cgroup.subtree_control, write pids to cgroup.procs, set memory.max / cpu.max. The "no internal process" rule and why moving a pid needs a common writable ancestor.
  https://fzakaria.com/2025/05/26/linux-cgroup-from-first-principles
- ctx.actions.run cannot suppress output on success. Wrap the tool in a runner that captures stdout/stderr to files and only dumps them on failure; expose them via OutputGroupInfo.
  https://fzakaria.com/2025/06/10/bazel-knowledge-diagnostic-messages-only-on-failure
- If repo name == target name you can write `bazel run @hello_world`. Name the module `foo.bzl` and consumers write load("@foo.bzl", ...) with no path to remember.
  https://fzakaria.com/2025/06/15/bazel-knowledge-homonymous-bazel-modules
- Three sins: / is read-only mounted into the sandbox (so system deps leak), Windows/macOS support distorts the design, and bzlmod re-invents the dependency management Google avoided via //third_party.
  https://fzakaria.com/2025/06/22/bazel-s-original-sins
- Multi-user nix daemon friction: creds must go in /root/.aws/credentials, --accept-flake-config for nixConfig prompts, writeText will NOT substitute (use writeTextFile + allowSubstitutes).
  https://fzakaria.com/2025/07/02/nix-s3-multi-user-woes
- Symlinking configs into ~ breaks the nix model -- you cannot nix copy your setup. Prefer wrapProgram setting the program's own config env var (BAT_CONFIG_PATH), like the vim module already does.
  https://fzakaria.com/2025/07/07/home-manager-is-a-false-enlightenment
- Transitions apply a build_setting transitively to a subtree. The trap: a target reachable both through and around a transition gets built TWICE. Only put transitions on root targets.
  https://fzakaria.com/2025/07/08/bazel-knowledge-transition-with-style
- _deploy.jar means one line of code changes the whole image layer. Split the java_binary runfiles mtree into jdk/maven/app layers instead. Note: the launcher is bash, so no distroless base.
  https://fzakaria.com/2025/07/15/bazel-knowledge-beyond-deploy-jar-for-oci-images
- Mixing prebuilt Maven jars with source-built rulesets silently shadows classes -- bytecode level varied with dependency ORDER. Pick one idiom and force rulesets onto it (proto_lang_toolchain runtime=, patch grpc-java).
  https://fzakaria.com/2025/07/28/bazel-knowledge-mixing-and-matching-how-to-build-third-party-is-lunacy
- <foo> desugars to __findFile __nixPath "foo". Override __findFile (via builtins.scopedImport) and angle brackets become flake attribute access. self beats getFlake -- stays pure.
  https://fzakaria.com/2025/08/10/angle-brackets-in-a-nix-flake-world
- cs.github.com beats LLMs for niche ecosystems (nix, bazel) where the training corpus is thin. Worth remembering before reaching for a model.
  https://fzakaria.com/2025/08/11/github-code-search-is-the-real-mvp
- CppNix is usable as a library: pkg-config in a devShell exposes nix-store/nix-expr/nix-main, then meson + a few API calls. No need to wrap the CLI in bash.
  https://fzakaria.com/2025/08/17/using-nix-as-a-library
- How unused_deps works: injects an aspect via --override_repository to dump javac params, reads --direct_dependencies, maps jars to labels via Target-Label in MANIFEST.MF, diffs against the .jdeps the compiler emitted.
  https://fzakaria.com/2025/08/27/bazel-knowledge-dive-into-unused-deps
- A test asserting clean shutdown PASSES falsely: Bazel's JUnit runner calls System.exit, which the JVM spec says exits regardless of non-daemon threads. Use an sh_test around the java_binary.
  https://fzakaria.com/2025/09/02/bazel-knowledge-testing-for-clean-jvm-shutdown
- A protoc plugin is just a program reading CodeGeneratorRequest on stdin and writing CodeGeneratorResponse on stdout. setInsertionPoint (e.g. class_scope:Foo) MERGES into generated files. Order on the CLI matters.
  https://fzakaria.com/2025/09/05/writing-a-protoc-plugin-in-java
- Linux capabilities are xattrs, and tar --xattrs carries them. So Bazel can put CAP_NET_RAW into an OCI layer without ever calling sudo setcap in an action.
  https://fzakaria.com/2025/09/09/bazel-knowledge-smuggling-capabilities-through-a-tarball
- AFL++ end to end: afl-cc instruments branches, seed with an empty file, afl-fuzz finds the magic string. The point is that fuzzing is cheap and we do not do it.
  https://fzakaria.com/2025/10/07/fuzzing-for-fun-and-profit
- The deriver in nix's db / the narinfo can name a .drv that does not exist anywhere. Because paths are "modulo FOD", one output has MANY valid derivations -- and you can even DELETE an inputDrv and get the same output.
  https://fzakaria.com/2025/10/29/nix-derivation-madness
- A public list of interview failures across 2011-2025. The useful part: interviewers often decide in five minutes, so a chunk of the outcome is not within the candidate's control.
  https://fzakaria.com/2025/12/26/failing-interviews
- The 2GiB relocation barrier: CALL (e8) takes a signed 32-bit relative offset. -mcmodel=large turns it into movabs+call -- 5 bytes becomes 12, and burns a register.
  https://fzakaria.com/2025/12/28/huge-binaries
- Linker thunks: a nearby shim the caller reaches with a normal relative jump, which then does an absolute indirect jump. lld does this for AArch64 already; x86_64 was declared not to need it.
  https://fzakaria.com/2025/12/29/huge-binaries-i-thunk-therefore-i-am
- Even mcmodel=large overflows elsewhere: .eh_frame_hdr assumes 32-bit, TLS is 32-bit by construction. Math on how far multiple GOTs + thunks get you before large is unavoidable.
  https://fzakaria.com/2025/12/30/huge-binaries-papercuts-and-limits

### 2026

- General-purpose tools charge a 90% abstraction tax for the 10% used. LLMs make small purpose-built tools (the author's tiny linker) cheap enough that bespoke beats generic.
  https://fzakaria.com/2026/01/01/bespoke-software-is-the-future
- Linker relaxation: R_X86_64_GOTPCRELX tells the linker it may rewrite an indirect GOT call (6 bytes) into a direct call (5) plus one byte of padding -- usually the 0x67 addr32 prefix, not a nop.
  https://fzakaria.com/2026/01/30/crazy-shit-linkers-do-relaxation
- COMDAT dedupes template instantiations, and the linker picks by .o ORDER, not by content. So link order silently decides the code model -- or, with differing -D flags, the program logic. ODR is not checked.
  https://fzakaria.com/2026/02/03/crazy-shit-linkers-do-common-data-comdat-sections
- ls reports apparent size, du reports allocated. A linker script placing sections 8GiB apart makes an 8GiB file that is 12KiB on disk. truncate -s 1P is free.
  https://fzakaria.com/2026/02/11/creating-massively-huge-fake-files-and-binaries
- The reverse of relaxation: patch one opcode byte to turn LEA (compute far address, overflows) into MOV (load a nearby 8-byte pointer slot filled by R_X86_64_64). Same instruction length, so nothing shifts.
  https://fzakaria.com/2026/02/18/linker-pessimization
- /run/opengl-driver/lib is a deliberate FHS-shaped impurity, because libGL must match the host kernel and bundling it would kill the cache. Purity yields where hardware demands it.
  https://fzakaria.com/2026/03/07/nix-is-a-lie-and-that-s-ok
- Nobody uses mcmodel=large for its stated purpose. lld crashed past 2GiB of .eh_frame_hdr; libgcc/libunwind fall back to LINEAR search (13s vs 18ms). st_name in Elf64_Sym is 32-bit, so .strtab caps at 4GiB.
  https://fzakaria.com/2026/03/27/does-anyone-actually-use-the-large-code-model
- -O3 is leaving performance on the table. Instrumented PGO then BOLT took sqlite3 from 14.2s to 10.5s -- 1.38x faster than the distro package. "A poor profile beats no profile".
  https://fzakaria.com/2026/05/23/leaving-performance-on-the-table
- LLMs let the author finish projects that perfectionism had always killed, specifically outside their wheelhouse (esp32 firmware, frontend).
  https://fzakaria.com/2026/05/31/ai-is-a-boon-for-the-anal-retentive
- 64-byte cache line: array-of-structs wastes the whole line to read one bool. Struct-of-arrays packs 64 flags per fetch (30x at 1KiB structs). For RANDOM access the WORKING SET SIZE decides the latency tier.
  https://fzakaria.com/2026/06/01/every-byte-matters
- A .drv does not know what language produced it. Rewrite /gnu/store -> /nix/store and swap builtin:download -> builtin:fetchurl and nix-daemon builds Guix's graph. That is guix-transfer.
  https://fzakaria.com/2026/06/05/the-guix-nix-abomination-leveraging-guix-derivations-in-nix
- tomberek's generalisation: guix-transfer is really "move derivations between realms". Derivations, not nix files, are the source of truth -- so promote a build PLAN between /alpha/store, /prod/store instead of re-evaluating.
  https://fzakaria.com/2026/06/08/relocatable-derivations
- Maps Jeff Dean's latency numbers onto dollars to make orders of magnitude legible. 1ns = $1M means 1MB sequential from SSD = $1T.
  https://fzakaria.com/2026/06/15/a-trillion-dollars
- Realising a derivation is: recurse inputDrvs, scrub env to a fixed set, set $out, exec the builder, check $out exists. About 100 lines of Go. Everything else (sandbox, sqlite db, substitution) is bookkeeping.
  https://fzakaria.com/2026/06/21/nix-build-in-under-100-lines
- The store prefix is IN the hash, so `--store /tmp/x` invalidates the whole graph down to gcc. $ORIGIN fixes RUNPATH but the kernel supports it in neither PT_INTERP nor shebangs.
  https://fzakaria.com/2026/06/21/nix-needs-relocatable-binaries
- wrap-buddy for pathological prebuilt binaries: save the first ~416 bytes to a sidecar, set PT_INTERP to PT_NULL so the kernel treats it as static, and overwrite the entry point with a stub that restores the original bytes and fakes the auxv.
  https://fzakaria.com/2026/06/22/hijacking-elf-entry-points-for-nixos-compatibility-or-wtf-is-wrap-buddy
- GuixPkgs: the whole Guix package set as a nix flake, built from the 357-byte seed into /nix/store. Pins a Guix commit via time-machine; Cachix cache because a cold build is hours.
  https://fzakaria.com/2026/06/25/guixpkgs-every-guix-package-as-a-nix-flake
- Running a first-time sprint: the hard part was turnout and a US travel advisory, not logistics. Surf/hack/surf/hack. Produced the "Attention, Nix and Tacos" trip report.
  https://fzakaria.com/2026/06/29/a-tacosprint-2026-retrospective
- Anubis proof-of-work is defeated trivially by the exact scrapers it targets (cookie amortises to zero) while charging every human seconds per fresh visit. A regressive tax.
  https://fzakaria.com/2026/07/09/who-does-anubis-actually-stop
- Opinionated: nix is not for everyone, drop macOS/Windows, BDFL is undervalued, flakes are meh, single-user install is better for one human, and we replicate the status quo instead of thinking bigger.
  https://fzakaria.com/2026/07/18/how-to-piss-off-your-nix-friends
- Sent an $ORIGIN-in-PT_INTERP patch to LKML expecting hostility, got collaboration. Brauner countered with eBPF struct_ops in binfmt_misc -- programmable interpreter selection, plus an L mode that substitutes the loader without stealing process identity.
  https://fzakaria.com/2026/07/20/linux-kernel-will-support-origin-sort-of
- mcmodel=large CANNOT build large binaries: every TLS access model has a 32-bit field by construction (TPOFF32 is an add $imm32). TPOFF64 exists but only in GOT slots. It is a hole in the psABI, not a compiler bug.
  https://fzakaria.com/2026/07/26/seriously-what-is-the-large-code-model-even-for
- Site redesign with AI plus Jekyll plugins for image srcsets, CSS content-hashing, and a sha256-derived masthead curve.
  https://fzakaria.com/2026/07/26/small-site-changes-and-new-design
- Mean +9%, median -46%, p99 +119% -- all from one dataset, all correct. Plot the CDF; crossing CDFs mean no single percentile can summarize it. Then ridgeline over the rollout, then split by cause.
  https://fzakaria.com/2026/07/27/the-mean-means-nothing
- A bootable VM where kernel, userland and PID 1 (shepherd) are all translated Guix, built by nix-daemon. The real lesson is the AUDIT: a status.json that fails if any ELF does not trace to a Guix output.
  https://fzakaria.com/2026/07/29/guix-by-nix
- nixpkgs builds openjdk from a 135MB temurin tarball (2 derivations). Guix does 19 successive JDK builds from jikes/classpath/jamvm (876 derivations). GuixPkgs gives nix the source-bootstrapped one.
  https://fzakaria.com/2026/07/30/nix-finally-has-a-source-bootstrapped-openjdk
- sandbox-paths is NOT in the .drv. Same derivation, different sandbox, different bytes, SAME output hash. The default /bin/sh is a compile-time property of the nix binary. The author poisoned a binary cache this way.
  https://fzakaria.com/2026/07/30/the-nix-sandbox-is-a-hidden-input
- stage0 as a Bazel toolchain, building unpatched abseil+googletest from the registry. Proof is an aspect-based trust report over every action; only the hex0 seed and the genrule shell escape.
  https://fzakaria.com/2026/08/01/a-c++-toolchain-from-357-bytes-in-bazel
- An attribute path is a PROGRAM, not a name. Each button press is a derivation taking the previous savestate; the store becomes the emulator's history. Limits: max-call-depth, then MAX_ARG_STRLEN at 21,845 presses.
  https://fzakaria.com/2026/08/05/super-mario-derivations
- Every nixpkgs version ever, from one input with ZERO flake inputs (inputs are eager; fetchTree by narHash is lazy). Storing only the NEWEST revision per version keeps the index flat instead of linear.
  https://fzakaria.com/2026/08/09/nixpkgs-multiverse-every-version-that-ever-existed
- The premise, not the tech, is the audacity: 246 CPython versions side by side, each with its own glibc. Closed devenv's 4-year-old pin-a-package issue. Adds daysBehind and provenance.
  https://fzakaria.com/2026/08/11/nixpkgs-multiverse-is-audacitymaxxing
- Zero-eval mode via tomberek's mkFakeDerivation: builtins.appendContext fakes storePath context so no --impure is needed. Census: all 271,187 indexed paths still live on the cache (14.8TB, never GC'd). Fakes have no drvPath -- append .out.
  https://fzakaria.com/2026/08/14/nixpkgs-multiverse-fast-mode
- Talk recordings from nix.vegas at DEFCON34: relocatable nix binaries, Guix by Nix, and the rant on opinionated nix takes.
  https://fzakaria.com/2026/08/16/defcon34-wrap-up
- A version pin is an INTERVAL of revisions, not a point. So "fewest nixpkgs to serve N pins" is activity selection, O(n log n) greedy, optimal -- as long as pins are contiguous. Holes (1.7%) make it NP-complete, so the pin is defined as the newest stretch.
  https://fzakaria.com/2026/08/17/nixpkgs-multiverse-the-fewest-nixpkgs
- builtins.fromJSON is EAGER -- one lookup costs the whole 5.3MB parse. Benchmarks builtins.exec vs importNative vs a giant .nix file (SLOWER than JSON) vs builtins.wasm + a patched read_file_range for a real SQLite VFS.
  https://fzakaria.com/2026/08/19/three-ways-to-smuggle-sqlite-into-nix
- SELF: ELF already reinvents string interning, indexes and a schema table by hand. As SQLite, strip is DELETE+VACUUM, patchelf is UPDATE, ldd is a JOIN. A whole 723-binary userland is SMALLER as one db.
  https://fzakaria.com/2026/08/23/your-executable-is-a-sqlite-database
- If the executable is a writable db, it can hold its own state. self-httpd serves its site, its routes and its visitor log out of the file it is running from. Editing a live site is a transaction; deploy is INSERT..SELECT from the old file.
  https://fzakaria.com/2026/08/24/actually-queryable-executables
- objcopy --add-section uses about 2x the file size in RAM because a section is bytes + a header entry + a name in .shstrtab. Reserve a 1-byte placeholder section at LINK time, then stamping is an append plus a 16-byte header patch.
  https://fzakaria.com/2026/08/25/stamping-build-info-in-constant-memory
- omniflake: about 12k flakes behind one input. They are NOT inputs -- a JSONL of locked pins plus a loader that replays what nix does with a lock file. Also found and fixed a quadratic lock-naming bug (21x).
  https://fzakaria.com/2026/08/28/one-flake-to-rule-them-all
- Measured the folklore: median flake pins a nixpkgs 506 days old TODAY but only 17 days old WHEN WRITTEN. So follows typically time-travels a flake about 1.5 years forward. 4 in 5 pinned revs were real channel bumps.
  https://fzakaria.com/2026/08/31/how-safe-is-follows

## Re-scraping this

Sitemap is the only complete listing (the Atom feed truncates at 10). To refresh:

```
curl -sSL https://fzakaria.com/sitemap.xml \
  | grep -o '<loc>[^<]*</loc>' | sed 's|</\?loc>||g' \
  | grep -v '/old_blog/' | grep -v '\.pdf$'
```

Post text is plain enough that stripping tags out of `<article>` gives clean prose -- no nav or footer boilerplate survives extraction.

## Related cairns

- [[fzakaria-nix-store-internals]]
- [[fzakaria-nix-eval-traps]]
- [[fzakaria-nix-sandbox-hidden-input]]
- [[fzakaria-nix-shell-closures]]
- [[fzakaria-nix-binary-cache]]
- [[fzakaria-nix-dynamic-derivations]]
- [[fzakaria-flakes-critique]]
- [[fzakaria-guix-nix-interop]]
- [[fzakaria-relocatable-nix]]
- [[fzakaria-elf-linking-cost]]
- [[fzakaria-jvm-reproducibility]]
- [[fzakaria-method]]
- [[nixpkgs-multiverse]]
- [[nix-shop]]
