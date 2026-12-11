"""Conversione dei rimandi scritti a mano in rimandi automatici (usato da dividi_v1.py).

  "Unità M, cap. N"  -> Unità \\ref{cu:<cap>}, cap. \\ref{c:<cap>}   (unità ricavata dal capitolo)
  "cap. N"           -> cap. \\ref{c:<cap>}\\stessaunita{<cap>}      (capitolo N della stessa unità)
  "Unità M"          -> Unità \\ref{u:<unità>}                       (l'unità intera)
  elenchi "cap. N e N" e intervalli "cap. N--N": ogni numero diventa un \\ref.

Si sostituiscono solo le cifre: spazi, ~ e a capo restano quelli dell'originale.
Non si toccano: commenti, blocchi lstlisting, "pag. N" (pagine degli appunti del prof).
"""
import re

S = r'(?:[ ~]|\n(?![ \t]*\n))+'          # spazio, ~ oppure un solo a capo (non una riga vuota)
LISTA = r'(?:' + S + r'e' + S + r'\d+|--\d+)*'
PAT = re.compile(r'(?<![A-Za-zÀ-ÿ])(?:(?P<A>Unità' + S + r'\d+,' + S + r'cap\.' + S + r'\d+' + LISTA + r')'
                 r'|(?P<C>Unità' + S + r'\d+)'
                 r'|(?P<B>cap\.' + S + r'\d+' + LISTA + r'))')

# rimandi senza numero (trovati leggendo il testo): vanno ricontrollati dopo il riordino
SENZA_NUMERO = [
    ('capitolo precedente', 'posizione'), ('ci si torna', 'posizione'), ('già visto', 'posizione'),
    ('i due problemi visti', 'posizione'), ('lo vedremo', 'posizione'),
    ('verrà più avanti', 'posizione'), ('tutto quello visto finora', 'posizione'),
    ('lezione successiva', 'lezione'), ('prossima lezione', 'lezione'),
]


def maschera(testo):
    """Commenti e lstlisting diventano \\x00 (a capo esclusi): lì non si cerca nulla."""
    out = list(testo)
    for m in re.finditer(r'\\begin\{lstlisting\}.*?\\end\{lstlisting\}', testo, re.S):
        for k in range(m.start(), m.end()):
            if out[k] != '\n':
                out[k] = '\x00'
    for m in re.finditer(r'(?<!\\)%[^\n]*', testo):
        for k in range(m.start(), m.end()):
            out[k] = '\x00'
    return ''.join(out)


def argomento_mobile(testo, pos):
    """True se pos sta dentro {..} di \\section, \\subsection, \\paragraph o \\caption."""
    for m in re.finditer(r'\\(section|subsection|paragraph|caption)\*?\{', testo[:pos]):
        prof, k = 1, m.end()
        while k < pos and prof:
            prof += {'{': 1, '}': -1}.get(testo[k], 0)
            k += 1
        if prof:
            return True
    return False


def converti(capitoli, info):
    """capitoli: dict nome -> lista di righe (modificata qui). info: dati dei capitoli."""
    da_u_n = {(c['unita'], c['cap']): c['nome'] for c in info}
    unita_di = {c['nome']: c['unita'] for c in info}
    import dividi_v1
    elenco = {'convertiti': [], 'lasciati': [], 'pagine': [], 'lstlisting': [], 'senza_numero': []}
    for nome, righe in capitoli.items():
        file = f'capitoli/{nome}.tex'
        testo = '\n'.join(righe)
        msk = maschera(testo)
        sostituzioni = []
        for m in PAT.finditer(msk):
            orig = testo[m.start():m.end()]
            cifre = list(re.finditer(r'\d+', orig))
            nums = [int(c.group()) for c in cifre]
            riga = testo.count('\n', 0, m.start()) + 1
            rec = {'file': file, 'riga': riga, 'originale': orig}
            if m.group('A'):
                u, caps = nums[0], nums[1:]
                bersagli = [da_u_n.get((u, n)) for n in caps]
                if None in bersagli:
                    elenco['lasciati'].append(dict(rec, motivo='capitolo inesistente'))
                    continue
                nuovi = [r'\ref{cu:%s}' % bersagli[0]] + [r'\ref{c:%s}' % b for b in bersagli]
                tipo = 'Unità M, cap. N'
            elif m.group('C'):
                u = nums[0]
                if not 1 <= u <= len(dividi_v1.UNITA):
                    elenco['lasciati'].append(dict(rec, motivo='unità inesistente'))
                    continue
                bersagli = ['u:' + dividi_v1.UNITA[u - 1]]
                nuovi = [r'\ref{u:%s}' % dividi_v1.UNITA[u - 1]]
                tipo = 'Unità M'
            else:
                u = unita_di[nome]
                bersagli = [da_u_n.get((u, n)) for n in nums]
                if None in bersagli:
                    elenco['lasciati'].append(dict(rec, motivo='capitolo inesistente'))
                    continue
                if argomento_mobile(testo, m.start()):
                    elenco['lasciati'].append(dict(rec, motivo='dentro un titolo (argomento mobile)'))
                    continue
                nuovi = [r'\ref{c:%s}\stessaunita{%s}' % (b, b) for b in bersagli]
                tipo = 'cap. N (stessa unità)'
            nuovo = orig
            for c, t in sorted(zip(cifre, nuovi), key=lambda x: -x[0].start()):
                nuovo = nuovo[:c.start()] + t + nuovo[c.end():]
            ricontrollare = len(nums) > (2 if m.group('A') else 1)
            sostituzioni.append((m.start(), m.end(), nuovo))
            elenco['convertiti'].append(dict(rec, nuovo=nuovo, tipo=tipo, bersagli=bersagli,
                                             ricontrollare=ricontrollare))
        for a, b, t in sorted(sostituzioni, reverse=True):
            testo = testo[:a] + t + testo[b:]
        nuove = testo.split('\n')
        assert len(nuove) == len(righe), nome   # i rimandi non cambiano il numero di righe
        righe[:] = nuove
        # non convertiti: pag. N (fuori dai commenti), rimandi nei lstlisting, rimandi senza numero
        msk = maschera(testo)
        for m in re.finditer(r'pag\.' + S + r'\d+', msk):
            elenco['pagine'].append({'file': file, 'riga': testo.count('\n', 0, m.start()) + 1,
                                     'originale': testo[m.start():m.end()]})
        for m in re.finditer(r'\\begin\{lstlisting\}.*?\\end\{lstlisting\}', testo, re.S):
            for r in re.finditer(r'(Unità|cap\.)[ ~]*\d+', m.group()):
                pos = m.start() + r.start()
                riga_txt = testo[testo.rfind('\n', 0, pos) + 1:testo.find('\n', pos)]
                elenco['lstlisting'].append({'file': file, 'riga': testo.count('\n', 0, pos) + 1,
                                             'originale': r.group(), 'contesto': riga_txt.strip()})
        for frase, genere in SENZA_NUMERO:
            for m in re.finditer(re.escape(frase), msk):
                pos = m.start()
                riga_txt = testo[testo.rfind('\n', 0, pos) + 1:testo.find('\n', pos)]
                elenco['senza_numero'].append({'file': file, 'riga': testo.count('\n', 0, pos) + 1,
                                               'frase': frase, 'genere': genere,
                                               'contesto': riga_txt.strip()})
    print(f"rimandi convertiti: {len(elenco['convertiti'])}; lasciati: {len(elenco['lasciati'])}; "
          f"pag.: {len(elenco['pagine'])}; in lstlisting: {len(elenco['lstlisting'])}; "
          f"senza numero: {len(elenco['senza_numero'])}")
    return elenco
