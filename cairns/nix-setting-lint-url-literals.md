+++
name = "nix-setting-lint-url-literals"
description = "nix.conf setting lint-url-literals -- Controls handling of unquoted URLs as part of the Nix language syntax."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-lint-url-literals"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: lint-url-literals

`lint-url-literals = ...` in nix.conf, `--lint-url-literals` / `--option lint-url-literals ...` on the command line.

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

Controls handling of unquoted URLs as part of the Nix language syntax.
The Nix language allows for URL literals, like so:

```
$ nix repl
nix-repl> http://foo
"http://foo"
```

Setting this to `warn` or `fatal` will cause the Nix parser to
warn or throw an error when encountering a URL literal:

```
$ nix repl --lint-url-literals fatal
nix-repl> http://foo
error: URL literal 'http://foo' is deprecated
       at «string»:1:1:

            1| http://foo
             | ^
```

Unquoted URLs are being deprecated and their usage is discouraged.

The reason is that, as opposed to path literals, URLs have no
special properties that distinguish them from regular strings, URLs
containing query parameters have to be quoted anyway, and unquoted URLs
may confuse external tooling.
