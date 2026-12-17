---
source: cairns/nixpkgs-man-packages-citrix-custom-certificates.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-citrix-custom-certificates

> nixpkgs manual, packages/citrix.section.md: Custom certificates -- The `Citrix Workspace App` in `nixpkgs` trusts several certificates from the Mozilla database by default.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/citrix.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-citrix-custom-certs

## Custom certificates {#sec-citrix-custom-certs}

The `Citrix Workspace App` in `nixpkgs` trusts several certificates [from the Mozilla database](https://curl.haxx.se/docs/caextract.html) by default. However, several companies using Citrix might require their own corporate certificate. On distros with imperative packaging, these certs can be stored easily in [`$ICAROOT`](https://citrix.github.io/receiver-for-linux-command-reference/), however, this directory is a store path in `nixpkgs`. To work around this issue, the package provides a simple mechanism to add custom certificates without rebuilding the entire package using `symlinkJoin`:

```nix
with import <nixpkgs> { config.allowUnfree = true; };
let
  extraCerts = [
    ./custom-cert-1.pem
    ./custom-cert-2.pem # ...
  ];
in
citrix_workspace.override { inherit extraCerts; }
```

## Related cairns

- [[nix-reference]]
