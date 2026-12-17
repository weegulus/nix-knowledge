+++
name = "nix-alt-sixos"
description = "sixos -- nixos-alike, last commit 2026-10-28"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-alt", "nix-alternative", "nixos-alike"]
related = ["nix-reference", "nix-implementations"]
status = "active"
verified = "2026-12-08"
+++

# sixos

class: nixos-alike | report status: active | runnable CLI: n/a | in nixpkgs: no

live repo status, read 2026-12-08T04:01:38Z via forgejo api: `{"how": "forgejo api", "archived": false, "updated_at": "2026-10-28T23:28:16+01:00", "default_branch": "master", "stars": 136}`

## discovery report entry

- **URLs:** https://codeberg.org/amjoseph/sixos, demo https://codeberg.org/amjoseph/six-demo, talk https://media.ccc.de/v/38c3-sixos-a-nix-os-without-systemd, Discourse https://discourse.nixos.org/t/sixos-a-nix-os-without-systemd/58141
- Nix. Codeberg API last commit 2026-10-28 "AGENTS.md: update", 136 stars.
- s6 replaces systemd. infuse.nix (https://codeberg.org/amjoseph/infuse.nix, v2.7 2026-10-25) replaces NixOS modules with "a more package-like approach". ownerboot (https://codeberg.org/amjoseph/ownerboot, 2026-06-26) handles boot.
- Built on nixpkgs; first public release at 38C3 (Discourse).
- **Mirrors and derivatives:** GitHub mirror https://github.com/G-structure/sixos (GPL-3.0 in that copy, 2025-07-03). https://github.com/MaezrFulldive/sixos-laptop (installer guide).
