# Ripetizioni — analisi su v1

Mappa delle spiegazioni ripetute, con la proposta di dove tenerle («sede») e di cosa fare delle
altre. **Niente è stato cambiato**: file e righe sono quelli di v1 (commit 84e3dd2); unità e capitoli
con la numerazione di oggi (U3.4 = Unità 3, cap. 4).

Azioni proposte:

- **RIMANDO**: si toglie la spiegazione e resta al massimo una riga di richiamo, con il rimando automatico alla sede;
- **ACCORCIARE**: si tiene solo la parte nuova, il resto diventa un rimando;
- **FONDERE**: due versioni dello stesso conto diventano una sola, nella sede, e le parti nuove si spostano lì;
- **LASCIARE**: ripetizione breve, voluta o già ridotta a un rimando: non si tocca.

## Riepilogo

- **18 tagli in 10 gruppi.** Tolgono 251 righe di sorgente su 7476 (3,4%) e circa 560 parole di
  testo su 20473 (2,7%, stesso conteggio di `parole_v1.csv`), più le formule e 2 figure che le accompagnano.
- **Prova di compilazione** su una copia, con ogni intervallo sostituito da una riga di richiamo:
  0 errori, 0 rimandi non definiti, 0 avvisi RIMANDO, **97 → 96 pagine**.
  - Il guadagno è piccolo perché 64 capitoli su 76 iniziano con `\newpage`: lo spazio liberato resta
    bianco in fondo all'ultima pagina del capitolo.
  - Senza quei `\newpage` lo stesso confronto dà **91 → 88 pagine**. I tagli valgono circa 3 pagine
    di contenuto, che si recuperano solo rivedendo le interruzioni di pagina dopo i tagli.
- Due tagli (B1 e C, ~15 parole) hanno senso solo se l'Unità 2 va prima dell'Unità 1 (vedi `ordine_v1.md`).

| gruppo | argomento | sede proposta | ripetizioni da togliere | azione | parole |
|---|---|---|---|---|---|
| G | DFT di una sinusoide su un bin (3 volte) | U7.4 non_parametrica:141-178 | U7.4:183-200; U7.8 dft_bin:10-92, 122-132, 139 | FONDERE | ~230 |
| B | Tenuta: definizione, rettangolo, scala in ritardo di T/2 | U2.5, U3.4, U5.6 | U1.1:50-51 (*); U5.6:14-16; U7.3:62-92; U7.9:39-61 | RIMANDO, ACCORCIARE | ~95 |
| K | Stimatore: motivazione, equazione, errore | U10.3:8-10; U10.4:54-89 | U10.3:52-61; U10.4:8-10 | ACCORCIARE, RIMANDO | ~78 |
| L | Doppio integratore discreto | U3.2 pd_stato:104-145 | U9.5:80-91 | RIMANDO | ~37 |
| I | Feedforward: idea e limiti | U6.3 inversione_processo | U8.1:24-37 | ACCORCIARE | ~35 |
| D | Da dove viene il ritardo di calcolo | U2.3 tempo_reale:31-40 | U4.2:9-11 | RIMANDO | ~25 |
| H | Motore DC comandato in tensione | U7.1 modello_per_controllo:117-165 | U7.11:55-95 | RIMANDO | ~24, 1 figura, 3 equazioni |
| Q | Note «Per Esame» ripetute | U3.5 esempio_guadagno_statico:103-118 | U9.8:86-87; U10.8:89-90 | ACCORCIARE | ~20 |
| C | Causalità nel discreto | U2.2 proprieta_sistemi:49-79 | U1.6:43-45 (*) | RIMANDO | ~9 |
| A | Modi campionati con i residui | U3.4 pd_trasferimento:95-107 | U5.1:29-35 | RIMANDO | ~6, 1 equazione |

(*) solo se l'Unità 2 va prima dell'Unità 1.

## I gruppi nel dettaglio

### G. DFT di una sinusoide su un bin — FONDERE (~230 parole)

Lo stesso risultato ($Y_\ell=-jNA/2$, $Y_{N-\ell}=Y_\ell^*$, zero altrove) è ricavato tre volte, con
lo stesso titolo del riquadro e la stessa verifica $N=32$, $\ell=5$.

- **Sede: U7.4 non_parametrica:141-178.** Eulero sul seno, serie geometrica, i tre casi e il riquadro «DFT di una sinusoide su un bin».
- **U7.4 non_parametrica:183-200** «DFT dell'ingresso»: lo stesso conto con $u_d$ al posto di $y_d$.
  → RIMANDO al riquadro di 170-178. Il riquadro «DFT dell'ingresso» (202-212) può restare, ridotto a una riga.
- **U7.8 dft_bin** «Conto completo»: lo stesso conto con le formule trigonometriche (10-92), lo
  stesso riquadro (122-132) e la stessa verifica (139). → FONDERE: si tengono solo le parti nuove, in
  coda a U7.4 o in un U7.8 ridotto:
  - il caso $m=-\ell$ e la periodicità $Y_{m+N}=Y_m$ (93-109);
  - perché tutti gli altri bin sono nulli (111-119);
  - la simmetria hermitiana per un segnale reale qualsiasi (133-138);
  - la frequenza angolare discreta $\theta_\ell$ (140).
- **Da decidere:** se il conto con le formule trigonometriche è quello svolto dal prof a lezione,
  conviene tenere quello come sede e togliere l'altro.
- **LASCIARE:** U7.4:38-41 (riquadro con la serie geometrica) e 117-139 (la sua dimostrazione):
  sono enunciato e dimostrazione, non una ripetizione.

### B. Tenuta di ordine zero (~95 parole, 1 figura)

**B1. La definizione.**

- **Sede: U2.5 convertitore_da:36-41** (riquadro definizione).
- **U1.1 problema_approssimazione:50-51** (paragrafo di due righe). → RIMANDO, solo se l'Unità 2 va prima dell'Unità 1; altrimenti LASCIARE.

**B2. Il rettangolo e $H_0(s)$.**

- **Sede: U3.4 pd_trasferimento:8-13 e 43-48.** Il rettangolo come differenza di due gradini e la sua trasformata con la proprietà del ritardo.
- **U5.6 risposta_zoh:14-16** ricava di nuovo il rettangolo. → ACCORCIARE: «è il rettangolo dell'Unità 3, cap. 4»; la formula di $H_0(s)$ (17-21) resta.

**B3. La scala: ampiezza sinc e ritardo di mezzo periodo.**

- **Sede: U5.6 risposta_zoh:63-82** (calcolo di $H_0(j\omega)$ e riquadro) e **118-127** («Nel tempo»).
- **U7.3 limiti_identificazione:62-92** («3. Misure con il computer»: scala, sinc, ritardo, figura).
  → ACCORCIARE a una riga, con rimando a U5.6 e a U7.9, dove l'effetto si corregge.
- **U7.9 correzione_tenuta:39-61** («Cosa succede davvero», testo e figura). → RIMANDO a U5.5 e U5.6.
  Resta «Conseguenza» (63-71), che è nuova.
- **LASCIARE:**
  - U4.6 stima_ritardo:53-62: anticipo con rimando, serve lì per stimare il ritardo dalla fase;
  - U5.5 t_grande:18-55: esempio numerico a $\Omega_s/4$, rimanda già a U5.6;
  - U7.9:73-82: già ridotto a un richiamo;
  - U6.1 risposta_frequenza_discreta:58-62: $G_d\approx G\,e^{-j\omega T/2}$, una riga con rimando.

### K. Stimatore (~78 parole)

- **Sede della motivazione: U10.3 osservabilita:8-10.**
- **Sede dello stimatore: U10.4 stimatore_predittore:54-89.** Copia più correzione, innovazione, errore con $\Phi-LH$, dead-beat, riquadro.
- **U10.4:8-10** «Perché uno stimatore»: la stessa motivazione di U10.3:8-10 (stati non accessibili, sensori costosi). → RIMANDO.
- **U10.3:52-61** «Lo stimatore»: la stessa equazione e lo stesso errore di U10.4:54-70.
  → ACCORCIARE: si tiene solo che la matrice dell'errore è $\Phi-LH$, la trasposta di quella del duale, con rimando al cap. 4.
- **LASCIARE:**
  - U8.6 disturbi_non_persistenti:50-57: anticipo del prof nella lezione sui disturbi, sei righe; manca un rimando in avanti a U10.4;
  - U10.3:69-72 e U10.8:75-78: due righe di `acker` sul duale;
  - U10.3:35-40 e U10.8:18-24: $\mathcal O$ della massa (in U10.8 basterebbe $\mathcal R$, ma è una sola formula).

### L. Doppio integratore (~37 parole)

- **Sede: U3.2 pd_stato:104-145.** A, B, C, $\Phi=I+AT$, $\Gamma$, $P_d(z)$, lettura fisica, \peresame.
- **U9.5 schema_regolazione:80-91** «In discreto»: stessi $\Phi$ e $\Gamma$, stessa lettura fisica,
  più un \peresame che ripete U3.2:107. → RIMANDO. Resta una riga con $\Phi$ e $\Gamma$, che servono subito dopo nell'esempio.
- **LASCIARE:**
  - U9.5:57-78: il modello ricavato da Newton, con la notazione F, G, H usata in tutta l'Unità 9.
    In alternativa la derivazione da Newton può passare in U3.2:106, che oggi dà A, B, C senza ricavarle;
  - U10.2:8-10 e U10.8:8-12: richiami di una riga con rimando;
  - U9.7:33-50 e 70-79: applicano il nucleo alla massa, quindi contenuto nuovo.

### I. Feedforward (~35 parole)

- **Sede: U6.3 inversione_processo:25-47 e 115-130.** Idea $U=P^{-1}Y^*$, gradino di velocità che diventa un impulso, rampa, i quattro problemi.
- **Sede: U6.4 feedforward_feedback:62-104.** Feedforward più retroazione, riquadro «99% FF».
- **U8.1 feedforward_limiti:24-37** («L'idea» e «Tre avvertenze»): la stessa equazione di U6.3:26 e tre dei quattro problemi.
  → ACCORCIARE a una frase con rimando a U6.3. Resta il punto 1 (riferimento senza discontinuità), con il rimando a U8.2.
- **LASCIARE:**
  - U8.2: il motore con il generatore di traiettoria e il riferimento liscio (sin contro 1−cos) è un esempio nuovo;
  - U8.3:91-94: riassunto di quattro righe che porta ai disturbi;
  - U8.9: il mantra, che rimanda già a U6.4;
  - U10.1:7-15 e 56-65: un richiamo con rimando e il conto $E=0$, nuovo.

### D. Da dove viene il ritardo di calcolo (~25 parole)

- **Sede: U2.3 tempo_reale:31-40.** Un periodo: RTC, $T_{ADC}$, $T_{CPU}$, $T_{DAC}$. A riga 59 annuncia già che l'argomento si riprende nell'Unità 4.
- **U4.2 ritardo_calcolo:9-11** «Da dove viene». → RIMANDO. Resta la definizione di $\Delta$ (28-34).

### H. Motore DC comandato in tensione (~24 parole, 1 figura, 3 equazioni)

- **Sede: U7.1 modello_per_controllo:117-165.** Motore comandato in corrente, poi in tensione con $L=0$ e la bemf in retroazione: $\Omega/V=k'/(s+p')$.
- **U7.11 parte_nota:55-95**: parte elettrica, parte meccanica, $L\simeq0$, bemf come attrito, schema a blocchi; stessa derivazione e stesso risultato.
  → RIMANDO. Restano 97-100 ($G(s)$ con l'integratore della posizione) e il resto del capitolo.
- **Da decidere:** la derivazione di U7.11, dalle equazioni delle due parti, è più completa di
  quella di U7.1, fatta con l'algebra dello schema a blocchi. Si può tenere la prima e spostarla in U7.1.
- **LASCIARE:**
  - U4.5 zeri_campionamento: motore comandato in corrente, per il grado relativo;
  - U6.3:69-75: inversione del blocco elettrico, altro scopo;
  - U8.2:53-58: significato fisico dei coefficienti, rimanda già a U7.11.

### Q. Note «Per Esame» ripetute (~20 parole)

Su 8 \peresame, la sede è l'elenco «come si svolge» in **U3.5 esempio_guadagno_statico:103-118**;
cinque note ripetono un suo punto.

- **LASCIARE:**
  - U3.2 pd_stato:107: la nota sul posto, a cui l'elenco rimanda;
  - U3.4 pd_trasferimento:153: una riga;
  - U6.1 risposta_frequenza_discreta:64: anche questa sul posto, e l'elenco ci rimanda;
  - U10.9 stato_stimato_disturbi:213-216: dice dove porta il capitolo e aggiunge il laboratorio.
- **U9.5 schema_regolazione:90-91**: si toglie con il gruppo L.
- **U9.8 stato_riferimento_nx:86-87** e **U10.8 massa_stimatore:89-90**. → ACCORCIARE: rimando
  all'elenco, più la parte propria (i volani servono per il ragionamento; il conto di K e L per la massa).
- Facoltativo: spostare l'elenco di U3.5 in testa al documento (vedi `ordine_v1.md`).

### C. Causalità nel discreto (~9 parole)

- **Sede: U2.2 proprieta_sistemi:49-79.** Perché grado del numeratore ≤ grado del denominatore; il riquadro dice anche «in discreto $m\le n$».
- **U1.6 dal_cd_al_codice:43-45.** → RIMANDO, solo se l'Unità 2 va prima dell'Unità 1.
- **LASCIARE:** U7.11 parte_nota:44-51: il derivatore ideale non è realizzabile; è un'applicazione, non una ripetizione.

### A. Modi campionati (~6 parole, 1 equazione)

- **Sede della serie geometrica e di $p_d=e^{pT}$: U1.4 matching_poli_zeri:34-58.**
- **Sede del caso generale con i residui: U3.4 pd_trasferimento:95-107.**
- **U5.1 modi_campionato:29-35** «Poli distinti. già visto»: la stessa formula di U3.4:97-99. → RIMANDO.
  È anche uno dei 10 «rimandi senza numero» di `rimandi_v1.md`, che così diventa automatico.
- **LASCIARE:**
  - U3.2:99-101 e U6.1:16-17: una riga ciascuno;
  - U5.3: la mappa completa, nuova;
  - U9.3:93-95, U10.4:46-49 e U10.7:37-43: richiami brevi, quasi tutti con rimando.

## Controllate e lasciate

Ripetizioni trovate ma da non toccare, perché brevi, volute o in contesti diversi:

- **Rumore di misura e sensitività**: U2.6 rumore_quantizzazione:13-17 e 40-62 contro U8.4
  disturbi_schema:44-47 e U8.7 sensitivita:37-47. È lo stesso conto in due contesti
  (quantizzazione; teoria generale con S, W e Bode), già collegati dal rimando in U8.7:52.
- **Saturazione**: U4.1 progetto_diretto:103-104 (due righe) annuncia quello che U4.4
  cancellazione_zeri:17-31 spiega con la definizione; U6.2:75-76 aggiunge la causa fisica.
- **Impulso di Kronecker**: è nel riquadro dei richiami di U1.1 e nella definizione di U3.1
  definizione_pd:32-36 (una formula).
- **Raggiungibilità e aliasing**: U5.2 poli_complessi_aliasing:123-129 e U9.3 allocazione_poli:30-61, già collegati.
- **Integratore discreto, polo in $z=1$**: U3.5:61, U4.3:7-14, U9.6:59-61 e U9.11:27-34, menzioni brevi con scopi diversi.
- **Equilibri**:
  - U9.7 equilibri_nucleo:8-13 riprende la conclusione di U9.6:63-67, in sei righe che introducono il capitolo, con rimando;
  - U9.8:8-14 riprende U9.5:13-16.
- **Primo ordine discreto**: U9.10 calcolo_nx_nu:55-64 ($\Phi=e^{-pT}$, $\Gamma$) e U3.5:32-39, lo stesso conto con $p=10$.
- **Definizione all'inizio e riquadro alla fine con lo stesso enunciato** (U3.1:24-27 e 57-65;
  U9.1:22-30 e 51-58): è lo schema dei tuoi appunti, non una ripetizione da togliere.
- **Eulero e Tustin** (U1.2 e U1.3): la struttura parallela è voluta.

## Nota trovata durante la lettura (non toccata)

- `capitoli/modello_per_controllo.tex:165`: «relaizione», refuso per «relazione».
