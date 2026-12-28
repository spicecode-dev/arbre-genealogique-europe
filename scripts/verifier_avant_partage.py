#!/usr/bin/env python3
"""Cherche des données personnelles dans un dossier avant de le rendre public.

python3 scripts/verifier_avant_partage.py . --noms Dupont,Lambert
"""
import argparse, hashlib, json, re, sys
from pathlib import Path

INTERDITS = {'.ged', '.docx', '.pdf', '.jpg', '.jpeg', '.png', '.xlsx', '.heic', '.webp'}
# L'image d'exemple du projet, telle quelle : famille inventée.
CONNUS = {'d43072210ae5791fbfacd5a0344ea22ac6030e3dfbf33aa8b01295f2687a4d59'}
COURRIEL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+')
TELEPHONE = re.compile(r'(?<![\d/_.-])(?:\+\d{2}|0)[ ./]?\d{1,3}(?:[ ./]\d{2,3}){2,4}(?!\d)')


def controle(dossier, noms):
    alertes = []
    motif = re.compile(r'\b(' + '|'.join(map(re.escape, noms)) + r')\b', re.I) if noms else None
    for f in sorted(Path(dossier).rglob('*')):
        if not f.is_file() or '.git' in f.parts or '__pycache__' in f.parts:
            continue
        if '.local.' in f.name:
            alertes.append(f'{f} : fichier privé (.local)')
        if f.suffix.lower() in INTERDITS:
            if hashlib.sha256(f.read_bytes()).hexdigest() in CONNUS:
                continue
            alertes.append(f"{f} : photo, document ou arbre, à retirer s'il vient de votre famille")
            continue
        try:
            texte = f.read_text(encoding='utf-8')
        except (UnicodeDecodeError, OSError):
            alertes.append(f'{f} : fichier non lisible, à regarder soi-même')
            continue
        if f.suffix == '.json':
            try:
                d = json.loads(texte)
            except ValueError:
                d = None
            if isinstance(d, dict) and d.get('personnes') and 'fictif' not in str(d.get('titre', '')).lower():
                alertes.append(f"{f} : semble contenir un vrai arbre")
        for n, ligne in enumerate(texte.splitlines(), 1):
            if COURRIEL.search(ligne):
                alertes.append(f'{f}:{n} : adresse de courriel')
            if TELEPHONE.search(ligne):
                alertes.append(f'{f}:{n} : numéro de téléphone possible')
            if motif and motif.search(ligne):
                alertes.append(f'{f}:{n} : nom « {motif.search(ligne).group(0)} »')
    return alertes


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('dossier')
    p.add_argument('--noms', default='', help='noms de votre famille, séparés par des virgules')
    a = p.parse_args()
    if not Path(a.dossier).is_dir():
        sys.exit(f'Dossier introuvable : {a.dossier}')
    r = controle(a.dossier, [n.strip() for n in a.noms.split(',') if n.strip()])
    print('\n'.join('- ' + x for x in r) if r else 'Rien trouvé. Relisez quand même les fichiers une fois vous-même.')
    sys.exit(1 if r else 0)
