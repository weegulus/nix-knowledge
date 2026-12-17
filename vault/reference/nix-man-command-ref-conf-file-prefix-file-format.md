---
source: cairns/nix-man-command-ref-conf-file-prefix-file-format.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-conf-file-prefix-file-format

> nix 2.35.6+jobserver (live) manual, command-ref/conf-file-prefix.md: File format -- Configuration files consist of `name = value` pairs, one per line.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/conf-file-prefix.md`
url: https://nix.dev/manual/nix/latest/command-ref/conf-file-prefix.html

### File format

Configuration files consist of `name = value` pairs, one per line.
Comments start with a `#` character.

Example:

```
keep-outputs = true       # Nice for developers
keep-derivations = true   # Idem
```

Other files can be included with a line like `include <path>`, where `<path>` is interpreted relative to the current configuration file.
A missing file is an error unless `!include` is used instead.

A configuration setting usually overrides any previous value.
However, for settings that take a list of items, you can prefix the name of the setting by `extra-` to *append* to the previous value.

For instance,

```
substituters = a b
extra-substituters = c d
```

defines the `substituters` setting to be `a b c d`.

Unknown option names are not an error, and are simply ignored with a warning.

## Related cairns

- [[nix-reference]]
