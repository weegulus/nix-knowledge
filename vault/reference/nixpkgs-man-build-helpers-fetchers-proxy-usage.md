---
source: cairns/nixpkgs-man-build-helpers-fetchers-proxy-usage.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-fetchers-proxy-usage

> nixpkgs manual, build-helpers/fetchers.chapter.md: Proxy usage -- Nixpkgs fetchers can make use of a http(s) proxy.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/fetchers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-fetchers-proxy

## Proxy usage {#sec-pkgs-fetchers-proxy}

Nixpkgs fetchers can make use of a http(s) proxy. Each fetcher will automatically inherit proxy-related environment variables (`http_proxy`, `https_proxy`, etc) via [impureEnvVars](https://nixos.org/manual/nix/stable/language/advanced-attributes#adv-attr-impureEnvVars).

The environment variable `NIX_SSL_CERT_FILE` is also inherited in fetchers, and can be used to provide a custom certificate bundle to fetchers. This is usually required for a https proxy to work without certificate validation errors.

To use a temporary Tor instance as a proxy for fetching from `.onion` addresses, add `nativeBuildInputs = [ tor.proxyHook ];` to the fetcher parameters.

[]{#fetchurl}

## Related cairns

- [[nix-reference]]
