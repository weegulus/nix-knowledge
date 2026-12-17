---
source: cairns/nixpkgs-man-hooks-perl.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-perl

> nixpkgs manual, hooks/perl.section.md: Perl -- Adds the `lib/perl5/site_perl` subdirectory of each build input to the `PERL5LIB` environment variable.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/perl.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#setup-hook-perl

# Perl {#setup-hook-perl}

Adds the `lib/perl5/site_perl` subdirectory of each build input to the `PERL5LIB` environment variable.
The hook applies when `perl` is in `buildInputs`.

## Related cairns

- [[nix-reference]]
