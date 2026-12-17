---
source: cairns/lix-man-advanced-topics-distributed-builds-using-the-legacy-format.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-advanced-topics-distributed-builds-using-the-legacy-format

> lix 2.96.0 manual, advanced-topics/distributed-builds.md: Using the legacy format -- Warning This format is frozen and new features / configuration options will not be backported to this format.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/advanced-topics/distributed-builds.md`

### Using the legacy format
> **Warning**
>
> This format is frozen and new features / configuration options will not be backported to this format.

It is possible to specify multiple builders separated by a semicolon or
a newline, e.g.

```console
  --builders 'ssh-ng://mac x86_64-darwin ; ssh-ng://beastie x86_64-freebsd'
```

Every machine specification consists of the elements listed in the section above, seperated by any amount of spaces or tabs.
The Attributes need to be provided **in order** and without names.
To leave a field at its default, set it to `-`.
Lists are colon seperated, without additional spaces.

```
lix@andesite.lix.systems    i686-linux      /home/deepslate/.ssh/id_ed25519        8 1 kvm
lix@diorite.lix.systems     i686-linux      /home/deepslate/.ssh/id_ed25519        8 2
lix@granite.lix.systems     i686-linux      /home/deepslate/.ssh/id_ed25519        1 2 kvm benchmark
```

#### Special handling of fields
- `uri`: Due to backward compatibility, the `ssh://` may be omitted for the store-uri.
- `ssh-public-host-key`: The key must be provided encoded in base64. Specifically calculated via `base64 -w0 /etc/ssh/ssh_host_ed25519_key.pub`

## Related cairns

- [[nix-reference]]
