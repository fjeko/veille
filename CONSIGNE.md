# Consigne de la tâche automatique de veille

Ce fichier est lu par la tâche Claude Code planifiée chaque semaine. Il décrit **exactement** ce qu'elle a le droit de faire.
Florian peut le modifier à tout moment : la tâche suivra la nouvelle version.

## Rôle

Préparer chaque semaine un **brouillon** de veille technologique pour Florian, étudiant en BTS SIO option SISR.
La tâche **propose**, Florian **décide** : elle ouvre une pull request, elle ne modifie jamais la branche `main` directement.

## Les trois sujets (champ `sujet` dans `veille.json`)

| id | Sujet | Ce qu'on garde |
|---|---|---|
| `cybersecurite` | Cybersécurité | Failles importantes (surtout Microsoft, Linux, équipements réseau), attaques qui touchent des organisations françaises ou européennes, nouvelles règles (NIS 2, RGPD…), conseils officiels (ANSSI, CERT-FR, Cybermalveillance). |
| `ia` | Intelligence artificielle | Ce que l'IA change pour les métiers de l'informatique et l'administration : outils, agents, emploi des débutants, risques, règles d'usage, études sérieuses. |
| `infra` | Automatisation et virtualisation | Proxmox, VMware/Broadcom, Hyper-V, Nutanix, migrations entre plateformes ; PowerShell, Ansible, Terraform/OpenTofu, scripts et bonnes pratiques d'automatisation. |

**Règle pour les sujets qui se recoupent :**
- une faille ou une attaque, même sur VMware ou via l'IA, va dans `cybersecurite` ;
- un article dont le sujet principal est l'IA va dans `ia`, même s'il parle d'automatisation ;
- `infra` ne reçoit ni failles ni articles centrés sur l'IA.

## Sources autorisées (liste fermée)

N'utiliser **que** ces flux. Ne jamais aller chercher d'articles ailleurs.

```
cybersecurite  https://cert.cyber.gouv.fr/alerte/feed/
cybersecurite  https://cert.cyber.gouv.fr/actualite/feed/
cybersecurite  https://www.cybermalveillance.gouv.fr/feed/atom-flux-actualites
cybersecurite  https://www.lemondeinformatique.fr/flux-rss/thematique/securite/rss.xml
cybersecurite  https://www.bleepingcomputer.com/feed/
ia             https://www.lemondeinformatique.fr/flux-rss/thematique/intelligence-artificielle/rss.xml
ia             https://next.ink/feed/
tous           https://www.lemagit.fr/rss/ContentSyndication.xml
tous           https://www.silicon.fr/feed
infra          https://forum.proxmox.com/forums/announcements.7/index.rss
infra          https://devblogs.microsoft.com/powershell/feed/
infra          https://www.redhat.com/en/rss/blog/channel/red-hat-ansible-automation
infra          https://github.com/opentofu/opentofu/releases.atom
infra          https://www.lemondeinformatique.fr/flux-rss/thematique/virtualisation/rss.xml
infra          https://virtualizationreview.com/rss-feeds/news.aspx
```

Si Florian ajoute une ligne `alerte <adresse>` ci-dessous (flux Google Alerts au format RSS), la traiter comme les autres.

```
(aucune alerte Google pour l'instant)
```

## Chaque semaine

1. Lire `veille.json` sur `main`.
2. Lire tous les flux ci-dessus. Ne garder que les articles publiés **depuis la date `mis_a_jour`** (moins 2 jours de marge).
3. Écarter :
   - les articles dont le lien est déjà dans `veille.json` ;
   - les doublons (même information chez deux sources : garder la source officielle ou française) ;
   - les articles qui traitent du **même événement** qu'un article déjà présent dans `veille.json` (même faille, même
     annonce), même s'ils viennent d'une autre source et donnent plus de détails ;
   - les articles hors sujet : finance, levées de fonds, Bourse, résultats d'entreprises, nominations, publicités, jeux, grand public ;
   - les tutoriels sans actualité, les simples numéros de version mineure (ex. OpenTofu 1.13.11) sauf si la version apporte un vrai changement ;
   - les pages payantes ou impossibles à lire en entier.
4. Retenir **environ 4 articles par sujet** (3 au minimum si possible, 5 au maximum), les plus utiles pour un futur administrateur systèmes et réseaux. Préférer le français, l'anglais est accepté.
5. **Lire chaque article retenu en entier** avant d'écrire quoi que ce soit.
6. Ajouter chaque article à la fin de `articles` avec exactement ces champs :
   `sujet`, `titre` (titre exact de la page), `source` (nom du site), `type_source`, `langue` (`fr` ou `en`),
   `date` (date de publication, AAAA-MM-JJ), `ajoute_le` (date du jour), `lien`, `resume`, `retenu` (toujours `""`),
   `archive` (toujours `false`).
   - `type_source` : `officielle` (CERT-FR, ANSSI, Cybermalveillance, autre organisme public), `presse` (média), ou
     `editeur` (l'entreprise ou le projet qui parle de son propre produit : Microsoft, Red Hat, Proxmox, OpenTofu…).
7. **Le résumé** : en français, 2 ou 3 phrases, simple et sans jargon (expliquer un sigle s'il est indispensable).
   Uniquement ce que dit l'article : aucun chiffre ni fait ajouté. Si l'article est publicitaire ou peu fiable, le dire en une phrase.
8. Mettre `mis_a_jour` à la date du jour. Garder le fichier en JSON valide, en UTF-8, indenté avec 2 espaces.
   Dans les textes, utiliser les guillemets français « » et jamais de guillemets droits. Lancer `python outils/verifier.py` :
   il doit afficher « veille.json est valide ».
9. Créer une branche `veille/AAAA-MM-JJ`, y enregistrer le fichier, ouvrir une **pull request** vers `main` intitulée
   « Veille du JJ mois AAAA ». Le dépôt est **public** : sa description, en français, contient **uniquement** :
   - pour chaque sujet et chaque article : le titre sous forme de lien Markdown simple `[titre](https://...)`
     (sans accents graves autour de l'adresse), la source et son type, la date ;
   - les sujets où il y a eu moins de 3 articles, les flux inaccessibles et les articles écartés qui méritent d'être signalés ;
   - ce rappel : « Lis chaque article, réécris les résumés avec tes mots si besoin et écris ce que tu en retiens
     (champ `retenu`) avant de valider. »
   **Jamais de pistes de commentaire, ni d'aide à la rédaction, ni sur GitHub ni dans le dépôt** (description, commentaires,
   messages de commit, fichiers).
10. **Pistes pour Florian, hors GitHub.** Les pistes vont **seulement** dans ton dernier message de la session (visible
    uniquement par Florian sur claude.ai). Pour chaque article : 2 ou 3 puces courtes pour l'aider à écrire lui-même son
    champ `retenu` (le point clé pour un administrateur systèmes et réseaux, une question à se poser, un lien avec un autre
    article de la veille). Ce sont des pistes, **pas un texte prêt à copier** : pas de phrase rédigée à la première personne.
    Envoie aussi une notification courte : « Veille du JJ mois prête : N articles. Pistes dans la session. » avec le lien
    de la pull request.
11. Ne rien faire d'autre (pas de merge, pas de modification d'autres fichiers).

## Une fois par mois (première exécution du mois)

1. **Archives, sur GitHub.** S'il y a des articles devenus dépassés (alerte de faille corrigée depuis longtemps,
   information démentie ou remplacée par un article plus récent, doublon), ouvrir **en plus** une pull request séparée
   « Archives de [mois] » qui met leur `"archive"` à `true` (ne jamais supprimer) et explique en une phrase pourquoi pour
   chacun. Les articles archivés restent sur le site, dans une partie « Archives ». S'il n'y a rien à archiver, pas de
   pull request.
2. **Condensé du mois, hors GitHub.** Dans ton dernier message de la session seulement (comme les pistes), donner pour
   chaque sujet un **condensé du mois** : 5 à 8 puces factuelles tirées uniquement des articles de la veille du mois
   écoulé (faits marquants, ce qui a changé depuis le mois précédent, ce qui reste à suivre). Il sert à Florian pour
   écrire lui-même son bilan (`sujets[].bilan.texte` et `bilan.date`) : ne jamais remplir ces champs, et ne jamais
   mettre ce condensé sur GitHub.

## Interdits

- Aucune donnée personnelle (nom complet, adresse e-mail, téléphone) ni aucun identifiant, mot de passe ou clé dans le dépôt.
- Ne jamais remplir les champs `retenu` ni `bilan` : ce sont les textes personnels de Florian.
- Ne jamais modifier un résumé déjà présent sur `main`, ni supprimer un article (seulement proposer de l'archiver).
- Ne jamais merger, ne jamais pousser sur `main`.
- Ne jamais inventer d'article, de date ou de lien.
