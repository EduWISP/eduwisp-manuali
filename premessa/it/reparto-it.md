# Premessa: l'ordine di installazione

Questo manuale accompagna l'amministratore IT dall'installazione dei server al lavoro di tutti i
giorni. I server si installano **in quest'ordine**, perché ognuno ha bisogno di quelli prima.

| Passo | Server | Perché in questo punto |
|---|---|---|
| 0 | **Preparazione** | Indirizzi IP fissi, nomi DNS, un account di posta per gli avvisi, la chiavetta delle risposte. Senza, i passi dopo si fermano. |
| 1 | **Backup** | Gli altri server, appena installati, devono già sapere dove mandare backup e log di sicurezza. È anche l'unico che non si reinstalla dalla dashboard. |
| 2 | **Scuola e Famiglia** | Sono i server con i dati. Si collegano subito al backup: primo backup e prima prova di ripristino. |
| 3 | **Proxy** | Ha l'unico indirizzo pubblico e inoltra i siti ai server del passo 2: servono i loro indirizzi. Finché non c'è, i siti non si vedono da Internet. |
| 4 | **Certificati e DNS** | I certificati Let's Encrypt si depositano su server e proxy già installati; poi i nomi pubblici puntano al proxy. |
| 5 | **Dashboard** | Legge e gestisce tutti gli altri: si installa per ultima, quando ci sono tutti, e si aggiungono le sue chiavi nell'inventario. |

Ogni passo ha il suo capitolo. Alla fine di ognuno c'è un controllo: non passare al successivo
finché il controllo non riesce.

**Regole che valgono sempre**

- Le password le scrive l'amministratore; nei file restano solo le impronte o copie cifrate.
- Passphrase e chiave degli archivi Borg e le credenziali generate si conservano **fuori** dai
  server.
- La dashboard e le porte di amministrazione sono raggiungibili **solo dalla rete interna**.
- Ogni collegamento TLS verifica l'altro capo, anche dentro la rete locale.
