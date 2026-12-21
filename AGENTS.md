# For AI agents

A library of sound effects (MP3) with a text description for each. You cannot hear the files, so choose from the descriptions.

## Find and download

Python 3.8 or later, no dependency, no API key:

```bash
curl -fsSLO https://raw.githubusercontent.com/premierecopilot/sound-effects-library/main/get.py
python3 get.py "door slam"                                   # search: title, category, duration, description
python3 get.py --category "Whooshes" --max 2 "soft"          # filter by category and duration in seconds
python3 get.py --save "Wooden Door Slam" --to sfx            # download one or more sounds by exact title
```

Every word of the search must appear in the title, the category or the description: start with one or two words, then widen. Without Python, read [`catalog.csv`](https://raw.githubusercontent.com/premierecopilot/sound-effects-library/main/catalog.csv) (`path,title,category,subcategory,duration_s,loop,description`) and download the ZIP of the category: `https://github.com/premierecopilot/sound-effects-library/releases/download/latest/<category>.zip` (names in the README table).

Download only the sounds you use, never the whole library "just in case".

## Choose well

- List the moments first (time, what happens on screen), then look for one sound per moment.
- Match the object or the action seen on screen first, then the mood.
- `duration_s` includes the tail. For a cut or a tap, prefer sounds under 2 s.
- `loop` = 1: seamless background bed, can be repeated under a whole scene.
- Whooshes and risers peak late: put the peak on the cut, not the start of the file.
- Impacts, clicks and foley peak early: put the start on the action.
- Effects usually sit 10 to 20 dB below the voice, ambiences 25 to 35 dB below.
- One sound per event. Do not repeat the same file more than twice in a row: take a close variant.

## Place them on a timeline

With the [PremiereCopilot MCP server](https://github.com/premierecopilot/premiere-pro-mcp) connected, import the files with `project_import_media`, then add them with `timeline_edit` on a free audio track. Setup for agents: https://www.premierecopilot.com/install.md
