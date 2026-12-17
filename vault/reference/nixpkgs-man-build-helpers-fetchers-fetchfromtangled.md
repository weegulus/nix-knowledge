---
source: cairns/nixpkgs-man-build-helpers-fetchers-fetchfromtangled.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-fetchers-fetchfromtangled

> nixpkgs manual, build-helpers/fetchers.chapter.md: `fetchFromTangled` -- This is to be used with tangled repositories.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/fetchers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#fetchfromtangled

## `fetchFromTangled` {#fetchfromtangled}

This is to be used with tangled repositories. `fetchFromTangled` works with
very similar arguments to `fetchFromGithub`. However, instead of a `owner` and
`repo`, a `did` argument is expected.

```nix
fetchFromTangled {
  did = "did:plc:jj6ajj6duxnlthwtnob4qyuv"; # tranquil.farm/tranquil-pds
  tag = "v6.6.0";
  hash = "sha256-cfTsjmK/IMqT5kMKOGpwwWbBlvtrCDOerUJJ8AVI3kY=";
}
```

## Related cairns

- [[nix-reference]]
