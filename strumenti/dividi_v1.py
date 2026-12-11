#!/usr/bin/env python3
"""v1: divide il main.tex a file unico (v0) in main.tex + capitoli/<nome>.tex.

Uso: python3 strumenti/dividi_v1.py <main.tex di v0> <cartella di uscita>

Passi (ognuno controllato):
  1. taglio per righe: ogni \\section con il suo contenuto va in capitoli/<nome>.tex; le righe
     \\newpage, \\normalsize, \\vspace{..}, \\enlargethispage{..} subito prima di un \\section o di
     un \\part vanno con ciò che segue. Verifica: rimettendo i file al posto degli \\input si
     riottiene v0 byte per byte;
  2. stato iniziale: prima riga di ogni capitolo \\inizio (o \\inizio[8pt] dopo «Il modello per
     il controllo», più \\compatto per «Confronto»); il \\normalsize iniziale viene sostituito;
  3. i blocchi "% spazi ridotti" (due righe di \\setlength, quattro lunghezze) diventano \\compatto;
  4. \\label{u:<unità>} dopo ogni \\part, \\etichetta{<nome>} dopo ogni \\section;
  5. rimandi scritti a mano -> \\ref (vedi converti_rimandi), con l'elenco per controllo/.
"""
import json, os, re, sys

# --------------------------------------------------------------------------- nomi
UNITA = ['approssimazione', 'segnali_sistemi', 'equivalente_discreto', 'zeri_instabili',
         'poli_scelta_t', 'modello_al_controllo', 'identificazione', 'feedforward_disturbi',
         'retroazione_regolazione', 'inseguimento_stima']
CAPITOLI = [
    # Unità 1
    'problema_approssimazione', 'eulero', 'tustin', 'matching_poli_zeri', 'confronto_metodi',
    'dal_cd_al_codice',
    # Unità 2
    'segnali', 'proprieta_sistemi', 'tempo_reale', 'convertitore_ad', 'convertitore_da',
    'rumore_quantizzazione',
    # Unità 3
    'definizione_pd', 'pd_stato', 'matrici_abc', 'pd_trasferimento', 'esempio_guadagno_statico',
    # Unità 4
    'progetto_diretto', 'ritardo_calcolo', 'esempi_ritardo', 'cancellazione_zeri',
    'zeri_campionamento', 'stima_ritardo',
    # Unità 5
    'modi_campionato', 'poli_complessi_aliasing', 'mappa_s_z', 't_piccolo', 't_grande',
    'risposta_zoh', 'regole_scelta_t',
    # Unità 6
    'risposta_frequenza_discreta', 'limiti_attuatore', 'inversione_processo',
    'feedforward_feedback',
    # Unità 7
    'modello_per_controllo', 'identificazione_base', 'limiti_identificazione', 'non_parametrica',
    'analizzatore', 'fft_matlab', 'welch', 'dft_bin', 'correzione_tenuta', 'modello_parametrico',
    'parte_nota',
    # Unità 8
    'feedforward_limiti', 'feedforward_motore', 'riferimenti_quadratura', 'disturbi_schema',
    'disturbi_persistenti', 'disturbi_non_persistenti', 'sensitivita', 'teorema_bode', 'mantra',
    'respect_unstable',
    # Unità 9
    'retroazione_stato', 'prefiltro', 'allocazione_poli', 'regolazione', 'schema_regolazione',
    'stati_equilibrio', 'equilibri_nucleo', 'stato_riferimento_nx', 'feedforward_nu',
    'calcolo_nx_nu', 'azione_integrale', 'nu_o_integrale',
    # Unità 10
    'modello_interno', 'inseguimento_stato', 'osservabilita', 'stimatore_predittore',
    'principio_separazione', 'velocita_stimatore', 'poli_stimatore', 'massa_stimatore',
    'stato_stimato_disturbi',
]
JOT8_DOPO = 'modello_per_controllo'   # lì \setlength{\jot}{8pt} resta in vigore fino alla fine
COMPATTO_EREDITATO = {'confronto_metodi'}   # eredita gli spazi ridotti da matching_poli_zeri

PREAMBOLO = r'''
% ---------------------------------------------------------------- struttura a capitoli (v1)
% stato all'inizio di ogni file di capitolo: dimensione normale (quindi spazi standard attorno
% alle equazioni) e \jot. \jot vale 3pt (standard) fino a «Il modello per il controllo» e 8pt
% dopo, perché lì \setlength{\jot}{8pt} è fuori da un gruppo: per ora resta così.
% Il \par chiude l'eventuale paragrafo del file precedente prima di cambiare dimensione.
\newcommand{\inizio}[1][3pt]{\par\normalsize\setlength{\jot}{#1}}
% spazi ridotti attorno alle equazioni (\small e \normalsize li azzerano: va ripetuto dopo)
\newcommand{\compatto}{%
  \setlength{\abovedisplayskip}{4pt}\setlength{\belowdisplayskip}{4pt}%
  \setlength{\abovedisplayshortskip}{2pt}\setlength{\belowdisplayshortskip}{4pt}}
\usepackage{refcount}
\makeatletter
% dopo ogni \section: etichetta del capitolo (c:) e della sua unità (cu:)
\newcommand{\etichetta}[1]{\label{c:#1}\begingroup\edef\@currentlabel{\thepart}\label{cu:#1}\endgroup}
% dopo un rimando "cap. N" senza unità: avvisa se il capitolo è finito in un'altra unità
\newcommand{\stessaunita}[1]{\ifnum\getrefnumber{cu:#1}=\value{part}\relax\else\@latex@warning{RIMANDO: c:#1 ora sta in un'altra unita}\fi}
\makeatother
% Nel main.tex ogni \input{capitoli/...} finisce con %: così tra un file e l'altro non entra lo
% spazio di fine riga, e i file uno dopo l'altro equivalgono al testo originale.
'''

ATTACCATE = re.compile(r'\\(newpage|normalsize|vspace\{[^}]*\}|enlargethispage\{[^}]*\})\s*(%.*)?$')
BLOCCO_A = r'\setlength{\abovedisplayskip}{4pt}\setlength{\belowdisplayskip}{4pt}'
BLOCCO_B = r'\setlength{\abovedisplayshortskip}{2pt}\setlength{\belowdisplayshortskip}{4pt}'
COMMENTO_SPAZI = re.compile(r'^\s*%\s*spazi ridotti')


def taglia(testo):
    """Restituisce (pezzi, info): pezzi = lista di ('main', righe) e ('cap', indice, righe)."""
    L = testo.split('\n')
    i_doc = L.index(r'\begin{document}')
    i_end = L.index(r'\end{document}')
    teste = []   # (riga di inizio, riga del comando, tipo)
    for i in range(i_doc + 1, i_end):
        m = re.match(r'\\(part|section)\{', L[i])
        if m:
            j = i
            while ATTACCATE.match(L[j - 1]):
                j -= 1
            teste.append((j, i, m.group(1)))
    pezzi = [('main', L[:teste[0][0]])]
    k = 0
    for n, (j, i, tipo) in enumerate(teste):
        fine = teste[n + 1][0] if n + 1 < len(teste) else i_end
        if tipo == 'part':
            pezzi.append(('main', L[j:fine]))
        else:
            pezzi.append(('cap', k, L[j:fine]))
            k += 1
    pezzi.append(('main', L[i_end:]))
    assert k == len(CAPITOLI), (k, len(CAPITOLI))
    return pezzi


def ricostruisci(pezzi):
    righe = []
    for p in pezzi:
        righe.extend(p[-1])
    return '\n'.join(righe)


def main():
    v0, uscita = sys.argv[1], sys.argv[2]
    testo = open(v0, encoding='utf-8').read()
    pezzi = taglia(testo)

    # 1. verifica del taglio: i pezzi rimessi in fila danno v0 byte per byte
    assert ricostruisci(pezzi) == testo, 'il taglio non è reversibile'
    print('taglio: ricostruzione identica a v0 byte per byte')

    # informazioni su unità e capitoli (numerazione attuale)
    info = []   # per capitolo: nome, unità (1..10), numero nell'unità, titolo
    unita = 0
    num = 0
    for p in pezzi:
        if p[0] == 'main' and any(r.startswith(r'\part{') for r in p[1]):
            unita += 1
            num = 0
        if p[0] == 'cap':
            num += 1
            titolo = next(r for r in p[2] if r.startswith(r'\section{'))[len(r'\section{'):-1]
            info.append({'nome': CAPITOLI[p[1]], 'unita': unita, 'cap': num, 'titolo': titolo,
                         'righe_v0': None})
    assert unita == len(UNITA)

    # copia "grezza" (solo taglio), per il controllo byte per byte dei singoli file
    os.makedirs(os.path.join(uscita, 'capitoli'), exist_ok=True)
    grezzi = {}
    for p in pezzi:
        if p[0] == 'cap':
            grezzi[CAPITOLI[p[1]]] = list(p[2])

    # 2-4. trasformazioni sui capitoli
    jot8 = False
    n_compatto = n_commenti = n_normalsize = 0
    capitoli = {}
    for p in pezzi:
        if p[0] != 'cap':
            continue
        nome = CAPITOLI[p[1]]
        righe = list(p[2])
        i_sec = next(i for i, r in enumerate(righe) if r.startswith(r'\section{'))
        # 2. stato iniziale: via il \normalsize tra le righe attaccate, \inizio in prima riga
        for i in range(i_sec):
            if re.match(r'\\normalsize\b', righe[i]):
                del righe[i]
                i_sec -= 1
                n_normalsize += 1
                break
        prima = r'\inizio[8pt]' if jot8 else r'\inizio'
        if nome in COMPATTO_EREDITATO:
            prima += r'\compatto'
        righe.insert(0, prima)
        i_sec += 1
        # 4. etichetta dopo il \section
        righe.insert(i_sec + 1, r'\etichetta{%s}' % nome)
        # 3. blocchi di spazi ridotti -> \compatto
        out = []
        i = 0
        while i < len(righe):
            if i + 1 < len(righe) and righe[i] == BLOCCO_A and righe[i + 1] == BLOCCO_B:
                if out and COMMENTO_SPAZI.match(out[-1]):
                    out.pop()
                    n_commenti += 1
                out.append(r'\compatto')
                n_compatto += 1
                i += 2
                continue
            if COMMENTO_SPAZI.match(righe[i]) and not (i + 2 < len(righe) and
                                                       righe[i + 1] == BLOCCO_A and righe[i + 2] == BLOCCO_B):
                raise SystemExit(f'commento "spazi ridotti" senza il blocco standard in {nome}: {righe[i+1]!r}')
            out.append(righe[i])
            i += 1
        capitoli[nome] = out
        if nome == JOT8_DOPO:
            jot8 = True
    print(f'\\normalsize iniziali sostituiti da \\inizio: {n_normalsize}; '
          f'blocchi -> \\compatto: {n_compatto} (con commento: {n_commenti})')

    # 5. rimandi
    import converti_rimandi
    elenco = converti_rimandi.converti(capitoli, info)

    # main.tex
    out_main = []
    u = 0
    for p in pezzi:
        if p[0] == 'main':
            for r in p[1]:
                if r == r'\begin{document}':
                    out_main.extend(PREAMBOLO.strip('\n').split('\n'))
                    out_main.append('')
                out_main.append(r)
                if r.startswith(r'\part{'):
                    out_main.append(r'\label{u:%s}' % UNITA[u])
                    u += 1
        else:
            out_main.append(r'\input{capitoli/%s.tex}%%' % CAPITOLI[p[1]])
    open(os.path.join(uscita, 'main.tex'), 'w', encoding='utf-8').write('\n'.join(out_main))
    for nome, righe in capitoli.items():
        open(os.path.join(uscita, 'capitoli', nome + '.tex'), 'w', encoding='utf-8').write(
            '\n'.join(righe) + '\n')
    os.makedirs(os.path.join(uscita, 'controllo'), exist_ok=True)
    open(os.path.join(uscita, 'controllo', 'rimandi_v1.md'), 'w', encoding='utf-8').write(
        scrivi_rimandi(elenco, info))
    # copia grezza e metadati, per i controlli
    os.makedirs(os.path.join(uscita, '_grezzi'), exist_ok=True)
    for nome, righe in grezzi.items():
        open(os.path.join(uscita, '_grezzi', nome + '.tex'), 'w', encoding='utf-8').write(
            '\n'.join(righe) + '\n')
    json.dump({'unita': UNITA, 'capitoli': info, 'rimandi': elenco},
              open(os.path.join(uscita, '_info.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print('scritti main.tex e', len(capitoli), 'file in capitoli/')



def pulisci_titolo(t):
    m = re.match(r'(.*?)\\texorpdfstring\{.*?\}\{(.*?)\}(.*)$', t)
    return (m.group(1) + m.group(2) + m.group(3)) if m else t


def cella(t):
    t = re.sub(r'\n[ \t]*', ' ⏎ ', t)
    return '`' + t.replace('|', '\\|') + '`'


def scrivi_rimandi(el, info):
    titolo = {c['nome']: f"U{c['unita']} c{c['cap']} {pulisci_titolo(c['titolo'])}" for c in info}
    conv = el['convertiti']
    from collections import Counter
    tipi = Counter(x['tipo'] for x in conv)
    def bersaglio(b):
        return titolo.get(b, b)
    r = ['# Rimandi — v1', '',
         'Rimandi scritti a mano convertiti in rimandi automatici da `strumenti/dividi_v1.py`',
         '(passaggio da v0 a v1). File e righe sono quelli di v1; «punta a» usa la numerazione di oggi.', '',
         'Forme usate (si sostituiscono solo le cifre: spazio normale, `~` e a capo restano quelli',
         "dell'originale, così gli a capo del PDF non cambiano):", '',
         r'- `Unità M, cap. N` → `Unità \ref{cu:<cap>}, cap. \ref{c:<cap>}`: il numero dell' + "'" +
         'unità si ricava dal capitolo citato;',
         r'- `cap. N` (capitolo N della stessa unità) → `cap. \ref{c:<cap>}\stessaunita{<cap>}`;',
         r'- `Unità M` (l' + "'" + r'unità intera) → `Unità \ref{u:<unità>}`.', '',
         '## Riepilogo', '',
         f"- convertiti: **{len(conv)}** ({tipi['Unità M, cap. N']} «Unità M, cap. N», "
         f"{tipi['cap. N (stessa unità)']} «cap. N», {tipi['Unità M']} «Unità M»);",
         f"- lasciati com'erano perché ambigui o verso capitoli inesistenti: **{len(el['lasciati'])}**;",
         f"- non convertiti di proposito: {len(el['pagine'])} «pag. N» (pagine degli appunti del prof) e "
         f"{len(el['lstlisting'])} dentro un `lstlisting`, dove `\\ref` non funziona;",
         f"- da ricontrollare a mano dopo il riordino: {sum(x['ricontrollare'] for x in conv)} intervalli ed elenchi, "
         f"{len(el['senza_numero'])} rimandi senza numero, {len(el['lstlisting'])} in `lstlisting`.", '']
    if el['lasciati']:
        r += ['## Lasciati com' + "'" + 'erano', '', '| file | riga | testo | motivo |', '|---|---|---|---|']
        r += [f"| {x['file']} | {x['riga']} | {cella(x['originale'])} | {x['motivo']} |" for x in el['lasciati']]
        r.append('')
    r += ['## Da ricontrollare a mano dopo il riordino', '',
          '### Intervalli ed elenchi', '',
          'Convertiti numero per numero, ma dopo il riordino i capitoli potrebbero non essere più',
          'consecutivi (o non stare più nella stessa unità).', '',
          '| file | riga | originale | forma nuova | punta a |', '|---|---|---|---|---|']
    for x in conv:
        if x['ricontrollare']:
            r.append(f"| {x['file']} | {x['riga']} | {cella(x['originale'])} | {cella(x['nuovo'])} | "
                     + '; '.join(bersaglio(b) for b in x['bersagli']) + ' |')
    r += ['', '### Rimandi senza numero', '',
          'Lasciati come sono: dipendono dalla posizione nel documento («posizione») o dall' + "'" +
          'ordine delle', 'lezioni («lezione»), e dopo il riordino potrebbero non essere più veri.', '',
          '| file | riga | frase | tipo | riga di testo |', '|---|---|---|---|---|']
    for x in el['senza_numero']:
        r.append(f"| {x['file']} | {x['riga']} | {x['frase']} | {x['genere']} | {cella(x['contesto'])} |")
    r += ['', '### Dentro lstlisting', '', '| file | riga | testo | riga di codice |', '|---|---|---|---|']
    for x in el['lstlisting']:
        r.append(f"| {x['file']} | {x['riga']} | {x['originale']} | {cella(x['contesto'])} |")
    r += ['', '## Non convertiti: pagine degli appunti del prof', '', '| file | riga | testo |', '|---|---|---|']
    for x in el['pagine']:
        r.append(f"| {x['file']} | {x['riga']} | {cella(x['originale'])} |")
    r += ['', '## Tutti i rimandi convertiti', '', '| # | file | riga | originale | forma nuova | punta a |',
          '|---|---|---|---|---|---|']
    for k, x in enumerate(conv, 1):
        r.append(f"| {k} | {x['file']} | {x['riga']} | {cella(x['originale'])} | {cella(x['nuovo'])} | "
                 + '; '.join(bersaglio(b) for b in x['bersagli']) + ' |')
    return '\n'.join(r) + '\n'


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    main()
