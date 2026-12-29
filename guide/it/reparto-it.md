# Guida rapida per il reparto IT

EduWISP gira su quattro tipi di server Debian 13, installati dalla stessa ISO firmata:
**scuola o famiglia** (i dati), **backup** (archivi cifrati), **proxy** (l'unico con l'indirizzo
pubblico) e **dashboard** (gestione di tutti i server, solo dalla rete interna).

## 1. Installare

1. Scarica la ISO da eduwisp.org e verificane la firma.
2. Prepara la chiavetta delle risposte (`eduwisp-risposte`, su Linux, Windows o Mac): una sola
   chiavetta per tutti i server, ognuno riconosciuto dal suo MAC.
3. Avvia ogni server dalla ISO con la chiavetta inserita: si installa da solo. Senza chiavetta,
   l'installatore fa le domande a schermo.
4. Ordine consigliato: backup → scuola e famiglia → proxy.

## 2. Collegare i server

Con Ansible: backup remoto, posta per gli avvisi, siti sul proxy, certificati, log di sicurezza
inoltrati al backup. Alla fine prova un backup e un ripristino.

## 3. Lavoro di tutti i giorni: la dashboard

![Tutti i server a colpo d'occhio](../../img/dashboard-tutti.jpg)

Stato di dischi, servizi, backup e certificati per ogni server. Dalla scheda **Azioni**:

![Azioni con conferma](../../img/dashboard-azioni.jpg)

- **Aggiorna i pacchetti**, **Backup adesso**, **Ricarica il certificato**: una conferma;
- **Ripristina da un backup…**: scegli il backup dall'elenco, nome del server e nuovo codice;
- **Reinstalla il server…**: ISO firmata, risposte, nome, nuovo codice, password della chiave.

Ripristino e reinstallazione partono dopo 10 minuti, si annullano e mandano un'email.

![Ripristino: si sceglie il backup](../../img/dashboard-ripristina.jpg)

## 4. Da ricordare

- Conserva fuori dai server passphrase e chiave degli archivi Borg e le credenziali generate.
- Le richieste delle autorità si gestiscono solo per iscritto (pagina «Autorità e registro»).
- Nessun servizio a pagamento: tutto è software libero.
