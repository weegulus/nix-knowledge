---
source: cairns/nixpkgs-man-hooks-nodejs-install-manuals.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-nodejs-install-manuals

> nixpkgs manual, hooks/nodejs-install-manuals.section.md: nodejsInstallManuals -- Detects manuals in Node.js packages, and attempts to install them in standard locations.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/nodejs-install-manuals.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#nodejs-install-manuals

# nodejsInstallManuals {#nodejs-install-manuals}

Detects manuals in Node.js packages, and attempts to install them in standard locations.
This detection is done by inspecting the package.json of the project and finding any entries
with type `man`.


There are no ways currently to configure this hook.

## Related cairns

- [[nix-reference]]
