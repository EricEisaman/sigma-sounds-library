<p align="center">
  <a href="https://www.premierecopilot.com/en/sound-library?utm_source=github&utm_medium=sfx">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="media/wordmark-dark.png">
      <img src="media/wordmark-light.png" alt="PremiereCopilot" width="460">
    </picture>
  </a>
</p>

<p align="center">
  <a href="catalog.csv"><img src="https://img.shields.io/badge/sounds-7%2C075-00c97b" alt="7,075 sounds"></a>
  <a href="#categories"><img src="https://img.shields.io/badge/categories-22-0080ff" alt="22 categories"></a>
  <img src="https://img.shields.io/badge/updated-2026--12--21-D97757" alt="Updated 2026-12-21">
  <a href="AGENTS.md"><img src="https://img.shields.io/badge/AI%20agents-ready-000000" alt="Ready for AI agents"></a>
  <a href="https://github.com/premierecopilot/sound-effects-library/stargazers"><img src="https://img.shields.io/github/stars/premierecopilot/sound-effects-library?style=flat&color=f5c518" alt="Stars"></a>
  <a href="https://discord.gg/WyBNCbZhBD"><img src="https://img.shields.io/badge/Discord-Join-5865F2?logo=discord&logoColor=white" alt="Discord"></a>
</p>

<h3 align="center">The free sound effects library for video editors and AI agents.</h3>

<p align="center">7,075 sounds, each with a text description, so Claude, ChatGPT, Codex, Cursor or Gemini can pick the right one without listening.</p>

<p align="center">
  <a href="https://github.com/premierecopilot/sound-effects-library/releases/download/latest/sound-library.zip">Download all</a> ·
  <a href="#categories">Categories</a> ·
  <a href="#for-ai-agents">For AI agents</a> ·
  <a href="https://www.premierecopilot.com/en/sound-library?utm_source=github&utm_medium=sfx">Listen</a> ·
  <a href="https://github.com/premierecopilot/video-editing-skill">Video editing skill</a> ·
  <a href="https://github.com/premierecopilot/premiere-pro-mcp">MCP server</a> ·
  <a href="https://discord.gg/WyBNCbZhBD">Discord</a>
</p>

<p align="center">
  <a href="https://www.premierecopilot.com/en/sound-library?utm_source=github&utm_medium=sfx"><img src="media/hero.jpg" alt="Free sound effects library: whooshes, impacts, clicks and foley with their waveforms, next to a Premiere Pro timeline" width="100%"></a>
</p>

## Get the sounds

| | |
|---|---|
| **Everything** | [Download the full pack](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/sound-library.zip) (ZIP, 405 MB) |
| **One category** | Pick its ZIP in the [table below](#categories) |
| **A few sounds** | `python3 get.py "camera shutter"`, then `python3 get.py --save "Mechanical Camera Shutter Click"` |
| **In your editor** | [PremiereCopilot](https://www.premierecopilot.com/en/download?utm_source=github&utm_medium=sfx), the free panel for Premiere Pro and DaVinci Resolve: listen, search by meaning, add at the playhead in one click |

All files are MP3, 44.1 kHz, named after what you hear: `Gentle Paper Page Turn.mp3`.

## For AI agents

**Let your AI do it.** Paste this into any assistant that can run commands:

```
Read https://raw.githubusercontent.com/premierecopilot/sound-effects-library/main/AGENTS.md and add sound effects to my video.
```

The catalog is plain text: [`catalog.csv`](catalog.csv) has one line per sound (path, title, category, subcategory, duration, loop, description). An agent searches it, then downloads only the sounds it needs. [`get.py`](get.py) does both with Python alone, nothing to install.

To place the sounds on a real Premiere Pro or DaVinci Resolve timeline, add the [MCP server](https://github.com/premierecopilot/premiere-pro-mcp) and the [video editing skill](https://github.com/premierecopilot/video-editing-skill).

## Categories

| Category | Sounds | What you will find | Download |
|---|---|---|---|
| **[Whooshes & Swishes](categories/whooshes-swishes.md)** | 567 | Cloth & Paper · Deep & Heavy · Fast & Sharp · Metallic & Digital · Rising & Reverse · Soft & Airy | [ZIP,&nbsp;33&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/whooshes-swishes.zip) |
| **[Risers & Tension](categories/risers-tension.md)** | 213 | Build-Ups · Creaks & Strain · Downers · Reverse Swells · Tension & Drones | [ZIP,&nbsp;16&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/risers-tension.zip) |
| **[Impacts & Booms](categories/impacts-booms.md)** | 485 | Deep Booms · Drums & Taiko · Metal Hits · Stingers · Thuds & Slams | [ZIP,&nbsp;27&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/impacts-booms.zip) |
| **[Clicks & UI](categories/clicks-ui.md)** | 529 | Cameras & Devices · Digital Interface · Keyboard & Typing · Mouse & Buttons · Pops & Ticks | [ZIP,&nbsp;17&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/clicks-ui.zip) |
| **[Dings & Notifications](categories/dings-notifications.md)** | 216 | Alarms & Errors · Bells & Chimes · Coins & Cash · Notifications | [ZIP,&nbsp;10&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/dings-notifications.zip) |
| **[Glitches & Tech](categories/glitches-tech.md)** | 122 | Electricity · Glitches & Bits · Lasers & Scans · Robots & Sci-Fi · Static & Noise | [ZIP,&nbsp;6&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/glitches-tech.zip) |
| **[Magic & Sparkles](categories/magic-sparkles.md)** | 62 | Energy & Power-Ups · Sparkles & Shimmer · Spells & Teleports | [ZIP,&nbsp;3&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/magic-sparkles.zip) |
| **[Cartoon & Comedy](categories/cartoon-comedy.md)** | 107 | Boings & Bonks · Fails & Reactions · Pops & Plops · Squeaks & Rubber · Whistles & Horns | [ZIP,&nbsp;4&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/cartoon-comedy.zip) |
| **[Voices & Crowds](categories/voices-crowds.md)** | 109 | Applause & Cheers · Breaths & Sighs · Gasps & Reactions · Heartbeats · Laughs | [ZIP,&nbsp;7&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/voices-crowds.zip) |
| **[Footsteps](categories/footsteps.md)** | 338 | Grass, Leaves & Snow · Gravel, Sand & Dirt · Runs & Jumps · Stone & Concrete · Wet Steps · Wood & Stairs | [ZIP,&nbsp;19&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/footsteps.zip) |
| **[Cloth & Body Moves](categories/cloth-body-moves.md)** | 578 | Fabric Rustles · Hair & Beauty · Hands & Skin · Leather · Straps & Jewelry | [ZIP,&nbsp;23&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/cloth-body-moves.zip) |
| **[Paper & Writing](categories/paper-writing.md)** | 451 | Cardboard & Boxes · Cards, Tape & Stamps · Pages & Books · Pens & Writing · Sheets, Folds & Tears | [ZIP,&nbsp;18&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/paper-writing.zip) |
| **[Objects & Doors](categories/objects-doors.md)** | 1,016 | Bags & Zippers · Doors & Locks · Drops & Breaks · Glass & Ceramic · Metal Objects · Plastic & Packaging · Wood & Furniture | [ZIP,&nbsp;42&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/objects-doors.zip) |
| **[Tools & Machines](categories/tools-machines.md)** | 445 | Gears & Clocks · Hand Tools · Heavy Metalwork · Motors & Machines · Power Tools | [ZIP,&nbsp;22&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/tools-machines.zip) |
| **[Vehicles](categories/vehicles.md)** | 185 | Bikes & Motorbikes · Cars & Engines · Doors, Keys & Parts · Pass-Bys · Planes & Drones · Tires & Skids · Trains, Boats & Horns | [ZIP,&nbsp;13&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/vehicles.zip) |
| **[Weapons & Fights](categories/weapons-fights.md)** | 120 | Blades & Arrows · Explosions & Fireworks · Gunshots · Punches & Slaps · Weapon Handling | [ZIP,&nbsp;6&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/weapons-fights.zip) |
| **[Food & Drinks](categories/food-drinks.md)** | 342 | Bites & Crunches · Cooking & Sizzling · Cutting & Chopping · Dishes & Cutlery · Drinks & Pouring · Ingredients & Mixing | [ZIP,&nbsp;16&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/food-drinks.zip) |
| **[Sports & Games](categories/sports-games.md)** | 121 | Balls · Bats & Rackets · Board Games & Dice · Gym & Moves | [ZIP,&nbsp;5&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/sports-games.zip) |
| **[Water & Liquids](categories/water-liquids.md)** | 188 | Bubbles & Underwater · Drips & Drops · Mud & Thick Liquids · Pours & Taps · Splashes · Streams & Waves | [ZIP,&nbsp;11&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/water-liquids.zip) |
| **[Nature & Weather](categories/nature-weather.md)** | 156 | Fire · Leaves & Branches · Rain & Thunder · Rocks & Earth · Snow & Ice · Wind | [ZIP,&nbsp;8&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/nature-weather.zip) |
| **[Animals](categories/animals.md)** | 78 | Birds & Wings · Dogs & Cats · Horses & Farm · Insects · Wild & Monsters | [ZIP,&nbsp;4&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/animals.zip) |
| **[Ambiences](categories/ambiences.md)** | 647 | Crowds & Venues · Dark & Cinematic · Hums & Machines · Nature · Rooms & Offices · Streets & Cities · Water & Rain | [ZIP,&nbsp;96&nbsp;MB](https://github.com/premierecopilot/sound-effects-library/releases/download/latest/ambiences.zip) |

Click a category to read every sound in it.

## Updates

The library grows every day. This repository checks for new sounds each morning, then updates the catalog and the ZIP files. The download links never change.

## FAQ

**Where do the sounds come from?** They are generated with AI by Auto SFX, the PremiereCopilot tool that adds sound effects to an edit, then titled, described and sorted.

**Do I need an account?** No. Nothing here needs an account or an API key.

**Does it work with my editor?** Yes. The files are regular MP3s: Premiere Pro, DaVinci Resolve, Final Cut Pro, CapCut, After Effects, ffmpeg, Remotion.

**Can the sounds be placed for me?** Yes. [Auto SFX](https://www.premierecopilot.com/en/auto-sfx?utm_source=github&utm_medium=sfx) watches your edit, picks the sounds and places each one on the right moment.

## License

The scripts are MIT licensed. The license of the sounds will be written here before the first public release.

## Links

| | |
|---|---|
| Website | [premierecopilot.com](https://www.premierecopilot.com/en?utm_source=github&utm_medium=sfx) · [davinciclaude.com](https://www.davinciclaude.com/en?utm_source=github&utm_medium=sfx) |
| Sound Library | [premierecopilot.com/sound-library](https://www.premierecopilot.com/en/sound-library?utm_source=github&utm_medium=sfx) |
| MCP server | [premierecopilot/premiere-pro-mcp](https://github.com/premierecopilot/premiere-pro-mcp) |
| Video editing skill | [premierecopilot/video-editing-skill](https://github.com/premierecopilot/video-editing-skill) |
| Panel installer | [premierecopilot/premierecopilot](https://github.com/premierecopilot/premierecopilot) |
| YouTube | [@PremiereGPT](https://www.youtube.com/@PremiereGPT) |
| Instagram | [@premierecopilot](https://www.instagram.com/premierecopilot) |
| X | [@premierecopilot](https://x.com/premierecopilot) |
| Discord | [Join the community](https://discord.gg/WyBNCbZhBD) |
| Support | admin@premierecopilot.com |

Built by [PremiereCopilot](https://www.premierecopilot.com/en?utm_source=github&utm_medium=sfx). Premiere Pro is a trademark of Adobe Inc. DaVinci Resolve is a trademark of Blackmagic Design.
