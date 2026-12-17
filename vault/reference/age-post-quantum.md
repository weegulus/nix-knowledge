---
source: cairns/age-post-quantum.md
tags: [age, agenix, post-quantum, mlkem, ml-kem-768, x25519, encryption, secrets, nixos, hndl]
type: reference
status: migrated
verified: 2026-09-04
---

# age-post-quantum

> age has native post-quantum recipients since v1.3.0 via age-keygen -pq; PQ and classic recipients cannot be mixed in one file, but the rule is per file, so agenix can migrate one secret at a time.

Measured 2026-09-04 against the age 1.3.1 binary that agenix wraps. A `-pq` keypair was generated and round-tripped, and the mixing and multi-identity cases were run directly. The agenix module decrypt path was read from `modules/age.nix`, and the agenix CLI recipient handling from the wrapper script on PATH. Feature status and spec pointers were read from the v1.3.0 and v1.3.2 release notes on FiloSottile/age.

## The flag is on age-keygen, not ssh-keygen

`-pq` is not an SSH thing:

```
$ age-keygen --help
Usage:
    age-keygen [-pq] [-o OUTPUT]

    -pq    Generate a post-quantum hybrid ML-KEM-768 + X25519 key pair.
           (This might become the default in the future.)
```

`ssh-keygen --help` has no `-pq`, and `man ssh-keygen` greps zero for `-pq|quantum|mlkem|kyber`. Confirmed on OpenSSH 10.5p1.

Shipped in age **v1.3.0** (2025-12-27), specified at C2SP with CCTV test vectors, so it is not experimental. v1.3.2 (2026-08-29) ships compatibility plugins (`age-plugin-pq`, `age-plugin-tag`, `age-plugin-tagpq`) for older clients.

## What it produces

```
recipient:  age1pq1...                 1959 chars
identity:   AGE-SECRET-KEY-PQ-1...       77 chars
stanza:     -> mlkem768x25519
```

Sizes measured on a trivial payload:

```
classic ssh-ed25519, 1 recipient    ~390 bytes
mlkem768x25519,      1 recipient    1668 bytes
mlkem768x25519,      2 recipients   3223 bytes
```

Roughly 1.4 KB of ML-KEM ciphertext per recipient. Matters for small secrets kept in a repo.

## No mixing, ever

```
$ age -r <ssh-ed25519 key> -r <age1pq1 key> -o dual.age
age: error: incompatible recipients: can't mix post-quantum and classic
recipients, or the file would be vulnerable to quantum computers
```

A file is **all-classic or all-PQ**. There is no dual-recipient transition file. That is the obvious safe-migration move, and it is closed off deliberately: the classic stanza would be the weak link, and age refuses to allow it.

## The rule is per file, and that is the escape

agenix's `secrets.nix` sets `publicKeys` per file, so each `.age` chooses its own recipient set independently. Migrate one secret, rebuild, prove the chain, then do the rest. That works because **multiple `-i` identities decrypt across mixed files**, order-independent:

```
age -d -i ~/.ssh/id_ed25519 -i pq.key classic.age  -> classic-payload
age -d -i ~/.ssh/id_ed25519 -i pq.key pqonly.age   -> pq-payload
age -d -i pq.key -i ~/.ssh/id_ed25519 classic.age  -> classic-payload
age -d -i pq.key -i ~/.ssh/id_ed25519 pqonly.age   -> pq-payload
```

Two PQ recipients on one file (a user key plus a host key) also works, and both decrypt.

## agenix does not require an SSH key

The activation path in `modules/age.nix` is a bare `age -d -i`:

```bash
IDENTITIES=()
for identity in ${toString cfg.identityPaths}; do
  test -r "$identity" || continue
  test -s "$identity" || continue
  IDENTITIES+=(-i); IDENTITIES+=("$identity")
done
${ageBin} --decrypt "${IDENTITIES[@]}" -o "$TMP_FILE" "${secretType.file}"
```

**Nothing in it assumes SSH.** The `identityPaths` option description says "Path to SSH keys to be used as identities" but the implementation is generic -- a native PQ identity file works verbatim. The docstring is misleading here.

Encryption side is the same: the CLI does `ENCRYPT+=(--recipient "$key")` with whatever string `secrets.nix` yields, so a 1959-char recipient is fine.

## Two traps

**The `test -r || continue` is a silent-degrade.** If the PQ identity is missing or unreadable at activation, agenix prints one WARNING and then runs `age --decrypt` with **zero** `-i` args. Every secret fails. Any service that needs one of those secrets fails to start. So the PQ identity must be on disk and in `identityPaths` **before** the rebuild that writes PQ-encrypted files -- two rebuilds, not one.

**The agenix CLI only auto-discovers SSH keys:**

```bash
if [ -f "$HOME/.ssh/id_rsa" ];     then DECRYPT+=(--identity "$HOME/.ssh/id_rsa"); fi
if [ -f "$HOME/.ssh/id_ed25519" ]; then DECRYPT+=(--identity "$HOME/.ssh/id_ed25519"); fi
```

A PQ identity is neither, so **every `agenix -e` and `agenix -r` needs an explicit `-i` forever after**. Forgetting it produces "No identity found to decrypt".

## The host identity is a chicken-and-egg

A host's age identity cannot itself be an agenix secret. The usual pattern is `age.identityPaths` pointing at a plaintext `0600 root:root` SSH host key, which has to persist across reboots on a tmpfs root. A PQ host identity is the same trust model in the same place, and on a tmpfs-root system needs its own persistence entry alongside the host key ones.

## age-inspect reads a file without decrypting it

New in v1.3.0, useful for auditing which secrets have actually been migrated:

```
This file is encrypted to the following recipient types:
  - "mlkem768x25519"
This file uses post-quantum encryption.
```

Not verified: `age-inspect` was not checked for presence in the nixpkgs age package.

## Related cairns

- [[agenix-authoring]]
- [[agenix-secret-content-stale]]
- [[nix-conf-include]]
