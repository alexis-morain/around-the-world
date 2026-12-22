"""Exporte data/films_du_monde.json vers web/src/data/films.json (format compact du site)."""
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rows = json.loads((ROOT / "data" / "films_du_monde.json").read_text())

CONTINENT_KEY = {"Europe": "europe", "Asie": "asia", "Afrique": "africa", "Amériques": "americas",
                 "Océanie": "oceania", "Moyen-Orient": "middle_east"}
# carte world-atlas : polygones sans code numérique, rattachés à un pays
NAME_TO_ISO = {"Kosovo": "XK", "Somaliland": "SO", "N. Cyprus": "CY"}


def metric(critere):
    """Découpe le critère en type + valeur, pour l'afficher dans les deux langues."""
    head, _, value = (critere or "").partition(" : ")
    if head.startswith("entrées"):
        kind = "admissions"
    elif head.startswith("recettes"):
        kind = "gross"
    elif head.startswith("popularité"):
        kind, value = "votes", value.replace(" votes", "")
    elif head.startswith("choix"):
        kind, value = "editorial", ""
    elif critere:
        kind, value = "press", critere
    else:
        kind = ""
    return kind, value.strip()


LATLNG = {c["cca2"]: c.get("latlng") for c in
          json.loads((ROOT / "data" / "raw" / "restcountries.json").read_text())}

def video_text(v):
    """Le champ vidéo est soit du texte, soit un objet JSON des agents de recherche."""
    if not v or not v.lstrip().startswith("{"):
        return v or ""
    d = json.loads(v)
    if not d.get("title"):
        return ""
    views = f", {d['views']} vues" if d.get("views") else ""
    url = f" ({d['url']})" if d.get("url") else ""
    return f"{d['title']}{views}{url}"


NOTES_FR = {k: v for k, v in json.loads((ROOT / "data" / "notes_fr.json").read_text()).items() if not k.startswith("_")}


def note_fr(note, iso=""):
    """Les agents de recherche ont parfois écrit la note en anglais : data/notes_fr.json la réécrit
    par pays, et la formule la plus fréquente est traduite ici."""
    if iso in NOTES_FR:
        return NOTES_FR[iso]
    return (note or "").replace("No sourced box office data.", "Aucun box-office sourcé.")


RATINGS_PATH = ROOT / "data" / "ratings.json"
RATINGS = json.loads(RATINGS_PATH.read_text()) if RATINGS_PATH.exists() else {}


def decade(annee):
    """1967 -> 1960 ; None si l'année est absente ou illisible."""
    try:
        return int(str(annee)[:4]) // 10 * 10
    except ValueError:
        return None


BS_PATH = ROOT / "data" / "livres_series.json"
BOOKS_SERIES = json.loads(BS_PATH.read_text()) if BS_PATH.exists() else {}
LB_PATH = ROOT / "data" / "letterboxd_best.json"
LB_BEST = json.loads(LB_PATH.read_text())["films"] if LB_PATH.exists() else {}

TR_PATH = ROOT / "data" / "resumes_fr_traduits.json"
TRANSLATED = json.loads(TR_PATH.read_text()) if TR_PATH.exists() else {}
YT_PATH = ROOT / "data" / "trailers_youtube.json"
YT_TRAILERS = json.loads(YT_PATH.read_text()) if YT_PATH.exists() else {}


def translation(key, overview_fr, overview_en):
    """Traduction française d'un résumé : (texte, langue source, URL source) ou None.

    Traduction de l'anglais : seulement si le résumé anglais n'a pas changé.
    Traduction d'une autre langue : seulement si l'œuvre n'a ni résumé français ni anglais."""
    t = TRANSLATED.get(key)
    if overview_fr or not isinstance(t, dict) or not t.get("fr"):
        return None
    if "en" in t:
        return (t["fr"], "en", "", "") if overview_en and t["en"] == overview_en else None
    if overview_en:
        return None
    return (t["fr"], t.get("src_lang", ""), t.get("src_url", ""), t.get("src_kind", ""))


def tr_fields(key, overview_fr, overview_en):
    """Champs du site. `src_kind` = "redige" : résumé écrit par nous d'après une page de presse ou
    d'éditeur ; la fiche le crédite « rédigé d'après cette source », quelle que soit la langue."""
    tr = translation(key, overview_fr, overview_en)
    if not tr:
        return {}
    out = {"overview_fr_tr": tr[0]}
    if tr[3] == "redige":
        out.update(overview_tr_lang=tr[1], overview_tr_src=tr[2], overview_tr_kind="redige")
    elif tr[1] != "en" or tr[2]:  # autre langue, ou anglais venu d'une page précise (lien de crédit)
        out.update(overview_tr_lang=tr[1], overview_tr_src=tr[2])
    return out


def with_translation(work, key):
    if not work:
        return work
    return {**work, **tr_fields(key, work.get("overview_fr"), work.get("overview_en"))}


def youtube_trailer(iso, title):
    t = YT_TRAILERS.get(iso)
    return t["key"] if isinstance(t, dict) and t.get("title") == title else ""


films = []
for r in rows:
    kind, value = metric(r.get("critere"))
    ratings_row = RATINGS.get(str(r.get("tmdb_id"))) or {}
    films.append({
        "iso2": r["iso2"], "ccn3": r.get("ccn3", ""), "latlng": LATLNG.get(r["iso2"]),
        "continent": CONTINENT_KEY.get(r["continent"], "other"),
        "level": r["niveau"] if r["niveau"] in "ABCD" else "",
        "title": r.get("titre_original") or "",
        "title_fr": r.get("title_fr") or "", "title_en": r.get("title_en_tmdb") or r.get("titre_en") or "",
        "year": str(r.get("annee") or ""), "lang": r.get("langue") or "",
        "animation": bool(r.get("animation")), "runtime": r.get("runtime"),
        "metric": kind, "value": value,
        "source": r.get("source") or "", "runner_up": r.get("second") or "",
        "tmdb_id": r.get("tmdb_id"), "imdb_id": r.get("imdb_id") or "",
        "poster": r.get("poster"), "poster_url": r.get("poster_url") or "",
        "poster_credit": r.get("poster_credit") or "", "backdrop": r.get("backdrop"),
        "overview_fr": r.get("overview_fr") or "", "overview_en": r.get("overview_en") or "",
        "providers_fr": r.get("providers_fr") or {}, "justwatch_fr": r.get("justwatch_fr") or "",
        "tmdb_top": r.get("tmdb_top") or "", "fatw": r.get("fatw") or "",
        "video": video_text(r.get("video")), "note_fr": note_fr(r.get("note"), r.get("iso2", "")),
        "decade": decade(r.get("annee")),
        "ratings": {k: ratings_row.get(k) for k in ("imdb", "tmdb", "rt")},
        "trailer": (ratings_row.get("trailer") or {}).get("key", "")
                   or youtube_trailer(r["iso2"], r.get("titre_original") or ""),
        "book": with_translation((BOOKS_SERIES.get(r["iso2"]) or {}).get("book"), f"book:{r['iso2']}"),
        "series": with_translation((BOOKS_SERIES.get(r["iso2"]) or {}).get("series"), f"series:{r['iso2']}"),
        "lb_best": LB_BEST.get(r["iso2"]),
        **tr_fields(f"film:{r['iso2']}", r.get("overview_fr"), r.get("overview_en")),
    })

out = {"updated": date.today().isoformat(), "name_to_iso": NAME_TO_ISO, "films": films}
payload = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
target = ROOT / "web" / "src" / "data" / "films.json"
target.write_text(payload)
print(len(films), "films ->", target)
