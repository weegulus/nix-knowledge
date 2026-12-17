---
source: cairns/agenix-pq-fido2.md
tags: [agenix, age, post-quantum, mlkem, fido2, age-plugin-fido2-hmac, secrets]
type: reference
status: migrated
verified: 2026-11-12
---

# agenix-pq-fido2

> Using agenix with only post-quantum age recipients (mlkem768x25519): hardware-key identities (age-plugin-fido2-hmac -pq) plus a host key from age-keygen -pq, why no SSH key can be a recipient any more, and a safe multi-rebuild migration order.

Measured 2026-11-12 with agenix CLI 0.15.0 and age 1.3.2: a secret encrypted to `mlkem768x25519` recipients (hardware-key-bound age identities made with `age-plugin-fido2-hmac -pq`, and a host key from `age-keygen -pq`) shows only mlkem768x25519 stanzas in its `.age` header and no ssh stanzas. age refuses to mix post-quantum and classic recipients, so once a file is PQ an SSH key cannot be one of its recipients.

## Layout

- A rules file (agenix finds it in the current directory or a parent; `secrets.nix` is the deprecated name). It can read each recipient from its own `.pub` file with `builtins.replaceStrings ["\n"] [""] (builtins.readFile ...)`, so the 1959-char PQ recipients never sit inline.
- One `age1pq1...` recipient file per identity.
- One identity file per hardware key, with mode 0600.
- A host identity file, root-owned 0400, listed in `age.identityPaths`.

agenix `cd`s into the rules file's directory (`agenix:176`), so secret file names stay relative to that directory.

## Using it

- Edit or decrypt with `agenix -e x.age -i <identity file>`, run from the secrets directory. The hardware key asks for PIN and touch.
- Pass only the identity file of the key that is plugged in. Passing the identity files of several keys when only one is present makes age try the first identity first, and that attempt fails. Cause of the failure UNKNOWN.
- Writing a NEW value needs no key at all: piped stdin skips decryption (`agenix:234-247`), so `$value | agenix -e x.age` just encrypts to the recipients.
- `age` and `age-keygen` need to be on PATH; the same age package agenix uses works.

## Migration order

1. Generate identities: `age-plugin-fido2-hmac -pq -g` per key (one key plugged in at a time, output redirected to an identity file), then `age-keygen -pq -o <host key path>` as root.
2. Prove the mix in a scratch directory first: encrypt a throwaway to all the recipients, decrypt with each.
3. Rebuild 1: add the PQ host key to `identityPaths` NEXT TO the existing ssh host key. Classic files still decrypt (age 1.3.2 tries identities in any order, tested in both directions).
4. Swap recipients and rekey: `agenix -r -i <old ssh identity>` (the old identity decrypts, the new recipients encrypt).
5. Rebuild 2: secrets now open with the PQ host key. Hash-check one decrypted secret against the hardware-key decrypt path.
6. Drop the ssh key from `identityPaths`, rebuild 3.

A related lead ([[age-post-quantum]]) warned that agenix silently decrypts with ZERO identities if an identity path is unreadable. Keeping the old identity alongside the new one until the new one is proven (the order above) makes that impossible to hit.

## Rekeying does not unpublish old ciphertext

Rekeying only affects files from then on. Old classic ciphertext that was ever published stays in whatever copy or history already holds it and still opens with the old SSH key. Swapping recipients alone therefore protects nothing that is already published; only rotating the underlying secret values does.

## Lost keys

Losing the host identity means secrets needed at boot fail until the identity is restored or re-created and the secrets are rekeyed from another recipient that can still decrypt them.

## Related cairns

- [[age-post-quantum]]
- [[agenix-secret-content-stale]]
