+++
name = "nix-setting-external-builders"
description = "nix.conf setting external-builders -- Helper programs for building derivations, specified in JSON format, e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-external-builders"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: external-builders

`external-builders = ...` in nix.conf, `--external-builders` / `--option external-builders ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `[]` |  |
| nix 2.36.0 | yes | `[]` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `[]` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `[]` |  |
| nixdram 2.36.0-4 | yes | `[]` |  |
| nixsuper 2.35.0pre-b327961 | yes | `[]` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Helper programs for building derivations, specified in JSON format, e.g.

```json
[ {"systems": ["aarch64-linux"], "program": "/path/to/helper", "args": ["bla"]} ]
```

Whenever Nix needs to build a derivation for a system contained in *systems*, it will invoke *program* with the command line arguments *args*, and an additional argument containing the path of a JSON document that describes the build environment.
The JSON document looks like this:

```json
{
  "args": [
    "-e",
    "/nix/store/vj1c3wf9…-source-stdenv.sh",
    "/nix/store/shkw4qm9…-default-builder.sh"
  ],
  "builder": "/nix/store/s1qkj0ph…-bash-5.2p37/bin/bash",
  "env": {
    "HOME": "/homeless-shelter",
    "builder": "/nix/store/s1qkj0ph…-bash-5.2p37/bin/bash",
    "nativeBuildInputs": "/nix/store/l31j72f1…-version-check-hook",
    "out": "/nix/store/2yx2prgx…-hello-2.12.2"
    …
  },
  "inputPaths": [
    "/nix/store/14dciax3…-glibc-2.32-54-dev",
    "/nix/store/1azs5s8z…-gettext-0.21",
    …
  ],
  "outputs": {
    "out": "/nix/store/2yx2prgx…-hello-2.12.2"
  },
  "realStoreDir": "/nix/store",
  "storeDir": "/nix/store",
  "system": "aarch64-linux",
  "tmpDir": "/private/tmp/nix-build-hello-2.12.2.drv-0/build",
  "tmpDirInSandbox": "/build",
  "topTmpDir": "/private/tmp/nix-build-hello-2.12.2.drv-0",
  "version": 1
}
```

## doc (manix 2.37.0pre-5cc4538)

Helper programs for building derivations, specified in JSON format, e.g.

```json
[ {"systems": ["aarch64-linux"], "program": "/path/to/helper", "args": ["bla"]} ]
```

Whenever Nix needs to build a derivation for a system contained in *systems*, it will invoke *program* with the command line arguments *args*, and an additional argument containing the path of a JSON document that describes the build environment.
The JSON document looks like this:

```json
{
  "args": [
    "-e",
    "/nix/store/vj1c3wf9…-source-stdenv.sh",
    "/nix/store/shkw4qm9…-default-builder.sh"
  ],
  "builder": "/nix/store/s1qkj0ph…-bash-5.2p37/bin/bash",
  "env": {
    "HOME": "/homeless-shelter",
    "builder": "/nix/store/s1qkj0ph…-bash-5.2p37/bin/bash",
    "nativeBuildInputs": "/nix/store/l31j72f1…-version-check-hook",
    "out": "/nix/store/2yx2prgx…-hello-2.12.2"
    …
  },
  "inputPaths": [
    "/nix/store/14dciax3…-glibc-2.32-54-dev",
    "/nix/store/1azs5s8z…-gettext-0.21",
    …
  ],
  "outputs": {
    "out": "/nix/store/2yx2prgx…-hello-2.12.2"
  },
  "realStoreDir": "/nix/store",
  "storeDir": "/nix/store",
  "system": "aarch64-linux",
  "tmpDir": "/private/tmp/nix-build-hello-2.12.2.drv-0/build",
  "tmpDirInSandbox": "/build",
  "topTmpDir": "/private/tmp/nix-build-hello-2.12.2.drv-0",
  "version": 1
}
```

A derivation with [`__veneers`](https://nix.dev/manual/nix/latest/language/advanced-attributes.html#adv-attr-veneers) adds `veneers`, one object per veneer with `manifest`, `target`, the path in the sandbox the veneer is mounted on, `writable`, and `references`, a file in *topTmpDir* listing the store paths the manifest refers to, one per line.
The manifests are left out of `inputPaths`, and the helper mounts each veneer itself.
