---
source: cairns/lix-man-advanced-topics-post-build-hook-updating-lix-configuration.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-advanced-topics-post-build-hook-updating-lix-configuration

> lix 2.96.0 manual, advanced-topics/post-build-hook.md: Updating Lix Configuration -- Edit `/etc/nix/nix.conf` to run our hook, by adding the following configuration snippet at the end: post-build-hook = /etc/nix/upload-to-cache.sh Then, resta...

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/advanced-topics/post-build-hook.md`

# Updating Lix Configuration

Edit `/etc/nix/nix.conf` to run our hook, by adding the following
configuration snippet at the end:

    post-build-hook = /etc/nix/upload-to-cache.sh

Then, restart the `nix-daemon`.

## Related cairns

- [[nix-reference]]
