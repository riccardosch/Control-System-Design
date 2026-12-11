# Riquadri e Per Esame — v1

85 riquadri soluzione, 33 riquadri definizione, 8 \peresame, nell'ordine del documento.
Unità e capitoli con la numerazione di oggi; «prima riga» è la prima riga del contenuto.

## Soluzioni (85)

| # | file | unità | capitolo | titolo | prima riga |
|---|---|---|---|---|---|
| 1 | capitoli/eulero.tex | 1 | 2 Eulero all'indietro | Discretizzazione con Eulero all'indietro | `Dato un controllore continuo $C(s)$, un'approssimazione discreta si ottiene con la sostituzione` |
| 2 | capitoli/tustin.tex | 1 | 3 Tustin (trapezoidale) | Discretizzazione con Tustin | `Dato un controllore continuo $C(s)$, un'approssimazione discreta si ottiene con la sostituzione` |
| 3 | capitoli/matching_poli_zeri.tex | 1 | 4 Corrispondenza poli-zeri (pole-zero matching) | Discretizzazione con corrispondenza poli-zeri | `Data $G(s)$ in forma fattorizzata, si mappano poli e zeri con $z=\e^{sT}$` |
| 4 | capitoli/dal_cd_al_codice.tex | 1 | 6 Dal Cd(z) al codice | Equazione alle differenze (modello ARMA) | `\begin{equation} ⏎ y_d(k)=-\sum_{i=1}^{n}a_i^*\,y_d(k-i)+\sum_{j=0}^{m}b_j^*\,u_d(k+m-n-j).` |
| 5 | capitoli/dal_cd_al_codice.tex | 1 | 6 Dal Cd(z) al codice | Dal controllore continuo al codice | `\begin{equation} ⏎ C(s)` |
| 6 | capitoli/proprieta_sistemi.tex | 2 | 2 Proprietà dei sistemi | Causalità | `\begin{equation} ⏎ G(s)=\frac{N(s)}{D(s)}\ \text{causale (fisicamente realizzabile)}` |
| 7 | capitoli/tempo_reale.tex | 2 | 3 Architettura in tempo reale | Campionamento e tempo-invarianza | `Per ogni $\Delta\in\,]0,T[$:` |
| 8 | capitoli/convertitore_ad.tex | 2 | 4 Convertitore A/D e quantizzazione | Quantizzazione come rumore additivo | `\begin{equation} ⏎ v_q(kT)=v_i(kT)+\eta_q,\qquad \eta_q\in\Big]-\frac q2,\,\frac q2\Big].` |
| 9 | capitoli/convertitore_da.tex | 2 | 5 Convertitore D/A e ZOH | Conclusione del prof | `Anche con una CPU a bit infiniti, A/D e D/A introducono approssimazioni -> inutile investire in` |
| 10 | capitoli/rumore_quantizzazione.tex | 2 | 6 Quale rumore di quantizzazione conta | Investire sull'A/D | `\begin{equation} ⏎ \frac{Y}{\lambda_{ADC}}=-W\ \ (\text{nessuna reiezione in banda}),` |
| 11 | capitoli/definizione_pd.tex | 3 | 1 Definizione di Pd(z) | Equivalente discreto del processo | `$P_d(z)$ è la trasformata Z della risposta della catena D/A $+$ $P(s)$ $+$ A/D all'impulso di` |
| 12 | capitoli/pd_stato.tex | 3 | 2 Pd in variabili di stato | Equivalente discreto in variabili di stato | `\begin{equation} ⏎ x_d(k+1)=\Phi\,x_d(k)+\Gamma\,u_d(k),\quad y_d(k)=C\,x_d(k)+D\,u_d(k),` |
| 13 | capitoli/pd_stato.tex | 3 | 2 Pd in variabili di stato | Funzione di trasferimento del DTE | `\begin{equation} ⏎ P_d(z)=C\,(zI-\Phi)^{-1}\Gamma+D=C\,\frac{\mathrm{adj}(zI-\Phi)}{\det(zI-\Phi)}\,\Gamma+D.` |
| 14 | capitoli/pd_stato.tex | 3 | 2 Pd in variabili di stato | Doppio integratore campionato | `\begin{equation} ⏎ \frac{1}{s^2}` |
| 15 | capitoli/matrici_abc.tex | 3 | 3 Da P(s) alle matrici A, B, C | Forma canonica di controllo | `\begin{equation} ⏎ \dot x=\begin{bmatrix}` |
| 16 | capitoli/pd_trasferimento.tex | 3 | 4 Pd con le funzioni di trasferimento | Equivalente con tenuta di ordine zero | `\begin{equation} ⏎ P_d(z)=\big(1-z^{-1}\big)\,\Zt\Big[\frac{P(s)}{s}\Big].` |
| 17 | capitoli/pd_trasferimento.tex | 3 | 4 Pd con le funzioni di trasferimento | Poli e zeri dell'equivalente con tenuta | `Poli: $p_{id}=\e^{p_iT}$, stesso numero di $P(s)$. Zeri: ''hidden story'' -> dipendono da come i` |
| 18 | capitoli/esempio_guadagno_statico.tex | 3 | 5 Esempio 10/(s+10) e guadagno statico | Guadagno statico dell'equivalente ZOH | `\begin{equation} ⏎ G_d(1)=G(0).` |
| 19 | capitoli/progetto_diretto.tex | 4 | 1 Progetto diretto del controllore | Progetto diretto del controllore | `Dati il processo $P=B/A$ e l'anello chiuso desiderato $W$:` |
| 20 | capitoli/ritardo_calcolo.tex | 4 | 2 Ritardo di calcolo | Equivalente discreto con ritardo di calcolo | `\begin{equation} ⏎ \begin{cases}x^*(k+1)=\Phi^*x^*(k)+\Gamma^*u_d(k)\\ y_d(k)=C^*x^*(k)\end{cases}` |
| 21 | capitoli/esempi_ritardo.tex | 4 | 3 Esempi con ritardo | Integratore con ritardo $\Delta=0{,}6\,T$ | `\begin{equation} ⏎ P_{dd}(z)=\frac{0{,}4z+0{,}6}{z\,(z-1)}=\frac{0{,}4\,(z+1{,}5)}{z\,(z-1)}.` |
| 22 | capitoli/esempi_ritardo.tex | 4 | 3 Esempi con ritardo | $10/(s+10)$ con ritardo: $T=0{,}1$~s, $\Delta=0{,}065$~s | `\begin{equation} ⏎ P_{dd}(z)=\frac{10\,(\Gamma_0z+\Gamma_1)}{z\,(z-\Phi)}` |
| 23 | capitoli/cancellazione_zeri.tex | 4 | 4 Cancellazione con B+ e B- | Cancellazione by design | `\begin{equation} ⏎ W=\frac{B^+B_W}{A_W}` |
| 24 | capitoli/zeri_campionamento.tex | 4 | 5 Zeri di campionamento | Zeri dei sistemi campionati (Åström) | `Per $T\to0$:` |
| 25 | capitoli/zeri_campionamento.tex | 4 | 5 Zeri di campionamento | Motore comandato in corrente | `Comandato dal computer e letto con l'encoder ha \emph{intrinsecamente} uno zero instabile: con` |
| 26 | capitoli/stima_ritardo.tex | 4 | 6 Stima del ritardo dalla fase | Stima del ritardo | `\begin{equation} ⏎ \Delta\varphi=-\bar\omega\,\Delta` |
| 27 | capitoli/modi_campionato.tex | 5 | 1 Modi del sistema campionato | Modi discreti | `I poli di $G_d(z)$ sono in $p_{di}=\e^{p_iT}$ con \emph{la stessa molteplicità} del continuo; come` |
| 28 | capitoli/poli_complessi_aliasing.tex | 5 | 2 Poli complessi e aliasing | Poli immaginari | `Un polo sull'asse immaginario, $j\omega$, va sul cerchio unitario all'angolo $\theta=\omega T$; al` |
| 29 | capitoli/mappa_s_z.tex | 5 | 3 Mappa completa s -> z | Mappa $s\to z$ | `Nella striscia $\|\omega\|\le\Omega_N$: semipiano sinistro -> dentro il cerchio unitario, semipiano` |
| 30 | capitoli/t_piccolo.tex | 5 | 4 T troppo piccolo | Bit e frequenza di campionamento | `Per distinguere i poli discreti serve una rappresentazione interna con molti bit, e il numero di bit` |
| 31 | capitoli/t_piccolo.tex | 5 | 4 T troppo piccolo | Evitare una frequenza di campionamento eccessiva | `Non serve, e richiede più bit sia nei calcoli sia nei coefficienti; in più rende più alti gli impulsi` |
| 32 | capitoli/t_grande.tex | 5 | 5 T troppo grande | Campionatore e tenuta non ricostruiscono il segnale | `L'uscita della tenuta è sempre una scala: fondamentale con ampiezza diversa da $1$ e in ritardo di` |
| 33 | capitoli/risposta_zoh.tex | 5 | 6 Risposta in frequenza della ZOH | La tenuta come funzione di trasferimento | `Tenuta = campionatore impulsivo + $H_0(s)$:` |
| 34 | capitoli/risposta_zoh.tex | 5 | 6 Risposta in frequenza della ZOH | Risposta in frequenza della tenuta | `\begin{equation} ⏎ H_0(j\omega)=T\,\mathrm{sinc}\Big(\frac{\omega T}{2}\Big)\,\e^{-j\omega T/2},` |
| 35 | capitoli/regole_scelta_t.tex | 5 | 7 Regole per scegliere T | Come scegliere $T$ | `È un compromesso fra cinque vincoli:` |
| 36 | capitoli/risposta_frequenza_discreta.tex | 6 | 1 Risposta in frequenza discreta | Risposta in frequenza discreta | `$G_d(z)$ stabile BIBO e $u_d(k)=\cos(\theta k)$: a regime` |
| 37 | capitoli/limiti_attuatore.tex | 6 | 2 Limiti dell'attuatore | Limiti dell'attuatore | `Prima di comandare o identificare un processo bisogna conoscere i limiti dell'attuazione e scegliere` |
| 38 | capitoli/inversione_processo.tex | 6 | 3 Inversione del processo e retroazione | Inversione e retroazione | `$U=P^{-1}Y^*$ dice quale comando serve e se è realizzabile: fronti ripidi chiedono impulsi o` |
| 39 | capitoli/feedforward_feedback.tex | 6 | 4 Feedforward + feedback | Feedforward + feedback | `Il feedforward ($P^{-1}$, dal modello) dà il comando anche nei transitori; la retroazione corregge` |
| 40 | capitoli/limiti_identificazione.tex | 7 | 3 Limiti dell'identificazione | Identificazione ad anello chiuso | `Misuro $u$ e $y$, ingresso e uscita del processo, e confronto ampiezze e fasi:` |
| 41 | capitoli/non_parametrica.tex | 7 | 4 Identificazione non parametrica | Serie geometrica sui bin | `\begin{equation} ⏎ \sum_{k=0}^{N-1}\e^{j2\pi\frac{kq}{N}}=` |
| 42 | capitoli/non_parametrica.tex | 7 | 4 Identificazione non parametrica | DFT di una sinusoide su un bin | `\begin{equation} ⏎ Y_\ell=-j\,\frac{NA}{2},\qquad` |
| 43 | capitoli/non_parametrica.tex | 7 | 4 Identificazione non parametrica | DFT dell'ingresso | `\begin{equation} ⏎ U_\ell=\frac{NA}{2j}=-j\,\frac{NA}{2},` |
| 44 | capitoli/non_parametrica.tex | 7 | 4 Identificazione non parametrica | DFT dell'uscita | `\begin{equation} ⏎ Y_\ell=\frac N2\,(B_c-jB_s),` |
| 45 | capitoli/non_parametrica.tex | 7 | 4 Identificazione non parametrica | Risposta in frequenza dalla DFT | `Ingresso sinusoidale su un bin, solo la parte a regime:` |
| 46 | capitoli/analizzatore.tex | 7 | 5 Analizzatore di funzioni di trasferimento | Strategia | `\begin{equation} ⏎ \text{chirp: visione d'insieme veloce}` |
| 47 | capitoli/fft_matlab.tex | 7 | 6 FFT in MATLAB | Risposta in frequenza in MATLAB | `Passi della procedura:` |
| 48 | capitoli/welch.tex | 7 | 7 Metodo di Welch | Metodo di Welch | `\begin{equation} ⏎ \overline{\|Y_m\|}=\frac1K\sum_{i=1}^{K}\big\|\mathrm{dft}_i(y)_m\big\|` |
| 49 | capitoli/dft_bin.tex | 7 | 8 Conto completo | DFT di una sinusoide su un bin | `\begin{equation} ⏎ Y_\ell=-j\,\frac N2,\qquad Y_{N-\ell}=Y_{-\ell}=+j\,\frac N2=Y_\ell^*,\qquad Y_m=0\ \ \t...` |
| 50 | capitoli/correzione_tenuta.tex | 7 | 9 Correzione della tenuta | Correzione della tenuta | `\begin{equation} ⏎ \mathrm{FR}_{\text{corretta}}(\omega_\ell)=\mathrm{FR}(\omega_\ell)\cdot\frac{1}{\mathrm...` |
| 51 | capitoli/modello_parametrico.tex | 7 | 10 Modello parametrico | Modello parametrico | `Dai punti della risposta in frequenza, due strade:` |
| 52 | capitoli/parte_nota.tex | 7 | 11 Parte nota del processo | Parte nota del processo | `La procedura deve restituire due parametri, $k$ e $p$: una funzione di trasferimento con ''zero zeri e un p...` |
| 53 | capitoli/feedforward_limiti.tex | 8 | 1 Il feedforward e i suoi limiti | Feedforward con il filtro | `\begin{equation} ⏎ U=\hat P^{-1}(s)\,F(s)\,Y^*(s),\qquad \text{grado relativo di }F\ \ge\ \text{grado relat...` |
| 54 | capitoli/feedforward_motore.tex | 8 | 2 Il feedforward del motore | Feedforward del motore | `\begin{equation} ⏎ V_{a,ff}=\frac{RJ}{k_t}\,\ddot\theta^*+\Big(\frac{BR}{k_t}+k_t\Big)\dot\theta^*` |
| 55 | capitoli/riferimenti_quadratura.tex | 8 | 3 Riferimenti in quadratura | Generatore in quadratura | `\begin{equation} ⏎ \frac{\Theta_{out}}{\Theta^*}=\frac{k_1}{s^2+k_2s+k_1},\qquad \omega_n=\sqrt{k_1},\quad` |
| 56 | capitoli/disturbi_schema.tex | 8 | 4 Disturbi: lo schema e la classe 1 | Errori di misura | `La retroazione non è robusta agli errori di misura: passano direttamente sull'uscita. Correggerli è` |
| 57 | capitoli/disturbi_persistenti.tex | 8 | 5 Disturbi persistenti e filtraggio selettivo | Filtro selettivo | `Un elimina-banda centrato su $\omega_0$ toglie l'effetto di un disturbo periodico, ma:` |
| 58 | capitoli/disturbi_non_persistenti.tex | 8 | 6 Disturbi non persistenti | Campioni anomali | `Criterio $\|y(k)-y(k-1)\|\ge\Delta y$, poi al posto della misura sospetta: il campione precedente, la` |
| 59 | capitoli/sensitivita.tex | 8 | 7 Sensitività e disturbi | Sensitività | `$S+W=1$. Fino a $\omega_{gc}$ $W\simeq1$ (l'uscita segue il riferimento), oltre cala come $\|PC\|$:` |
| 60 | capitoli/teorema_bode.tex | 8 | 8 Il teorema integrale di Bode | Teorema integrale di Bode, continuo | `Anello chiuso stabile, $PC$ di grado relativo almeno $2$, $p_i$ i poli di $PC$ con $\mathrm{Re}[p_i]>0$:` |
| 61 | capitoli/teorema_bode.tex | 8 | 8 Il teorema integrale di Bode | Teorema integrale di Bode, discreto | `Anello chiuso stabile, $L(z)$ strettamente propria (sempre, con la ZOH e il ritardo di calcolo):` |
| 62 | capitoli/mantra.tex | 8 | 9 Feedforward + retroazione: il mantra | Il mantra | `Con il modello perfetto $Y=R$ a ogni frequenza, \emph{qualunque} sia $C$. Feedforward per` |
| 63 | capitoli/respect_unstable.tex | 8 | 10 Lettura: Respect the Unstable | Respect the unstable | `Con poli instabili $p_i$ la terra da spostare è $\pi\sum_i\mathrm{Re}[p_i]$, e va sistemata tutta` |
| 64 | capitoli/retroazione_stato.tex | 9 | 1 La retroazione dallo stato | Retroazione dallo stato | `\begin{equation} ⏎ u=-Kx` |
| 65 | capitoli/prefiltro.tex | 9 | 2 Poli sì, zeri no: il prefiltro | Poli con la retroazione, zeri con il prefiltro | `Poli dove voglio con $k_{1c}$, $k_{2c}$; zero dove voglio con il prefiltro $\frac{k_4s+1}{k_3s+1}$. Due` |
| 66 | capitoli/allocazione_poli.tex | 9 | 3 Allocazione dei poli nel discreto | Raggiungibilità e osservabilità dopo il campionamento | `$(A,B)$ raggiungibile [$(A,C)$ osservabile]: il discreto equivalente è raggiungibile [osservabile] se,` |
| 67 | capitoli/allocazione_poli.tex | 9 | 3 Allocazione dei poli nel discreto | Allocazione dei poli nel discreto | `$\Sigma_{de}$ raggiungibile -> esiste $K_d$ tale che con $u_d(k)=-K_d\,x_d(k)$ gli autovalori di` |
| 68 | capitoli/regolazione.tex | 9 | 4 Dal portare a zero alla regolazione | Regolazione dell'integratore | `All'equilibrio $\dot x=0$, quindi $\bar u=k(\bar x^*-\bar x)=0$ -> $\bar x=\bar x^*$: lo stato si ferma` |
| 69 | capitoli/stati_equilibrio.tex | 9 | 6 Gli stati di equilibrio | Equilibri e tipo | `Se $P(s)$ è di tipo $\geq1$ ($F$ con almeno un autovalore in $0$): l'equilibrio non si mantiene con` |
| 70 | capitoli/stati_equilibrio.tex | 9 | 6 Gli stati di equilibrio | Conclusione del prof | `Se un sistema continuo ha uno o più integratori, il suo equivalente discreto è di tipo $\geq1$ (poli` |
| 71 | capitoli/equilibri_nucleo.tex | 9 | 7 Gli equilibri come nucleo | Equilibri con integratori | `Tipo $\geq1$: $\bar u=0$ e $\bar x\in\ker(F)$ in continuo, $\bar x\in\ker(I-\Phi)$ in discreto. Per` |
| 72 | capitoli/stato_riferimento_nx.tex | 9 | 8 Lo stato di riferimento Nx | Lo stato di riferimento | `$x_r=N_x\,r$, con $x_r$ di equilibrio e $H_rN_x=I$, così $y=H_rx_r=r$. Massa:` |
| 73 | capitoli/feedforward_nu.tex | 9 | 9 Tipo 0: il feedforward Nu | Lo schema generale di regolazione | `\begin{equation} ⏎ u=N_u\,r+K\,(N_x\,r-x)\qquad(\text{oppure }\hat x\text{ al posto di }x):` |
| 74 | capitoli/calcolo_nx_nu.tex | 9 | 10 Il calcolo di Nx e Nu | Calcolo di $N_x$ e $N_u$ | `Le due condizioni, una sopra l'altra:` |
| 75 | capitoli/azione_integrale.tex | 9 | 11 L'azione integrale e lo stato aumentato | Azione integrale con lo stato aumentato | `\begin{equation} ⏎ z(k+1)=\big[\Phi^*-\Gamma^*K^*\big]\,z(k)+\begin{bmatrix}-1\\\Gamma KN_x\end{bmatrix}r(k):` |
| 76 | capitoli/nu_o_integrale.tex | 9 | 12 Nu o azione integrale: l'esempio | Riepilogo della regolazione | `A voce il prof chiude così la regolazione:` |
| 77 | capitoli/modello_interno.tex | 10 | 1 L'inseguimento e il modello interno | Inseguimento | `Tre strade per far seguire $y^*$ all'uscita:` |
| 78 | capitoli/inseguimento_stato.tex | 10 | 2 Inseguimento con la retroazione dallo stato | Inseguimento con la retroazione dallo stato | `\begin{equation} ⏎ u=\ddot y^*+K_1\,(y^*-x_1)+K_2\,(\dot y^*-x_2):` |
| 79 | capitoli/osservabilita.tex | 10 | 3 Osservabilità e stima dello stato | Stima dello stato | `$\Sigma$ osservabile -> il duale è raggiungibile -> i poli dello stimatore, gli autovalori di` |
| 80 | capitoli/stimatore_predittore.tex | 10 | 4 Lo stimatore predittore | Stimatore predittore | `$\hat x(k+1)=\Phi\hat x(k)+\Gamma u(k)+L\big[y(k)-H\hat x(k)\big]$, errore` |
| 81 | capitoli/principio_separazione.tex | 10 | 5 Il principio di separazione | Principio di separazione | `Gli autovalori dell'insieme retroazione più stimatore sono quelli di $\Phi-\Gamma K$ (fissati da $K$)` |
| 82 | capitoli/velocita_stimatore.tex | 10 | 6 La velocità dello stimatore | Velocità dello stimatore | `Lo stimatore è un sensore dello stato, con la sua dinamica: va messo più veloce della retroazione,` |
| 83 | capitoli/poli_stimatore.tex | 10 | 7 Modi più veloci e poli complessi | Poli dello stimatore | `Specifiche $\to\lambda_C\to K$, poi $\lambda_E=\big(\min_i\|\lambda_{iC}\|\big)^{4\div10}\to L$. Con` |
| 84 | capitoli/massa_stimatore.tex | 10 | 8 La massa con lo stimatore | Retroazione dallo stato stimato in pratica | `Osservabilità e raggiungibilità del discreto; $K$ con \texttt{acker} su $(\Phi,\Gamma)$, $L$ con` |
| 85 | capitoli/stato_stimato_disturbi.tex | 10 | 9 Stato stimato e disturbi | Retroazione dallo stato stimato con un disturbo costante | `Con un disturbo costante matched, a regime:` |

## Definizioni (33)

| # | file | unità | capitolo | titolo | prima riga |
|---|---|---|---|---|---|
| 1 | capitoli/problema_approssimazione.tex | 1 | 1 Il problema | Controllore discreto | `Controllore descritto dalla sua` |
| 2 | capitoli/segnali.tex | 2 | 1 Segnali | Segnale | `Funzione, di solito del tempo, che porta informazione su un fenomeno. Ha una variabile` |
| 3 | capitoli/segnali.tex | 2 | 1 Segnali | Segnale numerico | `Tempo discreto e ampiezza discreta: è l'unico tipo di segnale che una CPU sa elaborare.` |
| 4 | capitoli/convertitore_ad.tex | 2 | 4 Convertitore A/D e quantizzazione | Passo di quantizzazione | `A/D unipolare a $N$ bit: $2^N$ livelli sull'escursione $V_{FS}$,` |
| 5 | capitoli/convertitore_da.tex | 2 | 5 Convertitore D/A e ZOH | Tenuta di ordine zero (ZOH) | `Mantiene il valore di ogni campione per tutto il periodo:` |
| 6 | capitoli/definizione_pd.tex | 3 | 1 Definizione di Pd(z) | Equivalente discreto del processo | `L'equivalente a tempo discreto (DTE) $P_d(z)$ è la funzione di trasferimento discreta tra` |
| 7 | capitoli/definizione_pd.tex | 3 | 1 Definizione di Pd(z) | Impulso di Kronecker | `\begin{equation} ⏎ \delta(k)=\begin{cases} 1 & k=0 \\ 0 & k\neq0 \end{cases}` |
| 8 | capitoli/esempio_guadagno_statico.tex | 3 | 5 Esempio 10/(s+10) e guadagno statico | Guadagno statico | `Ingresso costante unitario; a transitorio finito (tutti i modi spenti) misuro l'uscita a regime.` |
| 9 | capitoli/progetto_diretto.tex | 4 | 1 Progetto diretto del controllore | Zeri instabili | `Zeri nella stessa regione dei poli instabili: $\mathrm{Re}[s]>0$ in continuo, $\|z\|>1$ in` |
| 10 | capitoli/ritardo_calcolo.tex | 4 | 2 Ritardo di calcolo | Ritardo di calcolo | `Tempo tra l'istante di campionamento e la transizione dell'uscita del D/A:` |
| 11 | capitoli/ritardo_calcolo.tex | 4 | 2 Ritardo di calcolo | Equivalente discreto con ritardo | `$P_{dd}(z)$ = equivalente discreto (tenuta + campionatore) del processo virtuale` |
| 12 | capitoli/esempi_ritardo.tex | 4 | 3 Esempi con ritardo | Inversa instabile | `Un sistema discreto ha inversa instabile se ha zeri fuori dal cerchio unitario -> problemi nel` |
| 13 | capitoli/cancellazione_zeri.tex | 4 | 4 Cancellazione con B+ e B- | Saturazione | `L'attuatore non può dare il comando richiesto: tra controllore e processo c'è una funzione di` |
| 14 | capitoli/zeri_campionamento.tex | 4 | 5 Zeri di campionamento | Grado relativo | `$G(s)=N(s)/D(s)$ con $m=\deg N$ e $n=\deg D$:` |
| 15 | capitoli/poli_complessi_aliasing.tex | 5 | 2 Poli complessi e aliasing | Aliasing | `Due modi distinti nel tempo continuo producono la stessa sequenza di campioni: il modo veloce` |
| 16 | capitoli/risposta_zoh.tex | 5 | 6 Risposta in frequenza della ZOH | Regole pratiche | `$\omega\ll\Omega_N$ come regola empirica (rule of thumb), e \emph{tutti i segnali devono essere` |
| 17 | capitoli/limiti_attuatore.tex | 6 | 2 Limiti dell'attuatore | ``All actuators have limitations!'' | `Ogni attuatore ha limiti in \emph{ampiezza}, in \emph{frequenza} e nella \emph{forma d'onda}.` |
| 18 | capitoli/modello_per_controllo.tex | 7 | 1 Il modello per il controllo | Modello per il controllo | `Modello usato come base per il progetto del controllore: variabili di stato, funzione di` |
| 19 | capitoli/identificazione_base.tex | 7 | 2 L'identificazione | Procedura di identificazione | `Procedura per ottenere un modello del sistema basata sull'osservazione dei suoi ingressi e` |
| 20 | capitoli/non_parametrica.tex | 7 | 4 Identificazione non parametrica | Bin della DFT | `Con $F_s=1/T$ e $N$ campioni, la DFT descrive \emph{esattamente} solo somme di sinusoidi alle` |
| 21 | capitoli/disturbi_schema.tex | 8 | 4 Disturbi: lo schema e la classe 1 | I tre disturbi | `$M$ è un disturbo \emph{matched} (adattato): agisce attraverso lo stesso ingresso del comando. $M'$, sul` |
| 22 | capitoli/disturbi_persistenti.tex | 8 | 5 Disturbi persistenti e filtraggio selettivo | Disturbi persistenti | `Il rumore del resistore e le due EMI ci sono sempre, non in istanti particolari, anche se la loro` |
| 23 | capitoli/sensitivita.tex | 8 | 7 Sensitività e disturbi | Sensitività e sensitività complementare | `$S=\frac{1}{1+PC}$ è la sensitività (sensitivity function), $W=\frac{PC}{1+PC}$ la sensitività` |
| 24 | capitoli/teorema_bode.tex | 8 | 8 Il teorema integrale di Bode | Effetto materasso ad acqua (waterbed) | `Se abbasso $\|S\|$ in una banda, $\|S\|$ sale da un'altra parte: spingi da un lato e l'altro si solleva.` |
| 25 | capitoli/respect_unstable.tex | 8 | 10 Lettura: Respect the Unstable | Banda disponibile | `La frequenza $\Omega_a$ oltre la quale il sistema reale non è più noto con precisione: modi` |
| 26 | capitoli/retroazione_stato.tex | 9 | 1 La retroazione dallo stato | Allocazione dei poli (pole placement) | `Scegliere $K$ in modo che $A-BK$ abbia gli autovalori voluti. Senza altri ingressi, se hanno tutti` |
| 27 | capitoli/prefiltro.tex | 9 | 2 Poli sì, zeri no: il prefiltro | Perché lo zero non si sposta | `La retroazione dallo stato agisce sull'ingresso della catena di integratori, il ''motore'' della` |
| 28 | capitoli/allocazione_poli.tex | 9 | 3 Allocazione dei poli nel discreto | Raggiungibilità e osservabilità | `\emph{Raggiungibile}: con l'ingresso porto lo stato da zero a qualunque punto. Test (rango di Kalman):` |
| 29 | capitoli/regolazione.tex | 9 | 4 Dal portare a zero alla regolazione | Regolazione e inseguimento | `\emph{Regolazione} (regulation): portare il sistema a un equilibrio costante diverso dall'origine,` |
| 30 | capitoli/schema_regolazione.tex | 9 | 5 Lo schema di regolazione e la massa | Stato di equilibrio | `$\bar x$ è di equilibrio, con l'ingresso costante $\bar u$, se lo stato non cambia più (''there's no` |
| 31 | capitoli/equilibri_nucleo.tex | 9 | 7 Gli equilibri come nucleo | Nucleo e span | `Il \emph{nucleo} (kernel) di $A$ è l'insieme dei vettori che $A$ manda in zero,` |
| 32 | capitoli/modello_interno.tex | 10 | 1 L'inseguimento e il modello interno | Principio del modello interno | `Con la retroazione non si insegue perfettamente $y^*$, a meno che il controllore $C$ contenga un` |
| 33 | capitoli/osservabilita.tex | 10 | 3 Osservabilità e stima dello stato | Sistema duale e osservabilità | `Il \emph{duale} di $\Sigma$ è $\Sigma_d=\{\Phi^\top,H^\top,\Gamma^\top\}$: si traspone la matrice` |

## Per Esame (8)

| # | file | unità | capitolo | testo |
|---|---|---|---|---|
| 1 | capitoli/pd_stato.tex | 3 | 2 Pd in variabili di stato | `il modello di stato del doppio integratore è dato per scontato.` |
| 2 | capitoli/pd_trasferimento.tex | 3 | 4 Pd con le funzioni di trasferimento | `a mano solo funzioni molto semplici, come l'esempio del cap. \ref{c:esempio_guadagno_statico}\stessaunita{e...` |
| 3 | capitoli/esempio_guadagno_statico.tex | 3 | 5 Esempio 10/(s+10) e guadagno statico | `come si svolge, secondo il prof:` |
| 4 | capitoli/risposta_frequenza_discreta.tex | 6 | 1 Risposta in frequenza discreta | `non viene chiesto (a mano ''you get crazy''). Un Bode per il discreto non` |
| 5 | capitoli/schema_regolazione.tex | 9 | 5 Lo schema di regolazione e la massa | `il modello di stato del doppio integratore (la massa sotto una forza) è dato per` |
| 6 | capitoli/stato_riferimento_nx.tex | 9 | 8 Lo stato di riferimento Nx | `il prof chiede al massimo modelli $2\times2$ (o $3\times3$ aumentati): i volani servono` |
| 7 | capitoli/massa_stimatore.tex | 10 | 8 La massa con lo stimatore | `doppio integratore dato per scontato, modelli al massimo $2\times2$, a mano` |
| 8 | capitoli/stato_stimato_disturbi.tex | 10 | 9 Stato stimato e disturbi | `i modelli $3\times3$ arrivano solo con i modelli aumentati, con variabili in più per i` |
