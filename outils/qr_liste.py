#!/usr/bin/env python3
"""Met à jour la liste des ressources de qr/index.html (page « QR codes à projeter »).
À lancer depuis la racine du dépôt après chaque ajout de ressource : python3 outils/qr_liste.py"""
import os, re, json, glob

IGNORE = {'revisions/3pm/'}          # redirections
ORDRE = ['Toutes les classes', '3PM', '3PM · Révisions', 'CAP', 'Bac Pro',
         "Jeux d'automatismes", 'Révisions sur téléphone', 'Quiz live']

def titre(f):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<title>([^<]*)', s)
    t = (m.group(1) if m else f).replace(' · Etienne Claverie', '').strip()
    return re.sub(r'^Je révise · ', '', t)

def groupe(p):
    if p == 'classe/': return 'Toutes les classes'
    if p.startswith('classe/3PM/revision/') and p != 'classe/3PM/revision/': return '3PM · Révisions'
    if p.startswith('classe/3PM/'): return '3PM'
    if p.startswith('classe/CAP/'): return 'CAP'
    if p.startswith('classe/bacpro/'): return 'Bac Pro'
    if p.startswith('maths/'): return "Jeux d'automatismes"
    if p.startswith('revisions/'): return 'Révisions sur téléphone'
    if p.startswith('quiz-live/'): return 'Quiz live'
    return 'Autres'

fichiers = (glob.glob('classe/**/*.html', recursive=True) + glob.glob('maths/**/index.html', recursive=True)
            + glob.glob('revisions/**/index.html', recursive=True) + ['quiz-live/eleve.html'])
res = []
for f in fichiers:
    p = f[:-len('index.html')] if f.endswith('index.html') else f
    if p in IGNORE or not os.path.isfile(f): continue
    res.append({'g': groupe(p), 't': titre(f), 'p': p})
cle = lambda r: (ORDRE.index(r['g']) if r['g'] in ORDRE else 99, not r['p'].endswith('/'), r['p'].count('/'), r['p'])
res.sort(key=cle)

page = 'qr/index.html'
s = open(page, encoding='utf-8').read()
bloc = '/*LISTE*/\nconst RESSOURCES=' + json.dumps(res, ensure_ascii=False, indent=0) + ';\n/*FIN*/'
s = re.sub(r'/\*LISTE\*/.*?/\*FIN\*/', lambda m: bloc, s, flags=re.S)
open(page, 'w', encoding='utf-8').write(s)
print(len(res), 'ressources dans', page)
