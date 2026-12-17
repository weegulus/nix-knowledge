+++
name = "nix-setting-experimental-features"
description = "nix.conf setting experimental-features -- Experimental features that are enabled."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-experimental-features"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: experimental-features

`experimental-features = ...` in nix.conf, `--experimental-features` / `--option experimental-features ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `[]` |  |
| nix 2.36.0 | yes | `[]` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `[]` |  |
| lix 2.95.4 | yes | `[]` |  |
| lix 2.96.0 | yes | `[]` |  |
| manix 2.37.0pre-5cc4538 | yes | `[]` |  |
| nixdram 2.36.0-4 | yes | `[]` |  |
| nixsuper 2.35.0pre-b327961 | yes | `[]` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Experimental features that are enabled.

Example:

```
experimental-features = nix-command flakes
```

The following experimental features are available:

{{#include experimental-features-shortlist.md}}

Experimental features are [further documented in the manual](https://nix.dev/manual/nix/latest/development/experimental-features.html).

## doc (determinate 3.24.5-main.59ec5e4)

Experimental features that are enabled.

Example:

```
experimental-features = ca-derivations
```

The following experimental features are available:

{{#include experimental-features-shortlist.md}}

Experimental features are [further documented in the manual](@docroot@/development/experimental-features.md).

## doc (lix 2.95.4, lix 2.96.0)

Experimental features that are enabled.

Example:

```
experimental-features = nix-command flakes
```

The following experimental features are available:

{{#include @generated@/../../../lix/libutil/experimental-features-shortlist.md}}

Experimental features are [further documented in the manual](https://docs.lix.systems/manual/lix/stable/contributing/experimental-features.html).
