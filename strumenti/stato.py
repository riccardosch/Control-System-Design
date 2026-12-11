#!/usr/bin/env python3
"""Copia strumentata del documento: prima di ogni riga \\section{...} (in main.tex e nei file
\\input{capitoli/...}) scrive su <job>.stato i parametri di composizione in vigore.
Uso: python3 stato.py <cartella_sorgente> <cartella_copia>"""
import os, re, shutil, sys
src, dst = sys.argv[1], sys.argv[2]
shutil.rmtree(dst, ignore_errors=True); os.makedirs(dst)
MACRO = r'''\makeatletter
\newwrite\statofile\immediate\openout\statofile=\jobname.stato
\newcommand{\dumpstato}[1]{\begingroup\escapechar=`\\%
\immediate\write\statofile{=== #1}%
\immediate\write\statofile{font \f@encoding/\f@family/\f@series/\f@shape/\f@size/\f@baselineskip; currsize \meaning\@currsize}%
\immediate\write\statofile{baselineskip \the\baselineskip; lineskip \the\lineskip; lineskiplimit \the\lineskiplimit; stretch \baselinestretch}%
\immediate\write\statofile{display \the\abovedisplayskip; \the\belowdisplayskip; \the\abovedisplayshortskip; \the\belowdisplayshortskip; jot \the\jot}%
\immediate\write\statofile{par \the\parskip; \the\parindent; leftskip \the\leftskip; rightskip \the\rightskip; @rightskip \the\@rightskip; parfillskip \the\parfillskip; spaceskip \the\spaceskip; xspaceskip \the\xspaceskip; hangindent \the\hangindent; hangafter \the\hangafter; looseness \the\looseness}%
\immediate\write\statofile{liste \meaning\@listi; \meaning\@listii; topsep \the\topsep; partopsep \the\partopsep; itemsep \the\itemsep; parsep \the\parsep; labelsep \the\labelsep; labelwidth \the\labelwidth; leftmargin \the\leftmargin; rightmargin \the\rightmargin; listparindent \the\listparindent; itemindent \the\itemindent; leftmargini \the\leftmargini; leftmarginii \the\leftmarginii}%
\immediate\write\statofile{tabelle arraystretch \arraystretch; tabcolsep \the\tabcolsep; arraycolsep \the\arraycolsep; arrayrulewidth \the\arrayrulewidth; doublerulesep \the\doublerulesep; fboxsep \the\fboxsep; fboxrule \the\fboxrule}%
\immediate\write\statofile{skip \the\smallskipamount; \the\medskipamount; \the\bigskipamount; float \the\textfloatsep; \the\floatsep; \the\intextsep; \topfraction; \bottomfraction; \textfraction; \floatpagefraction; caption \the\abovecaptionskip; \the\belowcaptionskip; multicol \the\multicolsep; \the\columnsep}%
\immediate\write\statofile{penalita \the\clubpenalty; \the\widowpenalty; \the\displaywidowpenalty; \the\brokenpenalty; \the\interlinepenalty; \the\predisplaypenalty; \the\postdisplaypenalty; \the\interdisplaylinepenalty; \the\binoppenalty; \the\relpenalty; \the\hyphenpenalty; \the\exhyphenpenalty; \the\linepenalty; \the\adjdemerits; \the\doublehyphendemerits; \the\finalhyphendemerits; \the\floatingpenalty}%
\immediate\write\statofile{tolleranze \the\tolerance; \the\pretolerance; \the\emergencystretch; \the\hbadness; \the\vbadness; \the\hfuzz; \the\vfuzz; lingua \the\language; \the\uchyph; \the\lefthyphenmin; \the\righthyphenmin; sfcode \the\sfcode`\.; \the\sfcode`\,}%
\immediate\write\statofile{math \the\mathsurround; \the\thinmuskip; \the\medmuskip; \the\thickmuskip; \the\nulldelimiterspace; \the\delimitershortfall; \the\delimiterfactor; \the\scriptspace}%
\immediate\write\statofile{pagina \the\hsize; \the\vsize; \the\textwidth; \the\textheight; \the\linewidth; \the\columnwidth; \the\topskip; \the\maxdepth; \meaning\@textbottom; \meaning\@texttop}%
\immediate\write\statofile{colore \current@color; nobreak \if@nobreak T\else F\fi; noskipsec \if@noskipsec T\else F\fi; everypar \detokenize\expandafter{\the\everypar}; spaziorimasto \the\spaziorimasto; unitlength \the\unitlength}%
\endgroup}
\makeatother
'''
k = 0
def strumenta(testo):
    global k
    out = []
    for riga in testo.split('\n'):
        if re.match(r'\\section\{', riga):
            k += 1
            out.append(r'\dumpstato{%d %s}' % (k, re.sub(r'[^A-Za-z0-9 ]', '', riga[9:50])))
        out.append(riga)
    return '\n'.join(out)
main = open(os.path.join(src, 'main.tex'), encoding='utf-8').read()
main = main.replace('\\begin{document}', MACRO + '\\begin{document}', 1)
# i file di capitolo vanno strumentati nell'ordine in cui main.tex li carica
parti = re.split(r'(?m)^(\\input\{capitoli/[^}]+\}%?)$', main)
for i, p in enumerate(parti):
    m = re.fullmatch(r'\\input\{(capitoli/[^}]+)\}%?', p)
    if m:
        nome = m.group(1)
        os.makedirs(os.path.join(dst, 'capitoli'), exist_ok=True)
        t = open(os.path.join(src, nome), encoding='utf-8').read()
        open(os.path.join(dst, nome), 'w', encoding='utf-8').write(strumenta(t))
    else:
        parti[i] = strumenta(p)
open(os.path.join(dst, 'main.tex'), 'w', encoding='utf-8').write(''.join(parti))
print('sezioni strumentate:', k)
