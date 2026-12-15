![banner](assets/banner.svg)

<pre>
    _______________________________
   /                              /,
  /   Fabio C. aka ryuw list      //
 /_______________________________//
(_______________________________(/
</pre>


# Cyber Wordlists Lab

*Read this page in [English](README.en.md).*

Raccolta curata di **liste di password** (solo stringhe) per attività di
**penetration testing autorizzato in ambiente locale/lab** e per la
**didattica nei corsi di cybersecurity**.

> Master attuale: **1.014.682** password uniche (`master/master-passwords.txt`).

## 🎯 Scopo
- Raccogliere le password più diffuse e quelle "mai cambiate".
- Documentare le credenziali di **default** dei prodotti (router, IoT, DB).
- Fornire un riferimento unico per dictionary attack in lab.

## ⚠️ Uso etico e legale
Materiale fornito **esclusivamente** per test su sistemi di cui si possiede
autorizzazione scritta e per formazione difensiva. L'uso contro sistemi di
terzi senza consenso è illegale.

**Questo repository NON contiene** dump di credenziali reali, coppie
email:password o combo-list (dati personali). Solo stringhe password e
credenziali di default documentate dai vendor.

## 🗂️ Struttura
| Cartella | Contenuto |
|----------|-----------|
| `common/` | top-1k / 10k / 100k / 1m ordinate per frequenza |
| `by-country/` | liste per lingua/paese (in curazione) |
| `default-credentials/` | credenziali di default per prodotto |
| `keyboard-patterns/` | sequenze da tastiera |
| `master/` | lista unificata e deduplicata |

Rigenera la lista unificata con `./scripts/build-master.sh`.

## 🛠️ Come si usa (lab autorizzato)
```bash
# hash MD5 con hashcat
hashcat -m 0 -a 0 hashes.txt master/master-passwords.txt

# john the ripper
john --wordlist=common/top-100k.txt hashes.txt

# servizio SSH (solo su target autorizzati)
hydra -l admin -P common/top-10k.txt ssh://10.0.0.5
```

## 📚 Provenienza e licenze
Vedi `SOURCES.md`. Licenza del progetto: MIT (`LICENSE`).

## 🧰 Strumenti

`scripts/crack-time.py` — stima i tempi di cracking (dictionary + brute-force), utile per la didattica:

    # dictionary attack sul master (hash MD5)
    python3 scripts/crack-time.py --algo md5 --wordlist master/master-passwords.txt

    # brute-force con bcrypt fino a 10 caratteri
    python3 scripts/crack-time.py --algo bcrypt --max-len 10

    # velocità reale misurata sul proprio hardware con `hashcat -b`
    python3 scripts/crack-time.py --rate 5e10 --wordlist dictionaries/it.txt

Preset di velocità disponibili: md5, ntlm, sha1, sha256, bcrypt, wpa2 (valori indicativi, didattici).

---

Ideato e realizzato da **Fabio Carletti** aka *Ryuw*.
