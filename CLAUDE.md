# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Node Editor Switcher is a Blender extension that adds a pie menu, header buttons and shortcuts to switch between node editors. It is published on [extensions.blender.org](https://extensions.blender.org/add-ons/node-editor-switcher/).

## Commands

`blender` is not on PATH. Use the full path of an installed Blender (4.2 or newer).

```sh
ruff check source/
ruff format source/
<blender.exe> --factory-startup -c extension validate ./source
<blender.exe> --factory-startup -c extension build --source-dir=./source --output-dir=./dist
```

- `--factory-startup` stops the user's other add-ons from loading and filling the output with their errors.
- `build.bat` runs the same build, but its Blender path is hardcoded to a 4.2.0 install and it writes the zip to the repo root. `dist/` is gitignored, the repo root is not.
- There are no automated tests. Test behavior in Blender with the extension installed.

## Architecture

All the code is in `source/__init__.py`. `source/blender_manifest.toml` holds the extension metadata and the release version; there is no `bl_info`. Only `source/` is packaged.

- **Operators**: each editor is a `SwitchNodeEditorBase` subclass that sets `ui_type`, plus `shader_type` for the editors that share `ShaderNodeTree` (`OBJECT`, `WORLD`, `LINESTYLE`).
- **Preferences lookup**: always use `context.preferences.addons[__package__]`. Extensions get a `bl_ext.<repo>.` package prefix, so a hardcoded name fails.
- **Header buttons**: `draw_switch_buttons` is prepended or appended to `NODE_HT_header`. The `button_location` update callback removes it and adds it again to change sides. For `OFF` it stays registered and draws nothing.
- **Keymaps**: `registerKeymaps` adds the shortcuts to the add-on keyconfig. The preferences panel draws the same entries from the *user* keyconfig, looked up by operator name, so that user edits are kept.

### Adding a node editor

The editor list is repeated in several places, and all of them need the new entry:

1. The operator class and the `classes` tuple
2. `NODE_MT_NODE_PIE_Menu.draw`
3. The `buttons` list in `draw_switch_buttons` (its `shader_type` must match the operator's, or the active button is not highlighted)
4. The `show_*` and `show_pie_*` properties, and their rows in `Preferences.draw`
5. The key list in `registerKeymaps` and the operator list in the Hotkey box of `Preferences.draw`
6. The shortcut list in `README.md`

## Commits

Commit automatically after each change, without asking, once the checks pass (`ruff check source/` and `extension validate`).

- Stage only your files, by path. Never `git add -A` or `git add .`. Leave the user's other uncommitted changes alone.
- One logical change per commit.
- Subject: short, lowercase, imperative, no period, for example `add line style node editor`.
- Add a body only for what the diff does not show: the reason, a constraint, a step to run. One or two lines, no implementation details.
- Do not push, amend, force, or create branches unless the user asks.
- Never use `--no-verify`. If a hook fails, fix the cause and make a new commit.

## Python Style

- Line length 120, formatted and linted with ruff (`ruff format`, `ruff check`).
- Python 3.11 syntax at most, the version bundled with Blender 4.2 (`blender_version_min`).
- Add type hints to function signatures.
- Docstrings: Google style and short. A one-line summary of what the function does, then one line per `Args:`, `Returns:` and `Raises:` entry. No explanation of how it works.
- Comments: minimal. Default to no comment and use clear names. At most one short line, only for what the code cannot show (a workaround, an ordering constraint). Never narrate the change.
