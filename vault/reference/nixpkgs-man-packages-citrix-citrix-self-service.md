---
source: cairns/nixpkgs-man-packages-citrix-citrix-self-service.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-citrix-citrix-self-service

> nixpkgs manual, packages/citrix.section.md: Citrix Self-service -- The self-service is an application for managing Citrix desktops and applications.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/citrix.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-citrix-selfservice

## Citrix Self-service {#sec-citrix-selfservice}

The [self-service](https://support.citrix.com/article/CTX200337) is an application for managing Citrix desktops and applications. Please note that this feature only works with at least `citrix_workspace_20_06_0` and later versions.

To set this up, you first have to [download the `.cr` file from the Netscaler Gateway](https://its.uiowa.edu/support/article/102186). After that, you can configure the `selfservice` like this:

```ShellSession
$ storebrowse -C ~/Downloads/receiverconfig.cr
$ selfservice
```

## Related cairns

- [[nix-reference]]
