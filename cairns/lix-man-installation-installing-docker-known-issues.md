+++
name = "lix-man-installation-installing-docker-known-issues"
description = "lix 2.96.0 manual, installation/installing-docker.md: Known issues -- Lix in Docker is very sensitive to functional DNS resolution if you are running with Pasta protections which are enabled by default since Lix 2.93.0 on most..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/installation/installing-docker.md`

# Known issues

Lix in Docker is very sensitive to **functional** DNS resolution if you are running with [Pasta protections](../advanced-topics/pasta.md) which are enabled by default since Lix 2.93.0 on most distributions.
If you notice failure to download things, double check whether your **first** DNS entry in `/etc/resolv.conf` is functional.

Lix with [Pasta protections](../advanced-topics/pasta.md) does not support failing over the next entries.
