+++
name = "nix-dp-cr-line-endings"
description = "deprecated language feature cr-line-endings -- CR (`\\r`) and CRLF (`\\r\\n`) are deprecated as line delimiters in Nix code."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-dp", "dp-cr-line-endings"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# deprecated feature: cr-line-endings

re-allow with `extra-deprecated-features = cr-line-endings` in nix.conf (Lix's deprecation mechanism).

## availability

| implementation | known |
|---|---|
| nix 2.35.6+jobserver (live) | no (no deprecated-features mechanism dumped) |
| nix 2.36.0 | no (no deprecated-features mechanism dumped) |
| determinate 3.24.5-main.59ec5e4 | no (no deprecated-features mechanism dumped) |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | no (no deprecated-features mechanism dumped) |
| nixdram 2.36.0-4 | no (no deprecated-features mechanism dumped) |
| nixsuper 2.35.0pre-b327961 | no (no deprecated-features mechanism dumped) |

## doc (lix 2.95.4, lix 2.96.0)

CR (`\r`) and CRLF (`\r\n`) are deprecated as line delimiters in Nix code.
The reason for the CR line ending deprecation is that no OS still uses them anymore.
The reason for the CRLF line ending deprecation is that there is a fatal bug in the indentation-stripping logic of indented strings,
breaking all indented strings when CRLF indentation is used.
In a future language revision, the CRLF line endings will be allowed again but with fixed semantics.

To fix this, convert all files to have regular `\n` endings and disable all software which performs platform-specific normalizations.
