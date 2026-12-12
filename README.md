# Buckshot Roulette – Item Placement Suggestions

[日本語](README.ja.md)

Version 1.0

The mod suggests an empty slot when you draw an item with the keyboard or a controller. Confirm the highlighted slot or move to another empty slot before placing the item. When possible, the mod suggests a slot next to an item of the same type. For a new type, it prefers a slot with an empty space beside it so you can group matching items later.

Mouse placement uses the game's usual slot clicks. If you draw with the mouse and switch to the keyboard before placing the item, choose the slot manually. To get a suggestion on your next draw, use the keyboard or controller to draw it.

## Requirements

- Buckshot Roulette on Steam for Windows, Build ID `16736575`. Supports single-player, including Double or Nothing.
- Python 3.10 or later, available as `python` on the command line. [Download Python for Windows](https://www.python.org/downloads/windows/)
- At least 1 GB of free space on the drive where the game is installed.
- `ModLoader-Self-Setup_7.0.1-WIN.zip` from the GodotModding release assets. [Godot Mod Loader 7.0.1](https://github.com/GodotModding/godot-mod-loader/releases/tag/v7.0.1)

## Install

1. Close the game. In your Steam Library, right-click **Buckshot Roulette** and choose **Manage → Browse local files**.
2. Extract the contents of the Item Placement Suggestions distribution ZIP directly into the folder Steam opens. `Install-ItemPlacement.cmd` should be next to the `Buckshot Roulette_windows` folder. Include the `ItemPlacement-Source` folder. The installer builds the mod ZIP for the loader from its three files.
3. Put `ModLoader-Self-Setup_7.0.1-WIN.zip` next to `Install-ItemPlacement.cmd`. Leave the loader ZIP as a ZIP file.
4. Double-click `Install-ItemPlacement.cmd`. Wait for `Item Placement: install OK`.
5. Start the game with **Play** in Steam. If you see a restart prompt, close the game and launch it again from Steam. In single-player, draw an item with the keyboard or controller when the item case appears. The suggested slot should be highlighted.

## Build the release ZIP from source

From the repository root, run `python -B tools/package.py` with Python 3.10 or later. This creates `out/BuckshotRoulette-Item-Placement-Suggestions-v1.0.zip`. Follow the installation steps above using that ZIP. The game and the Godot Mod Loader archive are only needed for installation.

## Update or remove

Close the game and open PowerShell in the folder Steam opened in step 1. For an update, first extract the entire new distribution ZIP into the same folder, replacing the previous installer and source files. Then run the update command below. The installer ignores any old `BuckshotRouletteMod-ItemPlacement.zip` beside the launcher. Updates use the same mod ID and supported game build.

| Action | Command |
| --- | --- |
| Update the mod | `python -B .\install_item_placement.py update --game-root .` |
| Remove the mod and keep the loader and generated hooks | `python -B .\install_item_placement.py remove --game-root .` |
| Remove the mod and the loader installed by this script | `python -B .\install_item_placement.py uninstall --game-root .` |

Use `remove` if other mods share the loader. After removal, you can delete the installer files, `ItemPlacement-Source` folder, and ZIPs you placed in the game folder. The script leaves game saves and local logs in place.

## Troubleshooting

If the mod does not work after restarting from Steam, double-click `Check-ItemPlacement-Hooks.cmd`. This optional check reports whether the game's first launch generated the two hooks the mod uses. Run it after the first Steam launch. For startup or item placement errors, see `%APPDATA%\Godot\app_userdata\Buckshot Roulette\logs\modloader.log`.

## Development and verification

OpenAI Codex assisted with development. The mod author verified it in-game.

## Third-party credits

- **Godot Mod Loader 7.0.1** by the GodotModding contributors, under CC0 1.0. The installer applies a compatibility fix to hook generation for this game build. [GodotModding release and dependency archive](https://github.com/GodotModding/godot-mod-loader/releases/tag/v7.0.1) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)
- **JSON Schema Validator** by Sahedo and **Godot RE Tools (GDRE)** by bruvzg, both under the MIT License. The installer preserves the license notices in the copies supplied with Godot Mod Loader 7.0.1. The validator supports loader metadata validation, and GDRE is a tool distributed with the loader. [Loader archive containing both components](https://github.com/GodotModding/godot-mod-loader/releases/tag/v7.0.1)

## License

Copyright 2026 KwaiBird

Item Placement Suggestions is licensed under the PolyForm Noncommercial License 1.0.0. See [LICENSE.txt](LICENSE.txt) for the license terms and [NOTICE.txt](NOTICE.txt) for the copyright notice.

Buckshot Roulette and its content remain the property of their respective rights holders. The components listed under Third-party credits are governed by their own licenses.
