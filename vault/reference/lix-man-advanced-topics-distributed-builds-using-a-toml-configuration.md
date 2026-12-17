---
source: cairns/lix-man-advanced-topics-distributed-builds-using-a-toml-configuration.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-advanced-topics-distributed-builds-using-a-toml-configuration

> lix 2.96.0 manual, advanced-topics/distributed-builds.md: Using a TOML configuration -- Each machine is configured as an attribute within the map called `machines`.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/advanced-topics/distributed-builds.md`

### Using a TOML configuration

Each machine is configured as an attribute within the map called `machines`.
The attributes name is the machines name.
Attributes can be in any order.

For example:

```toml
version = 1

[machines.andesite]
uri = "ssh-ng://lix@andesite.lix.systems" # toml also allows for comments
system-types = ["i686-linux"]
jobs = 8
speed-factor = 1.0
supported-features = ["kvm"]
ssh-key = "/home/deepslate/.ssh/id_ed25519"

[machines.diorite]
uri = "ssh-ng://lix@diorite.lix.systems"
system-types = ["i686-linux"]
jobs = 8
speed-factor = 2.0
ssh-key = "/home/deepslate/.ssh/id_ed25519"

[machines.granite]
uri = "ssh-ng://lix@granite.lix.systems"
system-types = ["i686-linux"]
jobs = 1
speed-factor = 2.0
supported-features = ["kvm", "benchmark"]
ssh-key = "/home/deepslate/.ssh/id_ed25519"

[machines.legacy]
uri = "ssh-ng://nix@nix-15-11.nixos.org"
enable = false

```

> **Note**
>
> If the version tag is omitted (e.g. in the CLI), it defaults to the latest version.
> It is strongly recommended to always provide a version tag for configuration within files to avoid breakage.

For testing purposes, one can also define a builder ad hoc on the CLI as follows:
`--builders 'machines.andesite = {uri = "ssh-ng://lix@andesite.lix.systems", jobs = 8}'`


#### Special handling of fields
 - `enable` (**optional**)
    If set to false, the declared machine will not be loaded.
    This allows one to statically disable machines.

    Defaults to true

## Related cairns

- [[nix-reference]]
