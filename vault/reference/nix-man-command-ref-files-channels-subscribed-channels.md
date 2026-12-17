---
source: cairns/nix-man-command-ref-files-channels-subscribed-channels.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-files-channels-subscribed-channels

> nix 2.35.6+jobserver (live) manual, command-ref/files/channels.md: Subscribed channels -- The list of subscribed channels is stored in - `~/.nix-channels` - `$XDG_STATE_HOME/nix/channels` if [`use-xdg-base-directories`] is set to `true` in the fol...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/files/channels.md`
url: https://nix.dev/manual/nix/latest/command-ref/files/channels.html

## Subscribed channels

The list of subscribed channels is stored in

- `~/.nix-channels`
- `$XDG_STATE_HOME/nix/channels` if [`use-xdg-base-directories`] is set to `true`

in the following format:

```
<url> <name>
...
```

[`nix-channel`]: https://nix.dev/manual/nix/latest/command-ref/nix-channel.html
[`use-xdg-base-directories`]: https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-use-xdg-base-directories

## Related cairns

- [[nix-reference]]
