#!/usr/bin/env python3
"""Stima del tempo di cracking: dictionary attack + brute-force per lunghezza/charset.
Velocità indicative su GPU moderna (ordine di grandezza, solo didattico)."""
import argparse

PRESETS = {           # H/s
    "md5":    1.0e11, # ~100 GH/s
    "ntlm":   1.0e11, # ~100 GH/s
    "sha1":   5.0e10, # ~50  GH/s
    "sha256": 1.0e10, # ~10  GH/s
    "bcrypt": 2.0e5,  # ~200 KH/s (cost 5)
    "wpa2":   1.0e6,  # ~1   MH/s
}
CHARSETS = {
    "num (0-9)":        10,
    "minusc (a-z)":     26,
    "alfanum (a-z0-9)": 36,
    "Aa0 (62)":         62,
    "+simboli (95)":    95,
}

def human(s):
    if s < 1: return "<1s"
    for name, size in (("anni",31557600),("gg",86400),("h",3600),("m",60),("s",1)):
        if s >= size:
            v = s/size
            return f"{v:.1e} {name}" if (name=="anni" and v>=1e4) else f"{v:.1f}{name}"
    return f"{s:.0f}s"

def main():
    ap = argparse.ArgumentParser(description="Stima tempi di cracking")
    ap.add_argument("--algo", choices=PRESETS, default="md5")
    ap.add_argument("--rate", type=float, help="H/s custom (sovrascrive --algo)")
    ap.add_argument("--wordlist", help="file per stima dictionary attack")
    ap.add_argument("--max-len", type=int, default=12)
    a = ap.parse_args()

    rate = a.rate or PRESETS[a.algo]
    label = f"custom {rate:.1e} H/s" if a.rate else f"{a.algo} (~{rate:.0e} H/s)"
    print(f"== Velocita' assunta: {label} ==\n")

    if a.wordlist:
        n = sum(1 for _ in open(a.wordlist, "rb"))
        print(f"[Dictionary] {a.wordlist}: {n:,} candidate")
        print(f"             tempo max (intera lista): {human(n/rate)}\n")

    print("[Brute-force] tempo per esaurire lo spazio (peggior caso):")
    hdr = "len | " + " | ".join(f"{k:>14}" for k in CHARSETS)
    print(hdr); print("-"*len(hdr))
    for L in range(6, a.max_len+1):
        print(f"{L:>3} | " + " | ".join(f"{human(c**L/rate):>14}" for c in CHARSETS.values()))

if __name__ == "__main__":
    main()
