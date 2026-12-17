+++
name = "nix-builtin-placeholder"
description = "builtins.placeholder -- Return an output placeholder string for the specified *output* that will be substituted by the corresponding output path at build time."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-placeholder", "lib-placeholder"]
related = ["nix-reference", "nix-lib-placeholder"]
status = "active"
verified = "2026-12-08"
+++

# builtins.placeholder

`builtins.placeholder output` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Return an
[output placeholder string](https://nix.dev/manual/nix/latest/store/derivation/index.html#output-placeholder)
for the specified *output* that will be substituted by the corresponding
[output path](https://nix.dev/manual/nix/latest/glossary.html#gloss-output-path)
at build time.

Typical outputs would be `"out"`, `"bin"` or `"dev"`.

## doc (lix 2.95.4, lix 2.96.0)

Return a placeholder string for the specified *output* that will be
substituted by the corresponding output path at build time. Typical
outputs would be `"out"`, `"bin"` or `"dev"`.

## noogle

https://noogle.dev/f/builtins/placeholder/

aliases: `lib.placeholder`
