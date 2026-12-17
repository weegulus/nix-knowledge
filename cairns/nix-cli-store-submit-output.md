+++
name = "nix-cli-store-submit-output"
description = "nix store submit-output -- submit a store object as one of the outputs of the derivation currently being built"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli", "nix-store-submit-output"]
related = ["nix-reference", "nix-cli-store"]
status = "active"
verified = "2026-12-08"
+++

# nix store submit-output

`nix store submit-output path output`

submit a store object as one of the outputs of the derivation currently being built

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | yes, needs `dynamic-derivations` |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes, needs `dynamic-derivations` |
| nixdram 2.36.0-4 | yes, needs `dynamic-derivations` |
| nixsuper 2.35.0pre-b327961 | no |

## doc (nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4)

# Examples

* To submit a given [store object] as the output named `out`:

  ```console
  # nix store submit-output /nix/store/h6zs50y2662apmnbcnhnbxll76lv02yy-hello-2.12.3 out
  ```

# Description

`nix store submit-output` registers a [store object] as an output of the currently-running derivation.

It only functions when running inside a content-addressing derivation with the `builder-rpc-v0`
system feature, which provides a limited daemon socket to the builder.
Execution in any other environment will fail.

[store object]: https://nix.dev/manual/nix/latest/store/store-object.html
