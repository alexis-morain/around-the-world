"""Audit de complétude et de qualité des données du site (lecture seule).

Lit web/src/data/films.json (et data/raw/tierB_tmdb.json pour les langues des
pays), affiche le nombre de cas par problème et écrit le détail en JSON
(défaut : docs/audit-data.json). Option --http N : teste N URL de sources
(trois quarts de niveau A, hors TMDB, Wikidata et FATW).

Usage : python3 -I scripts/audit_data.py [--http 40] [--out chemin.json]
Rapport rédigé à partir de sa sortie : docs/audit-2026-12-22.md
"""
import json
import random
import re
import sys
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "web/src/data/films.json"
TIERB = ROOT / "data/raw/tierB_tmdb.json"

# Copie de EXTRA_LANGS (scripts/tmdb_tier_b.py) : langues de cinéma hors restcountries
EXTRA_LANGS = {
    "IN": {"te", "ml", "kn", "bn", "mr", "pa", "gu"},
    "PK": {"pa"}, "NG": {"yo", "ig", "ha"}, "GH": {"tw", "ak"},
    "SN": {"wo"}, "ML": {"bm"}, "BF": {"bm"}, "NE": {"ha"},
    "ES": {"ca", "eu", "gl"}, "PH": {"tl"}, "KE": {"sw"}, "CN": {"cn"},
    "HK": {"cn"}, "MO": {"cn"}, "ET": {"am"}, "MA": {"ar"},
    "IR": {"fa"}, "AF": {"fa"}, "IQ": {"ku"}, "UA": {"ru"},
    "BY": {"ru"}, "KZ": {"ru"}, "LV": {"ru"}, "EE": {"ru"},
}

WEAK_DOMAINS = ("facebook.com", "fb.com", "x.com", "twitter.com", "instagram.com",
                "tiktok.com", "youtube.com", "youtu.be", "linkedin.com")
BLOG_DOMAINS = ("blogspot.", "wordpress.com", "medium.com", "reddit.com", "quora.com")
AUTO_DOMAINS = ("themoviedb.org", "wikidata.org", "filmsaroundthe.world")
SNIPPET_RE = re.compile(r"extrait|snippet|résultat de recherche|page non ouverte|"
                        r"non ouverte|pas ouvert|non consult|non vérifi|sans ouvrir|"
                        r"non relu|à confirmer|invérifi", re.I)
WORLD_RE = re.compile(r"worldwide|mondial|monde|global|not domestic|non domestique|"
                      r"estimation|estimate|environ|~|≈|>|plus de|over |approx", re.I)
CURRENCY_RE = re.compile(r"[$€£¥৳₹₦₩₺₽]|\b(USD|EUR|SAR|LKR|MXN|ARS|BRL|DKK|NOK|SEK|"
                         r"CZK|PLN|HUF|RON|TRY|EGP|MAD|DZD|TND|KES|NGN|GHS|ZAR|R\$|R |"
                         r"crore|lakh|lei|kr|zł|Ft|Kč|dinars?|pesos?|reais|rands?|"
                         r"francs?|roupies?|rupees?|yuans?|wons?|bahts?|riyals?|"
                         r"dollars?|euros?|livres?)\b", re.I)
EN_WORDS_RE = re.compile(r"\b(viewers|tickets|admissions|million|billion|sold|copies|"
                         r"rating|share|episode|households)\b", re.I)
NONLATIN_RE = re.compile(r"[^\u0000-ɏḀ-ỿ -⁯ -ÿ’«»…–]")


def dom(u):
    return urllib.parse.urlparse(u).netloc.lower().removeprefix("www.") if u else ""


def generic(u):
    """URL vide, racine de site ou page de recherche."""
    if not u or not u.startswith("http"):
        return True
    p = urllib.parse.urlparse(u)
    if p.path in ("", "/") and not p.query:
        return True
    return "google." in p.netloc and "/search" in p.path


def main():
    args = sys.argv[1:]
    http_n = int(args[args.index("--http") + 1]) if "--http" in args else 0
    out = Path(args[args.index("--out") + 1]) if "--out" in args else ROOT / "docs/audit-data.json"

    films = json.loads(SITE.read_text())["films"]
    langs = {c["iso2"]: set(c.get("languages") or []) | EXTRA_LANGS.get(c["iso2"], set())
             for c in json.loads(TIERB.read_text())}
    R = defaultdict(list)  # problème -> liste de pays (ou détails)

    def add(key, iso, detail=None):
        R[key].append(iso if detail is None else f"{iso} : {detail}")

    levels = {t: defaultdict(Counter) for t in ("film", "book", "series")}
    for x in films:
        iso, cont = x["iso2"], x["continent"]
        b, s = x.get("book"), x.get("series")
        has_film = bool(x["title"])
        levels["film"][cont][x["level"] or "aucun"] += 1
        levels["book"][cont][b["level"] if b else "aucun"] += 1
        levels["series"][cont][s["level"] if s else "aucun"] += 1
        if not has_film:
            add("film_absent", iso)
        if not b:
            add("livre_absent", iso)
        if not s:
            add("serie_absente", iso)

        # ---------- Film ----------
        if has_film:
            lv, src, val = x["level"], x["source"], x["value"]
            if generic(src):
                add("film_source_generique", iso, src or "(vide)")
            if lv == "A":
                if not val:
                    add("film_A_sans_chiffre", iso)
                if any(d in dom(src) for d in AUTO_DOMAINS):
                    add("film_A_source_auto", iso, src)
                if WORLD_RE.search(val or ""):
                    add("film_A_chiffre_flou_ou_mondial", iso, val)
                if x["metric"] == "admissions" and CURRENCY_RE.search(val or ""):
                    add("film_A_admissions_en_monnaie", iso, val)
                if x["metric"] == "gross" and val and not CURRENCY_RE.search(val):
                    add("film_A_recettes_sans_monnaie", iso, val)
                if EN_WORDS_RE.search(val or ""):
                    add("film_A_valeur_en_anglais", iso, val)
                if x["year"] in ("2025", "2026"):
                    add("film_A_recent_total_a_suivre", iso, f"{x['title']} ({x['year']}) {val}")
            if any(d in dom(src) for d in WEAK_DOMAINS):
                add("film_source_reseau_social", iso, src)
            if any(d in dom(src) for d in BLOG_DOMAINS):
                add("film_source_blog", iso, src)
            ru = x.get("runner_up") or ""
            if re.search(r"\b202[56]\b", ru):
                add("film_runner_up_recent", iso, ru)
            if not ru and lv == "A":
                add("film_A_sans_second", iso)
            if ru.strip().lower() in ("non relevé", "non releve", "n/a", "?"):
                add("film_A_second_non_releve", iso)
            if not x["title_fr"]:
                add("film_titre_fr_vide", iso)
            if not x["title_en"]:
                add("film_titre_en_vide", iso)
            if (x["title_fr"] == x["title"] and x["title_en"] and x["title_en"] != x["title"]
                    and x["lang"] not in ("fr",)):
                add("film_titre_fr_original_mais_en_traduit", iso,
                    f"{x['title']} / EN {x['title_en']}")
            if NONLATIN_RE.search(x["title_fr"] or ""):
                add("film_titre_fr_non_latin", iso, x["title_fr"])
            if not x["year"]:
                add("film_annee_vide", iso)
            if not (x["poster"] or x["poster_url"]):
                add("film_sans_affiche", iso)
            if not (x["overview_fr"] or x.get("overview_fr_tr")):
                add("film_sans_resume_fr", iso)
            if not x["overview_en"]:
                add("film_sans_resume_en", iso)
            if not x["tmdb_id"]:
                add("film_sans_tmdb_id", iso)
            r = x.get("ratings") or {}
            if not any(r.get(k) for k in ("imdb", "tmdb", "rt")):
                add("film_sans_note", iso)
            if not x.get("trailer"):
                add("film_sans_bande_annonce", iso)
            if not x.get("providers_fr"):
                add("film_sans_plateforme_fr", iso)
            l = x["lang"]
            if not l or l == "zxx":
                add("film_langue_vide", iso, l or "(vide)")
            elif langs.get(iso) and not set(re.split(r"[/,]", l)) & langs[iso]:
                add("film_langue_hors_pays", iso, f"{l} (pays : {','.join(sorted(langs[iso]))})")

        # ---------- Livre ----------
        if b:
            src, val, note = b["source_url"], b["value"], b.get("research_note", "")
            if generic(src):
                add("livre_source_generique", iso, src or "(vide)")
            if b["level"] == "A":
                if not val:
                    add("livre_A_sans_chiffre", iso)
                if "wikidata.org" in dom(src):
                    add("livre_A_source_wikidata", iso)
            if any(d in dom(src) for d in WEAK_DOMAINS):
                add("livre_source_reseau_social", iso, src)
            if any(d in dom(src) for d in BLOG_DOMAINS + ("amazon.",)):
                add("livre_source_faible", iso, src)
            if SNIPPET_RE.search(note):
                add("livre_source_extrait", iso, f"{b['level']} {note[:140]}")
            if not b["orig"]:
                add("livre_titre_original_vide", iso)
            if not b["fr"]:
                add("livre_titre_fr_vide", iso, "wiki_fr existe" if b.get("wiki_fr") else "")
            if not b["en"]:
                add("livre_titre_en_vide", iso)
            if not b["author"]:
                add("livre_auteur_vide", iso)
            if not b["year"]:
                add("livre_annee_vide", iso)
            if not b["cover"]:
                add("livre_sans_couverture", iso)
            if not (b.get("overview_fr") or b.get("overview_fr_tr")):
                add("livre_sans_resume_fr", iso)
            if not b.get("overview_en"):
                add("livre_sans_resume_en", iso)
            if not (b.get("wiki_fr") or b.get("wiki_en")):
                add("livre_sans_article_wikipedia", iso)

        # ---------- Série ----------
        if s:
            src, val, note = s["source_url"], s["value"], s.get("research_note", "")
            if generic(src):
                add("serie_source_generique", iso, src or "(vide)")
            if s["level"] == "A":
                if not val:
                    add("serie_A_sans_chiffre", iso)
                if "themoviedb.org" in dom(src):
                    add("serie_A_source_tmdb", iso)
            if any(d in dom(src) for d in WEAK_DOMAINS):
                add("serie_source_reseau_social", iso, src)
            if any(d in dom(src) for d in BLOG_DOMAINS):
                add("serie_source_blog", iso, src)
            if SNIPPET_RE.search(note):
                add("serie_source_extrait", iso, f"{s['level']} {note[:140]}")
            if not s["fr"]:
                add("serie_titre_fr_vide", iso)
            if not s["en"]:
                add("serie_titre_en_vide", iso)
            if not s["year"]:
                add("serie_annee_vide", iso)
            if not s["poster"]:
                add("serie_sans_affiche", iso)
            if not s.get("tmdb_id"):
                add("serie_sans_tmdb_id", iso)
            if not (s.get("overview_fr") or s.get("overview_fr_tr")):
                add("serie_sans_resume_fr", iso)
            if not s.get("overview_en"):
                add("serie_sans_resume_en", iso)
            sl = s.get("lang") or ""
            if not sl:
                add("serie_langue_vide", iso)
            elif langs.get(iso) and sl not in langs[iso]:
                add("serie_langue_hors_pays", iso, f"{sl} (pays : {','.join(sorted(langs[iso]))})")

    # Doublons entre pays
    for key, getter in (("film_doublon", lambda x: x["tmdb_id"]),
                        ("livre_doublon", lambda x: x["book"] and x["book"]["qid"]),
                        ("serie_doublon", lambda x: x["series"] and x["series"]["tmdb_id"])):
        seen = defaultdict(list)
        for x in films:
            k = getter(x)
            if k:
                seen[k].append(x["iso2"])
        for k, isos in seen.items():
            if len(isos) > 1:
                add(key, "/".join(isos), str(k))

    # Langue rédactionnelle des valeurs A
    report = {
        "total_pays": len(films),
        "niveaux": {t: {c: dict(v) for c, v in d.items()} for t, d in levels.items()},
        "problemes": {k: v for k, v in sorted(R.items())},
    }

    if http_n:
        report["http"] = http_check(films, http_n)

    out.write_text(json.dumps(report, ensure_ascii=False, indent=1))
    for k, v in sorted(R.items()):
        print(f"{len(v):4d}  {k}")
    print("->", out)


def http_check(films, n):
    """Teste n URL de sources (hors TMDB, Wikidata, FATW), niveaux A d'abord."""
    pool = []
    for x in films:
        for typ, o, src in (("film", x, x["source"]),
                            ("livre", x.get("book"), (x.get("book") or {}).get("source_url")),
                            ("serie", x.get("series"), (x.get("series") or {}).get("source_url"))):
            if not o or not src or any(d in dom(src) for d in AUTO_DOMAINS):
                continue
            lv = o["level"]
            pool.append((x["iso2"], typ, lv, src))
    rnd = random.Random(20261222)
    a = [p for p in pool if p[2] == "A"]
    other = [p for p in pool if p[2] != "A"]
    k_a = min(len(a), round(n * 0.75))
    sample = rnd.sample(a, k_a) + rnd.sample(other, min(len(other), n - k_a))

    def probe(item):
        iso, typ, lv, url = item
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 "
                          "(KHTML, like Gecko) Chrome/124.0 Safari/537.36",
            "Accept-Language": "fr,en;q=0.8"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return {"iso": iso, "type": typ, "niveau": lv, "url": url,
                        "code": r.status, "final": r.geturl()}
        except urllib.error.HTTPError as e:
            return {"iso": iso, "type": typ, "niveau": lv, "url": url, "code": e.code}
        except Exception as e:  # DNS, TLS, délai
            return {"iso": iso, "type": typ, "niveau": lv, "url": url,
                    "code": None, "erreur": type(e).__name__ + ": " + str(e)[:120]}

    with ThreadPoolExecutor(10) as ex:
        res = list(ex.map(probe, sample))
    return {"pool": len(pool), "echantillon": len(res), "resultats": res}


if __name__ == "__main__":
    main()
