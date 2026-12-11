"""Met les plugins au nom de ridhaysf (métadonnées seulement).

Les fichiers LICENSE ne sont jamais modifiés : la licence MIT oblige à garder
la mention de copyright de l'auteur d'origine.
Usage : python3 .github/scripts/rebrand.py <owner/repo>
"""
import json, pathlib, re, sys

REPO = sys.argv[1] if len(sys.argv) > 1 else "ridhaysf/ridhaysf-plugins"
OWNER = REPO.split("/")[0]
ROOT = pathlib.Path(__file__).resolve().parents[2]
AR_NAME = "رضا يوسف"  # nom en arabe
AUTHOR = {"name": OWNER, "url": f"https://github.com/{OWNER}"}
UP_REPO = "majedphotos/majed-plugins"


def rename(name):
    return re.sub(r"^majed-", f"{OWNER}-", name)


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# Chaque plugin a son propre dépôt à ton nom : le catalogue pointe vers eux.
SPLIT = {
    "content-engine-v5": "content-engine",
    "majed-live-stage": "live-stage",
    "majed-xray-mirror": "xray-mirror",
    "majed-script": "reels-script",
    "majed-trips": "trips-sort",
    "majed-davinci": "davinci-montage",
    "prayer-widgets": "prayer-widgets",
    "majed-video": "video-ad-montage",
}
RENAMES = {f"{OWNER}-" + k[len("majed-"):] if k.startswith("majed-") else k: v for k, v in SPLIT.items()}

m_path = ROOT / ".claude-plugin" / "marketplace.json"
m = json.loads(m_path.read_text(encoding="utf-8"))
m["name"] = f"{OWNER}-plugins"
m["owner"] = AUTHOR
m["description"] = f"Plugins et skills de {OWNER}."
for p in m.get("plugins", []):
    repo_name = SPLIT.get(p["name"])
    if repo_name:
        p["name"] = repo_name
        p["source"] = {"source": "url", "url": f"https://github.com/{OWNER}/{repo_name}.git"}
        p.pop("version", None) if repo_name == "video-ad-montage" else None
    else:
        p["name"] = rename(p["name"])
save(m_path, m)

for pj in ROOT.glob("*/.claude-plugin/plugin.json"):
    d = json.loads(pj.read_text(encoding="utf-8"))
    d["name"] = rename(d["name"])
    d["author"] = AUTHOR
    folder = pj.parent.parent.name
    for k in ("homepage", "repository"):
        if k in d:
            d[k] = f"https://github.com/{REPO}/tree/main/{folder}"
    save(pj, d)

# Remplacer toutes les mentions de l'auteur d'origine dans les fichiers texte
# (sauf LICENSE et .github). Les URL des plugins hébergés ailleurs restent intactes
# pour que l'installation fonctionne.
TEXT_EXT = {".md", ".json", ".html", ".txt", ".py", ".yml", ".yaml"}
URL_RE = re.compile(r"https://github\.com/majedphotos/(?!majed-plugins)[\w.-]+")


def rebrand_text(t):
    t = re.sub(r" ?المصدر: \[[^\]]*\]\(https://github\.com/majedphotos/[^)]*\)\.?", "", t)
    keep = []
    def stash(mo):
        keep.append(mo.group(0))
        return f"@@URL{len(keep)-1}@@"
    t = URL_RE.sub(stash, t)
    t = t.replace(f"https://github.com/{UP_REPO}", f"https://github.com/{REPO}")
    t = t.replace(UP_REPO, REPO)
    t = re.sub(r"\[majedphotos/([\w.-]+)\]", r"[\1]", t)
    t = t.replace("@majed-plugins", f"@{OWNER}-plugins")
    t = re.sub(r"@majed_?photos\b", f"@{OWNER}", t)
    t = t.replace("majedphotos", OWNER)
    t = re.sub(r"\bmajed-(?=[a-z])", f"{OWNER}-", t)
    t = t.replace("Majed Alzaabi", OWNER).replace("ماجد الزعابي", AR_NAME)
    t = t.replace("الزعابي", "").replace("ماجد", AR_NAME)
    t = re.sub(r"\bMajed\b", OWNER, t)
    for i, u in enumerate(keep):
        t = t.replace(f"@@URL{i}@@", u)
    return t


for f in ROOT.rglob("*"):
    rel = f.relative_to(ROOT)
    if not f.is_file() or rel.parts[0] in (".git", ".github") or f.name in ("LICENSE", "SYNC.md"):
        continue
    if f.suffix.lower() not in TEXT_EXT and f.name != "README":
        continue
    try:
        t = f.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    t2 = rebrand_text(t)
    if t2 != t:
        f.write_text(t2, encoding="utf-8")

# Noms des plugins dans les README du catalogue = noms de tes dépôts
for md in [ROOT / "README.md"]:
    t = md.read_text(encoding="utf-8")
    t2 = re.sub(r"\n?<p[^>]*>\s*<img src=\"assets/add-marketplace\.gif\"[^>]*>\s*</p>\n?", "\n", t)
    for old, new in sorted(RENAMES.items(), key=lambda kv: -len(kv[0])):
        t2 = re.sub(rf"(?<![\w-]){re.escape(old)}(?![\w-])", new, t2)
    if t2 != t:
        md.write_text(t2, encoding="utf-8")
    for folder, repo_name in {"content-engine": "content-engine", "live-stage": "live-stage", "xray": "xray-mirror",
                              "script": "reels-script", "trips": "trips-sort"}.items():
        t2 = t2.replace(f"]({folder})", f"](https://github.com/{OWNER}/{repo_name})")
    t2 = t2.replace("| `video-ad-montage` |", f"| [`video-ad-montage`](https://github.com/{OWNER}/video-ad-montage) |")
    if t2 != t:
        md.write_text(t2, encoding="utf-8")
