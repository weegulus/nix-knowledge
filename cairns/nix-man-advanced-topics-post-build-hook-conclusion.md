+++
name = "nix-man-advanced-topics-post-build-hook-conclusion"
description = "nix 2.35.6+jobserver (live) manual, advanced-topics/post-build-hook.md: Conclusion -- We now have a Nix installation configured to automatically sign and upload every local build to a remote binary cache."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/advanced-topics/post-build-hook.md`
url: https://nix.dev/manual/nix/latest/advanced-topics/post-build-hook.html

# Conclusion

We now have a Nix installation configured to automatically sign and
upload every local build to a remote binary cache.

Before deploying this to production, be sure to consider the
[implementation caveats](#implementation-caveats).
