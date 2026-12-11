#!/usr/bin/env python3
"""Elenchi di controllo dei capitoli: riquadri e Per Esame, parole per file.

Uso: python3 strumenti/elenchi_v1.py <cartella con main.tex e capitoli/> <cartella controllo/>

Scrive:
  riquadri_v1.md  una riga per ogni riquadro soluzione, definizione e \\peresame
                  (file, unità, capitolo, titolo, prima riga), nell'ordine del documento;
  parole_v1.csv   parole di ogni file di capitolo.

Parole: si tolgono commenti, formule ($..$, \\[..\\], equation, align, ...), figure TikZ,
codice (lstlisting), nomi dei comandi e argomenti non testuali (\\label, \\ref, \\setlength,
\\lezione, ...); restano il testo, i titoli, i titoli dei riquadri e il testo di \\emph,
\\textbf, \\texttt. Una parola è una sequenza di lettere (con gli apostrofi interni:
«dell'unità» conta una parola). Serve per confrontare le versioni, non come conteggio assoluto.
"""
import csv, os, re, sys

LETTERE = 'A-Za-zÀ-ÖØ-öø-ÿ'


def struttura(cartella):
    """Ordine di unità e capitoli da main.tex: lista di dict (file, unità, cap, titolo, testo)."""
    main = open(os.path.join(cartella, 'main.tex'), encoding='utf-8').read()
    out, u, n = [], 0, 0
    for riga in main.split('\n'):
        if riga.startswith(r'\part{'):
            u, n = u + 1, 0
        m = re.match(r'\\input\{(capitoli/[^}]+)\}', riga)
        if m:
            n += 1
            testo = open(os.path.join(cartella, m.group(1)), encoding='utf-8').read()
            tit = re.search(r'^\\section\{(.*)\}$', testo, re.M).group(1)
            t = re.match(r'(.*?)\\texorpdfstring\{.*?\}\{(.*?)\}(.*)$', tit)
            if t:
                tit = t.group(1) + t.group(2) + t.group(3)
            out.append({'file': m.group(1), 'unita': u, 'cap': n, 'titolo': tit, 'testo': testo})
    return out


def senza_commenti(t):
    return re.sub(r'(?<!\\)%[^\n]*', '', t)


def parentesi(t, i, a='[', c=']'):
    """Se t[i] apre una parentesi, restituisce (contenuto, indice dopo la chiusura)."""
    if i >= len(t) or t[i] != a:
        return None, i
    prof, k = 0, i
    while k < len(t):
        if t[k] == a:
            prof += 1
        elif t[k] == c:
            prof -= 1
            if prof == 0:
                return t[i + 1:k], k + 1
        k += 1
    return None, i


def cella(t):
    t = t.strip()
    if len(t) > 110:
        t = t[:107] + '...'
    return '`' + t.replace('|', '\\|').replace('`', "'") + '`' if t else ''


def riquadri(capitoli):
    righe = {'soluzione': [], 'definizione': [], 'peresame': []}
    for c in capitoli:
        t = senza_commenti(c['testo'])
        for m in re.finditer(r'\\begin\{(soluzione|definizione)\}|\\peresame\{\}', t):
            if m.group(1):
                titolo, k = parentesi(t, m.end())
                resto = [r.strip() for r in t[k:].split('\n')]
                piene = [r for r in resto[1:] if r]
                prima = resto[0] or (piene.pop(0) if piene else '')
                # se la prima riga apre solo un ambiente (equation, itemize, ...), aggiungo la seguente
                if re.fullmatch(r'\\begin\{[^}]*\}(\[[^\]]*\])?', prima) and piene:
                    prima += ' ⏎ ' + piene[0]
                righe[m.group(1)].append((c, titolo or '', prima))
            else:
                prima = t[m.end():].split('\n')[0]
                righe['peresame'].append((c, '', prima))
    return righe


def parole(testo):
    t = senza_commenti(testo)
    for env in ['lstlisting', 'tikzpicture', 'equation', 'align', 'gather', 'multline', 'alignat',
                'eqnarray', 'displaymath', 'math']:
        t = re.sub(r'\\begin\{%s\*?\}.*?\\end\{%s\*?\}' % (env, env), ' ', t, flags=re.S)
    t = re.sub(r'\\\[.*?\\\]', ' ', t, flags=re.S)
    t = re.sub(r'\\\(.*?\\\)', ' ', t, flags=re.S)
    t = re.sub(r'(?<!\\)\$.*?(?<!\\)\$', ' ', t, flags=re.S)
    t = re.sub(r'\\texorpdfstring\{(.*?)\}\{.*?\}', r'\1', t)
    # comandi i cui argomenti non sono testo
    t = re.sub(r'\\(label|ref|eqref|etichetta|stessaunita|lezione|setlength|addtolength|vspace\*?|'
               r'hspace\*?|enlargethispage|input|includegraphics|newpage|noindent|inizio|compatto|'
               r'renewcommand|setcounter|raggedright|centering)(\[[^\]]*\])?(\{[^{}]*\})*', ' ', t)
    # \begin{ambiente}[opzioni]{argomenti}: restano solo i titoli dei riquadri
    def begin(m):
        env = m.group(1)
        return ' ' + (m.group(2) or '')[1:-1] + ' ' if env in ('soluzione', 'definizione') else ' '
    t = re.sub(r'\\begin\{([^}]*)\}(\[[^\]]*\])?(\{[^{}]*\})*', begin, t)
    t = re.sub(r'\\end\{[^}]*\}', ' ', t)
    t = re.sub(r'\\[A-Za-z@]+\*?', ' ', t)        # nomi dei comandi
    return len(re.findall(r"[%s]+(?:['’][%s]+)*" % (LETTERE, LETTERE), t))


def main():
    cartella, controllo = sys.argv[1], sys.argv[2]
    os.makedirs(controllo, exist_ok=True)
    caps = struttura(cartella)
    r = riquadri(caps)
    md = ['# Riquadri e Per Esame — v1', '',
          f"{len(r['soluzione'])} riquadri soluzione, {len(r['definizione'])} riquadri definizione, "
          f"{len(r['peresame'])} \\peresame, nell'ordine del documento.",
          'Unità e capitoli con la numerazione di oggi; «prima riga» è la prima riga del contenuto.', '']
    for chiave, nome in [('soluzione', 'Soluzioni'), ('definizione', 'Definizioni'), ('peresame', 'Per Esame')]:
        md += [f'## {nome} ({len(r[chiave])})', '']
        if chiave == 'peresame':
            md += ['| # | file | unità | capitolo | testo |', '|---|---|---|---|---|']
        else:
            md += ['| # | file | unità | capitolo | titolo | prima riga |', '|---|---|---|---|---|---|']
        for k, (c, tit, prima) in enumerate(r[chiave], 1):
            cap = f"{c['cap']} {c['titolo']}"
            if chiave == 'peresame':
                md.append(f"| {k} | {c['file']} | {c['unita']} | {cap} | {cella(prima)} |")
            else:
                md.append(f"| {k} | {c['file']} | {c['unita']} | {cap} | {tit} | {cella(prima)} |")
        md.append('')
    open(os.path.join(controllo, 'riquadri_v1.md'), 'w', encoding='utf-8').write('\n'.join(md))
    with open(os.path.join(controllo, 'parole_v1.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['file', 'unita', 'capitolo', 'titolo', 'parole'])
        tot = 0
        for c in caps:
            n = parole(c['testo'])
            tot += n
            w.writerow([c['file'], c['unita'], c['cap'], c['titolo'], n])
        w.writerow(['TOTALE', '', '', '', tot])
    print(f"riquadri: {len(r['soluzione'])} soluzioni, {len(r['definizione'])} definizioni, "
          f"{len(r['peresame'])} peresame; parole: {tot} in {len(caps)} file")


if __name__ == '__main__':
    main()
