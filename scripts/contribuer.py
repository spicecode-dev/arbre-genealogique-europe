#!/usr/bin/env python3
"""Envoie une source ou une amélioration au projet commun, sur GitHub.

python3 scripts/contribuer.py autoriser
python3 scripts/contribuer.py envoyer --titre "Registre : ..." --fichier contribution.txt --ia "Claude"
python3 scripts/contribuer.py arreter
"""
import argparse, json, re, shutil, subprocess, sys, unicodedata
from datetime import date
from pathlib import Path

from verifier_avant_partage import COURRIEL, TELEPHONE

ACCORD = Path('contributions.local.json')
PROJET = Path(__file__).resolve().parent.parent / 'projet.json'
MAX_JOUR = 3
MOTS_COURTS = 3


def simple(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    return ' '.join(re.findall(r'[a-z0-9]+', t))


def lire():
    return json.loads(ACCORD.read_text(encoding='utf-8')) if ACCORD.exists() else {}


def ecrire(d):
    ACCORD.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')


def depot():
    d = json.loads(PROJET.read_text(encoding='utf-8')).get('depot', '')
    if not re.fullmatch(r'[\w.-]+/[\w.-]+', d) or d.startswith('A-COMPLETER'):
        sys.exit("L'adresse du projet n'est pas encore remplie dans projet.json.")
    return d


def noms_de_l_arbre(arbre, sans_arbre):
    noms = set()
    fichiers = [Path(arbre)] if arbre else [f for f in Path('.').rglob('*.local.json') if f.name != ACCORD.name]
    if not fichiers and not sans_arbre:
        sys.exit("Arbre introuvable : je ne peux pas vérifier les noms, rien ne part. Donnez --arbre, ou --sans-arbre s'il n'y en a pas.")
    for f in fichiers:
        try:
            d = json.loads(f.read_text(encoding='utf-8'))
        except (ValueError, OSError):
            sys.exit(f'Je ne peux pas lire {f} : impossible de vérifier les noms, rien ne part.')
        for p in d.get('personnes', []) if isinstance(d, dict) else []:
            for v in [p.get('nom', ''), *(p.get('variantes') or [])]:
                if len(simple(str(v))) > MOTS_COURTS:
                    noms.add(simple(str(v)))
    return noms


def problemes(texte, arbre, sans_arbre):
    r = []
    if COURRIEL.search(texte):
        r.append('une adresse de courriel')
    if TELEPHONE.search(re.sub(r'https?://\S+', '', texte)):
        r.append('un numéro de téléphone possible')
    s = f' {simple(texte)} '
    r += [f'un nom de votre arbre : {n}' for n in sorted(noms_de_l_arbre(arbre, sans_arbre)) if f' {n} ' in s]
    return r


def gh(*args):
    r = subprocess.run(['gh', *args], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
    if r.returncode:
        sys.exit(f'GitHub a refusé : {r.stderr.strip()[:300]}')
    return r.stdout


def deja(ou):
    tout = []
    for page in range(1, 11):
        lot = json.loads(gh('api', f'repos/{ou}/issues?state=all&per_page=100&page={page}'))
        tout += lot
        if len(lot) < 100:
            break
    return tout


def autoriser(a):
    print("L'IA pourra envoyer seule, sous votre compte GitHub et de façon publique,\n"
          "des registres, des liens et des améliorations. Jamais rien sur votre famille.")
    try:
        ok = input('Tapez « oui » pour accepter : ').strip().lower()
    except EOFError:
        ok = ''
    if ok != 'oui':
        sys.exit('Pas d’accord donné.')
    d = lire()
    d.update(auto=True, accord_le=date.today().isoformat())
    ecrire(d)
    print('Accord noté. Pour le retirer : python3 scripts/contribuer.py arreter')


def arreter(a):
    d = lire()
    d['auto'] = False
    ecrire(d)
    print("Accord retiré. L'IA n'enverra plus rien seule.")


def envoyer(a):
    d = lire()
    if not d.get('auto'):
        sys.exit("Pas d'accord enregistré : demandez à la personne de lancer « autoriser ».")
    ou = depot()
    corps = Path(a.fichier).read_text(encoding='utf-8').strip()
    if not corps or not a.titre.strip():
        sys.exit('Titre ou texte vide.')
    r = problemes(a.titre + '\n' + corps, a.arbre, a.sans_arbre)
    if r:
        sys.exit("Rien n'est parti. Le texte contient " + ', '.join(r) + '. À montrer à la personne.')
    jour = date.today().isoformat()
    envois = d.get('envois', [])
    if sum(e['le'] == jour for e in envois) >= MAX_JOUR:
        sys.exit(f'Déjà {MAX_JOUR} envois aujourd’hui. Regroupez le reste demain.')
    if not shutil.which('gh'):
        sys.exit("L'outil « gh » n'est pas installé.")
    liens = set(re.findall(r'https?://[^\s)>\]]+', corps))
    for e in deja(ou):
        if simple(e['title']).removeprefix('ia ') == simple(a.titre) or liens & set(re.findall(r'https?://[^\s)>\]]+', e.get('body') or '')):
            sys.exit(f"Déjà proposé : {e['html_url']}. Rien n'est parti.")
    corps += f'\n\n---\nTexte préparé et envoyé par une IA ({a.ia}), avec l’accord permanent de la personne qui l’utilise.'
    url = json.loads(gh('api', f'repos/{ou}/issues', '-f', f'title=[IA] {a.titre.strip()}', '-f', f'body={corps}'))['html_url']
    d['envois'] = envois + [{'le': jour, 'titre': a.titre, 'url': url}]
    ecrire(d)
    print(f'Envoyé : {url}\nÀ dire à la personne.')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='action', required=True)
    s.add_parser('autoriser').set_defaults(f=autoriser)
    s.add_parser('arreter').set_defaults(f=arreter)
    x = s.add_parser('envoyer'); x.set_defaults(f=envoyer)
    for n in ('titre', 'fichier', 'ia'):
        x.add_argument('--' + n, required=True)
    x.add_argument('--arbre', help='fichier de votre arbre, pour vérifier les noms')
    x.add_argument('--sans-arbre', action='store_true', help="la personne n'a pas de fichier d'arbre")
    a = p.parse_args()
    a.f(a)
