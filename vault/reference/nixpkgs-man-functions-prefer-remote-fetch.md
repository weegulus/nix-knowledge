---
source: cairns/nixpkgs-man-functions-prefer-remote-fetch.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-functions-prefer-remote-fetch

> nixpkgs manual, functions/prefer-remote-fetch.section.md: prefer-remote-fetch overlay -- `prefer-remote-fetch` is an overlay that downloads sources on a remote builder.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/functions/prefer-remote-fetch.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-prefer-remote-fetch

# prefer-remote-fetch overlay {#sec-prefer-remote-fetch}

`prefer-remote-fetch` is an overlay that downloads sources on a remote builder. This is useful when the evaluating machine has a slow upload while the builder can fetch faster, directly from the source. To use it, put the following snippet as a new overlay:

```nix
self: super: (super.prefer-remote-fetch self super)
```

A full configuration example that sets the overlay up for your own account could look like this

```ShellSession
$ mkdir ~/.config/nixpkgs/overlays/
$ cat > ~/.config/nixpkgs/overlays/prefer-remote-fetch.nix <<EOF
  self: super: super.prefer-remote-fetch self super
EOF
```

## Related cairns

- [[nix-reference]]
