+++
name = "nix-alt-dinix"
description = "dinix -- nixos-alike (service layer), last commit 2026-12-08"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike-service-layer"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# dinix

class: nixos-alike (service layer) | report status: active | runnable CLI: yes (wrapper) | in nixpkgs: no (`dinit` itself yes 0.23.0)

live repo status, read 2026-12-08T04:01:51Z via gh api: `{"how": "gh api", "archived": false, "pushed_at": "2026-12-08T01:13:27Z", "last_commit": "2026-12-08T01:12:31Z", "default_branch": "main", "stars": 19, "fork_of": null, "license": "Apache-2.0"}`

## discovery report entry

- **URLs:** https://github.com/nixidae/dinix, docs https://lillecarl.github.io/dinix/
- Apache-2.0. Last commit 2026-12-08 (GH API).
- "Build dinit service configurations with the NixOS module system", mainly for containers (README).

## deep dive (114-dinix.md, subagent report, URL per claim)

# 114. dinix

Researched 2026-12-08 through `gh api` and raw GitHub contents of https://github.com/nixidae/dinix, the monorepo it is
exported from (https://github.com/nixidae/nixidae), and the docs site. Nothing was cloned, built or run.
Labels: **[code]** means the repository's code, tests or CI show it. **[docs]** means only the README or the docs say
it.

## 1. Overview

- GitHub description: "dinit configured with the NixOS module system" (https://api.github.com/repos/nixidae/dinix)
  [docs].
- README: "Build dinit service configurations with the NixOS module system. dinix renders a services directory, checks
  it with `dinit-check` at build time, and wraps `dinit` so it finds that directory with no arguments. The main use is
  supervising several processes inside one container image built from a Nix closure."
  (https://github.com/nixidae/dinix/blob/main/README.md) [docs].
- Origin: the flake comment says "Work on dinix happens in nixidae, which this repository is exported from"
  (https://github.com/nixidae/dinix/blob/main/flake.nix) [code]. The latest commits are "Lock the sources at nixidae
  <hash>" (commits API) [code]. nixidae has a `josh-export.yml` workflow (https://github.com/nixidae/nixidae/tree/main/.github/workflows)
  [code].
- Docs: https://nixidae.github.io/dinix/ (200), built by `pages.yml` from `dev.nix docs.site`. The README's link
  https://lillecarl.github.io/dinix/ returned 404 on 2026-12-08.

## 2. Design

- Kernel and OS base: none of its own. dinix is a library that produces dinit configurations and wrappers. It does not
  produce an OS (README "Entry point", "Outputs") [docs]. `flake.nix` has `outputs = _: { };` and the comment "dinix is
  a library, called as `import ./. { pkgs; modules; }`" [code].
- Service manager: dinit (https://davmac.org/projects/dinit). `options.nix` has `package` with default `pkgs.dinit`, so
  it uses the caller's nixpkgs dinit (https://github.com/nixidae/dinix/blob/main/options.nix) [code]. The README states
  measurements "against dinit 0.22.1" [docs].
- Module system: `default.nix` calls `lib.evalModules { modules = [ ./options.nix ] ++ modules; specialArgs = { inherit pkgs; }; }`
  (https://github.com/nixidae/dinix/blob/main/default.nix) [code]. This is the nixpkgs module *library* with dinix's own
  option set, not a NixOS system evaluation.
- NixOS relation, Modular Services: dinix implements nixpkgs' portable "modular services" interface. Entries go under
  `system.services.<name>`, and the README says "one module works under systemd, under finit and under dinit". It adds a
  `dinit.*` tree for state dirs, users and raw service settings (README "Modular services") [docs]. The README says
  `tests/collections/modular.nix` and `tests/collections/php-upstream.nix` "run nixpkgs' own modules unmodified" [docs].
- Outputs (README) [docs]:
  - `containerWrapper`: dinit as PID 1 reading services from the store, with no shell or writable root needed.
  - `userWrapper`: dinit, dinit-check, dinitctl and dinit-monitor for an unprivileged user.
  - `verifyConfig`: runs `dinit-check` during the build.
- Init helpers in Rust [code]:
  - `dinix-init`: makes directories and runs `mustExist` checks. The README says it "cannot run a program" [docs].
  - `dinix-boot`: "A VM's first process: mounts what dinit needs, then becomes dinit", driven by a spec Nix writes,
    with `init=/dinix-boot DINIX_SPEC=/dinix-boot.spec` (https://github.com/nixidae/dinix/blob/main/dinix-boot/src/main.rs).
- How a "system" is built and booted: in container mode, build `config.containerWrapper` and use it as the image
  entrypoint. The tests use nix2container and podman (README "Tests") [docs]. In VM mode, `dinix-boot` is the kernel's
  `init=` [code]. Not found: a documented end-user procedure for booting a VM with dinix-boot.
- Service ports [code]: `services/` has modules for openssh, redis, postgres, memcached, nats, mysql (MariaDB),
  prometheus, mailpit, mosquitto, caddy, mongodb, meilisearch, mailhog, garage and kubernetes. Most option surfaces are
  copied from services-flake (README tables) [docs].

## 3. Getting started

From https://github.com/nixidae/dinix/blob/main/README.md [docs]:

```
nix run --file . config.userWrapper -- --user
```

This "serves 'Hello World' on port 8080" from `demo.nix`.

As a library:

```nix
import ./dinix {
  inherit pkgs;
  modules = [ ./my-services.nix ];
}
```

This returns `{ pkgs, lib, eval, options, config }`. Build `config.userWrapper` or `config.containerWrapper`. The
README says "Nothing here does import-from-derivation, so it is safe to evaluate inside a larger configuration."

Tests: `nix build --file ./dev.nix checks`, `nix build --file ./dev.nix collections.redis` (README) [docs].

## 4. Compatibility

- nixpkgs: none pinned for consumers. `default.nix` takes `pkgs ? import <nixpkgs> { }`, so it follows whatever nixpkgs
  the caller passes [code]. The standalone `dev.nix` and tests fetch the nixidae monorepo commit locked in `flake.lock`
  (`nixidae/nixidae` rev `ab326db14814`, 2026-12-08) through `nix/sources.nix` (https://github.com/nixidae/dinix/blob/main/nix/sources.nix)
  [code]. Not found: which nixpkgs branch nixidae itself pins (not read).
- Reuse of a NixOS configuration: only nixpkgs "modular services" (`system.services`) carry over [docs]. Ordinary NixOS
  options (`services.nginx.enable`, `systemd.services.*`, `users.users` with NixOS semantics, and so on) are not part of
  dinix's option set, because `default.nix` evaluates only `options.nix` plus the user's modules [code]. The README
  points to "Issue #15", which "collects what the interface cannot express yet". That link goes to
  https://github.com/Lillecarl/dinix/issues/15, which returned 404 on 2026-12-08 because issues are disabled on the
  exported repo [code].
- Users: `users.files` renders passwd, group, shadow and nsswitch. "No shadow entry can match a password, and there is
  no option to set a hash" (README) [docs].

## 5. Status

- Features: the services and outputs listed in section 2. The README says "each passes in all four test modes" [docs].
- Tests and CI [code], all in nixidae/nixidae because the exported repo has only `pages.yml`
  (https://github.com/nixidae/dinix/tree/main/.github/workflows):
  - `dinix-tests.yml`: scheduled run succeeded on 2026-12-08, 07, 06 and 04, and failed on 2026-12-05
    (https://github.com/nixidae/nixidae/actions/workflows/dinix-tests.yml).
  - `dinix-extended.yml`: failed on every run from 2026-12-06 to 2026-12-08
    (https://github.com/nixidae/nixidae/actions/workflows/dinix-extended.yml). Open issue #1792 is titled
    "CI: dinix-extended.yml is red on main".
- Documented limitations (README) [docs]:
  - "dinit always exits 0", so a failed service reads as success under `restartPolicy: OnFailure`, in Jobs, or for
    `docker run` callers.
  - "dinit does not rotate `logfile`".
  - "dinit exits 1 at startup when it cannot create this socket" on a read-only root.
  - A postgres image needs `/bin/sh`.
  - postgres `createDatabase`, `initialDatabases` and `initialScript` are not ported.
- Open dinix issues in nixidae [code] (https://github.com/nixidae/nixidae/issues):
  - #1509 "container tests cannot run podman in a vivarium container guest".
  - #1506 "kubernetes collection fails under load".
  - #1430 "Upstream: static builds of dinit and s6-portable-utils are broken in nixpkgs".
  - #1433 "A TUI for dinit".
  - #1434 "Port services from services-flake".
  - Search counts: 22 open issues matching "dinix", 10 with "dinix" in the title.
- Latest commit: 2026-12-08T01:12:31Z "Lock the sources at nixidae ab326db14814" (commits API) [code].
- Commits: 627. Contributors: 1 (Lillecarl, 627) (contributors API) [code]. First commit 2025-09-14 [code].
- Issues and pull requests on `nixidae/dinix`: both disabled (`has_issues: false`, `has_pull_requests: false`). The
  pulls API returns 404 and there are 0 search hits [code]. Open dinix PRs in nixidae: 0 [code]. Stars 19, forks 2
  [code].

## 6. License

- Apache-2.0 (https://github.com/nixidae/dinix/blob/main/LICENSE, repo API) [code]. nixidae/nixidae is also Apache-2.0
  (repo API) [code].

## 7. Fit

- Suits, per its docs: "supervising several processes inside one container image built from a Nix closure", including
  Kubernetes-style read-only-root containers. It also suits running the same nixpkgs modular-service modules under
  dinit, and running services as an unprivileged user with `userWrapper` (README) [docs].
- Does not suit, per its docs: jobs or callers that need a non-zero exit when a service fails ("dinit always exits 0"),
  or password logins without mounting a real shadow file (README) [docs]. It is not a NixOS replacement. It has no
  kernel, bootloader or system activation of its own, and ordinary NixOS options do not apply [code].

## Gaps

- I did not read nixidae's own nixpkgs pin.
- The rendered docs site was only confirmed to load (200). Its pages were not read in full; the README was the main
  source.
- I did not check "all four test modes" against the test matrix.
- Issue #15 and issue #12 cited by the README are unreachable at their linked URLs, so their contents are not found.
- The 2026-12-05 dinix-tests failure was not investigated.
