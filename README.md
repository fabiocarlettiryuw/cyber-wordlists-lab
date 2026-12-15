![banner](assets/banner.svg)

<pre>
    _______________________________
   /                              /,
  /   Fabio C. aka ryuw list      //
 /_______________________________//
(_______________________________(/
</pre>


# Cyber Wordlists Lab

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
