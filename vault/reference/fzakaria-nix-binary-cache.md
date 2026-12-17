---
source: cairns/fzakaria-nix-binary-cache.md
tags: [nix, binary-cache, narinfo, nar, s3, gcs, substituters, fzakaria]
type: reference
status: migrated
verified: 2026-09-01
---

# fzakaria-nix-binary-cache

> The Nix binary cache HTTP protocol reverse-engineered from cache.nixos.org: narinfo fields, NAR, nixbase32, and /nix-cache-info's StoreDir (why a custom store dir cannot use the public cache), plus S3/GCS self-hosting and a census showing the public cache has never been GC'd.

**Provenance: distilled from posts on fzakaria.com read 2026-09-01. Claims are the AUTHOR'S, not verified against a running system or upstream source. A lead, not a finding -- re-verify before acting. URLs in [[fzakaria-blog-index]].** The 2021 protocol description predates current nix by years -- re-curl a narinfo before relying on field names.

## The protocol

Ref: /2021/08/12/a-nix-binary-cache-specification (the author turned it into an OpenAPI spec because the manual just points at nix-serve, a Perl CGI script in Eelco's personal repo)

- Take the 32-char hash part of a store path and GET `https://cache.nixos.org/<hash>.narinfo` (`content-type: text/x-nix-narinfo`).
- That file names `URL: nar/<filehash>.nar.xz`, plus `Compression`, `FileHash`, `FileSize`, `NarHash`, `NarSize`, `References`, `Deriver`, `Sig`.
- `FileHash` is the hash of the compressed NAR; `NarHash` is the hash after `unxz`. Both verifiable with `nix-hash --type sha256 --flat --base32`.
- **Everything in Nix is nixbase32**, to fit POSIX path limits. `sha256sum` has no base32 option, which is why the tooling feels awkward.
- NAR exists because ordinary archive formats are not reproducible (they record mtimes). Extract one with `nix-store --restore`.
- `/nix-cache-info` gives `StoreDir`, `WantMassQuery`, `Priority`. **StoreDir is the important one:** the store directory is baked into every build recipe, so a different store dir cannot use the public cache at all. That single fact is the root of the relocatability work in [[fzakaria-relocatable-nix]].
- `References` is immediate deps only. Running the thing needs the full transitive runtime closure.

## Self-hosting

Refs: /2020/07/15/setting-up-a-nix-s3-binary-cache, /2021/06/22/...-gcs-binary-cache

S3 works natively: `nix-store --generate-binary-cache-key`, `nix sign-paths --key-file`, `nix copy --to s3://bucket`, then add to `substituters` + `trusted-public-keys`. GCS works too because it is S3-API-compatible -- `s3://bucket?endpoint=https://storage.googleapis.com&profile=gcp` with an HMAC key. The author's stated pain points: no programmatic way to edit `nix.conf`, and a single shared private key is uncomfortable with multiple contributors.

Multi-user daemon friction (/2025/07/02/nix-s3-multi-user-woes): the daemon runs as root, so AWS creds have to land in `/root/.aws/credentials`; some commands use the user and others the daemon, which is nasty with short-lived STS tokens. `--accept-flake-config` skips the `nixConfig` prompt in CI. The author is openly unconvinced the multi-user default was the right call for single-human laptops.

## A concurrency measurement worth copying

Ref: /2021/08/10/investigating-hydration-times-with-nix

A colleague hypothesised that `max-jobs 0` (to force cache-only) also serialises DOWNLOADS. The author built a synthetic 1GiB two-derivation test, pushed to Cachix, timed it both ways -- and **could not reproduce it**. The negative result was published, naming `http-connections` (default 25) as the knob that actually governs substituter concurrency. See [[fzakaria-method]].

## The cache is forever

Ref: /2026/08/14/nixpkgs-multiverse-fast-mode

While building the multiverse index the author ran a census of every indexed historical path: as of 2026-08-14 the author reports **all 271,187 of them still live**, about 14.8 TB, back to 2013, same signing key. The NixOS infra has never garbage collected the binary cache -- it is an S3 bucket that only grows. Everything in [[nixpkgs-multiverse]] depends on that continuing to be true.

## Related cairns

- [[fzakaria-blog-index]]
- [[fzakaria-nix-store-internals]]
- [[fzakaria-nix-sandbox-hidden-input]]
- [[fzakaria-relocatable-nix]]
- [[nixpkgs-multiverse]]
