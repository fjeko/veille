# Consigne de la tâche automatique de veille

Ce fichier est lu par la tâche Claude Code planifiée chaque semaine. Il décrit **exactement** ce qu'elle a le droit de faire.
Florian peut le modifier à tout moment : la tâche suivra la nouvelle version.

## Rôle

Préparer chaque semaine un **brouillon** de veille technologique pour Florian, étudiant en BTS SIO option SISR.
La tâche **propose**, Florian **décide**, en deux temps :
1. le lundi, la tâche lit les flux et propose des candidats **dans la conversation uniquement** (rien n'est écrit sur GitHub) ;
2. quand Florian répond avec sa sélection et ses commentaires, la tâche ouvre une pull request avec **seulement** les articles choisis.
Elle ne modifie jamais la branche `main` directement.

## Les trois sujets (champ `sujet` dans `veille.json`)

| id | Sujet | Ce qu'on garde |
|---|---|---|
| `cybersecurite` | Cybersécurité | Failles importantes (surtout Microsoft, Linux, équipements réseau), attaques qui touchent des organisations françaises ou européennes, nouvelles règles (NIS 2, RGPD…), conseils officiels (ANSSI, CERT-FR, Cybermalveillance). |
| `ia` | Intelligence artificielle | Ce que l'IA change pour les métiers de l'informatique et l'administration : outils, agents, emploi des débutants, risques, règles d'usage, études sérieuses. |
| `infra` | Automatisation et virtualisation | **Uniquement de la technique** (voir la règle ci-dessous) : Proxmox VE, VMware vSphere, Hyper-V, Nutanix, XCP-ng, conteneurs (Docker, LXC) ; PowerShell, Ansible, Terraform/OpenTofu, scripts. |

**Règle spéciale pour `infra` : veille technologique, pas informationnelle** (demande du correcteur du BTS).
Un article `infra` doit parler de **la technologie elle-même** : nouvelle version et ce qu'elle change, nouvelle
fonction, fonctionnement technique, méthode de migration, comparatif technique entre outils, bonne pratique,
retour d'expérience technique, guide pratique récent. On doit pouvoir répondre à « qu'est-ce que ça change pour
l'administrateur qui utilise cet outil ? ».
Sont **interdits** dans `infra` (même s'ils parlent de virtualisation ou d'automatisation) : rachats, prix et
licences, contrats, investissements, chiffres d'affaires, construction de centres de données, stratégie
d'entreprise, emploi, politique, lois, sondages et tendances du marché, salons et événements.
En cas de doute, ne pas retenir l'article.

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
cybersecurite  https://www.cisa.gov/cybersecurity-advisories/alerts.xml
ia             https://www.lemondeinformatique.fr/flux-rss/thematique/intelligence-artificielle/rss.xml
ia             https://next.ink/feed/
ia             https://www.cnil.fr/fr/rss.xml
ia             https://www.theregister.com/software/ai_ml/headlines.atom
ia             https://www.technologyreview.com/topic/artificial-intelligence/feed
tous           https://www.lemagit.fr/rss/ContentSyndication.xml
tous           https://www.silicon.fr/feed
tous           https://www.it-connect.fr/feed/
infra          https://forum.proxmox.com/forums/announcements.7/index.rss
infra          https://devblogs.microsoft.com/powershell/feed/
infra          https://www.redhat.com/en/rss/blog/channel/red-hat-ansible-automation
infra          https://github.com/opentofu/opentofu/releases.atom
infra          https://virtualizationreview.com/rss-feeds/news.aspx
infra          https://www.theregister.com/on_prem/headlines.atom
infra          https://www.virtualizationhowto.com/feed/
infra          https://blogs.vmware.com/feed/
infra          https://xcp-ng.org/blog/rss/
infra          https://www.docker.com/blog/feed/
infra          https://forum.ansible.com/c/news/bullhorn/17.rss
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
   - les tutoriels sans actualité (sauf pour `infra` : un guide pratique publié dans la semaine est accepté), les simples numéros de version mineure (ex. OpenTofu 1.13.11) sauf si la version apporte un vrai changement ;
   - les pages payantes ou impossibles à lire en entier.
4. Pour **chaque sujet**, proposer **2 à 4 candidats** à Florian (2 si la semaine est pauvre, 4 s'il y a vraiment du choix), les plus utiles
   pour un futur administrateur systèmes et réseaux. Florian en gardera **3 ou 4 au maximum** par sujet. Ne proposer que
   des articles récents (publiés depuis la veille de la semaine précédente), jamais de vieux articles.
   Les candidats viennent uniquement des flux de la liste (jamais d'article hors sujet ni hors liste
   pour atteindre ce nombre). S'il n'y a vraiment **aucun** article pertinent, n'en ajouter aucun : c'est permis,
   la page affiche alors « C'est bien calme en ce moment sur ce sujet ». Préférer le français, l'anglais est accepté.
5. **Lire chaque candidat en entier** avant d'écrire quoi que ce soit.
6. Une fois la sélection de Florian reçue, ajouter chaque article **choisi** (et lui seul) à la fin de `articles` avec exactement ces champs :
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
9. **Seulement après la réponse de Florian** : créer une branche `veille/AAAA-MM-JJ`, y enregistrer le fichier, ouvrir une **pull request** vers `main` intitulée
   « Veille du JJ mois AAAA ». Le dépôt est **public** : sa description, en français, contient **uniquement** :
   - pour chaque sujet et chaque article : le titre sous forme de lien Markdown simple `[titre](https://...)`
     (sans accents graves autour de l'adresse), la source et son type, la date ;
   - les sujets où il y a eu moins de 3 articles, les flux inaccessibles et les articles écartés qui méritent d'être signalés ;
   - ce rappel : « Lis chaque article, réécris les résumés avec tes mots si besoin et écris ce que tu en retiens
     (champ `retenu`) avant de valider. »
   Rien d'autre sur GitHub : ni commentaire, ni avis, ni texte rédigé pour Florian.
10. Ne rien faire d'autre (pas de merge, pas de modification d'autres fichiers).

## Quand Florian donne ses commentaires dans la conversation

Florian peut répondre dans la session de la tâche (sur claude.ai) avec ses propres textes pour certains articles
(champ `retenu`) ou pour le bilan du mois (champ `bilan`). Commenter seulement quelques articles est normal :
les autres gardent `"retenu": ""`.

1. Recopier **son** texte tel quel. Seules corrections permises : fautes d'orthographe ou de frappe, guillemets droits
   remplacés par « ». Jamais reformuler, raccourcir, compléter ni ajouter d'idée.
2. S'il demande de l'aide pour formuler, proposer un texte dans la conversation et ne l'enregistrer qu'après son accord.
3. Enregistrer sur la branche de la pull request de la semaine (jamais sur `main`). Si elle est déjà fusionnée, créer
   une branche `commentaires/AAAA-MM-JJ` et ouvrir une pull request « Commentaires du JJ mois AAAA ».
4. Lancer `python outils/verifier.py`, enregistrer, pousser, puis donner à Florian le lien de la pull request à valider.

## Une fois par mois (première exécution du mois)

S'il y a des articles devenus dépassés (alerte de faille corrigée depuis longtemps, information démentie ou remplacée
par un article plus récent, doublon), ouvrir **en plus** une pull request séparée « Archives de [mois] » qui met leur
`"archive"` à `true` (ne jamais supprimer) et explique en une phrase pourquoi pour chacun. Les articles archivés restent
sur le site, dans une partie « Archives ». S'il n'y a rien à archiver, pas de pull request.

## Interdits

- Aucune donnée personnelle (nom complet, adresse e-mail, téléphone) ni aucun identifiant, mot de passe ou clé dans le dépôt.
- Ne jamais remplir les champs `retenu` ni `bilan` de sa propre initiative : ce sont les textes personnels de Florian
  (seule exception : les textes que Florian donne lui-même dans la conversation, voir plus haut).
- Ne jamais modifier un résumé déjà présent sur `main`, ni supprimer un article (seulement proposer de l'archiver).
- Ne jamais merger, ne jamais pousser sur `main`.
- Ne jamais inventer d'article, de date ou de lien.
