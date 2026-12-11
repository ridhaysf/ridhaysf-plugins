"""Met les plugins au nom de ridhaysf (métadonnées seulement).

Les fichiers LICENSE ne sont jamais modifiés : la licence MIT oblige à garder
la mention de copyright de l'auteur d'origine.
Usage : python3 .github/scripts/rebrand.py <owner/repo>
"""
import json, pathlib, re, sys

REPO = sys.argv[1] if len(sys.argv) > 1 else "ridhaysf/ridhaysf-plugins"
OWNER = REPO.split("/")[0]
ROOT = pathlib.Path(__file__).resolve().parents[2]
AUTHOR = {"name": OWNER, "url": f"https://github.com/{OWNER}"}
UP_REPO = "majedphotos/majed-plugins"


def rename(name):
    return re.sub(r"^majed-", f"{OWNER}-", name)


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


m_path = ROOT / ".claude-plugin" / "marketplace.json"
m = json.loads(m_path.read_text(encoding="utf-8"))
m["name"] = f"{OWNER}-plugins"
m["owner"] = AUTHOR
m["description"] = f"Plugins et skills de {OWNER} (basés sur majedphotos/majed-plugins, licence MIT)."
for p in m.get("plugins", []):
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

# Commandes d'installation dans les README : pointer vers ton dépôt
for md in list(ROOT.glob("README.md")) + list(ROOT.glob("*/README.md")):
    t = md.read_text(encoding="utf-8")
    t2 = t.replace(UP_REPO, "@@REPO@@").replace("@majed-plugins", f"@{OWNER}-plugins")
    t2 = re.sub(r"\bmajed-(?=[a-z])", f"{OWNER}-", t2)
    t2 = t2.replace("@@REPO@@", REPO)
    if t2 != t:
        md.write_text(t2, encoding="utf-8")
