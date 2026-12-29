# EduWISP · Manuali e guide rapide

🇮🇹 Manuali dettagliati e guide rapide illustrate di EduWISP, in italiano e inglese, per quattro
pubblici: **reparto IT**, **docenti e dirigenza**, **famiglie**, **studenti**.

- **Guide rapide** (`guide/<lingua>/`): due-quattro pagine con le schermate, scritte apposta.
- **Manuali** (`manuali/elenco.json`): premessa (per il reparto IT, l'ordine di installazione),
  guida rapida e poi le pagine del sito [eduwisp.org/docs](https://eduwisp.org/docs/) nell'ordine,
  con indice numerato. Così restano allineati alla documentazione: ogni modifica al sito entra
  nel manuale al rilascio successivo.

Ogni rilascio (`v*`) pubblica PDF, ODT e DOCX di tutto. Per generarli in locale servono `pandoc`,
Google Chrome o Chromium e una copia del repository [`docs`](https://github.com/EduWISP/docs):

```bash
make DOCS=../docs      # risultato in build/it e build/en
```

🇬🇧 *Detailed manuals and illustrated quick guides, in Italian and English, for the IT department,
teachers, families and students. Manuals are built from the documentation site pages, so they
stay in sync. Each `v*` release publishes PDF, ODT and DOCX.*

Licenza / License: [CC BY-SA 4.0](LICENSE). Schermate con soli dati di esempio.
