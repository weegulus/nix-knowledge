---
source: cairns/nix-lib-systems-examples-armv7a-android-prebuilt.md
tags: [nix-ref-generated, nix-ref-libdata, armv7a-android-prebuilt]
type: reference
status: active
verified: 2026-12-08
---

> lib.systems.examples.armv7a-android-prebuilt -- armv7a-unknown-linux-androideabi

# lib.systems.examples.armv7a-android-prebuilt

```json
{
  "androidNdkVersion": "27",
  "androidSdkVersion": "35",
  "config": "armv7a-unknown-linux-androideabi",
  "gcc": {
    "arch": "armv7-a",
    "float-abi": "softfp",
    "fpu": "vfpv3-d16"
  },
  "rust": {
    "rustcTarget": "armv7-linux-androideabi"
  },
  "useAndroidPrebuilt": true
}
```

## Related cairns

- [[nix-reference]]
