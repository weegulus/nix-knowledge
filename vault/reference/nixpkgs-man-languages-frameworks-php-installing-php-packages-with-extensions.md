---
source: cairns/nixpkgs-man-languages-frameworks-php-installing-php-packages-with-extensions.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-php-installing-php-packages-with-extensions

> nixpkgs manual, languages-frameworks/php.section.md: Installing PHP packages with extensions -- All interactive tools use the PHP package you get them from, so all packages at `php.packages.*` use the `php` package with its default extensions.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/php.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-php-user-guide-installing-packages-with-extensions

### Installing PHP packages with extensions {#ssec-php-user-guide-installing-packages-with-extensions}

All interactive tools use the PHP package you get them from, so all
packages at `php.packages.*` use the `php` package with its default
extensions. Sometimes this default set of extensions isn't enough and
you may want to extend it. A common case of this is the `composer`
package: a project may depend on certain extensions and `composer`
won't work with that project unless those extensions are loaded.

Example of building `composer` with additional extensions:

```nix
(php.withExtensions (
  { all, enabled }:
  enabled
  ++ (with all; [
    imagick
    redis
  ])
)).packages.composer
```

## Related cairns

- [[nix-reference]]
