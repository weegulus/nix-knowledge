+++
name = "nix-man-advanced-topics-post-build-hook"
description = "nix 2.35.6+jobserver (live) manual, advanced-topics/post-build-hook.md: Implementation Caveats -- Here we use the post-build hook to upload to a binary cache."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/advanced-topics/post-build-hook.md`
url: https://nix.dev/manual/nix/latest/advanced-topics/post-build-hook.html

# Implementation Caveats

Here we use the post-build hook to upload to a binary cache. This is a
simple and working example, but it is not suitable for all use cases.

The post build hook program runs after each executed build, and blocks
the build loop. The build loop exits if the hook program fails.

Concretely, this implementation will make Nix slow or unusable when the
internet is slow or unreliable.

A more advanced implementation might pass the store paths to a
user-supplied daemon or queue for processing the store paths outside of
the build loop.
