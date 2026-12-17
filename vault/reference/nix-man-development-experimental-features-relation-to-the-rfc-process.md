---
source: cairns/nix-man-development-experimental-features-relation-to-the-rfc-process.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-experimental-features-relation-to-the-rfc-process

> nix 2.35.6+jobserver (live) manual, development/experimental-features.md: Relation to the RFC process -- Experimental features and RFCs both allow approaching substantial changes while minimizing the risk.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/experimental-features.md`
url: https://nix.dev/manual/nix/latest/development/experimental-features.html

# Relation to the RFC process

Experimental features and [RFCs](https://github.com/NixOS/rfcs/) both allow approaching substantial changes while minimizing the risk.
However they serve different purposes:

- An experimental feature enables developers to iterate on and deliver a new idea without committing to it or requiring a costly long-running fork.
  It is primarily an issue of *implementation*, targeting Nix developers and early testers.
- The goal of an RFC is to make explicit all the implications of a change:
  Explain why it is wanted, which new use-cases it enables, which interface changes it requires, etc.
  It is primarily an issue of *design* and *communication*, targeting the broader community.

This means that experimental features and RFCs are orthogonal mechanisms, and can be used independently or together as needed.

## Related cairns

- [[nix-reference]]
