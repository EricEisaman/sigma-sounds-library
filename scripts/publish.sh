#!/usr/bin/env bash
# Upload the ZIP files made by sync.py to the "latest" release, then push the new catalog.
# Usage: scripts/publish.sh <folder of the ZIP files>   (needs gh, signed in)
set -euo pipefail
gh release view latest >/dev/null 2>&1 || gh release create latest --title "Sound library" \
  --notes "All the sounds, updated every day. sound-library.zip holds everything, the other files hold one category each."
gh release upload latest "$1"/*.zip --clobber
git add -A
git diff --cached --quiet || git commit -qm "Update the catalog: $(python3 -c 'import json; print(json.load(open("version.json"))["sounds"])') sounds"
git push
