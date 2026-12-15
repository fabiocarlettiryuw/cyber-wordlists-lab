#!/usr/bin/env bash
set -euo pipefail
SRC="$(mktemp -d)"
echo "[*] Sources in $SRC"
git clone --depth 1 https://github.com/danielmiessler/SecLists.git "$SRC/SecLists"
git clone --depth 1 https://github.com/berzerk0/Probable-Wordlists.git "$SRC/Probable"
git clone --depth 1 https://github.com/ihebski/DefaultCreds-cheat-sheet.git "$SRC/DefaultCreds"
echo "$SRC" > scripts/.src_path
echo "[+] Done. Path salvato in scripts/.src_path"
