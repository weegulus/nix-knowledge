---
source: cairns/nixpkgs-man-languages-frameworks-perl-cross-compiling-modules.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-perl-cross-compiling-modules

> nixpkgs manual, languages-frameworks/perl.section.md: Cross-compiling modules -- Nixpkgs has experimental support for cross-compiling Perl modules.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/perl.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-perl-cross-compilation

### Cross-compiling modules {#ssec-perl-cross-compilation}

Nixpkgs has experimental support for cross-compiling Perl modules. In many cases, it will just work out of the box, even for modules with native extensions. Sometimes, however, the Makefile.PL for a module may (indirectly) import a native module. In that case, you will need to make a stub for that module that will satisfy the Makefile.PL and install it into `lib/perl5/site_perl/cross_perl/${perl.version}`. See the `postInstall` for `DBI` for an example.

## Related cairns

- [[nix-reference]]
