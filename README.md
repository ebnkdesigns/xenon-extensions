# Xenon Extensions

Bundle of **addons** (TV & web portals) and **plugins** (**Xenon+** video players) for [Project Xenon](https://github.com/QuarkLabsHQ/project-xenon).

## Install in Xenon

Open **Addons & Plugins** in Xenon and paste:

```text
https://raw.githubusercontent.com/QuarkLabsHQ/xenon-extensions/main/bundle.json
```

Choose whichever addons and plugins you want — tags in the picker tell you which ones are `free`, `freemium`, `paid`, `tv support`, or `uses cursor`.

## Included Addons (`addons/`)

| Addon | Tags | URL |
| :--- | :--- | :--- |
| **Catflix** | `free` · `tv support` · `movies` · `series` | [catflix.mov/tv](https://catflix.mov/tv) |
| **Atlantic** | `free` · `tv support` · `movies` · `series` | [atlantic.bz/tv](https://atlantic.bz/tv) |
| **CueBox** | `free` · `uses cursor` · `movies` · `series` · `anime` | [cuebox.tv](https://cuebox.tv/) |
| **Filimo** | `freemium` · `tv support` · `persian` | [tv.filimo.com](https://tv.filimo.com/) |
| **Namava** | `freemium` · `tv support` · `persian` | [tv.namava.ir](https://tv.namava.ir/) |
| **Filmnet** | `paid` · `tv support` · `persian` | [tv.filmnet.ir](https://tv.filmnet.ir/) |
| **Sheyda** | `paid` · `tv support` · `persian` | [tv.sheyda.ir](https://tv.sheyda.ir/) |

## Included Plugins (`plugins/`)

| Plugin | Tags | Routes |
| :--- | :--- | :--- |
| **Vidarium** | `free` · `movies` · `series` · `anime` · `resume` | [vidarium.st](https://vidarium.st) |
| **Vidy** | `free` · `movies` · `series` · `anime` · `resume` | [vidy.st](https://www.vidy.st) |
| **CineLite** | `free` · `movies` · `series` | [embed.cinelite.st](https://embed.cinelite.st) |

## Create Your Own or Request One

- **Authoring Guide:** Read **[GUIDE.md](https://github.com/QuarkLabsHQ/project-xenon/blob/main/GUIDE.md)** in the Project Xenon repository to learn how to create addons, plugins, and custom bundles.
- **Auto-bundle script:** Run `python3 scripts/build-bundle.py` after adding or editing files in `addons/` or `plugins/`. GitHub Actions (`.github/workflows/update-bundle.yml`) also validates and rebuilds `bundle.json` automatically on every push.
- **Request an Addon:** [Open an addon request](https://github.com/QuarkLabsHQ/xenon-extensions/issues/new?template=addon-request.yml)
- **Request a Plugin:** [Open a plugin request](https://github.com/QuarkLabsHQ/xenon-extensions/issues/new?template=plugin-request.yml)

## Credits

- **Catflix** — [catflix.mov/tv](https://catflix.mov/tv)
- **Atlantic** — [atlantic.bz/tv](https://atlantic.bz/tv)
- **CueBox** — [cuebox.tv](https://cuebox.tv/)
- **Filimo** — [tv.filimo.com](https://tv.filimo.com/)
- **Namava** — [tv.namava.ir](https://tv.namava.ir/)
- **Filmnet** — [tv.filmnet.ir](https://tv.filmnet.ir/)
- **Sheyda** — [tv.sheyda.ir](https://tv.sheyda.ir/)
- **Vidarium** — [vidarium.st](https://vidarium.st)
- **Vidy** — [vidy.st](https://www.vidy.st)
- **CineLite** — [embed.cinelite.st](https://embed.cinelite.st)

## License

MIT License — see [LICENSE](LICENSE).
