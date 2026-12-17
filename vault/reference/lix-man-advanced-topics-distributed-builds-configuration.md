---
source: cairns/lix-man-advanced-topics-distributed-builds-configuration.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-advanced-topics-distributed-builds-configuration

> lix 2.96.0 manual, advanced-topics/distributed-builds.md: Configuration -- The list of remote machines can be specified on the command line or in the Lix configuration file.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/advanced-topics/distributed-builds.md`

## Configuration

The list of remote machines can be specified on the command line or in
the Lix configuration file. The former is convenient for testing.
Additionally, there are two supported formats to configure remote builders:
The legacy, "space"-separated format and starting with Lix 2.95.0, a TOML.

Remote builders can also be configured in `nix.conf`, e.g.

    builders = ssh-ng://mac x86_64-darwin ; ssh-ng://beastie x86_64-freebsd

Finally, remote builders can be configured in a separate configuration
file included in `builders` via the syntax `@file`. For example,

    builders = @/etc/nix/machines

causes the list of machines in `/etc/nix/machines` to be included. (This
is the default.)

If you want the builders to use caches, you likely want to set the
option `builders-use-substitutes` in your local `nix.conf`.

To build only on remote builders and disable building on the local
machine, you can use the option `--max-jobs 0`.

---

Each machine specification consists of the following attributes.
How those are combined within the configuration file differs for the formats, and will be explained further down.

1.  `uri` (**required**)
    The URI of the remote store in the format
    `ssh-ng://[username@]hostname[?port=<port>]`, e.g. `ssh-ng://nix@mac` or `ssh-ng://mac`.
    If the ssh server is not listening on port 22 (e.g. port 1337 in this case)
    the URI would be `ssh[-ng]://nix@mac?port=1337`. The hostname
    may be an alias defined in your `~/.ssh/config`.

2.  `system-types` (**optional**)
    A list of Nix platform type identifiers, such as
    `x86_64-darwin`. It is possible for a machine to support multiple
    platform types, e.g., `i686-linux` and `x86_64-linux`.

    Defaults to the local platform type

3.  `ssh-key` (**optional**)
    The SSH identity file to be used to log in to the remote machine.

    Defaults to SSHs regular identities.

4.  `jobs` (**optional**)
    The maximum number of builds that Lix will execute in parallel on
    the machine. Typically, this should be equal to the number of CPU
    cores divided by the cores within the target machines configuration, i.e. `jobs * cores ~= cpu cores`

    Defaults to 1; must be a positive integer.

5.  `speed-factor`
    The “speed factor”, indicating the relative speed of the machine. If
    there are multiple machines of the right type, Lix will prefer the
    fastest, taking load into account.

    Defaults to 1; must be a positive float.

6.  `supported-features` (**optional**)
    A list of *supported features*. If a derivation has
    the `requiredSystemFeatures` attribute, then Lix will only schedule
    the derivation on a machine that has the specified features. For
    example, the attribute

    ```nix
    requiredSystemFeatures = [ "kvm" ];
    ```

    will cause the build to be performed on a machine that has the `kvm`
    feature.

    Defaults to an empty list.

7.  `mandatory-features` (**optional**)
    A list of *mandatory features*. A machine will only
    be used to build a derivation if all the machine’s mandatory
    features appear in the derivation’s `requiredSystemFeatures`
    attribute.

    Defaults to an empty list.

8.  `ssh-public-host-key` (**optional**)
    The public host key of the remote machine.

    Defaults to basic ssh behavior (checking contents of the known-hosts file)

## Related cairns

- [[nix-reference]]
