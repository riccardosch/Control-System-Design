# Ordine delle unità — analisi su v1

Proposta di ordine ricavata dalle dipendenze fra capitoli. **Niente è stato cambiato**: file e righe
sono quelli di v1 (commit 84e3dd2); unità e capitoli con la numerazione di oggi.

## In breve

- L'ordine attuale segue già quasi del tutto le dipendenze. L'unico punto contro è l'Unità 1, che usa
  la tenuta, la catena A/D–D/A e la causalità prima che l'Unità 2 le definisca.
- **Proposta: scambiare le Unità 1 e 2.** Le altre restano dove sono.
- **Prova su una copia:** compila senza errori, 0 rimandi non definiti, 0 avvisi RIMANDO, 97 pagine come oggi.
- In `main.tex` cambia solo la posizione di un blocco di 9 righe. Nessun capitolo cambia unità,
  quindi tutti i rimandi si aggiornano da soli.

## Come l'ho ricavato

- **Rimandi espliciti:** 122 a un capitolo e 10 a un'unità intera; 71 collegano unità diverse.
- **Dipendenze implicite:** 19, lette nel testo: un concetto usato prima del capitolo che lo spiega
  per esteso, senza rimando. Sono elencate in fondo.
- **Conteggio:** per ognuno dei 3.628.800 ordini possibili delle 10 unità ho contato i rimandi e le
  dipendenze che puntano in avanti.
- **Controllo a mano:** ho poi guardato uno per uno quelli rimasti, perché non tutti sono un problema:
  - un **annuncio** in avanti («si riprende nell'Unità 4») è normale;
  - un **uso** in avanti (un concetto che serve prima di essere spiegato) no.

Rimandi espliciti fra unità diverse (riga: unità che rimanda; colonna: unità citata):

| da \ a | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| U1 | | | | | | | | | | |
| U2 | | | | 1 | | | | | | |
| U3 | 1 | | | 2 | | 1 | | | | |
| U4 | 1 | | 4 | | 1 | | | | | |
| U5 | 1 | | 2 | 2 | | | 1 | | | |
| U6 | | | | | 4 | | 3 | | | |
| U7 | | | | | 1 | 2 | | | | |
| U8 | | 1 | | 2 | 1 | 3 | 2 | | | |
| U9 | | | 6 | 1 | 3 | | | 2 | | 2 |
| U10 | | | 2 | | 1 | | | 6 | 12 | |

Le caselle sopra la diagonale sono i rimandi in avanti (11).

## L'ordine attuale

Puntano in avanti:

- **6 rimandi a capitolo:**
  - U3.5→U6.1: elenco sull'esame;
  - U4.6→U5.6: anticipo della fase della tenuta, con la formula;
  - U5.6→U7.9 e U6.1→U7.9: dove si corregge la tenuta;
  - U9.1→U10.3 e U9.9→U10.3: stimatori.
- **5 rimandi a unità:** U2.3, U3.2 e U3.4 → Unità 4; U6.2 e U6.4 → Unità 7.
- **3 dipendenze implicite:** U1.1 usa la tenuta (definita in U2.5) e la catena A/D (U2.4); U1.6 usa la causalità (riquadro in U2.2).

I rimandi espliciti in avanti sono tutti annunci o anticipi voluti. L'unico uso in avanti è nell'Unità 1.

## Proposta: l'Unità 2 prima dell'Unità 1

| nuova | oggi | titolo | lezioni |
|---|---|---|---|
| 1 | 2 | Segnali, sistemi e conversione | L3–L5 |
| 2 | 1 | Approssimazione del controllore discreto | L3–L4 |
| 3–10 | 3–10 | invariate | |

Effetti:

- **Dipendenze implicite:** le 3 in avanti diventano all'indietro. Ne nasce una sola, trascurabile:
  U2.2:77 nomina «l'equazione alle differenze», definita in U1.6, un termine noto dai corsi precedenti.
- **Rimandi espliciti in avanti:** restano 6 + 5, tutti annunci.
- **Ripetizioni:** due diventano rimandi all'indietro (gruppi B1 e C di `ripetizioni_v1.md`).
- **Lezioni:** le due unità iniziano entrambe con la lezione 3, quindi non si torna indietro.
- **Autonomia dell'Unità 2:** non usa la trasformata Z né $C_d$ o $P_d$ (controllato), quindi può stare in testa da sola.
- **Rimandi senza numero:** nessuno dei 10 di `rimandi_v1.md` è nelle Unità 1 o 2, quindi lo scambio non li tocca.

Per applicarla: in `main.tex` il blocco dell'Unità 2 (righe 173-181, da `\part{Segnali, sistemi e conversione}`
a `\input{capitoli/rumore_quantizzazione.tex}%`) va prima del blocco dell'Unità 1 (righe 162-170).
Le righe `\newpage` e `\normalsize` fra i due restano in mezzo.

## Alternative scartate

| ordine | in avanti: cap., unità, impliciti | perché no |
|---|---|---|
| 1 2 3 4 5 6 7 8 9 10 (attuale) | 6, 5, 3 | l'Unità 1 usa concetti dell'Unità 2 |
| **2 1 3 4 5 6 7 8 9 10** | **6, 5, 1** | **proposta** |
| 2 3 1 4 5 6 7 8 9 10 | 6, 6, 3 | l'Unità 3 confronta il suo metodo esatto con Eulero e Tustin in 5 punti: definizione_pd:7, pd_stato:71, pd_trasferimento:89 e 151, esempio_guadagno_statico:91-99 |
| 1 2 3 5 4 6 7 8 9 10 | 7, 5, 3 | le regole per scegliere $T$ (U5.7) usano il ritardo di calcolo (U4.2) |
| 2 1 3 4 5 7 6 8 9 10 | 7, 3, 1 | è il minimo del conteggio (10 rimandi espliciti in avanti contro 11) solo perché l'Unità 6 annuncia due volte l'identificazione; l'Unità 7 invece *usa* la risposta in frequenza discreta di U6.1 (correzione_tenuta:108, modello_parametrico:76) |
| Unità 9 e 10 scambiate | — | l'Unità 10 rimanda 12 volte all'Unità 9; i 2 rimandi dall'Unità 9 all'Unità 10 sono annunci degli stimatori |
| Unità 8 dopo la 9 | — | le Unità 9 e 10 usano feedforward e disturbi dell'Unità 8 (8 rimandi) |

## Spostamenti di capitoli (facoltativi)

Non cambiano l'ordine delle unità, ma vanno decisi insieme alle ripetizioni.

1. **Elenco «come si svolge l'esame»** (U3.5 esempio_guadagno_statico:103-118) in testa al documento,
   prima dell'Unità 1. È un'informazione generale, non legata al guadagno statico; i \peresame che lo
   ripetono diventerebbero rimandi a quella pagina.
2. **U7.8 «Conto completo» fuso con U7.4** (gruppo G). L'Unità 7 passerebbe da 11 a 10 capitoli; i
   rimandi si aggiornano da soli (nell'Unità 7 non ci sono numeri scritti a mano).
3. **Derivazione da Newton del modello della massa** (U9.5:57-60) spostata in U3.2, prima delle matrici (gruppo L).

## Prima di applicare

- **`studio.tex`** ha la stessa struttura in 10 unità e 70 rimandi scritti a mano («cap. N»), non
  convertiti in v1. Se si riordina `main.tex`, va deciso se riordinare anche `studio.tex`; in quel
  caso conviene prima convertire quei rimandi come in v1.
- **`massa_stimatore.tex:77`** ha «(cap. 7)» scritto a mano dentro un `lstlisting`. Lo scambio delle
  Unità 1 e 2 non lo tocca; va corretto a mano se cambiano i capitoli dell'Unità 10.
- **Pagine:** 64 capitoli su 76 iniziano con `\newpage`, e lo scambio lascia il documento a 97 pagine.

## Dipendenze implicite usate (19)

| capitolo che usa | capitolo che spiega | concetto |
|---|---|---|
| U1.1 problema_approssimazione | U2.5 convertitore_da | tenuta (definizione completa) |
| U1.1 problema_approssimazione | U2.4 convertitore_ad | catena A/D |
| U1.6 dal_cd_al_codice | U2.2 proprieta_sistemi | causalità |
| U2.2 proprieta_sistemi | U1.6 dal_cd_al_codice | «equazione alle differenze» |
| U3.1 definizione_pd | U1.1 problema_approssimazione | impulso di Kronecker, trasformata Z (riquadro dei richiami) |
| U3.4 pd_trasferimento | U1.4 matching_poli_zeri | $p\to e^{pT}$, serie geometrica |
| U4.2 ritardo_calcolo | U2.3 tempo_reale | origine del ritardo |
| U5.3 mappa_s_z | U1.4 matching_poli_zeri | stabilità, $\lvert e^{pT}\rvert$ |
| U5.6 risposta_zoh | U3.4 pd_trasferimento | rettangolo e $H_0(s)$ |
| U6.1 risposta_frequenza_discreta | U1.4 matching_poli_zeri | $\mathcal Z[p^k]$ |
| U6.2 limiti_attuatore | U4.4 cancellazione_zeri | saturazione |
| U7.3 limiti_identificazione | U5.6 risposta_zoh | scala della tenuta |
| U7.11 parte_nota | U2.2 proprieta_sistemi | realizzabile = proprio |
| U8.4 disturbi_schema | U2.6 rumore_quantizzazione | rumore di misura = riferimento |
| U8.7 sensitivita | U2.6 rumore_quantizzazione | $S$, $PS$, $-W$ |
| U9.5 schema_regolazione | U3.2 pd_stato | doppio integratore |
| U9.10 calcolo_nx_nu | U3.5 esempio_guadagno_statico | primo ordine discreto |
| U9.11 azione_integrale | U1.2 eulero | rettangoli di Eulero |
| U10.4 stimatore_predittore | U5.1 modi_campionato | modi $\lambda^k$, $k^q\lambda^k$ |
