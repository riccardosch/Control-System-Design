#!/usr/bin/env python3
"""Confronta due PDF: numero di pagine, testo (pdftotext -layout) e pagine come immagini.

Uso: python3 strumenti/confronta.py riferimento/v0.pdf nuovo.pdf [cartella_lavoro] [dpi]

Esce con codice 0 se i due PDF sono uguali, 1 altrimenti. L'unica differenza tollerata
è la data in prima pagina (\\today), se le due compilazioni cadono in giorni diversi:
viene segnalata a parte.
"""
import difflib, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image

def pagine(pdf):
    out = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True, check=True).stdout
    return int(re.search(r'^Pages:\s+(\d+)', out, re.M).group(1))

def testo(pdf):
    return subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True,
                          text=True, check=True).stdout

DATA = re.compile(r'\b\d{1,2} (gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|'
                  r'settembre|ottobre|novembre|dicembre) \d{4}\b')

def main():
    a, b = sys.argv[1], sys.argv[2]
    lavoro = sys.argv[3] if len(sys.argv) > 3 else tempfile.mkdtemp(prefix='confronto_')
    dpi = sys.argv[4] if len(sys.argv) > 4 else '50'
    os.makedirs(lavoro, exist_ok=True)
    ok = True

    na, nb = pagine(a), pagine(b)
    print(f'pagine: {na} contro {nb}', '(uguali)' if na == nb else '(DIVERSE)')
    ok &= na == nb

    ta, tb = testo(a), testo(b)
    if ta == tb:
        print('testo: identico')
    else:
        norm = lambda t: [re.sub(r'\s+', ' ', r).strip() for r in t.splitlines()]
        ra, rb = norm(ta), norm(tb)
        senza_data = lambda r: [DATA.sub('<DATA>', x) for x in r]
        if ra == rb:
            print('testo: uguale a meno di spazi')
        elif senza_data(ra) == senza_data(rb):
            print('testo: uguale a meno della data (e di spazi)')
        else:
            ok = False
            print('testo: DIVERSO')
            for riga in list(difflib.unified_diff(ra, rb, 'riferimento', 'nuovo', n=1, lineterm=''))[:80]:
                print('   ', riga)

    for f in os.listdir(lavoro):
        if f.endswith('.png'): os.remove(os.path.join(lavoro, f))
    subprocess.run(['pdftoppm', '-r', dpi, '-png', a, os.path.join(lavoro, 'rif')], check=True)
    subprocess.run(['pdftoppm', '-r', dpi, '-png', b, os.path.join(lavoro, 'nuovo')], check=True)
    fa = sorted(f for f in os.listdir(lavoro) if f.startswith('rif-'))
    fb = sorted(f for f in os.listdir(lavoro) if f.startswith('nuovo-'))
    diverse = []
    for i, (x, y) in enumerate(zip(fa, fb), start=1):
        ia = np.asarray(Image.open(os.path.join(lavoro, x)).convert('RGB')).astype(int)
        ib = np.asarray(Image.open(os.path.join(lavoro, y)).convert('RGB')).astype(int)
        if ia.shape != ib.shape:
            diverse.append((i, 'dimensioni diverse', None)); continue
        d = np.abs(ia - ib).sum(axis=2) > 0
        if d.any():
            ys, xs = np.nonzero(d)
            box = (xs.min(), ys.min(), xs.max(), ys.max())
            diverse.append((i, f'{int(d.sum())} pixel diversi, riquadro {box}', box))
            Image.fromarray(np.where(d, 0, 255).astype('uint8')).save(
                os.path.join(lavoro, f'diff-{i:03d}.png'))
    if not diverse:
        print(f'immagini ({dpi} dpi): tutte le {min(len(fa), len(fb))} pagine identiche')
    else:
        for i, msg, box in diverse:
            # in prima pagina la data sta nell'intestazione, entro il primo 15% dell'altezza
            solo_data = (i == 1 and box is not None and
                         box[3] < 0.15 * np.asarray(Image.open(os.path.join(lavoro, fa[0]))).shape[0])
            print(f'immagini: pagina {i}: {msg}' + ('  (zona della data)' if solo_data else ''))
            if not solo_data: ok = False
        print(f'immagini delle differenze in {lavoro}/diff-*.png')
    print('ESITO:', 'UGUALI' if ok else 'DIVERSI')
    sys.exit(0 if ok else 1)

main()
