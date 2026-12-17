+++
name = "nixpkgs-man-hooks-installshellfiles"
description = "nixpkgs manual, hooks/installShellFiles.section.md: `installShellFiles` -- This hook adds helpers that install artifacts like executable files, manpages and shell completions."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/installShellFiles.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#installshellfiles

# `installShellFiles` {#installshellfiles}

This hook adds helpers that install artifacts like executable files, manpages
and shell completions.

It exposes the following functions that can be used from your `postInstall`
hook:
