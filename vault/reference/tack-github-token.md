---
source: cairns/tack-github-token.md
tags: [tack, github, token, nixConfTokens, access-tokens, rate-limit, graphql, drift]
type: reference
status: migrated
verified: 2026-08-31
---

# tack-github-token

> Without a GitHub token, tack (manic-systems/tack) does not just warn: it reports wrong drift, calling a plainly-ahead nixpkgs 'diverged'. The graphql compare is token-only, an auth failure skips the REST fallback, and the shallow git DAG fetch it falls back to is capped. The nixConfTokens module option is only a permission flag and carries no token.

Measured against tack at commit 62a67545 (source read in the store: `fetch/auth.rs`, `fetch/http.rs`, `fetch/github.rs`, `fetch/compare_planner.rs`, `fetch/git/dag.rs`, `nix/module.nix`), 2026-08-31. `tack look` was run with and without a token and the outputs diffed, then run again with only the nix.conf scrape and with `GITHUB_TOKEN` and `GH_TOKEN` both verified unset.

The symptom is two warning lines on `tack look` / `tack update`:

```
tack: auth: github.com: no usable credentials
tack: no GitHub token; rev comparison falls back to commit lookup plus git DAG compare
(set GITHUB_TOKEN or GH_TOKEN, or opt into nix.conf access-tokens with TACK_NIX_CONF_TOKENS=1)
```

**It is not cosmetic noise. The answers are wrong.** Same repo, same moment, with and without a token: nixpkgs `83199d0 -> d2f6794` was reported as `diverged` without a token and `ahead` with one. A second input, `64fe2a7 -> 80370ea`, was reported as `unverified` without a token and `ahead` with one. nixpkgs was plainly ahead; unauthenticated tack called it `diverged`.

## Why it degrades so badly (tack @62a67545)

1. `http.rs:172` `github_graphql` calls `with_credential_fallback("github.com", false, ...)`. That `false` is `allow_anon`. With no token, `run_credentials` (`auth.rs:341`) hits `if !allow_anon { return Err(...) }` and never even tries an anonymous request. You get `FetchError::Auth { "github.com: no usable credentials" }`.
2. `compare_planner.rs` `compare_github` only falls through to the REST compare on `Ok(None)` or `Err(NotFound)`. An `Auth` error returns `Err` immediately, so the REST compare is skipped too.
3. `execute()` then hits `Err(err) => fallback_dag(job, Some(err))`.
4. `fallback_dag` does a real shallow git fetch, and it is bounded: `DEFAULT_DEEPEN_ROUNDS = 3`, `PACK_BYTE_LIMIT = 64 * 1024 * 1024` (`fetch/git/dag.rs:57-59`).

On a repo that moves thousands of commits between unstable bumps, that shallow window never reaches the merge base, so neither rev looks like an ancestor of the other and `CompareStatus::from_ancestry(false, false)` is `Diverged`. `unverified` is the `ui.rs:554` label for `status = None` while `expected = true`, i.e. the DAG walk gave up entirely.

(The shallow-window-causes-Diverged link is inference: the bound is read from source and the symptom fits exactly, but the fetch was not instrumented to prove that specific causal step.)

Side effect: every unauthenticated `tack look` does shallow git fetches against GitHub instead of one graphql call. It is slower, and it eats the anonymous REST rate limit.

## `nixConfTokens` is a permission flag, not a token

Copying `nixConfTokens = true;` from someone's config does nothing on its own. The module's entire config body for it:

```nix
environment.sessionVariables = lib.mkIf cfg.nixConfTokens {
  TACK_NIX_CONF_TOKENS = "1";
};
```

That is all. It grants permission to read `access-tokens` out of nix.conf. If nix.conf has no `access-tokens` (`nix config show` prints `access-tokens =` empty), the flag flips a switch onto an empty list and the warning persists.

## tack's credential order (`fetch/auth.rs`)

`token_for_host(host)`:

1. env, **ungated**: `GITHUB_TOKEN` then `GH_TOKEN` for github.com; `GITLAB_TOKEN` for gitlab.com.
2. otherwise `nix_conf_tokens()`, which is gated on `TACK_NIX_CONF_TOKENS` being truthy (anything but empty/`0`/`false`/`no`/`off`).

The nix.conf scrape reads `/etc/nix/nix.conf`, `<config_dir>/nix/nix.conf`, and everything in `$NIX_USER_CONF_FILES`; follows `!include` (stripping a leading `?`) to depth 16; and only takes lines keyed `access-tokens` or `extra-access-tokens`, later lines winning. See [[nix-conf-include]] for the nix-side mechanics, which are not symmetric with tack's.

## A working wiring (verified 2026-08-31)

- A file whose content is one line, `access-tokens = github.com=<token>`, kept outside the world-readable store. It must be readable by the user running tack, so the file's owner is load-bearing.
- `nix.extraOptions` with an `!include` of that file's path, plus `programs.tack.enable = true`, `nixConfTokens = true`, and, if a newer build than nixpkgs' is wanted, an explicit `package`. nixpkgs pins the v1.0.1 tag, which predates `tack update --exclude`. See [[version-attr-is-not-the-rev]].
- `programs.tack.enable` installs `cfg.package` itself, so a separate `environment.systemPackages` entry for it is redundant.
- Do not `imports` the tack flake's nixosModule when nixpkgs already ships one: two modules for the same program conflict. See [[nixpkgs-ships-the-module]].

Checks after activation: `/etc/nix/nix.conf` has the `!include` line, and `nix config show` prints `access-tokens = github.com=<redacted>`.

## Proving it without a relogin

`nixConfTokens` delivers the flag via `environment.sessionVariables`, which only reaches a shell at login (`/etc/profile` sources a hardcoded set-environment store path). So any activation leaves already-open shells without it, whatever rebuild command was used. You do not have to log out to prove the chain: set `TACK_NIX_CONF_TOKENS=1` in the environment for the one `tack look` command. Run with `GITHUB_TOKEN` and `GH_TOKEN` both verified unset in that same shell, this is a real proof that the nix.conf `!include` -> scraper path works rather than an env var sneaking in.

## TLS trust and token exposure

The token travels over tack's own TLS stack, not nix's. Tested at tack `8573f1f` (2026-10-21): it has no TLS configuration at all, so `SSL_CERT_FILE` and `NIX_SSL_CERT_FILE` change nothing, and trust comes from the `webpki-roots` and `rustls-webpki` versions in its `Cargo.lock` (1.0.7 and 0.103.13 there). That build completed a TLS handshake against a chain from a CA that other trust stores had distrusted. The consequence for a token is that its scope is what a network attacker with a certificate from a mistrusted CA would get, so prefer a narrow token (a fine-grained read-only PAT) over a general OAuth token. The real fix for trust-store problems is a tack lockfile bump upstream.

## Related cairns

- [[nix-conf-include]]
- [[tack-inputs]]
- [[nixpkgs-ships-the-module]]
- [[version-attr-is-not-the-rev]]
- [[restock-repo-trap]]
