---
source: cairns/agenix-authoring.md
tags: [agenix, secrets, age, sops, encryption]
type: reference
status: migrated
verified: 2026-08-31
---

# agenix-authoring

> Creating a new agenix secret and the four things that bite: the secrets.nix rule must exist before `agenix -e`, RULES defaults to ./secrets.nix so the working directory matters, a non-tty stdin turns EDITOR into `cp -- /dev/stdin` so a secret can be piped in, and `owner =` is needed for any non-root reader. Also: agenix has no sops-style one-file-many-keys.

The working recipe, in order. Order is not cosmetic: steps 1 and 2 both hard-fail if swapped. Line numbers below refer to the `pkgs/agenix.sh` and `modules/age.nix` of the agenix revision that was read on 2026-08-31 and will drift.

## 1. Add the rule to secrets.nix first

`keys()` in `agenix.sh` (`:118`) evaluates:

```
nix-instantiate --json --eval --strict \
  -E '(let rules = import ./secrets.nix; in rules."<file>.age".publicKeys)'
```

and `decrypt()` (`:130`) hard-errors `There is no rule for $FILE in $RULES.` when that comes back empty. So `agenix -e` will not even open an editor for a file with no rule. The rule is an attribute named after the file, such as `"github-token.age".publicKeys = [ ... ];`, listing the recipients' public keys.

The rule can be proven to resolve before running agenix by running that same `nix-instantiate` expression directly.

## 2. cd into the secrets directory

`RULES=${RULES:-./secrets.nix}` (`agenix.sh:104`). It is **relative to the current directory**, not to the file being edited. The identity is auto-detected: `$HOME/.ssh/id_rsa` then `$HOME/.ssh/id_ed25519` (`:137-141`), so `-i` is not needed when one of those is the right key.

## 3. Pipe the payload, do not paste it

`edit()` contains:

```sh
[ -t 0 ] || EDITOR='cp -- /dev/stdin'
```

and the `--help` says so: *"If STDIN is not interactive, EDITOR will be set to cp /dev/stdin"*. So a non-tty stdin turns `agenix -e` into a straight "encrypt whatever is piped in". That puts a credential into a secret with no manual typing or pasting:

```nushell
$"access-tokens = github.com=(gh auth token)\n" | agenix -e github-token.age
```

Nushell builds the string in memory and hands it to stdin; nothing renders to the terminal, and shell history only holds the literal text `(gh auth token)`, not its output. Verified: piping in nushell yields `PIPE` not `TTY`, and `cat -A` showed byte-exact content with a single trailing LF and no CR. Nushell also already trims the trailing newline off an external command's capture, so the explicit `\n` is the only line ending in the result.

The round-trip can be verified without printing the secret:

```nushell
let want = $"access-tokens = github.com=(gh auth token)"
(agenix -d github-token.age | str trim) == $want
```

`-d/--decrypt FILE` decrypts to stdout (`agenix.sh:17`); comparing prints only a bool.

## 4. owner = is needed for any non-root reader

`/run/agenix` is a symlink into `/run/agenix.d/<generation>`, and that directory is:

```
drwxr-x--x 3 root keys  /run/agenix.d
```

The `--x` for others means **traversal works for everyone**, listing does not. Reaching a secret by exact path therefore works, and the file's own mode and owner decide the rest. A secret declared with `owner = <a normal user>` is readable by that user, while a secret with no owner (so root-owned) is not.

So omitting `owner` means a user-space consumer silently reads nothing. A typical declaration sets `file`, `mode = "0400"` and `owner = <the consuming user>` on `age.secrets.<name>`.

## 5. The .age file must exist before the rebuild

`age.secrets.<n>.file` is `types.path` (`modules/age.nix:149-154`). A nix path literal that does not exist is a hard eval error, not a warning:

```
error: path '/.../definitely-not-here.age' does not exist
```

So creating the secret is genuinely step one, not a follow-up.

Relevant for threat modelling: agenix writes the plaintext to `mktemp -d` while encrypting, then `trap "cleanup" 0 2 3 15` removes it recursively (including on ctrl-c). Whether that cleartext touches a disk depends on where `mktemp -d` lands; if `/tmp` is a tmpfs it lives in RAM only.

## agenix cannot do sops-style one-file-many-keys

The answer is no, and it is structural. The complete per-secret option set in `modules/age.nix` is:

```
name, file, path, mode, owner, group, symlink
```

plus top-level `ageBin, secrets, secretsDir, secretsMountPoint, identityPaths`. There is no `key`, no `format`, nothing that indexes into a payload. And the activation step is one-in-one-out (`age.nix:93`):

```sh
${ageBin} --decrypt "${IDENTITIES[@]}" -o "$TMP_FILE" "${secretType.file}"
```

agenix never parses the plaintext, so it has nothing to index. **One secret = one `.age`.**

sops-nix is what does the other thing. From `Mic92/sops-nix` `modules/sops/default.nix`:

```nix
key    = lib.mkOption { ... };  # "Key used to lookup in the sops file", "" means whole file
format = lib.mkOption { type = lib.types.enum [ "yaml" "json" "binary" "dotenv" "ini" ]; };
```

That `key` + `format` pair is the entire trick.

Partial workarounds inside agenix:

- One `.age` holding a multi-line payload works fine when consumers share a format. The `access-tokens` fragment above is exactly that.
- Pointing several `age.secrets.*` entries at the same `file` works mechanically (`installSecret` never dedupes on `file`, though this was not built to confirm), but each decrypted copy is the WHOLE blob, so every consumer would read every other consumer's secret. Worse, not better.
- Grouping only helps where owner AND mode already match. With several distinct owners, the only honest merge is between secrets that share both.

The `.age` blob is ciphertext, so the threat to it is the age identity leaking. What does differ per secret is the blast radius, which is the argument for scoping a token before encrypting it.

## Related cairns

- [[nix-conf-include]]
- [[agenix-secret-content-stale]]
