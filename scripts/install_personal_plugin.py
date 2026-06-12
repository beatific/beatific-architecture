#!/usr/bin/env python3
"""Install the beatific-architecture plugin into a personal Codex marketplace."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path


PLUGIN_NAME = "beatific-architecture"


def build_parser() -> argparse.ArgumentParser:
    home = Path.home()
    source_default = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Install beatific-architecture as a personal Codex plugin."
    )
    parser.add_argument(
        "--source",
        default=str(source_default),
        help="Source plugin directory. Defaults to this script's plugin root.",
    )
    parser.add_argument(
        "--plugin-dir",
        default=str(home / ".codex" / "plugins" / PLUGIN_NAME),
        help="Destination plugin directory.",
    )
    parser.add_argument(
        "--marketplace",
        default=str(home / ".agents" / "plugins" / "marketplace.json"),
        help="Personal marketplace JSON path.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Replace an existing destination plugin directory.",
    )
    return parser


def ensure_plugin_source(source: Path) -> None:
    manifest = source / ".codex-plugin" / "plugin.json"
    skill = source / "skills" / PLUGIN_NAME / "SKILL.md"
    if not manifest.exists():
        raise SystemExit(f"Missing plugin manifest: {manifest}")
    if not skill.exists():
        raise SystemExit(f"Missing skill file: {skill}")


def copy_plugin(source: Path, destination: Path, force: bool) -> None:
    if source == destination:
        return
    if destination.exists():
        if not force:
            raise SystemExit(
                f"Destination already exists: {destination}\n"
                "Re-run with --force to replace it."
            )
        shutil.rmtree(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    ignore = shutil.ignore_patterns("__pycache__", ".DS_Store")
    shutil.copytree(source, destination, ignore=ignore)


def marketplace_entry(plugin_dir: Path) -> dict:
    return {
        "name": PLUGIN_NAME,
        "source": {
            "source": "local",
            "path": str(plugin_dir),
        },
        "policy": {
            "installation": "AVAILABLE",
            "authentication": "ON_INSTALL",
        },
        "category": "Productivity",
    }


def load_marketplace(path: Path) -> dict:
    if not path.exists():
        return {
            "name": "personal",
            "interface": {
                "displayName": "Personal",
            },
            "plugins": [],
        }
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    data.setdefault("name", "personal")
    data.setdefault("interface", {"displayName": "Personal"})
    data.setdefault("plugins", [])
    return data


def update_marketplace(path: Path, entry: dict) -> None:
    data = load_marketplace(path)
    plugins = data["plugins"]
    for index, plugin in enumerate(plugins):
        if plugin.get("name") == PLUGIN_NAME:
            plugins[index] = entry
            break
    else:
        plugins.append(entry)

    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
        file.write("\n")


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    source = Path(args.source).expanduser().resolve()
    destination = Path(args.plugin_dir).expanduser().resolve()
    marketplace = Path(args.marketplace).expanduser().resolve()

    ensure_plugin_source(source)
    copy_plugin(source, destination, args.force)
    update_marketplace(marketplace, marketplace_entry(destination))

    print(f"Installed plugin: {destination}")
    print(f"Updated marketplace: {marketplace}")
    print("Restart Codex, then install or enable the beatific-architecture plugin.")


if __name__ == "__main__":
    main()
