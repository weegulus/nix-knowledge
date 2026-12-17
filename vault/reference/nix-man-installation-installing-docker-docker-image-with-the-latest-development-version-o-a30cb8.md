---
source: cairns/nix-man-installation-installing-docker-docker-image-with-the-latest-development-version-o-a30cb8.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-installation-installing-docker-docker-image-with-the-latest-development-version-o-a30cb8

> nix 2.35.6+jobserver (live) manual, installation/installing-docker.md: Docker image with the latest development version of Nix -- To get the latest image that was built by Hydra run the following command:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/installation/installing-docker.md`
url: https://nix.dev/manual/nix/latest/installation/installing-docker.html

# Docker image with the latest development version of Nix

To get the latest image that was built by [Hydra](https://hydra.nixos.org) run
the following command:

```console
$ curl -L https://hydra.nixos.org/job/nix/master/dockerImage.x86_64-linux/latest/download/1 | docker load
$ docker run -ti nix:2.5pre20211105
```

You can also build a Docker image from source yourself:

```console
$ nix build ./\#hydraJobs.dockerImage.x86_64-linux
$ docker load -i ./result/image.tar.gz
$ docker run -ti nix:2.5pre20211105
```

## Related cairns

- [[nix-reference]]
