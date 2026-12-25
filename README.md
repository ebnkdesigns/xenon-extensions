# Xenon Extensions

Bundle of **addons** (TV & web portals) and **plugins** (**Xenon+** video players) for [Project Xenon](https://github.com/ebnkdesigns/project-xenon).

## Structure

- `bundle.json` — Master index listing every addon and plugin so users can pick which ones to install.
- `addons/` — Portal addons shown on the Xenon launcher:
  - `catflix.json` — TV-supporting portal (`catflix.mov/tv`, cursor auto-enables outside `/tv/`)
  - `atlantic.json` — TV-supporting portal (`atlantic.bz/tv`, cursor auto-enables outside `/tv/`)
  - `cuebox.json` — Web page portal (`cuebox.tv`, `130%` zoom, cursor on by default)
- `plugins/` — Player plugins used inside **Xenon+**:
  - `vidarium.json` — Movies, series, and anime
  - `vidy.json` — Movies, series, and anime
  - `cinelite.json` — Movies and series

## How to Install in Xenon

Open **Addons & Plugins** in Xenon and paste:

```text
https://raw.githubusercontent.com/ebnkdesigns/xenon-extensions/main/bundle.json
```

Choose whichever addons and plugins you want, or paste any individual file URL from `addons/` or `plugins/`.

## Credits

- **Catflix** — [catflix.mov/tv](https://catflix.mov/tv)
- **Atlantic** — [atlantic.bz/tv](https://atlantic.bz/tv)
- **CueBox** — [cuebox.tv](https://cuebox.tv/)
- **Vidarium** — [vidarium.st](https://vidarium.st)
- **Vidy** — [vidy.st](https://www.vidy.st)
- **CineLite** — [embed.cinelite.st](https://embed.cinelite.st)

## License

MIT License — see [LICENSE](LICENSE).
