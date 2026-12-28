# Node Editor Switcher Blender Addon
[Node Editor Switcher Blender Extension Platform](https://extensions.blender.org/add-ons/node-editor-switcher/)
![alt text](Image/AddonDemo.webp)
## Overview
Add a pie menu, quick buttons, and shortcuts for switching between the different node editors.

## Features
### Pie Menu: 
Accessible in the Node Editor, the pie menu is an easy way to switch between different node editors with a single click.

![alt text](Image/PieMenu.png)

- Default keyboard shortcut: `E`
- You can customize this shortcut, choose which editors are shown, or turn the pie menu off in the addon preferences.

### Quick Buttons: 

The quick buttons are displayed in the node editor header. They are off by default: set `Quick Access Button` to `Left` or `Right` in the addon preferences to show them, and choose which editors to include.

![alt text](Image/QuickButtons.png)

### Keyboard Shortcuts: 

The number key shortcuts are off by default, because Blender uses the same keys for its viewer node shortcuts (`Ctrl` + number to assign, number to view). To use them, tick the checkbox next to each shortcut in the `Hotkey` section of the addon preferences.

- `1`: Geometry Node Editor
- `2`: Shader Node Editor
- `3`: World Node Editor
- `4`: Compositor Node Editor
- `5`: Line Style Node Editor

You can also customize these shortcuts in the addon preferences or in Blender's keymap settings.

## Installation version <=1.0.1
To install the Node Editor Pie addon, follow these steps:
1. Download the `node_editor_pie.zip` file available [here](https://github.com/Victor-IX/NodeEditorSwitcher/releases/latest).
2. In Blender, go to `Edit > Preferences > Add-ons`.
3. Click on `Install...` and select the downloaded `node_editor_pie.zip` file.
4. Enable the addon by ticking the checkbox next to "Node Editor Pie" in the add-ons list.

## Installation version >1.0.1
Version 1.0.2 and newer are only available on Blender 4.2+ with the [Extension package](https://extensions.blender.org) enabled, and the addon can be installed directly from Blender!

## Compatibility
- Blender version: 4.2 and above (4.0 and above for version 1.0.1 and older)

## License
This addon is licensed under the [GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.html). See the `LICENSE` file for more details.

---

Feel free to reach out if you have any questions, feedback, or suggestions!
