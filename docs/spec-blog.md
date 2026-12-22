# Consigne de rédaction du blog (« le journal »)

Contrat pour tout agent qui écrit un article. Le calendrier fait foi pour le sujet, les
mots-clés, la date et les slugs : `seo/calendrier-editorial.md`. La recherche de mots-clés et
les SERP observées : `seo/recherche-2026-12-22.md`.

## Ce que le site est

Around the World (aroundtheworld.morain.fr) donne pour chaque pays le film, le livre et la
série nationaux **les plus vus ou lus dans le pays**, choisis à l'audience nationale (box-office,
entrées, ventes, audiences mesurées) quand la donnée existe, avec un niveau de fiabilité :

- film : A box-office national sourcé, B le plus noté sur TMDB (50 votes minimum), C choix
  éditorial, D dernier recours ;
- livre : A ventes, sondage ou classique scolaire avec source, B au moins 10 articles Wikipédia,
  C moins, D choix manuel ;
- série : A audience mesurée ou source explicite, B au moins 50 votes TMDB (ou source moins
  solide), C moins, D choix manuel.

Le site a aussi : une carte, un tirage au sort d'un pays (« le pays du jour », bouton « Tirer un
pays »), le suivi « vu » et « ma liste » sans compte (dans le navigateur), le catalogue filtrable,
la page Méthode, l'endroit où voir le film en France (JustWatch via TMDB). Usage typique : une
soirée par pays, film, livre ou série du même pays. N'invente aucune fonction.

## Les données du site (source de vérité pour les œuvres)

`web/src/data/films.json`, une entrée par pays (`iso2`). Champs utiles :
- film : `title` (original), `title_fr`, `title_en`, `year`, `level`, `metric`, `value`
  (chiffre), `source` (URL), `runner_up` (juste derrière), `note_fr` (arbitrage, limites) ;
- `book` : `orig`, `fr`, `en`, `author`, `year`, `level`, `metric`, `value`, `source_url`,
  `research_note` ;
- `series` : `orig`, `fr`, `en`, `year`, `level`, `metric`, `value`, `source_url`,
  `research_note`.

Lis l'entrée de chaque pays cité **avant** d'écrire. Le niveau et le chiffre d'une œuvre du site
se citent tels quels ; si la note dit qu'une source est fragile, l'article le dit aussi (c'est
la marque du site : la fiabilité est affichée, pas cachée). Ne contredis jamais le site sans le
dire : si ta recherche montre qu'un chiffre a changé (record battu, film encore en salles),
écris-le dans l'article avec la source et signale-le dans ton compte rendu final.

## Recherche

- Faits extérieurs (autres films, records, dates, audiences) : source primaire ou Wikipédia,
  par `webfetch`. Recherche web : la recherche native renvoie souvent 402, utilise la recherche
  de treg en Code Mode (`execute`, `search({query:"web search", namespace:"treg"})` ou
  `tools.treg.catalog_search`), au plus 0,05 $ par article. Rien de mémoire sur un chiffre.
- SERP facultative : au plus une lecture par langue, `tools.openseo.get_serp_results` (France
  2250/fr, États-Unis 2840/en), pour voir le format gagnant et les questions « People also ask ».
- Pas de chiffre inventé. Un chiffre sans source n'entre pas.

## Règles de forme (SEO et citation par les IA)

- **Mot-clé principal** de la langue en tête du `title` (ou au plus près), dans le H1 (le
  `title` sert de H1 si pas de `h1`), dans la première phrase et dans un H2.
- `title` 50 à 60 caractères, sans la marque, angle concret (chiffre, année), jamais putaclic.
  `description` 140 à 158 caractères : mot-clé, une preuve, une raison de lire.
- **Les deux premières phrases répondent** à la question du lecteur, sèchement, avec le chiffre.
- Chaque `##` est une question ou une affirmation précise ; sa première phrase (15 à 30 mots)
  y répond. Sections de 120 à 200 mots, autonomes. Pas de `#` dans le corps (le H1 vient du
  gabarit). `###` permis.
- 1 200 à 1 800 mots par langue. Au moins un tableau (œuvre, année, chiffre, source, niveau).
- FAQ de 3 à 5 questions dans le frontmatter, formulées comme on les tape dans une IA,
  réponses autonomes de 40 à 80 mots.
- Au moins deux sources nommées et liées dans le corps (institut national du cinéma, mesure
  d'audience, éditeur, Wikipédia en dernier recours), avec leur date de consultation si le
  chiffre bouge.
- Le site arrive comme une réponse utile, pas comme une pub : deux ou trois liens vers les
  fiches pays, une phrase sur la méthode quand elle éclaire. Le gabarit ajoute seul, en fin
  d'article, la FAQ, les tuiles des pays listés dans `countries` et un encart.
- Dire ce que font bien les autres listes (Letterboxd, IMDb, SensCritique) quand on s'en
  distingue. Jamais de dénigrement.

## Maillage

- Liens internes, chemins absolus avec la barre finale :
  - FR : `/pays/<iso en minuscules>/`, `/catalogue/?tab=film|book|series`, `/methode/`, `/` ;
    articles : `/blog/<slug-fr>/`.
  - EN : `/en/country/<iso>/`, `/en/catalogue/?tab=…`, `/en/methode/`, `/en/` ;
    articles : `/en/blog/<slug-en>/`.
- Vers un autre article **seulement s'il est daté avant ou le même jour** dans le calendrier
  (sinon 404 jusqu'à sa sortie). 3 à 6 liens internes par article, ancres descriptives.
- Liens externes : sources seulement.

## Style

- Style d'Alexis : `~/Documents/08_IA/01_About-me/anti-ai-writing-style.md`, à lire en entier.
  **Aucun tiret cadratin ni demi-cadratin** (— –), ni en FR ni en EN. Pas d'accroche
  passe-partout, pas de « plongeons dans », « véritable », « incontournable », « pépite »,
  « au cœur de », « dans un monde où », « it's worth noting », « delve », « tapestry »,
  « hidden gem », « must-watch », pas de triplets d'adjectifs. Phrases courtes, avis tranché
  quand il y a lieu. Ton calme, précis, un peu sec, curieux. « Nous » pour le site, avec
  parcimonie.
- Guillemets français « » et espaces insécables avant ; ; ! ? : en FR. Apostrophe courbe ’
  autorisée, droite acceptée (rester cohérent dans un fichier).
- Le FR s'écrit d'abord depuis le mot-clé FR ; l'EN est **réécrit** depuis le mot-clé EN
  (exemples, plateformes et comparaisons pour un lecteur anglophone), pas traduit. Même
  structure, même `translationKey`, FAQ adaptée.
- Si la skill `humanizer` est disponible, passe la prose FR dedans (mode autonome, type
  « article de blog ») sans toucher au frontmatter, aux titres, aux chiffres ni aux liens, et
  applique les mêmes corrections à l'EN.
- Titres d'œuvres : titre français ou anglais usuel, puis l'original entre parenthèses à la
  première mention (*L'Amiral* (명량, 2014)). Italique pour les titres d'œuvres.

## Fichiers

`web/src/content/blog/fr/<slug-fr>.md` et `web/src/content/blog/en/<slug-en>.md`, slugs du
calendrier. Frontmatter (chaînes entre guillemets doubles ; le schéma
`web/src/content.config.ts` fait foi) :

```yaml
---
title: "<mot-clé> : <angle>"
description: "<140-158 caractères>"
date: 2027-01-12
lang: fr
translationKey: "<clé du calendrier>"
keyword: "<mot-clé principal de la langue>"
countries: ["TR"]
faq:
  - q: "<question>"
    a: "<réponse autonome>"
---
```

`countries` : les ISO2 des pays du site dont l'article parle vraiment (1 à 8), dans l'ordre
d'importance ; le premier fournit l'image de partage.

Pas d'image dans le corps. Ne touche à aucun autre fichier du dépôt, ne lance pas de build, ne
committe pas.

## Contrôle avant de rendre

- `grep -n "—\|–" <fichiers>` vide.
- title et description dans leurs longueurs (compte-les).
- Mot-clé en title, première phrase, un H2.
- Chiffres des œuvres du site identiques à `films.json`, ou écart expliqué et sourcé.
- Liens internes : chemins valides et articles antérieurs seulement.
- Compte rendu final : fichiers écrits, nombre de mots par langue, sources principales,
  écarts trouvés avec les données du site (à corriger dans les données).
