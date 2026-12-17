+++
name = "nix-setting-deprecated-features"
description = "nix.conf setting deprecated-features -- Deprecated features that are allowed."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-deprecated-features"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: deprecated-features

`deprecated-features = ...` in nix.conf, `--deprecated-features` / `--option deprecated-features ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | yes | `[]` |  |
| lix 2.96.0 | yes | `[]` |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (lix 2.95.4, lix 2.96.0)

Deprecated features that are allowed.

Example:

```
deprecated-features = url-literals
```

The following deprecated feature features can be re-activated:

{{#include @generated@/../../../lix/libutil/deprecated-features-shortlist.md}}

Deprecated features are [further documented in the manual](https://docs.lix.systems/manual/lix/stable/contributing/deprecated-features.html).
