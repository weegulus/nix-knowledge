---
source: cairns/nixpkgs-man-languages-frameworks-javascript-use-the-project-primes-node-js-version.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-javascript-use-the-project-primes-node-js-version

> nixpkgs manual, languages-frameworks/javascript.section.md: Use the project's Node.js version -- It is often not documented which Node.js version the project uses, but if it is, use the same version when packaging.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/javascript.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#javascript-upstream-node-version

### Use the project's Node.js version {#javascript-upstream-node-version}

It is often not documented which Node.js version the project uses, but if it is, use the same version when packaging.

This can be a problem if the project uses the latest and greatest and you are trying to use an earlier version of Node.js.
Some cryptic errors regarding V8 may appear.

## Related cairns

- [[nix-reference]]
