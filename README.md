# Buckshot Roulette – Item Placement Suggestions

[日本語](README.ja.md)

Version 1.0.1

**Item Placement Suggestions helps you keep matching items together on the table.** When you draw an item with the keyboard or a controller, the mod automatically highlights a suggested empty slot. You decide where the item goes.

If you already have an item of the same type, the mod prefers an empty slot beside it. For a new type, it looks for two adjacent empty slots and highlights one, leaving room for a matching item later.

## How to use

Confirm the highlighted slot to accept the suggestion, or move to another empty slot and confirm there.

Mouse placement uses the game's usual slot clicks. If you draw with the mouse and switch to the keyboard before placing the item, choose the slot manually. To get a suggestion on your next draw, use the keyboard or controller to draw it.

## Before you start

For Buckshot Roulette on Steam for Windows, build `16736575`. Supports single-player, including Double or Nothing. No Python, batch files or separate installer required.

Close the game. In your Steam library, right-click **Buckshot Roulette → Manage → Browse local files**. This opens the game folder. If you already have a compatible Godot Mod Loader (GML), skip to step 2. Updating a working installation of the mod is optional.

## 1. Set up GML once (new installations only)

1. Download `ModLoader-Self-Setup_7.0.1-WIN.zip` from [GML v7.0.1 release assets](https://github.com/GodotModding/godot-mod-loader/releases/tag/v7.0.1). **Extract the `addons` folder** into the game folder, alongside `Buckshot Roulette_windows`.
2. Use **Download raw file** on [the official fix](https://github.com/GodotModding/godot-mod-loader/blob/751d4600d87f3fb0fd5f0269d087d0ae6806a3c7/addons/mod_loader/internal/mod_hook_preprocessor.gd) to replace the newly extracted `addons/mod_loader/internal/mod_hook_preprocessor.gd`. This step applies to v7.0.1. Do not overwrite an existing loader installation or `override.cfg`.
3. In Steam, open **Properties → General → Launch Options**. Save any existing options, then set this single line for the first launch only.

```text
--script addons/mod_loader/mod_loader_setup.gd --setup-create-override-cfg --only-setup
```

4. Click **Play** in Steam and wait for setup to close. **Restore your previous launch options**, leaving the field empty if it was empty before. Check for `godot` in the game folder and `override.cfg` beside the EXE. No manual edits are needed.

## 2. Install the mod

1. Open `Buckshot Roulette_windows` and **create a folder named `mods` next to `Buckshot Roulette.exe`**. Setup may leave this folder missing. If it already exists, use it.
2. **Keep the Item Placement Suggestions ZIP intact** and place it in `mods`. The ZIP name below is an example.

```text
Buckshot Roulette/
├─ addons/mod_loader/
├─ godot/
└─ Buckshot Roulette_windows/
   ├─ Buckshot Roulette.exe
   ├─ override.cfg
   └─ mods/
      └─ BuckshotRouletteMod-ItemPlacement-1.0.1.zip
```

3. Click **Play** in Steam. If GML generates `mod-hooks.zip` and prompts you to restart, follow the prompt.
4. In single-player, draw an item with the keyboard or controller. Check that an empty slot is highlighted. Move to another empty slot and confirm. The item should go into the slot you chose.

## Update or remove

Close the game and move the old Item Placement ZIP out of the game folder. For an update, put the new ZIP in `mods`. Keep only one version there. Leave other mods, GML, `override.cfg` and `mod-hooks.zip` in place. To roll back, remove the new ZIP and restore the previous one.

## Troubleshooting

- If the game closes immediately, check that you removed the one-time setup options.
- If no slot is highlighted, check the ZIP location, restart the game and draw another item using the keyboard or controller.
- In `%APPDATA%\Godot\app_userdata\Buckshot Roulette\logs\modloader.log`, look for `Initializing -> BuckshotRouletteMod-ItemPlacement`. This means GML started initializing the mod. A directory lookup error for `res://mods-unpacked/` alone does not require extracting the ZIP.

## Development and verification

OpenAI Codex assisted with development. The mod author verified it in-game.

## Third-party credits

- **Godot Mod Loader 7.0.1** by the GodotModding contributors, under CC0 1.0. The setup above uses the upstream hook fix for this build. GML and the fix are downloaded separately. [GodotModding release and dependency archive](https://github.com/GodotModding/godot-mod-loader/releases/tag/v7.0.1) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)
- **JSON Schema Validator** by Sahedo and **Godot RE Tools (GDRE)** by bruvzg, both under the MIT License. Keep the license notices supplied with Godot Mod Loader 7.0.1. The validator supports loader metadata validation, and GDRE is a tool distributed with the loader. [Loader archive containing both components](https://github.com/GodotModding/godot-mod-loader/releases/tag/v7.0.1)

## License

Copyright 2026 KwaiBird

Item Placement Suggestions is licensed under the PolyForm Noncommercial License 1.0.0. See [LICENSE.txt](LICENSE.txt) for the license terms and [NOTICE.txt](NOTICE.txt) for the copyright notice.

Buckshot Roulette and its content remain the property of their respective rights holders. The components listed under Third-party credits are governed by their own licenses.
