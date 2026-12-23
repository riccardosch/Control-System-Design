# Stile standard degli appunti (Control System)

Riferimento da seguire per ogni nuova parte di `main.tex`.
Modello: il capitolo **Eulero all'indietro** (e **Tustin**, impostato allo stesso modo).

## Struttura
- `\part{...}` = unità; intestazione su una sola riga: "Unità N: Titolo".
- `\section{...}` = capitolo; la numerazione riparte da 1 a ogni unità.
- Dopo ogni `\section{...}`: `\lezione{L16}` con le lezioni da cui viene il capitolo (compare in alto a destra).
- `\paragraph{...}` = passi interni al capitolo.
- Ogni capitolo su un metodo inizia in una pagina nuova (`\newpage`) e, se possibile, sta in una pagina.
- Intestazione compatta con `center` (niente `\maketitle`).
- Prima pagina: intestazione e indice (`tocdepth` 1: solo unità e capitoli); le unità iniziano dopo.
  L'indice è su due colonne, con `\cftbeforepartskip` a `0pt plus 1pt`. In `main.tex`, dalla L20, le voci
  sono in `\footnotesize` e quelle delle unità in `\small` (`\cftpartfont`, `\cftpartpagefont`): con 89
  capitoli la prima pagina è piena. Se non ci sta più, il passo successivo è accorciare i titoli che
  vanno a capo nell'indice. In `studio.tex` le voci sono ancora in `\small` con le unità a grandezza
  normale, l'intestazione è su una riga e `\multicolsep` è ridotto.

## Schema di un capitolo su un metodo
1. Equazione di partenza -> equazione approssimata, sulla stessa riga, con il grafico piccolo a destra
   (due `minipage` affiancate).
2. `\paragraph{Forma ricorsiva.}`
3. `\paragraph{Trasformata Z.}`: tutti i passaggi, poi elenco puntato delle proprietà usate
   (linearità, ritardo), poi lo sviluppo algebrico.
4. Frase di confronto con il caso continuo.
5. Risultato finale nel riquadro `soluzione`.
6. `\paragraph{Lettura come derivata.}`

## Equazioni
- Nessun numero: compare solo se l'equazione è richiamata con `\eqref` (`showonlyrefs`).
- Passaggi **a due a due**, affiancati sulla stessa riga, con la freccia in mezzo.
- Freccia: sempre `\freccia` (con scritta sopra: `\freccia[\Zt^{-1}]`). Non usare `\Longrightarrow`.
  È una freccia corta con ampio spazio attorno (larghezza totale `1.4cm`, definita nel preambolo).
- Se una riga non sta nel margine, ridurre il corpo (`\small`, `\footnotesize`), non lo spazio.

## Riquadri
- Bianco e nero, nessun colore; angoli squadrati; bordo `0.6pt`.
- `definizione` per le definizioni, `soluzione` per il risultato finale di un metodo.
- Richiami di teoria affiancati (es. Laplace a sinistra, Z a destra) con `tcbraster`.
- Link senza riquadri (`hyperref` con `hidelinks`).

## Grafici
- TikZ, piccoli, in bianco e nero, aree tratteggiate.
- Usare lo stile `grafico` e il comando `\assi` del preambolo.

## Testo
- Italiano, frasi brevi in stile appunti.
- Simboli: `T` periodo di campionamento; `\e`, `\Lap`, `\Zt` dal preambolo.
- Dove il prof dice che qualcosa serve (o non serve) all'esame: `\peresame{}` dal preambolo, che scrive
  **Per Esame:** in rosso (unica eccezione al bianco e nero), seguito da ciò che ha detto il prof.
- Fonte dei contenuti: `Lezioni_complete/`.

## Versione studio (`studio.tex`)
- Concentrato di `main.tex`: stesse unità e stessi capitoli, con gli stessi titoli e la stessa
  numerazione, così i rimandi "Unità X, cap. Y" valgono in tutti e due i file.
- Si tengono: titoli (`\paragraph`), passaggi delle dimostrazioni, riquadri `definizione` e
  `soluzione`, `\peresame{}`, tabelle di risultati, codice.
- Si tolgono: figure (niente TikZ), aneddoti, citazioni e commenti a voce senza contenuto tecnico;
  il testo di raccordo si riduce a una riga, con "->".
- I capitoli scorrono di seguito (niente `\newpage`); ogni unità comincia su una pagina nuova;
  nessun rientro di paragrafo.
- A ogni nuova lezione aggiornare anche `studio.tex`, con le stesse regole. **Regola sospesa** fino alla
  fine dello step 3 della riorganizzazione (decisione dell'utente dell'11/12/2026): le lezioni 19 e 20
  sono solo in `main.tex`.
