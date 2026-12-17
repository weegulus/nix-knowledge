---
source: cairns/nixpkgs-man-languages-frameworks-php-overriding-php-packages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-php-overriding-php-packages

> nixpkgs manual, languages-frameworks/php.section.md: Overriding PHP packages -- `php-packages.nix` form a scope, allowing us to override the packages defined within.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/php.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-php-user-guide-overriding-packages

### Overriding PHP packages {#ssec-php-user-guide-overriding-packages}

`php-packages.nix` form a scope, allowing us to override the packages defined
within. For example, to apply a patch to a `mysqlnd` extension, you can
pass an overlay-style function to `php`’s `packageOverrides` argument:

```nix
php.override {
  packageOverrides = final: prev: {
    extensions = prev.extensions // {
      mysqlnd = prev.extensions.mysqlnd.overrideAttrs (attrs: {
        patches = attrs.patches or [ ] ++ [
          # ...
        ];
      });
    };
  };
}
```

## Related cairns

- [[nix-reference]]
