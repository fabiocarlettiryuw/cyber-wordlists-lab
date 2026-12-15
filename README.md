# Cyber Wordlists Lab

Raccolta curata di **liste di password** (solo stringhe) per attività di
**penetration testing autorizzato in ambiente locale/lab** e per la
**didattica nei corsi di cybersecurity**.

## Scopo
- Raccogliere le password più diffuse per paese/lingua e quelle "mai cambiate".
- Documentare le credenziali di **default** dei prodotti (router, IoT, DB).
- Fornire un riferimento unico per dictionary attack in lab (hashcat/john/hydra).

## ⚠️ Uso etico e legale
Materiale fornito **esclusivamente** per test su sistemi di cui si possiede
autorizzazione scritta e per formazione difensiva. L'uso contro sistemi di
terzi senza consenso è illegale.

**Questo repository NON contiene e non accetterà** dump di credenziali reali,
coppie email:password, combo-list o altri dati personali (PII). Solo stringhe
password e credenziali di default documentate dai vendor.

## Struttura
Vedi le cartelle `common/`, `by-country/`, `default-credentials/`.
Rigenera la lista unificata con `./scripts/build-master.sh`.

## Provenienza e licenze
Vedi `SOURCES.md`. Ogni lista aggregata mantiene l'attribuzione alla fonte.
