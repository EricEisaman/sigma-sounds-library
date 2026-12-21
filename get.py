#!/usr/bin/env python3
"""Search the sound effects library and download only the sounds you need.

    python3 get.py "door slam"                          search
    python3 get.py --category Whooshes --max 2 soft     search with filters
    python3 get.py --save "Gentle Paper Page Turn" --to sfx    download by exact title

Python 3.8 or later, no dependency. Sounds are read straight from the ZIP of their category, without downloading it.
"""
import argparse
import csv
import io
import os
import re
import sys
import urllib.request
import zipfile

CATALOG = os.environ.get("SFX_CATALOG", "https://raw.githubusercontent.com/premierecopilot/sound-effects-library/main/catalog.csv")
ZIPS = os.environ.get("SFX_ZIPS", "https://github.com/premierecopilot/sound-effects-library/releases/download/latest")


def request(url, headers=None):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "sfx-get", **(headers or {})}), timeout=60)


class RemoteFile(io.RawIOBase):
    """A file on the web that zipfile can read piece by piece (HTTP ranges)."""

    def __init__(self, url):
        with request(url, {"Range": "bytes=0-0"}) as r:
            if r.status != 206:
                raise OSError("the server does not support partial downloads")
            self.url, self.size = r.url, int(r.headers["Content-Range"].split("/")[1])
        self.at = 0

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.at

    def seek(self, offset, whence=0):
        self.at = offset + (0, self.at, self.size)[whence]
        return self.at

    def readinto(self, buffer):
        end = min(self.at + len(buffer), self.size)
        if end <= self.at:
            return 0
        with request(self.url, {"Range": f"bytes={self.at}-{end - 1}"}) as r:
            data = r.read()
        buffer[:len(data)] = data
        self.at += len(data)
        return len(data)


def zip_name(folder):
    """"01 - Whooshes & Swishes" -> "whooshes-swishes.zip"."""
    return re.sub(r"[^a-z]+", "-", folder.lower()).strip("-") + ".zip"


def main():
    p = argparse.ArgumentParser(description="Search and download free sound effects.")
    p.add_argument("words", nargs="*", help="words to look for, or exact titles (or paths) with --save")
    p.add_argument("--category", help="part of a category or subcategory name")
    p.add_argument("--max", type=float, help="longest duration, in seconds")
    p.add_argument("--loop", action="store_true", help="only seamless loops")
    p.add_argument("--limit", type=int, default=20, help="results to show (default 20)")
    p.add_argument("--save", action="store_true", help="download the sounds with these exact titles or paths")
    p.add_argument("--to", default=".", help="folder for the downloads (default: here)")
    a = p.parse_args()

    with request(CATALOG) as r:
        sounds = list(csv.DictReader(io.TextIOWrapper(r, "utf-8")))

    if a.save:
        os.makedirs(a.to, exist_ok=True)
        missing = 0
        for title in a.words:
            same = [s for s in sounds if title.lower() in (s["title"].lower(), s["path"].lower())]
            if len(same) != 1:
                print(f"Not found: {title}" if not same else
                      f"Several sounds are called {title}, use the path:\n" + "\n".join("  " + s["path"] for s in same), file=sys.stderr)
                missing += 1
                continue
            found = same[0]
            folder, name = found["path"].split("/")[0], found["path"].split("/")[-1]
            with zipfile.ZipFile(io.BufferedReader(RemoteFile(f"{ZIPS}/{zip_name(folder)}"), 1 << 18)) as z:
                data = z.read(found["path"])
            with open(os.path.join(a.to, name), "wb") as f:
                f.write(data)
            print(os.path.join(a.to, name))
        return 1 if missing else 0

    words = " ".join(a.words).lower().split()
    hits = []
    for s in sounds:
        group = f"{s['category']} {s['subcategory']}".lower()
        text = f"{s['title']} {group} {s['description']}".lower()
        if (all(re.search(r"\b" + re.escape(w), text) for w in words) and (not a.category or a.category.lower() in group)
                and (a.max is None or float(s["duration_s"]) <= a.max) and (not a.loop or s["loop"] == "1")):
            hits.append((-sum(w in s["title"].lower() for w in words), s))
    hits.sort(key=lambda h: h[0])      # words in the title first
    for _, s in hits[:a.limit]:
        print(f"{s['title']} | {s['category']} | {s['duration_s']} s{' | loop' if s['loop'] == '1' else ''} | {s['description']}")
    print(f"{len(hits)} sounds" + (f", {a.limit} shown (--limit)" if len(hits) > a.limit else ""), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
