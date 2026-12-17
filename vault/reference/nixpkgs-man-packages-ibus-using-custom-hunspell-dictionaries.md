---
source: cairns/nixpkgs-man-packages-ibus-using-custom-hunspell-dictionaries.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-ibus-using-custom-hunspell-dictionaries

> nixpkgs manual, packages/ibus.section.md: Using custom hunspell dictionaries -- The IBus engine is based on `hunspell` to support completion in many languages.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/ibus.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-ibus-typing-booster-customize-hunspell

## Using custom hunspell dictionaries {#sec-ibus-typing-booster-customize-hunspell}

The IBus engine is based on `hunspell` to support completion in many languages. By default, the dictionaries `de-de`, `en-us`, `fr-moderne` `es-es`, `it-it`, `sv-se` and `sv-fi` are in use. To add another dictionary, the package can be overridden like this:

```nix
ibus-engines.typing-booster.override {
  langs = [
    "de-at"
    "en-gb"
  ];
}
```

_Note: each language passed to `langs` must be an attribute name in `pkgs.hunspellDicts`._

## Related cairns

- [[nix-reference]]
