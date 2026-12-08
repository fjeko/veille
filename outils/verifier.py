"""Vérifie que veille.json est valide avant toute publication.

Lancé automatiquement par GitHub à chaque proposition (pull request) et à chaque modification.
S'il trouve une erreur, GitHub affiche une croix rouge et empêche de valider : le site ne peut
donc jamais afficher une veille cassée. Le message indique la ligne ou l'article en cause.
"""
import json
import re
import sys

FICHIER = "veille.json"
TYPES_SOURCE = {"officielle", "presse", "editeur"}
LANGUES = {"fr", "en"}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
erreurs = []


def erreur(msg):
    erreurs.append(msg)


try:
    with open(FICHIER, encoding="utf-8") as f:
        data = json.load(f)
except json.JSONDecodeError as e:
    print(f"::error::veille.json n'est pas lisible, ligne {e.lineno}, colonne {e.colno} : {e.msg}.")
    print("Cause la plus fréquente : un guillemet droit \" dans un texte (utiliser « ») ou une virgule oubliée / en trop.")
    sys.exit(1)

if not isinstance(data.get("mis_a_jour"), str) or not DATE.match(data["mis_a_jour"]):
    erreur("« mis_a_jour » doit être une date AAAA-MM-JJ.")

sujets = data.get("sujets")
if not isinstance(sujets, list) or not sujets:
    erreur("« sujets » doit être une liste non vide.")
    sujets = []
ids = set()
for s in sujets:
    nom = s.get("titre", s.get("id", "?"))
    for champ in ("id", "titre", "sous_titre", "pourquoi"):
        if not isinstance(s.get(champ), str) or not s[champ].strip():
            erreur(f"Sujet « {nom} » : le champ « {champ} » est vide ou manquant.")
    ids.add(s.get("id"))
    bilan = s.get("bilan", {})
    if not isinstance(bilan, dict) or not isinstance(bilan.get("texte", ""), str):
        erreur(f"Sujet « {nom} » : « bilan » doit contenir « texte » et « date ».")
    elif bilan.get("texte", "").strip() and not DATE.match(bilan.get("date", "")):
        erreur(f"Sujet « {nom} » : le bilan est rempli, sa « date » doit être AAAA-MM-JJ.")
    for src in s.get("sources", []):
        if src.get("type") not in TYPES_SOURCE:
            erreur(f"Sujet « {nom} », source « {src.get('nom')} » : type inconnu (officielle, presse ou editeur).")

articles = data.get("articles")
if not isinstance(articles, list):
    erreur("« articles » doit être une liste.")
    articles = []
liens = set()
for i, a in enumerate(articles, 1):
    nom = f"Article {i} (« {str(a.get('titre', '?'))[:60]} »)"
    for champ in ("sujet", "titre", "source", "lien", "resume"):
        if not isinstance(a.get(champ), str) or not a[champ].strip():
            erreur(f"{nom} : le champ « {champ} » est vide ou manquant.")
    if a.get("sujet") not in ids:
        erreur(f"{nom} : sujet « {a.get('sujet')} » inconnu.")
    if a.get("type_source") not in TYPES_SOURCE:
        erreur(f"{nom} : « type_source » doit être officielle, presse ou editeur.")
    if a.get("langue") not in LANGUES:
        erreur(f"{nom} : « langue » doit être fr ou en.")
    for champ in ("date", "ajoute_le"):
        if not isinstance(a.get(champ), str) or not DATE.match(a[champ]):
            erreur(f"{nom} : « {champ} » doit être une date AAAA-MM-JJ.")
    if not str(a.get("lien", "")).startswith("https://"):
        erreur(f"{nom} : le lien doit commencer par https://")
    if a.get("lien") in liens:
        erreur(f"{nom} : ce lien est déjà présent (doublon).")
    liens.add(a.get("lien"))
    if not isinstance(a.get("retenu", ""), str):
        erreur(f"{nom} : « retenu » doit être un texte (entre guillemets).")
    if not isinstance(a.get("archive", False), bool):
        erreur(f"{nom} : « archive » doit valoir true ou false (sans guillemets).")

if erreurs:
    for e in erreurs:
        print(f"::error::{e}")
    sys.exit(1)

a_ecrire = sum(1 for a in articles if not a.get("archive") and not a.get("retenu", "").strip())
print(f"veille.json est valide : {len(articles)} articles, {len(sujets)} sujets.")
if a_ecrire:
    print(f"::warning::{a_ecrire} article(s) sans « Ce que j'en retiens » : pense à les compléter.")
