---
source: cairns/nixpkgs-man-build-helpers-testers-manual-compliance-items.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-testers-manual-compliance-items

> nixpkgs manual, build-helpers/testers.chapter.md: Manual compliance items -- The following compliance items are not yet automated and must be verified manually when implementing a new modular service integration.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#tester-modularServiceCompliance-manual

### Manual compliance items {#tester-modularServiceCompliance-manual}

The following compliance items are not yet automated and must be verified manually when implementing a new modular service integration.

- **Failing assertions prevent deployment.**
  A service with `assertions = [{ assertion = false; message = "..."; }]` must cause the deployment to fail.
  The mechanism is integration-specific (e.g., NixOS checks assertions during `system.build.toplevel` evaluation).

- **Warnings are visible to the user.**
  A service with `warnings = [ "..." ]` must surface the warning to the user.
  On NixOS these are `builtins.warn` messages emitted during evaluation.

[file system object]: https://nix.dev/manual/nix/latest/store/file-system-object

## Related cairns

- [[nix-reference]]
