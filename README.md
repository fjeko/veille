# Veille technologique — BTS SIO option SISR

Ma veille sur trois sujets :

- **Cybersécurité**
- **Intelligence artificielle** et son impact sur les métiers des systèmes et réseaux
- **Automatisation et virtualisation** des infrastructures

Elle est affichée sur mon portfolio : https://florianjeko.com/veille/

## Fonctionnement

- `veille.json` contient les articles retenus : sujet, titre, source et type de source, date de publication, lien, résumé et ce que j'en retiens.
- Chaque semaine, une tâche automatique lit une liste fermée de flux RSS (voir `CONSIGNE.md`), écarte les doublons et les
  articles hors sujet, et propose une sélection sous forme de **pull request**.
- Je lis chaque article, je réécris les résumés si besoin, j'écris ce que j'en retiens, puis je valide (merge).
  Rien n'est publié sans ma relecture.
- Une fois par mois, la tâche propose d'archiver les articles dépassés (jamais de suppression) et me prépare un condensé
  pour écrire mon bilan de chaque sujet.
- `outils/verifier.py` vérifie automatiquement le fichier avant chaque validation.
