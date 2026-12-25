# Xenon Extensions Guide

Learn how to create **addons**, **plugins**, and **bundles** for [Project Xenon](https://github.com/ebnkdesigns/project-xenon).

---

## Concepts

| Type | Folder | Purpose |
| :--- | :--- | :--- |
| **Addon** (`"type": "addon"`) | `addons/*.json` | Launcher portal tile (either a TV-friendly site or a desktop web page). |
| **Plugin** (`"type": "plugin"`) | `plugins/*.json` | Video player definition used inside **Xenon+**. |
| **Bundle** (`"type": "bundle"`) | `bundle.json` | Master index listing addons and plugins so users can pick what to install in Xenon. |

> Xenon's **Addons & Plugins** manager only accepts **`bundle.json`** URLs.

---

## Standard Tags

Xenon shows tag pills in the bundle picker and installed lists so users immediately know what each entry offers:

| Tag | Meaning |
| :--- | :--- |
| `free` | Free to use |
| `freemium` | Free tier / select titles available; subscription unlocks full catalog |
| `paid` | Requires a paid subscription |
| `tv support` | Dedicated TV / D-pad remote interface (`"kind": "tv"`) |
| `uses cursor` | Desktop web page that enables the remote cursor by default (**never** used on `tv support` addons) |
| `movies`, `series`, `anime`, `resume`, `persian` | Optional content & feature descriptors |

---

## Creating an Addon (`addons/<id>.json`)

```json
{
  "type": "addon",
  "id": "example-tv",
  "name": "Example TV",
  "sub": "Short tagline shown on the tile",
  "description": "Longer description shown inside the bundle picker.",
  "kind": "tv",
  "version": "1.0.0",
  "author": "your-name",
  "homepage": "https://example.com/",
  "url": "https://tv.example.com/",
  "zoom": 1.0,
  "cursorMode": "off",
  "icon": "fa-solid fa-tv",
  "tier": "freemium",
  "tags": ["freemium", "tv support", "movies", "series"],
  "languages": ["en"],
  "regions": ["global"],
  "features": ["movies", "series", "tv-layout", "remote-dpad"],
  "requiresAccount": true,
  "updatedAt": "2026-12-25",
  "notes": "Optional extra details for users.",
  "theme": {
    "bg": "linear-gradient(145deg, #1b3b6f 0%, #0d1d3a 100%)",
    "fg": "#edf4ff",
    "sub": "#a8c6f7",
    "chipBg": "#cfe2ff",
    "chipFg": "#0c2247",
    "ring": "#6ea8ff"
  }
}
```

### Addon Field Reference

| Field | Required | Values / Notes |
| :--- | :---: | :--- |
| `type` | Yes | Must be `"addon"`. |
| `id` | Yes | Unique lowercase slug (e.g. `catflix`, `my-site`). |
| `name` | Yes | Display title. |
| `url` | Yes | Launch URL (`http://` or `https://`). Prefer the TV UI URL when available. |
| `kind` | Yes | `"tv"` (TV/remote friendly) or `"page"` (desktop web page). |
| `zoom` | No | Native WebView zoom factor (default `1.0`). |
| `cursorMode` | No | `"off"`, `"on"`, or `"outside-tv"` (turns cursor on automatically when leaving `/tv/`). |
| `icon` | No | Any bundled Font Awesome 6 class (e.g. `"fa-solid fa-film"`) or `"cat-head"`. |
| `tier` | No | `"free"`, `"freemium"`, or `"paid"`. |
| `tags` | No | Array of lowercase tags (see [Standard Tags](#standard-tags)). |
| `theme` | No | Launcher tile colors: `bg`, `fg`, `sub`, `chipBg`, `chipFg`, `ring`. |
| `sub` | No | Short subtitle on the launcher tile. |
| `description` | No | Description shown in the bundle picker. |
| `languages` / `regions` / `features` | No | Helpful metadata arrays. |
| `requiresAccount` | No | `true` if users must sign in. |
| `author` / `homepage` / `updatedAt` / `notes` | No | Attribution and maintenance metadata. |

---

## Creating a Plugin (`plugins/<id>.json`)

```json
{
  "type": "plugin",
  "id": "example-player",
  "name": "Example Player",
  "description": "Short summary of the player.",
  "version": "1.0.0",
  "author": "your-name",
  "homepage": "https://player.example.com",
  "origins": ["https://player.example.com"],
  "allow": "autoplay *; fullscreen *; encrypted-media; picture-in-picture",
  "protocol": "none",
  "supportsAnime": false,
  "movie": "https://player.example.com/movie/{tmdbId}",
  "tv": "https://player.example.com/tv/{tmdbId}/{season}/{episode}",
  "anime": "https://player.example.com/anime/{anilistId}/{episode}",
  "progressParam": "t",
  "tier": "free",
  "tags": ["free", "movies", "series"],
  "features": ["movies", "series"],
  "languages": ["en"],
  "updatedAt": "2026-12-25",
  "notes": "Optional notes about events or limitations."
}
```

### Supported URL Placeholders

- `{tmdbId}` — TMDB movie or TV ID
- `{anilistId}` — AniList ID (for `anime` route)
- `{season}` — Season number
- `{episode}` — Episode number
- `{color}` — Accent hex without `#` (`11a8a4`)

### Supported Player Protocols

- `"event-v1"` — `postMessage` event-based playback/progress protocol
- `"json-v1"` — `postMessage` JSON progress protocol
- `"none"` — Plain embed player (no external events required)

---

## Auto-Generating `bundle.json`

You never have to edit `bundle.json` by hand! Run:

```bash
python3 scripts/build-bundle.py
```

The script validates every file in `addons/` and `plugins/`, checks for duplicate IDs, enforces tag rules (e.g. never putting `uses cursor` on `tv support` addons), and rewrites `bundle.json`.

A GitHub Action (`.github/workflows/update-bundle.yml`) also runs this script automatically on pushes and pull requests touching `addons/` or `plugins/`.

---

## Hosting Your Own Bundle

1. Fork this repository (or create your own repo with `addons/`, `plugins/`, and `scripts/build-bundle.py`).
2. Add or edit JSON files inside `addons/` and `plugins/`.
3. Run `python3 scripts/build-bundle.py` (or let GitHub Actions update `bundle.json`).
4. Paste your raw `bundle.json` URL inside Xenon's **Addons & Plugins** page:
   ```text
   https://raw.githubusercontent.com/<user>/<repo>/main/bundle.json
   ```

---

## Requesting an Addon or Plugin

Don't want to write JSON? Open an issue using our templates:

- [Request an Addon](https://github.com/ebnkdesigns/xenon-extensions/issues/new?template=addon-request.yml)
- [Request a Plugin](https://github.com/ebnkdesigns/xenon-extensions/issues/new?template=plugin-request.yml)
