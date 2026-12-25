#!/usr/bin/env python3
"""Validate addons/ and plugins/ JSON files and regenerate bundle.json automatically."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ADDONS_DIR = ROOT / "addons"
PLUGINS_DIR = ROOT / "plugins"
BUNDLE_PATH = ROOT / "bundle.json"

VALID_TIERS = {"free", "freemium", "paid"}
VALID_CURSOR_MODES = {"off", "on", "outside-tv"}
VALID_PROTOCOLS = {"event-v1", "json-v1", "none"}

# Stable display order for built-in items; any new files append alphabetically.
ADDON_ORDER = ["catflix", "atlantic", "cuebox", "filimo", "namava", "filmnet", "sheyda"]
PLUGIN_ORDER = ["vidarium", "vidy", "cinelite"]


def normalize_tags(raw_tags, *, kind: str | None = None, cursor_mode: str | None = None, tier: str | None = None) -> list[str]:
    tags: list[str] = []
    seen: set[str] = set()

    def add(tag: str) -> None:
        t = str(tag).strip().lower()
        if t and t not in seen:
            seen.add(t)
            tags.append(t)

    if tier in VALID_TIERS:
        add(tier)

    if kind == "tv":
        add("tv support")
    elif kind == "page" and cursor_mode == "on":
        add("uses cursor")

    if isinstance(raw_tags, list):
        for t in raw_tags:
            t_low = str(t).strip().lower()
            # Never tag TV-supporting addons with "uses cursor".
            if kind == "tv" and t_low == "uses cursor":
                continue
            add(t_low)

    return tags


def validate_addon(path: Path, data: dict) -> dict:
    for field in ("type", "id", "name", "url"):
        if not data.get(field):
            raise ValueError(f"{path.name}: missing required field '{field}'")
    if data["type"] != "addon":
        raise ValueError(f"{path.name}: type must be 'addon'")
    if not str(data["url"]).startswith(("http://", "https://")):
        raise ValueError(f"{path.name}: url must start with http:// or https://")

    kind = data.get("kind", "page")
    if kind not in {"tv", "page"}:
        raise ValueError(f"{path.name}: kind must be 'tv' or 'page'")

    cursor_mode = data.get("cursorMode", "off")
    if cursor_mode not in VALID_CURSOR_MODES:
        raise ValueError(f"{path.name}: invalid cursorMode '{cursor_mode}'")

    tier = str(data.get("tier", "")).strip().lower()
    if tier and tier not in VALID_TIERS:
        raise ValueError(f"{path.name}: tier must be one of {sorted(VALID_TIERS)}")

    tags = normalize_tags(data.get("tags"), kind=kind, cursor_mode=cursor_mode, tier=tier or None)

    entry = {
        "id": str(data["id"]),
        "name": str(data["name"]),
        "kind": kind,
        "version": str(data.get("version", "1.0.0")),
        "url": f"addons/{path.name}",
        "cursorMode": cursor_mode,
        "tier": tier or "free",
        "tags": tags,
        "languages": data.get("languages", []),
        "requiresAccount": bool(data.get("requiresAccount", False)),
        "description": str(data.get("description") or data.get("sub") or ""),
    }
    if data.get("iconUrl"):
        raw_icon = str(data["iconUrl"])
        entry["iconUrl"] = raw_icon.lstrip("./").replace("../", "") if raw_icon.startswith("../") else raw_icon
    if data.get("color"):
        entry["color"] = str(data["color"]).strip().lower()
    return entry


def validate_plugin(path: Path, data: dict) -> dict:
    for field in ("type", "id", "name"):
        if not data.get(field):
            raise ValueError(f"{path.name}: missing required field '{field}'")
    if data["type"] != "plugin":
        raise ValueError(f"{path.name}: type must be 'plugin'")
    if not (data.get("movie") or data.get("tv") or data.get("anime")):
        raise ValueError(f"{path.name}: must define at least one route template (movie, tv, or anime)")

    protocol = data.get("protocol", "none")
    if protocol not in VALID_PROTOCOLS:
        raise ValueError(f"{path.name}: invalid protocol '{protocol}'")

    tier = str(data.get("tier", "free")).strip().lower()
    if tier not in VALID_TIERS:
        raise ValueError(f"{path.name}: tier must be one of {sorted(VALID_TIERS)}")

    tags = normalize_tags(data.get("tags"), tier=tier)

    return {
        "id": str(data["id"]),
        "name": str(data["name"]),
        "version": str(data.get("version", "1.0.0")),
        "url": f"plugins/{path.name}",
        "tier": tier,
        "tags": tags,
        "supportsAnime": bool(data.get("supportsAnime") and data.get("anime")),
        "languages": data.get("languages", []),
        "description": str(data.get("description", "")),
    }


def sort_key(order: list[str]):
    def _key(entry: dict) -> tuple[int, str]:
        try:
            return (order.index(entry["id"]), entry["id"])
        except ValueError:
            return (len(order), entry["id"])
    return _key


def build() -> int:
    addons: list[dict] = []
    seen_addon_ids: set[str] = set()
    for path in sorted(ADDONS_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        entry = validate_addon(path, data)
        if entry["id"] in seen_addon_ids:
            raise ValueError(f"Duplicate addon id: {entry['id']}")
        seen_addon_ids.add(entry["id"])
        addons.append(entry)

    plugins: list[dict] = []
    seen_plugin_ids: set[str] = set()
    for path in sorted(PLUGINS_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        entry = validate_plugin(path, data)
        if entry["id"] in seen_plugin_ids:
            raise ValueError(f"Duplicate plugin id: {entry['id']}")
        seen_plugin_ids.add(entry["id"])
        plugins.append(entry)

    addons.sort(key=sort_key(ADDON_ORDER))
    plugins.sort(key=sort_key(PLUGIN_ORDER))

    existing_version = "1.1.0"
    existing_updated = "2026-12-25"
    if BUNDLE_PATH.exists():
        old = json.loads(BUNDLE_PATH.read_text(encoding="utf-8"))
        existing_version = old.get("version", existing_version)
        existing_updated = old.get("updatedAt", existing_updated)

    bundle = {
        "type": "bundle",
        "id": "ebnkdesigns.default-bundle",
        "name": "Xenon Extensions Bundle",
        "version": existing_version,
        "updatedAt": existing_updated,
        "description": "Community collection of TV addons, web portals, and Xenon+ player plugins.",
        "addons": addons,
        "plugins": plugins,
    }

    BUNDLE_PATH.write_text(json.dumps(bundle, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Updated bundle.json with {len(addons)} addon(s) and {len(plugins)} plugin(s).")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(build())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
