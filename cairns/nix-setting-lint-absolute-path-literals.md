+++
name = "nix-setting-lint-absolute-path-literals"
description = "nix.conf setting lint-absolute-path-literals -- Controls handling of absolute path literals (paths starting with `/`) and home path literals (paths starting with `~/`)."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-lint-absolute-path-literals"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: lint-absolute-path-literals

`lint-absolute-path-literals = ...` in nix.conf, `--lint-absolute-path-literals` / `--option lint-absolute-path-literals ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `"ignore"` |  |
| nix 2.36.0 | yes | `"ignore"` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `"ignore"` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `"ignore"` |  |
| nixdram 2.36.0-4 | yes | `"ignore"` |  |
| nixsuper 2.35.0pre-b327961 | yes | `"ignore"` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Controls handling of absolute path literals (paths starting with `/`) and home path literals (paths starting with `~/`).

- `ignore`: Ignore without warning (default)
- `warn`: Emit a warning about non-portability
- `fatal`: Treat as a parse error

It is true that some files are more difficult to reference with relative paths,
because they would require lots of `../../..` upward traversing to reach them.
But firstly, it is probably not a good idea to reference these files ---
such paths often make Nix expressions less portable and reproducible,
as they depend on the file system layout of the machine evaluating the expression.

Secondly, with [pure evaluation mode](#conf-pure-eval), most such files are prohibited to access anyway,
whether by absolute or relative paths.
In that case, enabling this lint in fatal mode is less disruptive,
because the paths pure eval allows are usually not the ones that would be ergonomically expressed with absolute paths anyway.
