#!/usr/bin/env bash
shopt -s nullglob
set -euo pipefail
OUT="master/master-passwords.txt"
echo "[*] Building $OUT"
cat common/*.txt by-country/*.txt keyboard-patterns/*.txt \
  | tr -d '\r' \
  | grep -av '^\s*$' \
  | awk '!seen[$0]++' \
  > "$OUT"
echo "[+] $(wc -l < "$OUT") password uniche in $OUT"
