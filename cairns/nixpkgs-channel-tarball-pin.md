+++
name = "nixpkgs-channel-tarball-pin"
description = "Pinning nixpkgs to the channels.nixos.org tarball instead of a GitHub archive: the channel tarball ships flake.nix, so flake-shaped consumers keep working; plain import of nixpkgs has no nixosSystem."
type = "reference"
tags = ["nixpkgs", "channels", "pinning", "flake", "tarball"]
related = []
status = "migrated"
verified = 2026-07-21
+++

Evaluated 2026-07-21: pin nixpkgs as a channel tarball (`https://channels.nixos.org/<channel>/nixexprs.tar.xz`) instead of a `github:NixOS/nixpkgs/<channel>` archive. This note records what was checked and what the swap does and does not change.

## Does the swap break the flake shape?

`nixpkgs.lib.nixosSystem` only exists on the **flake** output of nixpkgs. Confirmed: a plain `(import nixpkgs {}).lib` has no `nixosSystem`. If a channel tarball were flakeless, anything that uses `inputs.nixpkgs.lib` or `inputs.nixpkgs.lib.nixosSystem`, and every child input that does `follows = "nixpkgs"`, would receive a bare path where a flake is expected and break.

It does not break. The real nixos-unstable channel tarball of that day was streamed and listed (`nixos-26.11pre1037713.241313f4e8e5`, reached through `channels.nixos.org/nixos-unstable/nixexprs.tar.xz`, which redirects to `releases.nixos.org/...`). It ships `flake.nix` at its root. Modern channel tarballs are near-full tree exports (`.github/`, `.devcontainer/`, `.git-revision`, `flake.nix`). A pin tool that evaluates the tarball as a flake therefore keeps `.lib.nixosSystem` and all `follows` working.

## What a channel tarball is

- The channel branch is only advanced by Hydra after the channel tests pass, so `github:NixOS/nixpkgs/nixos-unstable` and the `channels.nixos.org/nixos-unstable` tarball point at the same green revision.
- The tarball also carries `programs.sqlite`, the database the channel-based command-not-found handler uses. A flake-based system that uses a prebuilt nix-index database for command lookup does not need it.
- Commonly claimed benefits, not independently measured here: roughly 12 MB smaller fetch (xz against GitHub's gzip codeload archive), and no GitHub throttling because channels.nixos.org is a CDN while codeload is rate limited.

## Checking a swap before committing it

To prove the toplevel is unchanged: copy the pin files to a scratch directory, repoint nixpkgs at the channel tarball there, re-lock in the copy, build the system derivation against it, and diff the two `system.build.toplevel` drvPaths. Do not edit the live lock without this check.

Verdict of the evaluation: the swap is safe but lateral for a flake-based system that has its own flake-era command-not-found replacement, since the branch and the tarball are the same revision.
