# Rimandi — v1

Rimandi scritti a mano convertiti in rimandi automatici da `strumenti/dividi_v1.py`
(passaggio da v0 a v1). File e righe sono quelli di v1; «punta a» usa la numerazione di oggi.

Forme usate (si sostituiscono solo le cifre: spazio normale, `~` e a capo restano quelli
dell'originale, così gli a capo del PDF non cambiano):

- `Unità M, cap. N` → `Unità \ref{cu:<cap>}, cap. \ref{c:<cap>}`: il numero dell'unità si ricava dal capitolo citato;
- `cap. N` (capitolo N della stessa unità) → `cap. \ref{c:<cap>}\stessaunita{<cap>}`;
- `Unità M` (l'unità intera) → `Unità \ref{u:<unità>}`.

## Riepilogo

- convertiti: **125** (59 «Unità M, cap. N», 56 «cap. N», 10 «Unità M»);
- lasciati com'erano perché ambigui o verso capitoli inesistenti: **0**;
- non convertiti di proposito: 7 «pag. N» (pagine degli appunti del prof) e 1 dentro un `lstlisting`, dove `\ref` non funziona;
- da ricontrollare a mano dopo il riordino: 7 intervalli ed elenchi, 10 rimandi senza numero, 1 in `lstlisting`.

## Da ricontrollare a mano dopo il riordino

### Intervalli ed elenchi

Convertiti numero per numero, ma dopo il riordino i capitoli potrebbero non essere più
consecutivi (o non stare più nella stessa unità).

| file | riga | originale | forma nuova | punta a |
|---|---|---|---|---|
| capitoli/progetto_diretto.tex | 111 | `cap. 3 e 5` | `cap. \ref{c:esempi_ritardo}\stessaunita{esempi_ritardo} e \ref{c:zeri_campionamento}\stessaunita{zeri_campionamento}` | U4 c3 Esempi con ritardo; U4 c5 Zeri di campionamento |
| capitoli/esempi_ritardo.tex | 52 | `cap. 1 e 4` | `cap. \ref{c:progetto_diretto}\stessaunita{progetto_diretto} e \ref{c:cancellazione_zeri}\stessaunita{cancellazione_zeri}` | U4 c1 Progetto diretto del controllore; U4 c4 Cancellazione con B+ e B- |
| capitoli/retroazione_stato.tex | 13 | `Unità 3, ⏎ cap.~2 e 3` | `Unità \ref{cu:pd_stato}, ⏎ cap.~\ref{c:pd_stato} e \ref{c:matrici_abc}` | U3 c2 Pd in variabili di stato; U3 c3 Da P(s) alle matrici A, B, C |
| capitoli/allocazione_poli.tex | 33 | `Unità 5, cap.~2 e 3` | `Unità \ref{cu:poli_complessi_aliasing}, cap.~\ref{c:poli_complessi_aliasing} e \ref{c:mappa_s_z}` | U5 c2 Poli complessi e aliasing; U5 c3 Mappa completa s -> z |
| capitoli/stati_equilibrio.tex | 66 | `cap.~7--12` | `cap.~\ref{c:equilibri_nucleo}\stessaunita{equilibri_nucleo}--\ref{c:nu_o_integrale}\stessaunita{nu_o_integrale}` | U9 c7 Gli equilibri come nucleo; U9 c12 Nu o azione integrale: l'esempio |
| capitoli/osservabilita.tex | 74 | `cap.~6 e 7` | `cap.~\ref{c:velocita_stimatore}\stessaunita{velocita_stimatore} e \ref{c:poli_stimatore}\stessaunita{poli_stimatore}` | U10 c6 La velocità dello stimatore; U10 c7 Modi più veloci e poli complessi |
| capitoli/principio_separazione.tex | 91 | `cap.~7 e 9` | `cap.~\ref{c:poli_stimatore}\stessaunita{poli_stimatore} e \ref{c:stato_stimato_disturbi}\stessaunita{stato_stimato_disturbi}` | U10 c7 Modi più veloci e poli complessi; U10 c9 Stato stimato e disturbi |

### Rimandi senza numero

Lasciati come sono: dipendono dalla posizione nel documento («posizione») o dall'ordine delle
lezioni («lezione»), e dopo il riordino potrebbero non essere più veri.

| file | riga | frase | tipo | riga di testo |
|---|---|---|---|---|
| capitoli/matrici_abc.tex | 8 | capitolo precedente | posizione | `capitolo precedente ($\Phi=\e^{AT}$, $P_d=C(zI-\Phi)^{-1}\Gamma$), prima mi servono $A,B,C$.` |
| capitoli/zeri_campionamento.tex | 95 | ci si torna | posizione | `\noindent È il motore dei laboratori: ci si torna con il controllo del moto ad alte prestazioni e il` |
| capitoli/modi_campionato.tex | 29 | già visto | posizione | `\paragraph{Poli distinti.} già visto: il gradino aggiunge $p_0=0$, ogni polo dà un esponenziale e` |
| capitoli/t_grande.tex | 7 | i due problemi visti | posizione | `\paragraph{Compromesso.} i due problemi visti (bit e pseudo-derivata) vengono da un $T$ troppo` |
| capitoli/disturbi_non_persistenti.tex | 106 | lezione successiva | lezione | `La domanda che apre la lezione successiva: ``what is the response of the feedback system to a` |
| capitoli/retroazione_stato.tex | 41 | lo vedremo | posizione | `\item \emph{controllo ottimo}: $K$ si può scegliere minimizzando un costo (lo vedremo);` |
| capitoli/feedforward_nu.tex | 65 | verrà più avanti | posizione | `stimatori verrà più avanti.` |
| capitoli/osservabilita.tex | 8 | tutto quello visto finora | posizione | `\paragraph{Il problema.} tutto quello visto finora ha bisogno delle variabili di stato, ma potremmo` |
| capitoli/osservabilita.tex | 74 | lezione successiva | lezione | `La regola pratica dei libri, che il prof spiega nella lezione successiva (cap.~\ref{c:velocita_stimatore}\stessaunita{velocita_stimatore} e \ref{c:poli_stimatore}\stessaunita{poli_stimatore}): poli dello` |
| capitoli/stato_stimato_disturbi.tex | 207 | prossima lezione | lezione | `\paragraph{Che cosa viene dopo.} nella prossima lezione il sistema si \emph{aumenta} con un modello` |

### Dentro lstlisting

| file | riga | testo | riga di codice |
|---|---|---|---|
| capitoli/massa_stimatore.tex | 77 | cap. 7 | `L = (acker(Phi', H', lambdaE))';    % lambdaE piu' veloci di lambdaC (cap. 7)` |

## Non convertiti: pagine degli appunti del prof

| file | riga | testo |
|---|---|---|
| capitoli/nu_o_integrale.tex | 33 | `pag.~8` |
| capitoli/nu_o_integrale.tex | 35 | `pag.~6` |
| capitoli/principio_separazione.tex | 63 | `pag.~3` |
| capitoli/massa_stimatore.tex | 12 | `pag.~7` |
| capitoli/massa_stimatore.tex | 53 | `pag.~8` |
| capitoli/stato_stimato_disturbi.tex | 102 | `pag.~11` |
| capitoli/stato_stimato_disturbi.tex | 133 | `pag.~12` |

## Tutti i rimandi convertiti

| # | file | riga | originale | forma nuova | punta a |
|---|---|---|---|---|---|
| 1 | capitoli/tempo_reale.tex | 59 | `Unità 4` | `Unità \ref{u:zeri_instabili}` | u:zeri_instabili |
| 2 | capitoli/pd_stato.tex | 142 | `Unità 4` | `Unità \ref{u:zeri_instabili}` | u:zeri_instabili |
| 3 | capitoli/pd_trasferimento.tex | 119 | `Unità 4` | `Unità \ref{u:zeri_instabili}` | u:zeri_instabili |
| 4 | capitoli/pd_trasferimento.tex | 151 | `Unità 1` | `Unità \ref{u:approssimazione}` | u:approssimazione |
| 5 | capitoli/pd_trasferimento.tex | 153 | `cap. 5` | `cap. \ref{c:esempio_guadagno_statico}\stessaunita{esempio_guadagno_statico}` | U3 c5 Esempio 10/(s+10) e guadagno statico |
| 6 | capitoli/esempio_guadagno_statico.tex | 112 | `cap. 2` | `cap. \ref{c:pd_stato}\stessaunita{pd_stato}` | U3 c2 Pd in variabili di stato |
| 7 | capitoli/esempio_guadagno_statico.tex | 115 | `Unità 6, cap. 1` | `Unità \ref{cu:risposta_frequenza_discreta}, cap. \ref{c:risposta_frequenza_discreta}` | U6 c1 Risposta in frequenza discreta |
| 8 | capitoli/progetto_diretto.tex | 111 | `cap. 3 e 5` | `cap. \ref{c:esempi_ritardo}\stessaunita{esempi_ritardo} e \ref{c:zeri_campionamento}\stessaunita{zeri_campionamento}` | U4 c3 Esempi con ritardo; U4 c5 Zeri di campionamento |
| 9 | capitoli/ritardo_calcolo.tex | 102 | `Unità 3, cap. 2` | `Unità \ref{cu:pd_stato}, cap. \ref{c:pd_stato}` | U3 c2 Pd in variabili di stato |
| 10 | capitoli/ritardo_calcolo.tex | 126 | `Unità 1, cap. 6` | `Unità \ref{cu:dal_cd_al_codice}, cap. \ref{c:dal_cd_al_codice}` | U1 c6 Dal Cd(z) al codice |
| 11 | capitoli/ritardo_calcolo.tex | 177 | `cap. 3` | `cap. \ref{c:esempi_ritardo}\stessaunita{esempi_ritardo}` | U4 c3 Esempi con ritardo |
| 12 | capitoli/esempi_ritardo.tex | 52 | `cap. 1 e 4` | `cap. \ref{c:progetto_diretto}\stessaunita{progetto_diretto} e \ref{c:cancellazione_zeri}\stessaunita{cancellazione_zeri}` | U4 c1 Progetto diretto del controllore; U4 c4 Cancellazione con B+ e B- |
| 13 | capitoli/esempi_ritardo.tex | 114 | `Unità 3, cap. 5` | `Unità \ref{cu:esempio_guadagno_statico}, cap. \ref{c:esempio_guadagno_statico}` | U3 c5 Esempio 10/(s+10) e guadagno statico |
| 14 | capitoli/cancellazione_zeri.tex | 8 | `cap. 1` | `cap. \ref{c:progetto_diretto}\stessaunita{progetto_diretto}` | U4 c1 Progetto diretto del controllore |
| 15 | capitoli/cancellazione_zeri.tex | 9 | `cap. 3` | `cap. \ref{c:esempi_ritardo}\stessaunita{esempi_ritardo}` | U4 c3 Esempi con ritardo |
| 16 | capitoli/cancellazione_zeri.tex | 31 | `cap. 1` | `cap. \ref{c:progetto_diretto}\stessaunita{progetto_diretto}` | U4 c1 Progetto diretto del controllore |
| 17 | capitoli/zeri_campionamento.tex | 20 | `Unità 3` | `Unità \ref{u:equivalente_discreto}` | u:equivalente_discreto |
| 18 | capitoli/zeri_campionamento.tex | 61 | `Unità 3, cap. 2` | `Unità \ref{cu:pd_stato}, cap. \ref{c:pd_stato}` | U3 c2 Pd in variabili di stato |
| 19 | capitoli/stima_ritardo.tex | 11 | `cap. 2` | `cap. \ref{c:ritardo_calcolo}\stessaunita{ritardo_calcolo}` | U4 c2 Ritardo di calcolo |
| 20 | capitoli/stima_ritardo.tex | 54 | `Unità 5, cap. 6` | `Unità \ref{cu:risposta_zoh}, cap. \ref{c:risposta_zoh}` | U5 c6 Risposta in frequenza della ZOH |
| 21 | capitoli/modi_campionato.tex | 10 | `Unità 3, cap. 4` | `Unità \ref{cu:pd_trasferimento}, cap. \ref{c:pd_trasferimento}` | U3 c4 Pd con le funzioni di trasferimento |
| 22 | capitoli/modi_campionato.tex | 83 | `Unità 3, cap. 4` | `Unità \ref{cu:pd_trasferimento}, cap. \ref{c:pd_trasferimento}` | U3 c4 Pd con le funzioni di trasferimento |
| 23 | capitoli/t_piccolo.tex | 35 | `Unità 1, cap. 6` | `Unità \ref{cu:dal_cd_al_codice}, cap. \ref{c:dal_cd_al_codice}` | U1 c6 Dal Cd(z) al codice |
| 24 | capitoli/t_grande.tex | 55 | `cap. 6` | `cap. \ref{c:risposta_zoh}\stessaunita{risposta_zoh}` | U5 c6 Risposta in frequenza della ZOH |
| 25 | capitoli/risposta_zoh.tex | 126 | `Unità 7, cap. 9` | `Unità \ref{cu:correzione_tenuta}, cap. \ref{c:correzione_tenuta}` | U7 c9 Correzione della tenuta |
| 26 | capitoli/risposta_zoh.tex | 127 | `Unità 4, cap. 6` | `Unità \ref{cu:stima_ritardo}, cap. \ref{c:stima_ritardo}` | U4 c6 Stima del ritardo dalla fase |
| 27 | capitoli/regole_scelta_t.tex | 114 | `cap. 4` | `cap. \ref{c:t_piccolo}\stessaunita{t_piccolo}` | U5 c4 T troppo piccolo |
| 28 | capitoli/regole_scelta_t.tex | 115 | `Unità 4, cap. 2` | `Unità \ref{cu:ritardo_calcolo}, cap. \ref{c:ritardo_calcolo}` | U4 c2 Ritardo di calcolo |
| 29 | capitoli/regole_scelta_t.tex | 117 | `cap. 6` | `cap. \ref{c:risposta_zoh}\stessaunita{risposta_zoh}` | U5 c6 Risposta in frequenza della ZOH |
| 30 | capitoli/risposta_frequenza_discreta.tex | 14 | `Unità 5, cap. 2` | `Unità \ref{cu:poli_complessi_aliasing}, cap. \ref{c:poli_complessi_aliasing}` | U5 c2 Poli complessi e aliasing |
| 31 | capitoli/risposta_frequenza_discreta.tex | 55 | `Unità 5, cap. 3` | `Unità \ref{cu:mappa_s_z}, cap. \ref{c:mappa_s_z}` | U5 c3 Mappa completa s -> z |
| 32 | capitoli/risposta_frequenza_discreta.tex | 60 | `Unità 5, cap. 6` | `Unità \ref{cu:risposta_zoh}, cap. \ref{c:risposta_zoh}` | U5 c6 Risposta in frequenza della ZOH |
| 33 | capitoli/risposta_frequenza_discreta.tex | 62 | `Unità 7, cap. 9` | `Unità \ref{cu:correzione_tenuta}, cap. \ref{c:correzione_tenuta}` | U7 c9 Correzione della tenuta |
| 34 | capitoli/limiti_attuatore.tex | 10 | `Unità 7` | `Unità \ref{u:identificazione}` | u:identificazione |
| 35 | capitoli/limiti_attuatore.tex | 33 | `Unità 5, cap. 7` | `Unità \ref{cu:regole_scelta_t}, cap. \ref{c:regole_scelta_t}` | U5 c7 Regole per scegliere T |
| 36 | capitoli/limiti_attuatore.tex | 113 | `cap. 3` | `cap. \ref{c:inversione_processo}\stessaunita{inversione_processo}` | U6 c3 Inversione del processo e retroazione |
| 37 | capitoli/inversione_processo.tex | 186 | `cap. 4` | `cap. \ref{c:feedforward_feedback}\stessaunita{feedforward_feedback}` | U6 c4 Feedforward + feedback |
| 38 | capitoli/feedforward_feedback.tex | 103 | `Unità 7` | `Unità \ref{u:identificazione}` | u:identificazione |
| 39 | capitoli/correzione_tenuta.tex | 75 | `Unità 5, cap. 6` | `Unità \ref{cu:risposta_zoh}, cap. \ref{c:risposta_zoh}` | U5 c6 Risposta in frequenza della ZOH |
| 40 | capitoli/correzione_tenuta.tex | 108 | `Unità 6, cap. 1` | `Unità \ref{cu:risposta_frequenza_discreta}, cap. \ref{c:risposta_frequenza_discreta}` | U6 c1 Risposta in frequenza discreta |
| 41 | capitoli/correzione_tenuta.tex | 108 | `cap. 10` | `cap. \ref{c:modello_parametrico}\stessaunita{modello_parametrico}` | U7 c10 Modello parametrico |
| 42 | capitoli/modello_parametrico.tex | 76 | `Unità 6, cap. 1` | `Unità \ref{cu:risposta_frequenza_discreta}, cap. \ref{c:risposta_frequenza_discreta}` | U6 c1 Risposta in frequenza discreta |
| 43 | capitoli/modello_parametrico.tex | 90 | `cap. 9` | `cap. \ref{c:correzione_tenuta}\stessaunita{correzione_tenuta}` | U7 c9 Correzione della tenuta |
| 44 | capitoli/modello_parametrico.tex | 112 | `cap. 9` | `cap. \ref{c:correzione_tenuta}\stessaunita{correzione_tenuta}` | U7 c9 Correzione della tenuta |
| 45 | capitoli/feedforward_limiti.tex | 21 | `Unità 4, cap. 1` | `Unità \ref{cu:progetto_diretto}, cap. \ref{c:progetto_diretto}` | U4 c1 Progetto diretto del controllore |
| 46 | capitoli/feedforward_limiti.tex | 24 | `Unità 6, ⏎ cap. 3` | `Unità \ref{cu:inversione_processo}, ⏎ cap. \ref{c:inversione_processo}` | U6 c3 Inversione del processo e retroazione |
| 47 | capitoli/feedforward_limiti.tex | 33 | `cap. 2` | `cap. \ref{c:feedforward_motore}\stessaunita{feedforward_motore}` | U8 c2 Il feedforward del motore |
| 48 | capitoli/feedforward_limiti.tex | 35 | `Unità 6, cap. 3` | `Unità \ref{cu:inversione_processo}, cap. \ref{c:inversione_processo}` | U6 c3 Inversione del processo e retroazione |
| 49 | capitoli/feedforward_limiti.tex | 36 | `Unità 4` | `Unità \ref{u:zeri_instabili}` | u:zeri_instabili |
| 50 | capitoli/feedforward_motore.tex | 53 | `Unità 7, cap. 11` | `Unità \ref{cu:parte_nota}, cap. \ref{c:parte_nota}` | U7 c11 Parte nota del processo |
| 51 | capitoli/riferimenti_quadratura.tex | 14 | `Unità 7, cap. 11` | `Unità \ref{cu:parte_nota}, cap. \ref{c:parte_nota}` | U7 c11 Parte nota del processo |
| 52 | capitoli/riferimenti_quadratura.tex | 67 | `Unità 5, cap. 7` | `Unità \ref{cu:regole_scelta_t}, cap. \ref{c:regole_scelta_t}` | U5 c7 Regole per scegliere T |
| 53 | capitoli/riferimenti_quadratura.tex | 94 | `cap. 4` | `cap. \ref{c:disturbi_schema}\stessaunita{disturbi_schema}` | U8 c4 Disturbi: lo schema e la classe 1 |
| 54 | capitoli/disturbi_non_persistenti.tex | 107 | `cap.~7` | `cap.~\ref{c:sensitivita}\stessaunita{sensitivita}` | U8 c7 Sensitività e disturbi |
| 55 | capitoli/sensitivita.tex | 10 | `cap.~4` | `cap.~\ref{c:disturbi_schema}\stessaunita{disturbi_schema}` | U8 c4 Disturbi: lo schema e la classe 1 |
| 56 | capitoli/sensitivita.tex | 52 | `Unità 2, cap.~6` | `Unità \ref{cu:rumore_quantizzazione}, cap.~\ref{c:rumore_quantizzazione}` | U2 c6 Quale rumore di quantizzazione conta |
| 57 | capitoli/sensitivita.tex | 52 | `cap.~4` | `cap.~\ref{c:disturbi_schema}\stessaunita{disturbi_schema}` | U8 c4 Disturbi: lo schema e la classe 1 |
| 58 | capitoli/mantra.tex | 11 | `cap.~1` | `cap.~\ref{c:feedforward_limiti}\stessaunita{feedforward_limiti}` | U8 c1 Il feedforward e i suoi limiti |
| 59 | capitoli/mantra.tex | 54 | `Unità 6, cap.~4` | `Unità \ref{cu:feedforward_feedback}, cap.~\ref{c:feedforward_feedback}` | U6 c4 Feedforward + feedback |
| 60 | capitoli/respect_unstable.tex | 10 | `cap.~8` | `cap.~\ref{c:teorema_bode}\stessaunita{teorema_bode}` | U8 c8 Il teorema integrale di Bode |
| 61 | capitoli/respect_unstable.tex | 50 | `cap.~8` | `cap.~\ref{c:teorema_bode}\stessaunita{teorema_bode}` | U8 c8 Il teorema integrale di Bode |
| 62 | capitoli/retroazione_stato.tex | 13 | `Unità 3, ⏎ cap.~2 e 3` | `Unità \ref{cu:pd_stato}, ⏎ cap.~\ref{c:pd_stato} e \ref{c:matrici_abc}` | U3 c2 Pd in variabili di stato; U3 c3 Da P(s) alle matrici A, B, C |
| 63 | capitoli/retroazione_stato.tex | 42 | `Unità 8, cap.~6` | `Unità \ref{cu:disturbi_non_persistenti}, cap.~\ref{c:disturbi_non_persistenti}` | U8 c6 Disturbi non persistenti |
| 64 | capitoli/retroazione_stato.tex | 42 | `Unità 10, ⏎ cap.~3` | `Unità \ref{cu:osservabilita}, ⏎ cap.~\ref{c:osservabilita}` | U10 c3 Osservabilità e stima dello stato |
| 65 | capitoli/retroazione_stato.tex | 49 | `cap.~2` | `cap.~\ref{c:prefiltro}\stessaunita{prefiltro}` | U9 c2 Poli sì, zeri no: il prefiltro |
| 66 | capitoli/prefiltro.tex | 16 | `Unità 3, cap.~3` | `Unità \ref{cu:matrici_abc}, cap.~\ref{c:matrici_abc}` | U3 c3 Da P(s) alle matrici A, B, C |
| 67 | capitoli/prefiltro.tex | 90 | `Unità 4` | `Unità \ref{u:zeri_instabili}` | u:zeri_instabili |
| 68 | capitoli/allocazione_poli.tex | 9 | `Unità 3, cap.~2` | `Unità \ref{cu:pd_stato}, cap.~\ref{c:pd_stato}` | U3 c2 Pd in variabili di stato |
| 69 | capitoli/allocazione_poli.tex | 25 | `cap.~2` | `cap.~\ref{c:prefiltro}\stessaunita{prefiltro}` | U9 c2 Poli sì, zeri no: il prefiltro |
| 70 | capitoli/allocazione_poli.tex | 33 | `Unità 5, cap.~2 e 3` | `Unità \ref{cu:poli_complessi_aliasing}, cap.~\ref{c:poli_complessi_aliasing} e \ref{c:mappa_s_z}` | U5 c2 Poli complessi e aliasing; U5 c3 Mappa completa s -> z |
| 71 | capitoli/allocazione_poli.tex | 74 | `Unità 5, cap.~2` | `Unità \ref{cu:poli_complessi_aliasing}, cap.~\ref{c:poli_complessi_aliasing}` | U5 c2 Poli complessi e aliasing |
| 72 | capitoli/schema_regolazione.tex | 54 | `cap.~6` | `cap.~\ref{c:stati_equilibrio}\stessaunita{stati_equilibrio}` | U9 c6 Gli stati di equilibrio |
| 73 | capitoli/schema_regolazione.tex | 81 | `Unità 3, cap.~2` | `Unità \ref{cu:pd_stato}, cap.~\ref{c:pd_stato}` | U3 c2 Pd in variabili di stato |
| 74 | capitoli/stati_equilibrio.tex | 66 | `cap.~7--12` | `cap.~\ref{c:equilibri_nucleo}\stessaunita{equilibri_nucleo}--\ref{c:nu_o_integrale}\stessaunita{nu_o_integrale}` | U9 c7 Gli equilibri come nucleo; U9 c12 Nu o azione integrale: l'esempio |
| 75 | capitoli/equilibri_nucleo.tex | 8 | `cap.~6` | `cap.~\ref{c:stati_equilibrio}\stessaunita{stati_equilibrio}` | U9 c6 Gli stati di equilibrio |
| 76 | capitoli/equilibri_nucleo.tex | 12 | `cap.~9` | `cap.~\ref{c:feedforward_nu}\stessaunita{feedforward_nu}` | U9 c9 Tipo 0: il feedforward Nu |
| 77 | capitoli/equilibri_nucleo.tex | 15 | `cap.~6` | `cap.~\ref{c:stati_equilibrio}\stessaunita{stati_equilibrio}` | U9 c6 Gli stati di equilibrio |
| 78 | capitoli/equilibri_nucleo.tex | 27 | `cap.~6` | `cap.~\ref{c:stati_equilibrio}\stessaunita{stati_equilibrio}` | U9 c6 Gli stati di equilibrio |
| 79 | capitoli/equilibri_nucleo.tex | 34 | `cap.~5` | `cap.~\ref{c:schema_regolazione}\stessaunita{schema_regolazione}` | U9 c5 Lo schema di regolazione e la massa |
| 80 | capitoli/stato_riferimento_nx.tex | 16 | `cap.~7` | `cap.~\ref{c:equilibri_nucleo}\stessaunita{equilibri_nucleo}` | U9 c7 Gli equilibri come nucleo |
| 81 | capitoli/feedforward_nu.tex | 8 | `cap.~5` | `cap.~\ref{c:schema_regolazione}\stessaunita{schema_regolazione}` | U9 c5 Lo schema di regolazione e la massa |
| 82 | capitoli/feedforward_nu.tex | 17 | `cap.~5` | `cap.~\ref{c:schema_regolazione}\stessaunita{schema_regolazione}` | U9 c5 Lo schema di regolazione e la massa |
| 83 | capitoli/feedforward_nu.tex | 27 | `cap.~4` | `cap.~\ref{c:regolazione}\stessaunita{regolazione}` | U9 c4 Dal portare a zero alla regolazione |
| 84 | capitoli/feedforward_nu.tex | 63 | `Unità 10, ⏎ cap.~3` | `Unità \ref{cu:osservabilita}, ⏎ cap.~\ref{c:osservabilita}` | U10 c3 Osservabilità e stima dello stato |
| 85 | capitoli/feedforward_nu.tex | 77 | `cap.~10` | `cap.~\ref{c:calcolo_nx_nu}\stessaunita{calcolo_nx_nu}` | U9 c10 Il calcolo di Nx e Nu |
| 86 | capitoli/calcolo_nx_nu.tex | 61 | `Unità 3, cap.~2` | `Unità \ref{cu:pd_stato}, cap.~\ref{c:pd_stato}` | U3 c2 Pd in variabili di stato |
| 87 | capitoli/calcolo_nx_nu.tex | 94 | `Unità 8, cap.~1` | `Unità \ref{cu:feedforward_limiti}, cap.~\ref{c:feedforward_limiti}` | U8 c1 Il feedforward e i suoi limiti |
| 88 | capitoli/calcolo_nx_nu.tex | 99 | `cap.~12` | `cap.~\ref{c:nu_o_integrale}\stessaunita{nu_o_integrale}` | U9 c12 Nu o azione integrale: l'esempio |
| 89 | capitoli/calcolo_nx_nu.tex | 100 | `cap.~11` | `cap.~\ref{c:azione_integrale}\stessaunita{azione_integrale}` | U9 c11 L'azione integrale e lo stato aumentato |
| 90 | capitoli/azione_integrale.tex | 33 | `cap.~6` | `cap.~\ref{c:stati_equilibrio}\stessaunita{stati_equilibrio}` | U9 c6 Gli stati di equilibrio |
| 91 | capitoli/azione_integrale.tex | 119 | `cap.~3` | `cap.~\ref{c:allocazione_poli}\stessaunita{allocazione_poli}` | U9 c3 Allocazione dei poli nel discreto |
| 92 | capitoli/nu_o_integrale.tex | 8 | `cap.~10` | `cap.~\ref{c:calcolo_nx_nu}\stessaunita{calcolo_nx_nu}` | U9 c10 Il calcolo di Nx e Nu |
| 93 | capitoli/nu_o_integrale.tex | 9 | `cap.~11` | `cap.~\ref{c:azione_integrale}\stessaunita{azione_integrale}` | U9 c11 L'azione integrale e lo stato aumentato |
| 94 | capitoli/nu_o_integrale.tex | 22 | `cap.~8` | `cap.~\ref{c:stato_riferimento_nx}\stessaunita{stato_riferimento_nx}` | U9 c8 Lo stato di riferimento Nx |
| 95 | capitoli/modello_interno.tex | 7 | `Unità 9` | `Unità \ref{u:retroazione_regolazione}` | u:retroazione_regolazione |
| 96 | capitoli/modello_interno.tex | 9 | `Unità 8, cap.~1` | `Unità \ref{cu:feedforward_limiti}, cap.~\ref{c:feedforward_limiti}` | U8 c1 Il feedforward e i suoi limiti |
| 97 | capitoli/modello_interno.tex | 52 | `Unità 9, cap.~11` | `Unità \ref{cu:azione_integrale}, cap.~\ref{c:azione_integrale}` | U9 c11 L'azione integrale e lo stato aumentato |
| 98 | capitoli/modello_interno.tex | 57 | `Unità 8, cap.~9` | `Unità \ref{cu:mantra}, cap.~\ref{c:mantra}` | U8 c9 Feedforward + retroazione: il mantra |
| 99 | capitoli/inseguimento_stato.tex | 10 | `Unità 9, cap.~5` | `Unità \ref{cu:schema_regolazione}, cap.~\ref{c:schema_regolazione}` | U9 c5 Lo schema di regolazione e la massa |
| 100 | capitoli/inseguimento_stato.tex | 98 | `Unità 8, ⏎ cap.~3` | `Unità \ref{cu:riferimenti_quadratura}, ⏎ cap.~\ref{c:riferimenti_quadratura}` | U8 c3 Riferimenti in quadratura |
| 101 | capitoli/inseguimento_stato.tex | 106 | `Unità 8, cap.~2` | `Unità \ref{cu:feedforward_motore}, cap.~\ref{c:feedforward_motore}` | U8 c2 Il feedforward del motore |
| 102 | capitoli/osservabilita.tex | 26 | `Unità 9, cap.~3` | `Unità \ref{cu:allocazione_poli}, cap.~\ref{c:allocazione_poli}` | U9 c3 Allocazione dei poli nel discreto |
| 103 | capitoli/osservabilita.tex | 35 | `Unità 9, ⏎ cap.~5` | `Unità \ref{cu:schema_regolazione}, ⏎ cap.~\ref{c:schema_regolazione}` | U9 c5 Lo schema di regolazione e la massa |
| 104 | capitoli/osservabilita.tex | 48 | `Unità 9, cap.~3` | `Unità \ref{cu:allocazione_poli}, cap.~\ref{c:allocazione_poli}` | U9 c3 Allocazione dei poli nel discreto |
| 105 | capitoli/osservabilita.tex | 52 | `Unità 8, cap.~6` | `Unità \ref{cu:disturbi_non_persistenti}, cap.~\ref{c:disturbi_non_persistenti}` | U8 c6 Disturbi non persistenti |
| 106 | capitoli/osservabilita.tex | 74 | `cap.~6 e 7` | `cap.~\ref{c:velocita_stimatore}\stessaunita{velocita_stimatore} e \ref{c:poli_stimatore}\stessaunita{poli_stimatore}` | U10 c6 La velocità dello stimatore; U10 c7 Modi più veloci e poli complessi |
| 107 | capitoli/stimatore_predittore.tex | 56 | `cap.~3` | `cap.~\ref{c:osservabilita}\stessaunita{osservabilita}` | U10 c3 Osservabilità e stima dello stato |
| 108 | capitoli/stimatore_predittore.tex | 76 | `cap.~8` | `cap.~\ref{c:massa_stimatore}\stessaunita{massa_stimatore}` | U10 c8 La massa con lo stimatore |
| 109 | capitoli/stimatore_predittore.tex | 87 | `cap.~3` | `cap.~\ref{c:osservabilita}\stessaunita{osservabilita}` | U10 c3 Osservabilità e stima dello stato |
| 110 | capitoli/principio_separazione.tex | 11 | `Unità 9, cap.~8` | `Unità \ref{cu:stato_riferimento_nx}, cap.~\ref{c:stato_riferimento_nx}` | U9 c8 Lo stato di riferimento Nx |
| 111 | capitoli/principio_separazione.tex | 45 | `Unità 9, ⏎ cap.~11` | `Unità \ref{cu:azione_integrale}, ⏎ cap.~\ref{c:azione_integrale}` | U9 c11 L'azione integrale e lo stato aumentato |
| 112 | capitoli/principio_separazione.tex | 88 | `cap.~8` | `cap.~\ref{c:massa_stimatore}\stessaunita{massa_stimatore}` | U10 c8 La massa con lo stimatore |
| 113 | capitoli/principio_separazione.tex | 91 | `cap.~7 e 9` | `cap.~\ref{c:poli_stimatore}\stessaunita{poli_stimatore} e \ref{c:stato_stimato_disturbi}\stessaunita{stato_stimato_disturbi}` | U10 c7 Modi più veloci e poli complessi; U10 c9 Stato stimato e disturbi |
| 114 | capitoli/poli_stimatore.tex | 42 | `Unità 5, cap.~2` | `Unità \ref{cu:poli_complessi_aliasing}, cap.~\ref{c:poli_complessi_aliasing}` | U5 c2 Poli complessi e aliasing |
| 115 | capitoli/poli_stimatore.tex | 108 | `cap.~8` | `cap.~\ref{c:massa_stimatore}\stessaunita{massa_stimatore}` | U10 c8 La massa con lo stimatore |
| 116 | capitoli/poli_stimatore.tex | 114 | `cap.~5` | `cap.~\ref{c:principio_separazione}\stessaunita{principio_separazione}` | U10 c5 Il principio di separazione |
| 117 | capitoli/massa_stimatore.tex | 9 | `Unità 9, cap.~5` | `Unità \ref{cu:schema_regolazione}, cap.~\ref{c:schema_regolazione}` | U9 c5 Lo schema di regolazione e la massa |
| 118 | capitoli/massa_stimatore.tex | 16 | `Unità 9, cap.~3` | `Unità \ref{cu:allocazione_poli}, cap.~\ref{c:allocazione_poli}` | U9 c3 Allocazione dei poli nel discreto |
| 119 | capitoli/massa_stimatore.tex | 27 | `Unità 9, cap.~5` | `Unità \ref{cu:schema_regolazione}, cap.~\ref{c:schema_regolazione}` | U9 c5 Lo schema di regolazione e la massa |
| 120 | capitoli/massa_stimatore.tex | 38 | `cap.~4` | `cap.~\ref{c:stimatore_predittore}\stessaunita{stimatore_predittore}` | U10 c4 Lo stimatore predittore |
| 121 | capitoli/massa_stimatore.tex | 90 | `Unità 3, cap.~5` | `Unità \ref{cu:esempio_guadagno_statico}, cap.~\ref{c:esempio_guadagno_statico}` | U3 c5 Esempio 10/(s+10) e guadagno statico |
| 122 | capitoli/stato_stimato_disturbi.tex | 61 | `Unità 8, cap.~4` | `Unità \ref{cu:disturbi_schema}, cap.~\ref{c:disturbi_schema}` | U8 c4 Disturbi: lo schema e la classe 1 |
| 123 | capitoli/stato_stimato_disturbi.tex | 67 | `Unità 9, cap.~6` | `Unità \ref{cu:stati_equilibrio}, cap.~\ref{c:stati_equilibrio}` | U9 c6 Gli stati di equilibrio |
| 124 | capitoli/stato_stimato_disturbi.tex | 142 | `cap.~2` | `cap.~\ref{c:inseguimento_stato}\stessaunita{inseguimento_stato}` | U10 c2 Inseguimento con la retroazione dallo stato |
| 125 | capitoli/stato_stimato_disturbi.tex | 214 | `Unità 3, cap.~5` | `Unità \ref{cu:esempio_guadagno_statico}, cap.~\ref{c:esempio_guadagno_statico}` | U3 c5 Esempio 10/(s+10) e guadagno statico |
