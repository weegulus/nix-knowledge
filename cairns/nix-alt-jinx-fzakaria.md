+++
name = "nix-alt-jinx-fzakaria"
description = "jinx (fzakaria) -- lang-only (transpiler), last commit 2026-10-13"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "lang-only-transpiler"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# jinx (fzakaria)

class: lang-only (transpiler) | report status: active | runnable CLI: yes (`jinx compile`) | in nixpkgs: no

live repo status, read 2026-12-08T04:01:09Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-10-13T02:28:56Z", "last_commit": "2026-10-13T02:28:43Z", "default_branch": "main", "stars": 36, "fork_of": null, "license": "MIT"}`

## discovery report entry

- **URLs:** https://github.com/fzakaria/jinx, site https://fzakaria.github.io/jinx/
- TypeScript, MIT. Last commit 2026-10-13 (GH API).
- "Nix, transpiled to TypeScript… writes TypeScript that evaluates to the same thing" (README). Unrelated to #24 despite the shared name.

## deep dive (57-jinx-fzakaria.md, subagent report, URL per claim)

# 57. jinx (fzakaria) -- deep dive

Researched 2026-12-07. Every claim cites a URL or `gh api` path fetched that session. Labels: **MEASURED** (raw
output or CI run seen), **SELF-REPORTED** (the project says so, no artifact checked), **ASSUMED** (my inference).

Pinned: `main` HEAD `7528b8db` (2026-10-13), `gh api repos/fzakaria/jinx/commits`.

Not to be confused with #24 `siraben/jinx` (a Rust JIT evaluator). This one is a Nix-to-TypeScript **compiler**.

## 1. What it is, who runs it, why

- Repo description: "Nix, transpiled to TypeScript". Site: https://fzakaria.github.io/jinx/ (`gh api repos/fzakaria/jinx`).
- README: "jinx reads Nix and writes TypeScript that evaluates to the same thing. The output is a program you can read,
  type-check, debug, profile and run in a browser." (https://github.com/fzakaria/jinx/blob/main/README.md).
- Who: Farid Zakaria (`fzakaria`). The contributors API lists only `fzakaria 82`.
- AI authorship is **CONFIRMED**. All 82 commits carry `Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>` and a
  `Claude-Session: https://claude.ai/code/session_01R9...` trailer (`gh api --paginate repos/fzakaria/jinx/commits`, rg
  count 82/82). The blog post says: "an AI co-authored a lot of this software with me."
  (https://fzakaria.com/2026/10/12/nixpkgs-for-the-frontend-impaired).
- Why, in their words:
  - "Nix evaluates nixpkgs with an interpreter, and an interpreter gives you a value. A compiler gives you a program,
    and once nixpkgs is a TypeScript program the tools built for TypeScript work on it: step through
    `stdenv.mkDerivation` in a debugger, profile an evaluation ..., evaluate a package set in a browser with no server
    behind it." (README "Why")
  - "The point is not to make Nix faster, it is to make Nixpkgs accessible to the TypeScript ecosystem." (blog post)
- Timeline:
  - Repo created 2026-10-12.
  - First commit `d0ce3d31` "Add jinx, a Nix to TypeScript transpiler" at 2026-10-12T03:02Z; last commit 2026-10-13T02:28Z.
  - HN discussion of the blog post: item 50244929, 90 points, 21 comments, 2026-10-26
    (`hacker-news.firebaseio.com/v0/item/50244929.json`).

## 2. Architecture

It is a **compiler (Nix -> TypeScript) plus a TypeScript runtime**. It computes `.drv` ATerms and store paths, and writes
`.drv` closures to the store on request. It does **not** build. Building is handed to `nix-store --realise`. There is
no daemon client for building. Sources: README "How it works" and https://github.com/fzakaria/jinx/blob/main/docs/verification.md.

- "Each `.nix` file becomes one `.ts` module of the same name ... A lambda is an arrow function, a `let` is a block of
  consts, an attribute set is an object literal, `import` is `require`." Laziness: `nix.thunk(() => ...)` wherever Nix
  would allocate a thunk, `nix.force` wherever Nix would force one (README).
- `src/syntax` (lexer/parser), `src/compiler` (emit, scope, source maps back to `.nix`), `src/runtime` (values,
  builtins, derivation, store-path, NAR, regex, TOML, JSON, XML, sort), `src/lib` (a hand-written "view" API for writing
  derivations in TS), and `src/browser` (shims for running in a tab) (`gh api repos/fzakaria/jinx/git/trees/main?recursive=1`).
- "No npm dependencies. Node 24 runs the TypeScript directly and `tsc` only checks" (README).
- Regexes are translated from POSIX ERE to JS and run on V8. Strings are UTF-16 internally
  (https://github.com/fzakaria/jinx/blob/main/docs/constraints.md).
- The precompiled nixpkgs tree is published at https://github.com/fzakaria/jinx-nixpkgs ("nixpkgs transpiled to
  TypeScript by jinx", last push 2026-10-13, `gh api repos/fzakaria/jinx-nixpkgs`).
- Target: "The runtime mirrors Nix 2.35.2" (constraints.md). The conformance `.exp` files are "the answers of Nix 2.34.8"
  (tests/conformance/README.md).

## 3. Install / use

Not in nixpkgs (`pkgs/by-name/ji/jinx/package.nix` on master returns 404). No releases. The flake exposes
`packages.<system>.jinx` (also `default`) and apps (`bench`, `serve`, `conformance`) (`flake.nix`, `nix/apps.nix`).

Copied from https://github.com/fzakaria/jinx/blob/main/docs/usage.md:

```console
$ nix run github:fzakaria/jinx -- eval ./default.nix
$ nix run github:fzakaria/jinx -- eval "$(nix eval --raw nixpkgs#path)" -A hello.drvPath
```

```nix
{
  inputs.jinx.url = "github:fzakaria/jinx";
  # packages = [ jinx.packages.x86_64-linux.jinx ];
}
```

Commands: `jinx eval <file> [-A attr] [--json]`, `jinx compile <dir> --out <tree>`, `jinx eval <file> --tree <tree>`,
`jinx instantiate <file> [-A attr]` (writes the `.drv` closure for `nix-store --realise`), and
`jinx eval-jobs <file> [--workers N]`. There is "no search path: nixpkgs is named by its path".

NixOS configuration (usage.md):

```console
$ jinx instantiate $nixpkgs/nixos --arg configuration ./configuration.nix -A config.system.build.toplevel
$ nix-store --realise /nix/store/...-nixos-system-....drv
```

## 4. Compatibility with CppNix

This is the best-evidenced project in this group.

| claim | status | evidence |
|---|---|---|
| Builtins (store-path, NAR, numbers, sort, regex, JSON/XML, TOML) bit-exact | **MEASURED in CI, live vs Nix** | `ci.yml` runs `nix develop -c env JINX_NIX_DIFF=1 npm test` ("Live differential against nix"), after `nix flake check`. The last run, 38337083209 (2026-10-13), shows every step `success`, including step 6 "Live differential against nix" and step 7 "Corpus against nix-instantiate" (`gh api repos/fzakaria/jinx/actions/runs/38337083209/jobs`). The CI Nix version is whatever `cachix/install-nix-action@v31` installs (UNKNOWN). |
| `tests/corpus/*.nix` print-identical to `nix-instantiate --eval --strict`, drvPaths included | **MEASURED in CI** | The same run: offline against recorded `.exp` (checks.corpus) and live (step 7). The corpus is small: 8 files (tree listing). |
| nix-conformance: 1,108 of 1,305 cases, "every `.drv` and NAR case among them" | **MEASURED in CI as a floor** | `nix/checks.nix` `conformance` runs `jinx test-conformance ${nix-conformance} --floor tests/conformance/expected.json`. `expected.json` = `{ "pass": 1108, "fail": 187, "skip": 10 }`. The suite is pinned in `flake.lock` (numtide/nix-conformance `62020dc5`). 187 failures remain, so **language conformance is ~85%, not complete**. Which cases fail is not committed. |
| Whole nixpkgs: 231,777 attrs on x86_64-linux, aarch64-linux, aarch64-darwin, 229,063 identical drvPaths, 2,714 both-error, 0 differ, 0 one-sided | **MEASURED by the author, artifact committed, not CI** | `site/parity/data/6510408d...json`: `machine {host: leviathan, cores: 256, memoryGb: 251}`, `jinxCommit 9c59ab44`, nixpkgs `6510408d`, summary as claimed. `tools/parity-compare.sh` joins on attrPath. A both-error case compares only that both start with `ERROR`, not the message. The run was on a private machine; `update.yml` (self-hosted `leviathan`) has **0 runs** (`gh api .../workflows/update.yml/runs`). |
| "14 minutes on 32 cores; nix-eval-jobs takes 26" (README) | **MISLEADING** | The parity JSON's `timing.jinx` is `{seconds: 818, attributes: 197453, earlierAttributes: 33636}`, against `timing.nix.seconds 1587` for all attributes. `parity-compare.sh` says "The jinx file may be several runs concatenated (--skip-done resumes)". So the jinx time covers ~85% of the attributes, and it is not a like-for-like whole-nixpkgs comparison. |
| docs/comparisons.md: "231,777 of 231,777" drvPaths checked | **Framing** | 2,714 of those are both-error, with the error text not compared. |

Known deviations (https://github.com/fzakaria/jinx/blob/main/docs/constraints.md):

- Pure eval only. No IFD. `fetchTarball`, `fetchGit`, `fetchTree`, builtin `fetchurl` and `getFlake` are errors.
  `storePath` and `scopedImport` are errors. `currentTime` is an error.
- `__contentAddressed` and `__impure` are errors. No dynamic derivations.
- UTF-16 strings: `substring` through a multibyte character and non-ASCII `match` can differ.
- Regex captures inside repeated groups and some `split` alternations can differ.
- Error positions and traces are not Nix's.
- "`import` resolves to a compiled module. A path outside every compiled tree is an error; there is no interpreter to
  fall back to" (on-demand compile into `~/.cache/jinx` covers ad-hoc files).

## 5. Performance (claims vs raw data)

- **MEASURED by the author, one laptop.** `site/bench/history.json` has 3 records, all on host `nyx` (Ryzen 7 7840U,
  Nix 2.34.8), dated 2026-10-12. The harness is `tools/bench.ts`: the median of 3 runs under GNU `time`, and each probe
  also compares the output with Nix (https://github.com/fzakaria/jinx/blob/main/docs/performance.md).
- **jinx is slower and heavier than Nix.** Warm cache: `lib` 2.5x, `hello` 4.6x, `firefox` 3.6x, `nixos` 5.1x,
  `sample` 3.3x. Cold runs are 2.9x to 10.4x. Peak RSS is 2x to 4x (nixos 2377 MB against Nix's 603 MB)
  (performance.md table). The blog post agrees: "Evaluating nixpkgs in TypeScript is ~3-5x slower."
- README: "All 41,313 `.nix` files in nixpkgs parse in 8 s and compile in 28 s". **SELF-REPORTED**, no artifact found.

## 6. Features, limitations, maintenance

- Features:
  - A readable compiled nixpkgs with source maps back to `.nix` lines, and debugger stepping.
  - Flame graphs per nixpkgs line (`docs/flamegraph-firefox.svg`).
  - A `.d.ts` generator for typed `pkgs.` completion (`tools/gen-nixpkgs-dts.ts`).
  - Browser evaluation of nixpkgs (site), and `eval-jobs`.
  - A TS authoring API (`loadNixpkgs`, `load`, `lazy`).
- Limitations: see the deviations above. No builds, no flakes, no fetchers, no IFD. Slower than Nix.
- Maintenance:
  - Last commit 2026-10-13. **No commits for ~8 weeks** as of 2026-12-07.
  - 36 stars, 2 forks, 0 issues and 0 PRs ever (`gh api repos/fzakaria/jinx`, `/issues?state=all`).
  - CI: 27 runs, 23 success / 4 failure; the last 5 are green.
  - The nixpkgs-tracking workflow is manual-only and has never run, so the parity number is pinned to nixpkgs `6510408d`
    (2026-10-11).
- Inspired others: #58 elnix and #59 nixpkgs-rust both cite jinx as their model.

## 7. License

MIT (`gh api repos/fzakaria/jinx` -> `MIT`). README: "The transpiled nixpkgs trees are derived from nixpkgs, which is MIT."

## When to pick it / when not

- **Pick it** to debug, profile or step through nixpkgs evaluation with JS tooling. Also to query nixpkgs from
  TypeScript, evaluate nixpkgs in a browser, or write derivations in TS that interoperate with nixpkgs. Its drvPath
  parity claim has the strongest evidence of any alternative here: CI live diffs, a pinned conformance floor, and a
  committed whole-nixpkgs artifact.
- **Don't pick it** as a faster or replacement evaluator. It is 2.5-5x slower and uses 2-4x the memory. It is pure-eval
  only, with no flakes, fetchers or IFD. About 15% of nix-conformance still fails. The parity run is tied to one
  October nixpkgs revision. Nobody has committed since 2026-10-13.

## Gaps

- I did not run anything (read-only rules). The CI pass is confirmed from the Actions API step conclusions, not from logs.
- Which 187 nix-conformance cases fail is not recorded in the repo. Not found.
- The Nix version on the CI runner (from `cachix/install-nix-action@v31`) is not pinned in the workflow. UNKNOWN.
- The "41,313 files parse in 8 s" claim has no artifact. Not found.
- NixOS Discourse search (`search.json?q=jinx`) found no topic about this project. The HN thread exists (above) and I
  did not read its comments.
