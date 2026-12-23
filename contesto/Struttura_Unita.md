# Control System — Struttura delle unità

✓ = già scritto · tra parentesi le lezioni da cui prendere il contenuto

## Unità 1 — Approssimazione del controllore discreto
1. Il problema ✓ — controllore discreto, catena A/D → C_d(z) → ZOH, approccio semplificato *(L3)*
2. Eulero all'indietro ✓ — rettangoli, forma ricorsiva, s ↔ (1−z⁻¹)/T, lettura come derivata *(L3)*
3. Tustin (trapezoidale) ✓ — trapezi, s ↔ (2/T)(1−z⁻¹)/(1+z⁻¹) *(L3)*
4. Corrispondenza poli-zeri ✓ — modo campionato, serie geometrica, p → e^{pT}, stabilità *(L3)*
5. Confronto ✓ — quando usare quale metodo, tabella del polo di 1/(s+a) *(L3)*
6. Dal C_d(z) al codice — equazione alle differenze (ARMA), algoritmo ricorsivo della rete correttrice con Eulero *(L4)*

## Unità 2 — Segnali, sistemi e conversione
1. Segnali — definizione, classificazione per dominio e codominio: analogico, campionato, quantizzato, numerico *(L3, L4)*
2. Proprietà dei sistemi — orientati, dinamici, lineari, causali, tempo-invarianti; causalità ⇔ deg N ≤ deg D *(L4)*
3. Architettura in tempo reale — clock, T_ADC, T_CPU, T_DAC in un periodo; il campionamento distrugge la tempo-invarianza *(L5)*
4. Convertitore A/D e quantizzazione — campionatore + quantizzatore + divisione per q; q = V_FS/2^N; arrotondamento e troncamento; esempio a 8 bit; rumore additivo *(L4, L5)*
5. Convertitore D/A e ZOH — moltiplicazione per q_DAC + tenuta; esempio K_p = 2 *(L5)*
6. Quale rumore di quantizzazione conta — λ_ADC passa con T, λ_DAC è attenuato dove |C| è grande → investire sull'A/D *(L5)*

## Unità 3 — Equivalente discreto del processo
1. Definizione di P_d(z) ✓ — punto di vista del computer, impulso di Kronecker, P_d = Y_d *(L3)*
2. P_d in variabili di stato — Φ = e^{AT}, Γ = ∫e^{Aσ}dσ B, dimostrazione, serie e matrice nilpotente, P_d = C(zI−Φ)⁻¹Γ + D, poli in e^{λT}, doppio integratore (zero in −1) *(L4, L6)*
3. Da P(s) alle matrici A, B, C — a cosa serve, denominatore monico, quattro passi (blocchi, dinamica, stati, uscita), forma canonica di controllo *(L6)*
4. P_d con le funzioni di trasferimento — segnale a scatola, P_d = (1−z⁻¹) Z[P(s)/s], caso generale con poli reali, zeri di campionamento, tavole (errore tipico) e `c2d` *(L5, L6)*
5. Esempio 10/(s+10) e guadagno statico — calcolo a mano, verifica in variabili di stato, P_d(1) = P(0) *(L6, L11)*

## Unità 4 — Zeri instabili
1. Progetto diretto del controllore ✓ — C = (1/P)·W/(1−W), zeri → poli, saturazione, integratore, zeri spuri *(L3)*
2. Ritardo di calcolo — Δ = T_ADC + T_CPU + T_DAC, ingresso che cambia a metà periodo, Γ₀ e Γ₁, stato aumentato, dimensione infinita in continuo *(L7)*
3. Esempi con ritardo — integratore con Δ = 0,6T (zero in −1,5, instabile per Δ > T/2); 10/(s+10) con ritardo *(L7, L8)*
4. Cancellazione con B⁺ / B⁻ — W deve contenere gli zeri instabili *(L7)*
5. Zeri di campionamento — risultato di Åström (tabella per grado relativo), motore DC comandato in corrente *(L7)*
6. Stima del ritardo dalla fase — Δ = −Δφ/ω, la ZOH aggiunge circa T/2 *(L8)*

## Unità 5 — Poli del sistema campionato e scelta di T
1. Modi del sistema campionato — poli in e^{pT} con la stessa molteplicità *(L8)*
2. Poli complessi e aliasing — vettori rotanti, θ = ωT, modi diversi con gli stessi campioni *(L8)*
3. Mappa completa s → z — poli alla frequenza di Nyquist, poli reali, come leggere un polo discreto *(L9)*
4. T troppo piccolo — poli ammassati vicino a 1, più bit, realizzazione in cascata, operatore delta, pseudo-derivata *(L9)*
5. T troppo grande — gradini della ZOH, armoniche *(L9)*
6. Risposta in frequenza della ZOH — T·sinc, ritardo T/2, repliche dello spettro *(L10)*
7. Regole per scegliere T — filtro antialiasing (fattore 100), disturbi, tempo di salita, limiti hardware *(L10)*

## Unità 6 — Dal modello al controllo
1. Risposta in frequenza discreta — G_d(e^{jθ}), metodo grafico con i vettori (solo l'idea: all'esame non viene chiesta) *(L10, L11)*
2. Limiti dell'attuatore — ampiezza, frequenza, forma d'onda; ponte H *(L11)*
3. Inversione del processo e retroazione — U = P⁻¹Y*, profili realizzabili, perché il feedforward da solo non basta, la retroazione inverte solo dove |CP| ≫ 1 *(L11)*
4. Feedforward + feedback — profilo CNC, transitori, "99% FF, 1% FBK" *(L12)*

## Unità 7 — Identificazione
1. Il modello per il controllo ✓ — definizione di identificazione + solo sistemi lineari (segnali piccoli); rappresentazione esigente (circuito RC: gradino → τ, corrente → R e C, nessun esperimento universale) e meno esigente (motore DC in corrente e in tensione: 3-4 parametri fisici → 2) *(L12)*
2. L'identificazione ✓ — parametrica e non parametrica, risposta impulsiva e convoluzione, risposta in frequenza per punti, risposta all'impulso = derivata della risposta al gradino *(L12)*
3. Limiti dell'identificazione ✓ — ipotesi strutturali e stabilità BIBO (integratore: sinusoide + costante; BIBO: transitorio che si spegne), identificazione ad anello chiuso (motore in posizione stabilizzato da k_p, |P| = |W|/B, ∠P = ∠W − Φ), misure con il computer (ZOH: sinc e ritardo ωT/2) *(L12)*
4. Identificazione non parametrica ✓ — obiettivo; risoluzione e bin (ΔΩ = Ω_s/N, Δf = 1/(NT), fuori bin); DFT dell'ingresso (U_ℓ = NA/(2j), simmetria hermitiana); DFT dell'uscita (Y_ℓ = N/2 (B_c − jB_s)) *(L13, L14)*
5. Analizzatore di funzioni di trasferimento ✓ — rapporto Y_ℓ/U_ℓ = G_d, una frequenza alla volta (TFA, scarto del transitorio), chirp (definizione, inviluppo, spettro piatto) e strategia *(L13)*
6. FFT in MATLAB ✓ — fft(detrend), indice +1, scarto del transitorio, unwrap, demo 2π/(s+2π), procedura *(L13)*
7. Metodo di Welch ✓ — blocchi, media delle DFT, demo con rumore *(L13)*
8. Conto completo — DFT della sinusoide campionata: sviluppo con Eulero, somma su periodi interi, casi m = ℓ, m = N−ℓ, m = −ℓ, modulo e fase *(L13, L14)*
9. Correzione della tenuta — divisione per sinc e fase +ωT/2; la spiegazione completa della tenuta è nell'Unità 5, cap. 6 *(L14)*
10. Modello parametrico — `invfreqs` sui punti corretti, `invfreqz` sui punti grezzi con θ = ωT, pesi, demo *(L13, L14)*
11. Parte nota del processo — filtri N/P e D/P, motore in posizione → k/(s+p) del Lab 1 *(L14)*

## Unità 8 — Feedforward e disturbi
1. Il feedforward e i suoi limiti — modello del laboratorio k/(s+p), U = P⁻¹Y*, tre avvertenze, filtro F(s) che rende realizzabile l'inversa *(L15)*
2. Il feedforward del motore — P⁻¹ = s²/k + sp/k come parallelo di accelerazione e velocità, schema TG + FF + FB, significato fisico (RJ/k_t, BR/k_t + k_t), riferimento liscio (1 − cos ωt) *(L15)*
3. Riferimenti in quadratura — derivate filtrate non in quadratura, generatore k₁/(s² + k₂s + k₁) con ω_n = √k₁ e ζ = k₂/(2√k₁) *(L15)*
4. Disturbi: lo schema e la classe 1 — M (matched), M′, N; offset del sensore (la stanza), la retroazione non è robusta agli errori di misura; drift della cella di carico *(L15)*
5. Disturbi persistenti e filtraggio selettivo — classe 2 (periodici, non periodici, resistore, EMI), notch N(s) e i nomi del prof, i due problemi *(L15)*
6. Disturbi non persistenti — campione errato, bit alterato, criterio Δy, tre rimedi (precedente, predizione lineare, stimatore) *(L15)*
7. Sensitività e disturbi — schema con R = 0 e −N, sovrapposizione degli effetti, S = 1/(1+PC) e W = PC/(1+PC) (il prof la chiama T), S + W = 1 (vettori), Bode lontano da ω_gc e picco, ω_gc ≈ banda *(L16)*
8. Il teorema integrale di Bode — spingere l'attraversamento, ∫ ln|S| dω = 0 (π Σ Re p_i con poli instabili), bilancio delle aree su asse lineare, discreto fino a Ω_N, effetto materasso ad acqua *(L16)*
9. Feedforward + retroazione: il mantra — feedforward, retroazione, stima dei disturbi; Y = R(S + W) = R con il modello perfetto *(L16)*
10. Lettura: Respect the Unstable — G. Stein (prima Bode Lecture, 1989), tre fatti sui sistemi instabili, la "terra" di Bode (π Σ Re p_i) da sistemare sotto la banda disponibile Ω_a, scopa, X-29, Gripen e Chernobyl, Ω_a almeno 10 volte il polo instabile *(L17)*

## Unità 9 — Retroazione dallo stato e regolazione
1. La retroazione dallo stato — richiami (stato, u = −Kx, A − BK, allocazione dei poli), vantaggi (MIMO, ottimo, stimatori), svantaggio: poli sì, zeri no *(L16)*
2. Poli sì, zeri no: il prefiltro — G(s) = (k₃s+1)/(s²+k₂s+k₁) con due integratori, k₁c e k₂c spostano solo il denominatore, prefiltro "WD40" (k₄s+1)/(k₃s+1) e le sue due condizioni *(L16)*
3. Allocazione dei poli nel discreto — raggiungibilità e osservabilità (rango di Kalman), aliasing degli autovalori, teoremi Im(λᵢ − λⱼ) ≠ 2kπ/T, ipotesi su T, u_d = −K_d x_d con |λ| < 1 *(L16)*
4. Dal portare a zero alla regolazione — la retroazione di Teoria dei sistemi "spegne" il sistema, regolazione e inseguimento, integratore in tre passi, blocco dopo il nodo *(L16)*
5. Lo schema di regolazione e la massa — x_r = N_x r e H_r, stato di equilibrio, massa senza attrito (F, G, H, Φ, Γ; Per Esame), allocazione dead-beat *(L16)*
6. Gli stati di equilibrio — autovalore in 0 ⇔ F non invertibile, massa, tipo, con integratori equilibri solo con ū = 0, discreto (autovalore e polo in 1), due soluzioni (cap. 7-12) *(L16)*
7. Gli equilibri come nucleo — (A) tipo ≥ 1 e (B) tipo 0, x̄ ∈ ker F e ker(I − Φ), nucleo e span, massa (forma di Jordan, x̄ ∈ span{[1 0]ᵀ}) in continuo e in discreto *(L17)*
8. Lo stato di riferimento N_x — x_r = N_x r con H_r N_x = I, massa N_x = [1 0]ᵀ, due volani e molla torsionale (N_x = [1 0 1 0]ᵀ, verifica con il modello fisico); Per Esame: al massimo modelli 2×2 (o 3×3 aumentati) *(L17)*
9. Tipo 0: il feedforward N_u — tipo ≥ 1 basta la retroazione, tipo 0 errore a regime, u_ss = N_u r, schema generale u = N_u r + K(N_x r − x), stato stimato *(L17)*
10. Il calcolo di N_x e N_u — due condizioni, matrice a blocchi [Φ − I, Γ; H_r, 0], invertibilità, verifica sulla massa, esempio 1/(s+p) con N_u = p, il modello non è mai esatto *(L17)*
11. L'azione integrale e lo stato aumentato — e = y − r, somma cumulata 1/(z − 1), schema, stato aumentato Φ*, Γ*, K* = [K_I K] con acker *(L17)*
12. N_u o azione integrale: l'esempio — p = 2, T = 0,1 s, poli in 0,9: K_I = 0,110 e K_1 = 0,207 (anche a mano), simulazione N_u contro integrale, riepilogo della regolazione, motore del laboratorio *(L17)*

## Unità 10 — Inseguimento e stima dello stato
1. L'inseguimento e il modello interno — feedforward puro P⁻¹, principio del modello interno (sinusoide ω/(s² + ω²), gradino e integratore), FF + FBK con E = 0 *(L17)*
2. Inseguimento con la retroazione dallo stato — massa, u_ff = ÿ*, x* = [y*; ẏ*], u = ÿ* + K₁(y* − x₁) + K₂(ẏ* − x₂), equivalente a PD + FF, dinamica dell'errore *(L17)*
3. Osservabilità e stima dello stato — sistema duale, O = R_dᵀ, osservabile ⇔ duale raggiungibile ⇔ autovalori di Φ − LH arbitrari, stimatore ed errore (Φ − LH)ε, L = acker(Φ', H', poli)' *(L17)*
4. Lo stimatore predittore — stimatore ad anello aperto (copia del sistema), ε(k) = Φᵏε(0) e i tre casi |λ| < 1, = 1, > 1, predittore con l'innovazione y − ŷ, ε(k+1) = (Φ − LH)ε(k), dead-beat con Cayley–Hamilton (massa: L = [2; 1/T]) *(L18)*
5. Il principio di separazione — schema completo, z = [ε; x] e Φ* triangolare a blocchi, α(z) = α_E(z) α_C(z), K e L progettati in modo indipendente, W_io con entrambi i denominatori, i poli dello stimatore si cancellano in W_ry *(L18)*
6. La velocità dello stimatore — analogia con il trasduttore G_T (W_ry = CP/(1 + CP G_T), banda del trasduttore ≫ ω_c), polo dominante, "estimation must be faster than control", p_dE = (p_dc)⁴ (0,9391 → 0,7778) *(L18)*
7. Modi più veloci e poli complessi — ρ = e^{σT}, θ = ωT, l'errore (ρe^{jθ})⁴, poli ρ⁴e^{±jθ} o reali ρ^{4÷10}, regola λ_E = (min|λ_iC|)^{4÷10}, simulazione con stimatori 4×, 10× e lento *(L18)*
8. La massa con lo stimatore — 𝒪 e ℛ (det 𝒪 = T, det ℛ = −T³), K e L a mano (K = [3709 119,9], L = [0,4445; 49,39]), Simulink Discrete State-Space (A = Φ − LH, B = [Γ L], C = I, D = 0), acker; Per Esame: modelli al massimo 2×2, a mano solo i casi semplici *(L18)*
9. Stato stimato e disturbi — d matched dopo la tenuta, con d = 0 la stima converge, con d costante x₁ − x̂₁ = −Td/ℓ₂ e x̂₂ = −d(T/2 − ℓ₁/ℓ₂) ≠ 0 a massa ferma, refusi degli appunti, simulazione con d = 0,5 N, verso l'osservatore dei disturbi; Per Esame: modelli 3×3 solo aumentati *(L18)*
10. Disturbo costante: PD e integrale — massa con PD, W_dy = −1/(s² + k₂s + k₁), errore a regime −d/k₁; l'integratore lo annulla ma toglie 90° a tutte le frequenze (C* si progetta su P/s), demo N_u contro integrale, segno di K_I corretto, perché i margini contano *(L19)*
11. L'osservatore dei disturbi (DOB) — d = a − b, â e b̂ ricostruiti da u e y, u = u′ + Ĝ₁⁻¹d̂, limiti (modelli noti, inversa stabile e propria, disturbo matched), motore in tensione: V_d = (R/k_t)τ_d *(L19)*
12. Il disturbo equivalente — Ohnishi, motore in corrente, motore nominale (k_tn, J_n, attrito nullo), τ_dis = τ_d + ΔJ sΩ + BΩ − Δk I + F, DOB con i soli parametri nominali *(L19)*
13. Il filtro del DOB — derivata approssimata sg/(s + g), lo stesso filtro sui due rami, τ̂_dis = g/(s + g) τ_dis, disturbo che resta −s/(s + g) *(L19)*
14. DOB o azione integrale? — sP/(s + PC*) contro P(1 − LPF), Y/U = P, modello nominale sbagliato, tabella di confronto *(L19)*
15. La banda del DOB — rumore di misura (LPF/P)N, compromesso sulla banda, simulazione con g = 5, 20 e 100, filtro del secondo ordine se si misura la posizione *(L19)*
16. Gli ingressi inaccessibili — definizione (UI), disturbo come uscita di un sistema autonomo, sinusoide, modello di ordine zero ḋ = 0 e del primo ordine, UIO *(L20)*
17. Il modello aumentato del motore — motore in corrente 3×3, 𝒪 di rango 3 e ℛ di rango 2, forma di Kalman, x̂₁ e x̂₂ in retroazione, x̂₃ in feedforward, confronto con il filtro del DOB; Per Esame: è il 3×3 aumentato *(L20)*
18. Stimatore e saturazione — comando preso prima della saturazione (Φ − ΓK − LH, può essere instabile) o dopo (Φ − LH), simulazione *(L20)*
19. Lo schema completo — retroazione, compensazione e saturazione insieme; motore in tensione, V_deq = V_d + V_f + V_bemf, modello 3×3 con il solo V_d *(L20)*
20. Il modello semplificato — stimatore senza attrito né forza controelettromotrice, parametri nominali F₂ₙ e G₂ₙ, motore compensato = doppio integratore, quale modello usare per K, ranghi conservati nel discreto *(L20)*
21. K e L a mano sul 3×3 — k₁ = p²/b, k₂ = 2p/b; ℓ₁ = 3q, ℓ₂ = 3q², ℓ₃ = −q³/b; le stesse formule nel discreto, numeri e codice con acker (non svolto a lezione) *(L20)*
22. Il Laboratorio 2 — stimatore 2×2 contro 3×3, gradino e rampa con e senza compensazione, lista di controllo *(L20)*
