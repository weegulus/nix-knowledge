---
source: cairns/lix-man-installation-installing-docker-docker-image-with-the-latest-development-version-o-9e6569.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-installation-installing-docker-docker-image-with-the-latest-development-version-o-9e6569

> lix 2.96.0 manual, installation/installing-docker.md: Docker image with the latest development version of Lix -- FIXME: There are not currently images of development versions of Lix.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/installation/installing-docker.md`

# Docker image with the latest development version of Lix

FIXME: There are not currently images of development versions of Lix. Tracking issue: https://git.lix.systems/lix-project/lix/issues/381

You can build a Docker image from source yourself and copy it to either:

Podman: `nix run '.#dockerImage.copyTo' containers-storage:lix`

Docker: `nix run '.#dockerImage.copyToDockerDaemon'`

Then:

```console
$ docker run -ti lix
```

## Related cairns

- [[nix-reference]]
