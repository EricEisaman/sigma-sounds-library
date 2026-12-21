<p align="center">
  <a href="https://www.premierecopilot.com/en/sound-library?utm_source=github&utm_medium=sfx">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="media/wordmark-dark.png">
      <img src="media/wordmark-light.png" alt="PremiereCopilot" width="460">
    </picture>
  </a>
</p>

<p align="center">
  <a href="catalog.csv"><img src="https://img.shields.io/badge/sounds-{{SOUNDS_BADGE}}-00c97b" alt="{{SOUNDS}} sounds"></a>
  <a href="#categories"><img src="https://img.shields.io/badge/categories-{{CATEGORIES}}-0080ff" alt="{{CATEGORIES}} categories"></a>
  <img src="https://img.shields.io/badge/updated-{{DATE_BADGE}}-D97757" alt="Updated {{DATE}}">
  <a href="AGENTS.md"><img src="https://img.shields.io/badge/AI%20agents-ready-000000" alt="Ready for AI agents"></a>
  <a href="https://github.com/premierecopilot/sound-effects-library/stargazers"><img src="https://img.shields.io/github/stars/premierecopilot/sound-effects-library?style=flat&color=f5c518" alt="Stars"></a>
  <a href="https://discord.gg/WyBNCbZhBD"><img src="https://img.shields.io/badge/Discord-Join-5865F2?logo=discord&logoColor=white" alt="Discord"></a>
</p>

<h3 align="center">The free sound effects library for video editors and AI agents.</h3>

<p align="center">{{SOUNDS}} sounds, each with a text description, so Claude, ChatGPT, Codex, Cursor or Gemini can pick the right one without listening.</p>

<p align="center">
  <a href="{{ALL}}">Download all</a> ·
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
| **Everything** | [Download the full pack]({{ALL}}) (ZIP, {{SIZE}} MB) |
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

{{TABLE}}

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
