# Recherche de mots-clés pour le blog Around the World, 22/12/2026

OpenSEO (seo.morain.fr), projet « Around the World » `14ea112e-ca20-4662-b52f-a94f875c7e00`
(domaine aroundtheworld.morain.fr, créé pour l'occasion, marché par défaut France), DataForSEO derrière.
Volumes mensuels Google, KD 0-100. FR = France (2250, fr), EN = États-Unis (2840, en). Le Royaume-Uni n'a pas été mesuré.

## Méthode et crédits

- Lecture de `PRODUCT.md`, `CLAUDE.md` et de `web/src/data/films.json` (199 pays, film, livre, série, niveau A à D).
- 5 graines FR passées dans `research_keywords` (150 résultats chacune). Les lignes renvoyées sont du bruit
  (« un film par pays » ramène « la femme de ménage film », etc.) : **inutilisées**. Le travail vient des listes
  composées à la main et passées dans `get_keyword_metrics`.
- `get_keyword_metrics` : 248 mots-clés FR, 251 EN (lot 1), 62 FR + 70 EN (lot 2, formulations « par pays »).
  Un des lots FR a été lancé trois fois (une erreur de script de ma part a perdu la réponse deux fois).
- `get_serp_results` : 8 SERP (4 FR, 4 EN), profondeur 10, avec les People Also Ask.
- **Crédits : non mesurés**, l'instance ne renvoie pas le solde (`creditsRemaining: null`, aucun `creditsCharged`).
  Estimation par les tarifs annoncés (graines ≈ 54 chacune, métriques et SERP quelques crédits par lot) :
  de l'ordre de 600 à 800, donc sous le plafond de 1 500. À confirmer dans l'onglet d'usage d'OpenSEO.
- Réserves : KD à 0 est très fréquent sur les requêtes à faible volume, à lire comme « pas de signal », pas comme
  « facile ». Un mot-clé absent du tableau est à zéro ou non renvoyé : noté « n.d. » ou « <10 ». Les volumes
  de pays-langues proches (« dutch movies » 18 100, « australian movies » 12 100, « brazilian movies » 33 100)
  mélangent sûrement des films américains ou des recherches sans rapport avec le cinéma du pays : prudence.

## Ce qu'il faut retenir

1. **Les têtes de requête génériques « un film / un livre par pays » n'ont presque pas de volume** : FR « un film par pays »
   n.d., « film du monde » 170 / KD 12, « cinéma du monde » 140 / 22 ; EN « movie from every country » 10,
   « book from every country » 30 / 7, « read around the world challenge » 390, « movies by country » 40.
   Mais la SERP existe et elle est faible (Reddit, Letterboxd, IMDb lists, SensCritique, un blog) : ce sont des
   pages de positionnement et de lien, pas de trafic.
2. **Le volume est dans les cinémas et séries nationaux nommés** : FR film coréen 5 400, série turque 6 600,
   telenovela 5 400, film japonais 3 600, film turc 3 600, film espagnol 2 900, série coréenne 2 900, nollywood 2 400.
   EN brazilian movies 33 100, bollywood movies 22 200, korean drama 60 500, highest grossing indian movie 18 100,
   korean movies 18 100, chinese dramas 18 100, indian movies 14 800, nollywood 9 900, vietnamese movies 9 900,
   african movies 8 100, japanese movies 8 100, turkish series 6 600.
3. **KD basse sur presque tout cet espace**, sauf les mots larges (best movies of all time 33, highest grossing
   films of all time 54, korean drama 42-47, mubi 48, criterion channel 68, letterboxd 91).
4. **Un seul vrai créneau « audience nationale »** : « box office mondial » 12 100 / 16 (FR), « highest grossing indian movie »
   18 100 / 9, « highest grossing korean film » 140 / 6. Le reste des « film le plus vu en [pays] » est à zéro en volume, mais
   le SERP « film le plus vu au japon » montre un contenu réel (Wikipédia, SensCritique, un blog, nippon.com) : à traiter en
   hub, pas en article isolé.
5. **L'outil du site a un marché propre** : random country generator 22 200 / 11, random country 9 900 / 11,
   country picker 880 / 9 (EN) ; jeu des pays du monde 6 600 / 0, pays aléatoire 880, pays au hasard 590 (FR). La SERP est
   probablement tenue par des jeux de géographie (non vérifiée) : angle « pays au hasard pour votre soirée ».
6. **Alternatives et suivi** : goodreads alternative 2 900 / 16, letterboxd for books 1 900 / 5, movie bucket list 33 100 / 35,
   movie tracker app 1 300 / 45, tv time alternative 720 / 4, letterboxd alternative 210 / 5 (FR 30).
7. **Les défis lecture FR sont tenus par les rallyes scolaires** (SERP « défi lecture tour du monde » : Monecole, Bout de Gomme,
   Booknode) ; le créneau adulte « read around the world » EN est tenu par ayearofreadingtheworld.com, bookriot, BBC.

## Tableaux par famille

Format : mot-clé, volume, KD, intention (Google/DataForSEO : toutes informationnelles sauf mention).

### A. « Un film / un livre / une série par pays » (tête de famille)

| FR | Vol | KD | EN | Vol | KD |
|---|---|---|---|---|---|
| un film par pays | n.d. | 4 | movie from every country | 10 | n.d. |
| film du monde | 170 | 12 | movies from around the world | 40 | 20 |
| cinéma du monde | 140 | 22 | world cinema | 590 | 25 |
| cinéma mondial | 30 | 1 | movies by country | 40 | 0 |
| livre de chaque pays / un livre par pays | n.d. | n.d. | book from every country | 30 | 7 |
| tour du monde en livres | n.d. | n.d. | read a book from every country | 40 | 7 |
| challenge lecture | 260 | 0 | read around the world challenge | 390 | 0 |
| défi lecture | 170 | 0 | read around the world | 260 | 4 |
| défi lecture tour du monde | n.d. | n.d. | around the world reading challenge | 390 | 0 |
| littérature du monde | 40 | 1 | books from around the world | 320 | 0 |
| littérature étrangère | 70 | 0 | reading the world | 320 | 12 |
| roman étranger | 110 | 0 | books by country | 110 | 1 |
| série du monde entier / séries du monde | n.d. | n.d. | armchair travel | 390 | 0 |
| | | | world literature | 1 900 | 8 |
| | | | best movie from each country | 20 | n.d. |
| | | | world cinema list | 10 | 50 |

### B. Box-office, records, « le plus vu / le plus lu »

| FR | Vol | KD | EN | Vol | KD |
|---|---|---|---|---|---|
| box office mondial | 12 100 | 16 | highest grossing films of all time | 110 000 | 54 |
| box office france | 60 500 | 18 (classement hebdo, hors sujet) | highest grossing films worldwide | 590 | 60 |
| film le plus rentable de l'histoire | 720 | 8 | highest grossing indian movie | 18 100 | 9 |
| record box office | 590 | 12 | highest grossing bollywood movies | 4 400 | 18 |
| film le plus vu au monde | 480 | 1 | highest grossing korean film | 140 | 6 |
| film français le plus vu | 170 | 3 | highest grossing movies in japan | 140 | 5 |
| film le plus vu en france | 170 | 0 | highest grossing film in china | 260 | 3 |
| box office italie | 110 | n.d. | highest grossing film in the philippines | 70 | 6 |
| box office japon | 70 | 15 | international box office | 260 | 54 |
| box office chine | 70 | n.d. | box office by country | 10 | 67 |
| box office allemagne / espagne / inde | 30 / 20 / 20 | n.d. | most popular movie by country (et variantes « in every country ») | <10 | n.d. |
| film le plus vu au japon, en corée, en inde, au brésil, au mexique, en turquie, au maroc… | n.d. (zéro renvoyé) | | highest grossing film in germany, italy, spain, brazil, turkey, russia, iran, mexico, nigeria… | n.d. (mexico 10 / 49) | |
| livre le plus vendu au monde | 1 600 | 0 | best selling books of all time | 12 100 | 30 |
| livre le plus vendu en france | 90 | 1 | best selling book in the world | 880 | 34 |
| roman le plus lu au monde | 30 | n.d. | most read book in the world | 320 | 36 |
| manga le plus vendu | 260 | 0 | best selling book in japan | 30 | 0 |
| série la plus regardée au monde | 210 | 0 | most watched tv series in the world | 210 | 69 |

### C. Cinémas nationaux (film)

| FR | Vol | KD | EN | Vol | KD |
|---|---|---|---|---|---|
| film coréen | 5 400 | 0 | korean movies | 18 100 | 4 |
| meilleur film coréen | 1 000 | 0 | best korean movies | 6 600 | 5 |
| film japonais | 3 600 | 0 | japanese movies | 8 100 | 2 |
| meilleur film japonais | 390 | 0 | best japanese movies | 2 400 | 0 |
| film turc | 3 600 | 0 | turkish movies | 6 600 | 2 |
| film espagnol | 2 900 | 0 | spanish movies | 8 100 | 0 |
| film chinois | 1 900 | 0 | best chinese movies | 1 000 | 3 |
| film italien | 1 900 | 0 | italian movies | 6 600 | 7 |
| film iranien | 1 600 | 0 | iranian movies | 2 400 | 2 |
| film bollywood | 1 300 | 0 | bollywood movies | 22 200 | 0 |
| film marocain | 1 300 | 0 | moroccan movies | 1 600 | 0 |
| film allemand | 1 300 | 0 | best german movies | 590 | 0 |
| film brésilien | 1 000 | 0 | brazilian movies | 33 100 | 0 |
| film russe | 880 | 0 | russian movies | 5 400 | 2 |
| film arabe | 720 | 0 | arabic movies | 1 900 | 0 |
| films africains | 720 | 0 | african movies | 8 100 | 4 |
| film africain | 720 | 0 | best african movies / films | 390 / 390 | 0 |
| film portugais | 720 | 0 | nigerian movies | 5 400 | 12 |
| film belge | 480 | 0 | filipino movies | 4 400 | 1 |
| film norvégien | 390 | 0 | vietnamese movies | 9 900 | 5 |
| film argentin | 320 | 0 | mexican movies | 8 100 | 4 |
| film australien / israélien / libanais | 260 each | 0 | cuban movies | 1 900 | 0 |
| film québécois, roumain, kazakh | 170 / 170 / 140 | 0-1 | egyptian movies | 6 600 | 1 |
| nollywood | 2 400 | 4 | nollywood | 9 900 | 20 |
| cinéma africain | 140 | 4 | nollywood movies | 3 600 | 20 |
| films nollywood | 90 | 0 | african cinema | 140 | 5 |
| cinéma indien | 140 | 0 | indian movies | 14 800 | 9 |
| meilleur film indien | 170 | 0 | best indian movies | 2 400 | 1 |
| meilleur film chinois | 170 | 0 | tamil movies / telugu movies | 12 100 / 14 800 | 4 / 31 |
| meilleur film turc | 70 | 0 | georgian / peruvian / serbian movies | 720 / 720 / 1 600 | 0-12 |
| film vostfr | 2 400 | 8 | foreign films / foreign language films | 1 600 / 1 900 | 4 / 2 |
| film étranger | 110 | 8 | best foreign films / movies | 1 900 / 1 900 | 11 / 0 |
| meilleur film étranger | 70 | 0 | subtitled movies | 2 400 | 11 |
| films étrangers à voir, film en version originale | n.d. / 20 | n.d. / 0 | foreign movies on netflix | 1 300 | 13 |

### D. Séries

| FR | Vol | KD | EN | Vol | KD |
|---|---|---|---|---|---|
| série turque | 6 600 | 0 | turkish series / turkish drama | 6 600 / 5 400 | 22 |
| série turque en français | 1 000 | 0 | turkish drama series | 6 600 | 20 |
| séries turques netflix | 260 | 0 | best turkish series / dramas | 1 600 / 1 600 | 3 / 7 |
| meilleures séries turques | 50 | 0 | turkish tv series | 1 300 | 15 |
| k-drama | 8 100 | 16 | korean drama / dramas | 60 500 | 42-47 |
| série coréenne | 2 900 | 0 | best korean dramas / k dramas | 14 800 | 16 |
| séries coréennes netflix | 12 100 | 0 | k drama list | 3 600 | 21 |
| meilleure série coréenne | 480 | 0 | learn korean with kdrama | 40 | 0 |
| telenovela | 5 400 | 0 | telenovela | 27 100 | 24 |
| meilleures telenovelas | 50 | 0 | mexican telenovelas | 9 900 | 8 |
| série mexicaine | 480 | 0 | brazilian telenovelas | 720 | 0 |
| drama chinois / c-drama | 1 600 / 1 900 | 0-2 | chinese dramas | 18 100 | 8 |
| drama japonais / j-drama | 720 / 590 | 0 | japanese dramas | 6 600 | 23 |
| thai drama | 590 | 0 | thai dramas | 2 400 | 0 |
| série italienne | 1 300 | 0 | pakistani dramas | 6 600 | 25 |
| série allemande | 1 000 | 0 | spanish tv shows | 4 400 | 1 |
| série espagnole | 720 | 0 | best spanish tv series | 1 000 | 0 |
| série britannique / chinoise | 720 / 720 | 0 | best spanish language tv shows | 1 000 | 0 |
| série danoise | 590 | 0 | israeli tv series | 880 | 0 |
| série irlandaise | 590 | 0 | best indian web series / tv shows | 720 / 320 | 0 |
| série scandinave | 480 | 0 | colombian series | 480 | 0 |
| série marocaine | 480 | 0 | danish tv series | 390 | 0 |
| série nordique | 390 | 0 | best foreign tv series / shows | 260 / 260 | 3 / 0 |
| série belge | 260 | 0 | foreign tv shows | 140 | 5 |
| série indienne, russe, canadienne | 210 each | 0 | foreign series on netflix | 480 | 7 |
| série sud-africaine | 140 | 0 | best international tv shows | 90 | 5 |
| série étrangère à voir, séries étrangères | n.d. / 10 | n.d. | best japanese tv shows | 170 | 11 |

### E. Livres et littératures

| FR | Vol | KD | EN | Vol | KD |
|---|---|---|---|---|---|
| romans japonais | 880 | 0 | japanese literature | 1 600 | 3 |
| littérature japonaise | 480 | 0 | best japanese novels | 480 | 0 |
| littérature russe | 480 | 0 | russian literature | 2 900 | 2 |
| meilleurs livres japonais | 170 | 0 | chinese novels | 1 000 | 0 |
| roman coréen | 170 | 0 | nordic noir books | 720 | 0 |
| polar scandinave | 170 | 0 | latin american literature | 590 | 5 |
| polar nordique / polars nordiques | 260 / 90 | 0 | arabic literature | 480 | 14 |
| littérature chinoise | 140 | 0 | african literature | 390 | 5 |
| littérature coréenne | 140 | 0 | korean literature | 390 | 14 |
| auteur africain | 140 | 0 | indian novels | 260 | 0 |
| littérature arabe | 110 | 0 | turkish novels | 170 | 1 |
| littérature africaine | 210 | 0 | iranian novels | 170 | 2 |
| roman iranien | 70 | 0 | best african novels | 70 | 0 |
| littérature latino-américaine | 30 | 52 | best latin american novels | 90 | 0 |
| classiques de la littérature africaine | n.d. | n.d. | african classics books | 10 | 49 |
| littérature indienne / scandinave | 50 / 50 | 0 | translated fiction / best translated books | 90 / 140 | 0 |

### F. Outil, suivi, soirée

| FR | Vol | KD | EN | Vol | KD |
|---|---|---|---|---|---|
| jeu des pays du monde | 6 600 | 0 | random country generator | 22 200 | 11 |
| pays aléatoire | 880 | 0 | random country | 9 900 | 11 |
| pays au hasard | 590 | 0 | country picker | 880 | 9 |
| roulette pays | 140 | 0 | country roulette | 70 | 0 |
| tirage au sort pays | 90 | 0 | world map interactive | 14 800 | 18 |
| carte du monde interactive | 1 000 | 7 | movie map of the world | 50 | 16 |
| films à voir absolument | 1 600 | 6 | movie bucket list | 33 100 | 35 |
| liste de films à voir avant de mourir | n.d. | n.d. | movies to watch before you die / 1001 movies | 880 / 2 400 | 0 |
| letterboxd (marque) | 110 000 | 91 | letterboxd for books | 1 900 | 5 |
| letterboxd alternative | 30 | n.d. | letterboxd alternative / goodreads alternative | 210 / 2 900 | 5 / 16 |
| application suivi films / liste de films vus | n.d. | n.d. | movie tracker app / movie watchlist | 1 300 / 590 | 45 / 20 |
| mubi (marque) | 22 200 | 20 | mubi / criterion channel (marques) | 60 500 / 40 500 | 48 / 68 |
| idées soirée à thème | 390 | 0 | international movie night | 10 | n.d. |
| soirée cinéma du monde / soirée à thème pays / soirée tour du monde | n.d. / 10 / 10 | 14 | dinner and a movie around the world, movie night by country | n.d. | n.d. |
| apprendre une langue avec des films | 10 | n.d. | learn spanish with netflix | 10 | 0 |

## SERP observées (22/12/2026)

| Requête | Qui classe | Format gagnant | Angle libre |
|---|---|---|---|
| FR « un film par pays » | 1 page non identifiée (« Je prévois de regarder un film de chaque pays »), Wikipédia (catégorie), SensCritique (liste de 262 films, puis une 2e liste), cinetrafic, cinemadetout, un blog « Tour du monde des films ». AI Overview présent. PAA : meilleurs films de chaque pays, catalogue Netflix par pays, 10 films les plus connus, film n°1 au monde | Listes utilisateur et catégories d'annuaire, aucun site dédié | Aucune page ne classe à l'audience nationale ni n'affiche un niveau de fiabilité |
| FR « film le plus vu au japon » | Wikipédia (plus gros succès au Japon), SensCritique (100 plus gros succès), espacelanguetokyo, universdujapon, IMDb (100 plus populaires), nippon.com, japaventura. PAA : film le plus connu au Japon, film japonais à voir | Listes Top 10 / Top 100 par pays | Le pays + trois œuvres (film, livre, série) + chiffre sourcé, mis à jour (le Maître du Kabuki est cité par nippon.com) |
| FR « défi lecture tour du monde » | monecole, boutdegomme, booknode (challenge littéraire), rallye-lecture, un blog famille, collège | Rallyes lecture scolaires (albums jeunesse) | Créneau adulte vide : un tour du monde en livres avec un livre par pays et sa source |
| FR « série turque » | IMDb (100 séries turques), Netflix, toutistanbul, allocine, canalplus, turkvost, SensCritique, m6. PAA : 10 meilleures, la plus regardée au monde, la plus populaire, meilleure sur Netflix, knowledge graph | Listes + pages plateformes | Audience mesurée en Turquie (Asmalı Konak est A sur le site) contre popularité d'export |
| EN « watch a movie from every country » | r/movies, Letterboxd (2 listes), IMDb (2 listes), blogs (thebitesizedbackpacker), resetera. PAA : comment regarder un film d'un autre pays | Listes communautaires, fils Reddit | Même vide qu'en FR, et IMDb/Letterboxd classent à la note |
| EN « read a book from every country » | ayearofreadingtheworld.com (n°1), r/booksuggestions, readaroundtheworldchallenge.com, Book Riot, BBC (Reading the world in 196 books), ShelfLife app | Blogs de lectrice, un article BBC, un site-défi | Livre le plus lu dans chaque pays avec ventes ou sondage, pas « le meilleur » ; PAA absents |
| EN « highest grossing indian movie » | Wikipédia (highest-grossing in India), IMDb, 1000 Crore Club, sacnilk, koimoi, bollywoodhungama, Britannica. PAA : film indien le plus rentable, Dhurandhar 2, bollywood | Listes Wikipédia et sites de box-office | Chiffre net Inde contre worldwide (le site a Pushpa 2, A, ≈1 234 crore net) : nuance que les listes mélangent |
| EN « best foreign tv series » | IMDb (hors UK/US), un fil Reddit, Netflix, smitabhattacharya, Rotten Tomatoes, mhzchoice, collider. PAA : top 10 foreign dramas, top 10 on Netflix, Amazon Prime | Listes notées, blog | « Audience nationale » : ce que les habitants regardent vraiment, ex. Uzalo (ZA, A), Avenida Brasil (BR, A) |

## Liste classée des sujets candidats (40)

Score : priorité = volume combiné FR + EN, KD, SERP faible, et capacité du site à illustrer avec des œuvres A. Pages à
mailler : accueil ; fiche pays `/pays/<iso>/` et `/en/country/<iso>/` ; catalogue `?tab=film|book|series` ; carte ; page Méthode ;
tirage « pays du jour ».

| # | Sujet (angle propre au site) | Mot-clé FR | Vol FR / KD | Mot-clé EN | Vol EN / KD | Pays et œuvres du site | Page à mailler |
|---|---|---|---|---|---|---|---|
| 1 | Les séries turques que la Turquie regarde vraiment (audience, pas export) | série turque | 6 600 / 0 | turkish series | 6 600 / 22 | TR : Asmalı Konak (A), Recep İvedik 5 (B), La Madone au manteau de fourrure (B) | `/pays/tr/`, `?tab=series` |
| 2 | Cinéma coréen : le film le plus vu de Corée et ce qu'il dit du pays | film coréen | 5 400 / 0 | korean movies | 18 100 / 4 | KR : L'Amiral (17,6 M d'entrées, A), Celui qui revient (livre A), 그대 그리고 나 (série A) | `/pays/kr/` |
| 3 | K-drama : lesquels les Coréens regardent vraiment | séries coréennes netflix / k-drama | 12 100 / 0 ; 8 100 / 16 | best korean dramas | 14 800 / 16 | KR série A | `/pays/kr/`, `?tab=series` |
| 4 | Le film indien le plus rentable : net Inde ou monde ? | film indien le plus rentable | n.d. | highest grossing indian movie | 18 100 / 9 | IN : Pushpa 2 (A, ≈1 234 crore net), Ramayan (série A) | `/en/country/in/`, Méthode |
| 5 | Bollywood, mais pas que : Tamil, Telugu, Hindi, trois cinémas et leurs records | film bollywood | 1 300 / 0 | indian movies / tamil movies | 14 800 / 9 ; 12 100 / 4 | IN | `/pays/in/` |
| 6 | Nollywood : le film nigérian le plus rentable et comment on le mesure | nollywood | 2 400 / 4 | nollywood / nigerian movies | 9 900 / 20 ; 5 400 / 12 | NG : Behind The Scenes (A, 2,76 Md NGN), Le monde s'effondre (B), Shanty Town (A) | `/pays/ng/` |
| 7 | Cinéma africain : un film par pays, avec le niveau de fiabilité | film africain / cinéma africain | 720 ; 140 | african movies | 8 100 / 4 | SN Une si longue lettre (A), MA, ZA Mr. Bones 2 (A), KE, ET Difret (B), CI | `?tab=film`, carte, continent Afrique |
| 8 | Littérature africaine : un livre le plus lu par pays | littérature africaine | 210 / 0 | african literature | 390 / 5 | NG, SN Une si longue lettre (livre A), ZA, DZ, ET L'Amour jusqu'au tombeau (A), EG | `?tab=book` |
| 9 | Telenovelas : lesquelles ont vraiment dominé la télé | telenovela | 5 400 / 0 | telenovela / mexican telenovelas | 27 100 / 24 ; 9 900 / 8 | MX Cuna de Lobos (A), BR Avenida Brasil (A), CO Je suis Betty, la moche (A), AR Valientes (A) | `?tab=series` |
| 10 | Cinéma brésilien : Tropa de Elite, le film le plus vu | film brésilien | 1 000 / 0 | brazilian movies | 33 100 / 0 (prudence) | BR : Troupe d'Élite 2 (11,1 M, A), La Bande à Mônica (livre A) | `/pays/br/` |
| 11 | Le Japon vu par ses chiffres : Demon Slayer, Oshin, Murakami | film japonais | 3 600 / 0 | japanese movies | 8 100 / 2 | JP : Demon Slayer (¥40,75 Md, A), Murakami (livre A), Oshin (série A) | `/pays/jp/` |
| 12 | Box-office mondial : ce que dit le palmarès international, ce qu'il cache | box office mondial | 12 100 / 16 | highest grossing films of all time | 110 000 / 54 | Les 82 pays A, Méthode | Méthode, `?tab=film` |
| 13 | Chine : Ne Zha 2, plus gros succès de l'histoire du pays | film chinois | 1 900 / 0 | chinese movies / highest grossing film in china | 1 000 / 3 ; 260 / 3 | CN : Ne Zha 2 (¥15,46 Md, A), Le Monde ordinaire (livre A) | `/pays/cn/` |
| 14 | Dramas chinois : la série la plus vue en Chine | drama chinois / c-drama | 1 600 / 0 ; 1 900 / 2 | chinese dramas | 18 100 / 8 | CN Scissor Seven (série B) | `/pays/cn/` |
| 15 | Cinéma iranien : un film à 12 M d'entrées | film iranien | 1 600 / 0 | iranian movies | 2 400 / 2 | IR : ۷۰ سی (12 M, A), Souvashoun (livre B), پایتخت (série B) | `/pays/ir/` |
| 16 | Cinéma vietnamien et philippin : deux records récents | n.d. | n.d. | vietnamese movies / filipino movies | 9 900 / 5 ; 4 400 / 1 | VN Mưa đỏ (8,88 M, A), PH Hello, Love, Again (A), Noli me tangere (A) | `/pays/vn/`, `/pays/ph/` |
| 17 | Séries nordiques : audiences danoises, suédoises, norvégiennes | série scandinave / série danoise | 480 ; 590 | scandinavian tv series / danish tv series | 170 ; 390 | DK Matador (A), SE Svensson Svensson (A), NO The Heavy Water War (A) | continent Europe, `?tab=series` |
| 18 | Polar nordique : quel livre est le plus lu dans chaque pays du Nord | polar nordique | 260 / 0 | nordic noir books | 720 / 0 | DK La Chute du roi (A), SE Les Émigrants (A), NO Le Monde de Sophie (B), IS Edda (B) | `?tab=book` |
| 19 | Littérature russe : Guerre et Paix, livre le plus lu en Russie ? | littérature russe | 480 / 0 | russian literature | 2 900 / 2 | RU : Guerre et Paix (A), Cheburashka (22,4 M, A), Better Than Us (B) | `/pays/ru/` |
| 20 | Littérature japonaise : Murakami, le plus lu ? | romans japonais | 880 / 0 | japanese literature | 1 600 / 3 | JP : La Ballade de l'impossible (A) | `/pays/jp/` |
| 21 | Un film espagnol que l'Espagne a vu : Ocho apellidos vascos | film espagnol | 2 900 / 0 | spanish movies | 8 100 / 0 | ES : Ocho apellidos vascos (A), Farmacia de guardia (série A) | `/pays/es/` |
| 22 | Séries espagnoles : audience nationale contre exportées (angle à vérifier) | série espagnole | 720 / 0 | spanish tv shows | 4 400 / 1 | ES Farmacia de guardia (A) | `?tab=series` |
| 23 | Cinéma italien : Pour une poignée de dollars et Montalbano | film italien | 1 900 / 0 | italian movies | 6 600 / 7 | IT : Pour une poignée de dollars (14,8 M, A), Montalbano (A), La Divine Comédie (B) | `/pays/it/` |
| 24 | Cinéma marocain et séries marocaines | film marocain | 1 300 / 0 | moroccan movies | 1 600 / 0 | MA : film 2026 (500 000+, A), La Nuit sacrée (A), Bnate Lalla Menanna (A) | `/pays/ma/` |
| 25 | Cinéma égyptien et arabe : les records égyptiens | film arabe | 720 / 0 | egyptian movies / arabic movies | 6 600 / 1 ; 1 900 / 0 | EG : ولاد رزق 3 (A), La Trilogie du Caire (B) | `/pays/eg/` |
| 26 | Séries ramadan, de 1 à 30 : ce que le monde arabe regarde | série ramadan / série arabe | 10 ; 40 | arabic movies | 1 900 / 0 | EG عين سحرية (B), MA Bnate Lalla Menanna | `?tab=series` |
| 27 | Cinéma allemand : Die Trapp-Familie et la clinique de la Forêt-Noire | film allemand | 1 300 / 0 | best german movies | 590 / 0 | DE : Die Trapp-Familie (26,8 M, estimation, A), Le Parfum (A), La clinique de la Forêt-Noire (A) | `/pays/de/` |
| 28 | Cinéma russe : les 22 M d'entrées de Cheburashka | film russe | 880 / 0 | russian movies | 5 400 / 2 | RU Cheburashka (A) | `/pays/ru/` |
| 29 | Un livre par pays : le défi lecture du site | challenge lecture / défi lecture | 260 ; 170 | read around the world challenge | 390 / 0 | 165 livres, `?tab=book`, niveaux A à D | `?tab=book`, Méthode |
| 30 | Le livre le plus lu dans chaque pays : comment on le mesure | livre le plus vendu au monde | 1 600 / 0 | best selling books of all time | 12 100 / 30 | FR Le Petit Prince (A), US Ne tirez pas sur l'oiseau moqueur (A), GB Le Seigneur des anneaux (A) | Méthode, `?tab=book` |
| 31 | Un film par pays : pourquoi nous classons à l'audience, pas à la note | film du monde | 170 / 12 | movie from every country | 10 | 197 films, niveaux A à D, Letterboxd cité en Méthode | Méthode, accueil |
| 32 | Pays au hasard : tirer sa soirée au sort | pays aléatoire / pays au hasard | 880 ; 590 | random country generator | 22 200 / 11 | Le tirage 3-2-1 | Accueil, tirage |
| 33 | Soirée tour du monde : film, livre et série du même pays (mode d'emploi) | idées soirée à thème | 390 / 0 | movie night by country | n.d. | N'importe quel pays, fiche trois blocs | Accueil, fiche pays |
| 34 | Alternative à Letterboxd pour suivre ses films, livres et séries par pays | letterboxd alternative | 30 | letterboxd alternative / letterboxd for books | 210 / 5 ; 1 900 / 5 | Suivi « vu / ma liste » sans compte | Accueil, `?tab=` |
| 35 | Goodreads alternative : un suivi de lecture par pays, sans compte | n.d. | n.d. | goodreads alternative | 2 900 / 16 | Suivi localStorage | `?tab=book` |
| 36 | Films à voir absolument : 20 pays à cocher | films à voir absolument | 1 600 / 6 | movie bucket list / 1001 movies | 33 100 / 35 ; 2 400 / 0 | Catalogue + carte | Catalogue |
| 37 | Les 15 meilleurs films étrangers selon leurs spectateurs | film étranger / film vostfr | 110 / 8 ; 2 400 / 8 | best foreign films | 1 900 / 11 | 82 films A | `?tab=film` |
| 38 | Meilleures séries étrangères : l'audience du pays d'origine | séries étrangères | 10 | best foreign tv series | 260 / 3 | 123 séries, 43 en A | `?tab=series` |
| 39 | Le film du jour : pays inattendus (Kazakhstan, Géorgie, Lamb d'Islande) | film kazakh / film géorgien | 140 ; 70 | kazakh / georgian / icelandic movies | 590 ; 720 ; 320 | KZ, GE, IS Lamb (B) | Fiche pays, carte |
| 40 | Cartographier un tour du monde en œuvres : ce que la carte montre | carte du monde interactive | 1 000 / 7 | world map interactive | 14 800 / 18 | La carte (sélecteur film, livre, série) | Accueil, carte |

Remarques :
- Les sujets 1-11 sont les mieux dotés en volume (FR et EN) et en KD ; ils tiennent la première moitié du calendrier. 29-32 sont les
  sujets de marque : peu de volume, mais ils posent le site sur la SERP « un film par pays » encore sans acteur dédié.
- Pour Nollywood (6), le niveau A repose sur un seul chiffre brut en NGN (note de la fiche) : le dire dans l'article.
- Corée (2) : le site classe L'Amiral (2014, 17,6 M) comme film A ; un record plus récent peut exister, à vérifier avant publication.
- Les chiffres des œuvres viennent de `films.json` ; ne pas les arrondir sans relire la note de la fiche.

## Questions vues dans les People Also Ask

- FR : Quels sont les meilleurs films de chaque pays ? Quels sont les 10 films les plus connus au monde ? Quel est le film n°1 au monde ?
  Quel est le film le plus connu au Japon ? Quel est le film japonais à voir absolument ? Quelle est la série turque la plus regardée au monde ?
  Quelle est la meilleure série turque sur Netflix ?
- EN : How to watch a movie from another country? What is India's highest-grossing film ever? What is the highest grossing Bollywood film?
  What are the top 10 foreign drama series to watch? What are the top 10 foreign series on Netflix? What are the best foreign series on Amazon Prime?

## Limites

- Aucun volume Royaume-Uni mesuré. Aucun mot-clé espagnol (le site est FR/EN).
- Les listes de « mot-clé par pays » (film le plus vu en Corée, au Mexique, etc.) sont à zéro ou non renvoyées : le trafic viendra
  des mots « [pays] movies / film [nationalité] », pas de la formulation « le plus vu ».
- Sonde GEO (ChatGPT, Perplexity) non lancée : hors budget prévu, à faire sur les 5 sujets retenus.
