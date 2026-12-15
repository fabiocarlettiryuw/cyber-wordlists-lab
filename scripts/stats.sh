#!/usr/bin/env bash
set -euo pipefail
echo "File              Password"
for f in common/*.txt by-country/*.txt; do
  printf "%-18s %s\n" "$(basename "$f")" "$(wc -l < "$f")"
done
