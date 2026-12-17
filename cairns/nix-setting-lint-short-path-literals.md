+++
name = "nix-setting-lint-short-path-literals"
description = "nix.conf setting lint-short-path-literals -- Controls handling of relative path literals that don't start with `./` or `../`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-lint-short-path-literals"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: lint-short-path-literals

`lint-short-path-literals = ...` in nix.conf, `--lint-short-path-literals` / `--option lint-short-path-literals ...` on the command line.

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

Controls handling of relative path literals that don't start with `./` or `../`.

- `ignore`: Ignore without warning (default)
- `warn`: Emit a warning suggesting to use `./` prefix
- `fatal`: Treat as a parse error

For example, with this setting set to `warn` or `fatal`, `foo/bar` would
suggest using `./foo/bar` instead.

This is useful for improving code readability and making path literals
more explicit.
