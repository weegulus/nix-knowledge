+++
name = "nixpkgs-man-languages-frameworks-ios-troubleshooting"
description = "nixpkgs manual, languages-frameworks/ios.section.md: Troubleshooting -- In some rare cases, it may happen that after a failure, changes are not picked up."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/ios.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#troubleshooting

## Troubleshooting {#troubleshooting}

In some rare cases, it may happen that after a failure, changes are not picked
up. Most likely, this is caused by a derived data cache that Xcode maintains.
To wipe it you can run:

```bash
$ rm -rf ~/Library/Developer/Xcode/DerivedData
```
