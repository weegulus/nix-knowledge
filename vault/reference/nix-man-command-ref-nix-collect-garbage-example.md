---
source: cairns/nix-man-command-ref-nix-collect-garbage-example.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-collect-garbage-example

> nix 2.35.6+jobserver (live) manual, command-ref/nix-collect-garbage.md: Example -- To delete from the Nix store everything that is not used by the current generations of each profile, do

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-collect-garbage.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-collect-garbage.html

# Example

To delete from the Nix store everything that is not used by the current
generations of each profile, do

```console
$ nix-collect-garbage -d
```

[profiles]: https://nix.dev/manual/nix/latest/command-ref/files/profiles.html
[store objects]: https://nix.dev/manual/nix/latest/store/store-object.html

## Related cairns

- [[nix-reference]]
