"""Bring the repository up to date with the online pack. Usage: python3 scripts/sync.py <folder for the ZIP files>

Changes nothing if the pack has not moved, or is not online. Writes `changed=true|false` to $GITHUB_OUTPUT.
"""
import json
import os
import re
import shutil
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

API = os.environ.get("SOUND_LIBRARY_API", "https://api.premierecopilot.com/api/sound-library")
RELEASE = "https://github.com/premierecopilot/sound-effects-library/releases/download/latest"
ROOT = Path(__file__).resolve().parents[1]


def fetch(url: str):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "sound-library-sync"}), timeout=60)


def finish(changed: bool, message: str) -> None:
    if out := os.environ.get("GITHUB_OUTPUT"):
        with open(out, "a") as f:
            f.write(f"changed={str(changed).lower()}\n")
    print(message)
    sys.exit()


def slug(folder: str) -> str:
    """"01 - Whooshes & Swishes" -> "whooshes-swishes" (same rule in get.py)."""
    return re.sub(r"[^a-z]+", "-", folder.lower()).strip("-")


try:
    info = json.load(fetch(f"{API}/pack/info"))
except urllib.error.HTTPError as e:
    if e.code != 404:
        raise
    finish(False, "::notice::The pack is not online yet, nothing to update.")
state = ROOT / "version.json"
if state.exists() and json.loads(state.read_text()) == info:
    finish(False, "Already up to date.")

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
pack = out / "sound-library.zip"
with fetch(f"{API}/pack?source=github") as r, open(pack, "wb") as f:
    shutil.copyfileobj(r, f, 1 << 20)

with zipfile.ZipFile(pack) as z:
    # Everything sits in one root folder. Git only keeps the sheets and the catalog, never the sounds.
    docs = {n.split("/", 1)[1]: z.read(n).decode() for n in z.namelist() if n.endswith((".md", ".csv", ".json"))}
    catalog = json.loads(docs["catalog.json"])
    if len(catalog["sounds"]) < info["sounds"] * 0.9:
        sys.exit(f"Incomplete pack: {len(catalog['sounds'])} sounds out of {info['sounds']}")
    folders: dict[str, list[dict]] = {}
    for s in catalog["sounds"]:
        folders.setdefault(s["path"].split("/")[0], []).append(s)
    sizes = {}
    for name in folders:      # one ZIP per category, paths identical to the catalog
        target = out / f"{slug(name)}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_STORED) as c:
            for n in z.namelist():
                inner = n.split("/", 1)[1]
                if inner.startswith(f"{name}/"):
                    c.writestr(z.getinfo(n).__class__(inner, z.getinfo(n).date_time), z.read(n))
        sizes[name] = target.stat().st_size

sheets = ROOT / "categories"
shutil.rmtree(sheets, ignore_errors=True)
sheets.mkdir()
rows = []
for name in sorted(folders):
    (sheets / f"{slug(name)}.md").write_text(docs[f"{name}/README.md"])
    subs = " · ".join(sorted({s["subcategory"] for s in folders[name]} - {"Other"}))
    rows.append(f"| **[{name.split(' - ', 1)[-1]}](categories/{slug(name)}.md)** | {len(folders[name]):,} | {subs} "
                f"| [ZIP,&nbsp;{max(1, round(sizes[name] / 1e6))}&nbsp;MB]({RELEASE}/{slug(name)}.zip) |")
for name in ("catalog.csv", "catalog.json"):
    (ROOT / name).write_text(docs[name])
sounds = f"{len(catalog['sounds']):,}"
readme = (ROOT / "scripts/README.template.md").read_text()
for key, value in {
    "SOUNDS": sounds, "SOUNDS_BADGE": sounds.replace(",", "%2C"), "CATEGORIES": str(len(folders)),
    "DATE": catalog["updated"], "DATE_BADGE": catalog["updated"].replace("-", "--"), "ALL": f"{RELEASE}/sound-library.zip",
    "SIZE": str(round(info["size"] / 1e6)),
    "TABLE": "\n".join(["| Category | Sounds | What you will find | Download |", "|---|---|---|---|", *rows]),
}.items():
    readme = readme.replace("{{" + key + "}}", value)
(ROOT / "README.md").write_text(readme)
state.write_text(json.dumps(info) + "\n")
finish(True, f"Updated: {sounds} sounds.")
