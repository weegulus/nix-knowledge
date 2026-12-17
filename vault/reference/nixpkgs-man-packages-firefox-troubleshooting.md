---
source: cairns/nixpkgs-man-packages-firefox-troubleshooting.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-firefox-troubleshooting

> nixpkgs manual, packages/firefox.section.md: Troubleshooting -- If add-ons are marked as broken or the signature is invalid, make sure you have Firefox ESR installed.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/firefox.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-firefox-troubleshooting

## Troubleshooting {#sec-firefox-troubleshooting}
If add-ons are marked as broken or the signature is invalid, make sure you have Firefox ESR installed. Normal Firefox does not provide the ability anymore to disable signature verification for add-ons; thus, Nix add-ons get disabled by the normal Firefox binary.

If add-ons do not appear installed despite being defined in your nix configuration file, reset the local add-on state of your Firefox profile by clicking `Help -> More Troubleshooting Information -> Refresh Firefox`. This can happen if you switch from manual add-on mode to nix add-on mode and then back to manual mode and then again to nix add-on mode.

## Related cairns

- [[nix-reference]]
