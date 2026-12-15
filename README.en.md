![banner](assets/banner.svg)

<pre>
    _______________________________
   /                              /,
  /   Fabio C. aka ryuw list      //
 /_______________________________//
(_______________________________(/
</pre>


# Cyber Wordlists Lab

*Leggi questa pagina in [italiano](README.md).*

A curated collection of **password lists** (plain strings only) for
**authorised penetration testing in local or lab environments** and for
**teaching in cybersecurity courses**.

> Current master list: **1,014,682** unique passwords (`master/master-passwords.txt`).

## 🎯 Purpose
- Collect the most widespread passwords and the ones that never get changed.
- Document **default** credentials shipped with products (routers, IoT, databases).
- Provide a single reference for dictionary attacks in the lab.

## ⚠️ Ethical and legal use
This material is provided **exclusively** for testing systems you own or for
which you hold written authorisation, and for defensive training. Using it
against third-party systems without consent is illegal.

**This repository does NOT contain** real credential dumps, email:password
pairs or combo lists (personal data). It holds password strings only, plus
default credentials documented by the vendors themselves.

## 🗂️ Layout
| Folder | Contents |
|----------|-----------|
| `common/` | top 1k / 10k / 100k / 1m, sorted by frequency |
| `by-country/` | lists by language and country (work in progress) |
| `default-credentials/` | default credentials by product |
| `keyboard-patterns/` | keyboard walk sequences |
| `master/` | unified, deduplicated list |

Rebuild the unified list with `./scripts/build-master.sh`.

## 🛠️ Usage (authorised lab only)
```bash
# MD5 hashes with hashcat
hashcat -m 0 -a 0 hashes.txt master/master-passwords.txt

# john the ripper
john --wordlist=common/top-100k.txt hashes.txt

# SSH service (authorised targets only)
hydra -l admin -P common/top-10k.txt ssh://10.0.0.5
```

## 📚 Sources and licensing
See `SOURCES.md`. Project licence: MIT (`LICENSE`).

## 🧰 Tools

`scripts/crack-time.py` — estimates cracking times (dictionary and brute force),
useful for teaching:

    # dictionary attack against the master list (MD5 hashes)
    python3 scripts/crack-time.py --algo md5 --wordlist master/master-passwords.txt

    # brute force with bcrypt up to 10 characters
    python3 scripts/crack-time.py --algo bcrypt --max-len 10

    # real speed measured on your own hardware with `hashcat -b`
    python3 scripts/crack-time.py --rate 5e10 --wordlist dictionaries/it.txt

Available speed presets: md5, ntlm, sha1, sha256, bcrypt, wpa2 (indicative
figures, for teaching purposes).

---

Created by **Fabio Carletti** aka *Ryuw*.
