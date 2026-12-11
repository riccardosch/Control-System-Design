> Documento di stato dell'utente, copiato com'è l'11/12/2026 (il testo qui sotto non è stato modificato).
> Dopo la copia, i commit 0337ccd e bfc0da0 sono stati portati anche su `main`: dove il testo dice
> «solo sul branch», oggi `main` e il branch di lavoro coincidono.

# Riorganizzazione del file "Control System"

Repository `riccardosch/Control-System-Design`, branch di lavoro `claude/laughing-lamport-6nrxhe`.
Il file è `main.tex` con un file per capitolo in `capitoli/`: 10 unità, 76 capitoli, 97 pagine, fino
alla lezione 18. Obiettivo: togliere le spiegazioni ripetute e ordinare il file come un libro, senza
perdere contenuto. Si procede a step, ognuno chiuso da un commit di controllo (v0, v1, v2...).

## Stato al 11/12/2026

- **Step 1 fatto.** v0 = commit 6889ec3, v1 = commit 84e3dd2, su branch e main. Verifica superata:
  97 pagine identiche a v0, nel testo e come immagini. I tag v0 e v1 esistono solo nella sessione di
  Claude Code (push rifiutato): si creano dal PC con `git tag -a v0 6889ec3 ...`, `git tag -a v1 84e3dd2 ...`,
  `git push origin v0 v1`.
- **Analisi per gli step 2 e 3** (commit 0337ccd, solo sul branch): `controllo/ordine_v1.md`
  (dipendenze e ordine) e `controllo/ripetizioni_v1.md` (18 tagli in 10 gruppi).
- **Step 2 (riordino): da lanciare** con il prompt dell'11/12. Il controllo dei rimandi espliciti
  per il nuovo ordine è fatto: su 123 rimandi a capitoli, 33 puntano in avanti prima e dopo, nessuno nuovo.

## Nuovo ordine (step 2)

| | Unità | Capitoli (file) |
|---|---|---|
| 1 | Segnali, sistemi e conversione | ex Unità 2 |
| 2 | Approssimazione del controllore discreto | ex Unità 1 |
| 3 | Equivalente discreto del processo | invariata |
| 4 | Zeri instabili | invariata |
| 5 | Poli del sistema campionato e scelta di T | come prima, più risposta_frequenza_discreta dopo risposta_zoh |
| 6 | Identificazione | ex Unità 7 |
| 7 | Feedforward | limiti_attuatore, inversione_processo, feedforward_feedback, feedforward_limiti, feedforward_motore, riferimenti_quadratura |
| 8 | Disturbi e sensitività | disturbi_schema, disturbi_persistenti, disturbi_non_persistenti, sensitivita, teorema_bode, mantra, respect_unstable |
| 9 | Retroazione dallo stato e regolazione | invariata |
| 10 | Inseguimento | modello_interno, inseguimento_stato |
| 11 | Stima dello stato | osservabilita, stimatore_predittore, principio_separazione, velocita_stimatore, poli_stimatore, massa_stimatore, stato_stimato_disturbi |

L'unità «Dal modello al controllo» sparisce. La lezione 19 (osservatore dei disturbi) va in coda a
«Stima dello stato». Regola delle pagine: il primo capitolo di ogni unità non ha `\newpage`, gli altri
sì, tranne confronto_metodi e welch.

## Decisioni per lo step 3 (tagli delle ripetizioni)

I numeri dei capitoli qui sotto sono quelli di v1.

- **Gruppi di tagli** di `ripetizioni_v1.md`: tutti, un commit per gruppo. K (stimatore) per ultimo,
  dopo la lezione 19, perché l'osservatore dei disturbi riprenderà quel materiale.
- **G, DFT di una sinusoide su un bin**: restano tutte e due le dimostrazioni, in U7.4 (non_parametrica),
  dove il risultato serve la prima volta. Principale: la serie geometrica con gli esponenziali, con le
  righe di intuizione del prof. Subito dopo: il conto trigonometrico di U7.8 (dft_bin), in un riquadro
  «Dimostrazione alternativa (come a lezione)». La ripetizione dentro U7.4 (DFT dell'ingresso) diventa un richiamo.
- **H, motore DC in tensione** (scelta B, e regola del progetto: le equazioni di fisica si ricavano la
  prima volta che compaiono): il conto completo di U7.11 (parte_nota) va in U7.1 (modello_per_controllo).
  In U7.11 resta la formula finale con un rimando. La parte meccanica è già ricavata in U4.5 (motore
  comandato in corrente); in U7.1 si richiama. Da uniformare: in U4.5 l'attrito si chiama B_m, altrove B.
- **Massa** (scelta B): la derivazione da Newton (U9.5) va in U3.2 (pd_stato), dove serve la prima volta.
- **Elenco «come si svolge l'esame»** (U3.5): proposto in testa al documento, da confermare.

## Da decidere più avanti

- `studio.tex` (53 pagine, file unico con 70 rimandi scritti a mano): non toccarlo fino alla fine
  dello step 3; poi allinearlo o rigenerarlo dal file nuovo.
- Interruzioni di pagina: 64 capitoli su 76 iniziano con `\newpage`, quindi i tagli fanno guadagnare
  poco (97 → 96 pagine; senza quei `\newpage` sarebbero 91 → 88). Da rivedere dopo lo step 3.
- `\jot` (spazio tra le righe delle equazioni su più righe): 3pt nei capitoli fino a «Il modello per il
  controllo», 8pt dopo, per un `\setlength` rimasto fuori da un gruppo. Conservato com'è in ogni file;
  da uniformare o no.
