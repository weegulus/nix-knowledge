+++
name = "nix-xp-recursive-nix"
description = "experimental feature recursive-nix -- Allow derivation builders to call Nix, and thus build derivations recursively."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-recursive-nix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: recursive-nix

enable with `experimental-features = recursive-nix` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Allow derivation builders to call Nix, and thus build derivations
recursively.

Example:

```
with import <nixpkgs> {};

runCommand "foo"
  {
     # Optional: let Nix know "foo" requires the experimental feature
     requiredSystemFeatures = [ "recursive-nix" ];
     buildInputs = [ nix jq ];
     NIX_PATH = "nixpkgs=${<nixpkgs>}";
  }
  ''
    hello=$(nix-build -E '(import <nixpkgs> {}).hello.overrideDerivation (args: { name = "recursive-hello"; })')

    mkdir -p $out/bin
    ln -s $hello/bin/hello $out/bin/hello
  ''
```

An important restriction on recursive builders is disallowing
arbitrary substitutions. For example, running

```
nix-store -r /nix/store/lrs9qfm60jcgsk83qhyypj3m4jqsgdid-hello-2.10
```

in the above `runCommand` script would be disallowed, as this could
lead to derivations with hidden dependencies or breaking
reproducibility by relying on the current state of the Nix store. An
exception would be if
`/nix/store/lrs9qfm60jcgsk83qhyypj3m4jqsgdid-hello-2.10` were
already in the build inputs or built by a previous recursive Nix
call.


Refer to [recursive-nix tracking issue](https://github.com/NixOS/nix/milestone/47) for feature tracking.
