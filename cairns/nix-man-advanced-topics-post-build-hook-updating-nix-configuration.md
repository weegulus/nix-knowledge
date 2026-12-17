+++
name = "nix-man-advanced-topics-post-build-hook-updating-nix-configuration"
description = "nix 2.35.6+jobserver (live) manual, advanced-topics/post-build-hook.md: Updating Nix Configuration -- Edit `/etc/nix/nix.conf` to run our hook, by adding the following configuration snippet at the end: post-build-hook = /etc/nix/upload-to-cache.sh Then, resta..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/advanced-topics/post-build-hook.md`
url: https://nix.dev/manual/nix/latest/advanced-topics/post-build-hook.html

# Updating Nix Configuration

Edit `/etc/nix/nix.conf` to run our hook, by adding the following
configuration snippet at the end:

    post-build-hook = /etc/nix/upload-to-cache.sh

Then, restart the `nix-daemon`.
