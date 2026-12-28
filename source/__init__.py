import bpy
import rna_keymap_ui
from bpy.props import EnumProperty, BoolProperty


class SwitchNodeEditorBase(bpy.types.Operator):
    bl_idname = ""
    bl_label = ""

    ui_type: str
    shader_type: str = ""

    @classmethod
    def poll(cls, context: bpy.types.Context) -> bool:
        """Check that the active area is a node editor."""
        return context.area is not None and context.area.type == "NODE_EDITOR"

    def execute(self, context):
        context.area.ui_type = self.ui_type
        if self.shader_type:
            context.space_data.shader_type = self.shader_type
        return {"FINISHED"}


class SwitchNodeEditor(SwitchNodeEditorBase):
    bl_idname = "node.switch_to_shader_editor"
    bl_label = "Switch to Shader Editor"
    ui_type = "ShaderNodeTree"
    shader_type = "OBJECT"


class SwitchWorldEditor(SwitchNodeEditorBase):
    bl_idname = "node.switch_to_world_editor"
    bl_label = "Switch to World Editor"
    ui_type = "ShaderNodeTree"
    shader_type = "WORLD"


class SwitchLineStyleEditor(SwitchNodeEditorBase):
    bl_idname = "node.switch_to_linestyle_editor"
    bl_label = "Switch to Line Style Editor"
    ui_type = "ShaderNodeTree"
    shader_type = "LINESTYLE"


class SwitchCompositorEditor(SwitchNodeEditorBase):
    bl_idname = "node.switch_to_compositor_editor"
    bl_label = "Switch to Compositor Editor"
    ui_type = "CompositorNodeTree"


class SwitchGeometryEditor(SwitchNodeEditorBase):
    bl_idname = "node.switch_to_geometry_editor"
    bl_label = "Switch to Geometry Editor"
    ui_type = "GeometryNodeTree"


class NODE_MT_NODE_PIE_Menu(bpy.types.Menu):
    bl_idname = "NODE_MT_NODE_PIE_Menu"
    bl_label = "Node Editor Pie Menu"

    @classmethod
    def poll(cls, context: bpy.types.Context) -> bool:
        """Check that the pie menu is enabled in the preferences."""
        return context.preferences.addons[__package__].preferences.pie_menu != "OFF"

    def draw(self, context):
        pref = context.preferences.addons[__package__].preferences
        pie = self.layout.menu_pie()

        for show, operator, text, icon in [
            (pref.show_pie_material, "node.switch_to_shader_editor", "Shader", "NODE_MATERIAL"),
            (pref.show_pie_world, "node.switch_to_world_editor", "World", "WORLD_DATA"),
            (pref.show_pie_geometry_nodes, "node.switch_to_geometry_editor", "Geometry", "GEOMETRY_NODES"),
            (pref.show_pie_compositor, "node.switch_to_compositor_editor", "Compositor", "NODE_COMPOSITING"),
            (pref.show_pie_line_style, "node.switch_to_linestyle_editor", "Line Style", "LINE_DATA"),
        ]:
            if show:
                pie.operator(operator, text=text, icon=icon)
            else:
                # Empty slot, keeps the other editors in the same direction
                pie.separator()


def switch_button(row, operator, icon, active=False):
    return row.operator(operator, text="", icon=icon, depress=active)


def draw_switch_buttons(self, context):
    pref = context.preferences.addons[__package__].preferences
    if pref.button_location != "OFF":
        layout = self.layout
        row = layout.row(align=True)
        area = context.area
        space_data = context.space_data

        buttons = []

        if pref.show_material:
            buttons.append(("ShaderNodeTree", "OBJECT", "node.switch_to_shader_editor", "NODE_MATERIAL"))
        if pref.show_world:
            buttons.append(("ShaderNodeTree", "WORLD", "node.switch_to_world_editor", "WORLD_DATA"))
        if pref.show_geometry_nodes:
            buttons.append(("GeometryNodeTree", "", "node.switch_to_geometry_editor", "GEOMETRY_NODES"))
        if pref.show_compositor:
            buttons.append(("CompositorNodeTree", "", "node.switch_to_compositor_editor", "NODE_COMPOSITING"))
        if pref.show_line_style:
            buttons.append(("ShaderNodeTree", "LINESTYLE", "node.switch_to_linestyle_editor", "LINE_DATA"))

        for ui_type, shader_type, operator, icon in buttons:
            active = area.ui_type == ui_type and (shader_type == "" or space_data.shader_type == shader_type)
            switch_button(row, operator, icon, active)


class Preferences(bpy.types.AddonPreferences):
    bl_idname = __package__

    button_location: EnumProperty(
        name="Quick Access Button",
        description="Location of the quick access buttons for switching between different node editors located in the header of the node editor",
        items=[
            ("OFF", "Off", "Do not display the button in the header"),
            ("LEFT", "Left", "Place the button on the left side of the UI"),
            ("RIGHT", "Right", "Place the button on the right side of the UI"),
        ],
        default="OFF",
        update=lambda self, context: update_header_buttons(),
    )  # type: ignore

    show_material: BoolProperty(
        name="Material",
        description="Show the material nodes in the node editor",
        default=True,
    )  # type: ignore

    show_world: BoolProperty(
        name="World",
        description="Show the world nodes in the node editor",
        default=True,
    )  # type: ignore

    show_line_style: BoolProperty(
        name="Line Style",
        description="Show the line style nodes in the node editor",
        default=False,
    )  # type: ignore

    show_geometry_nodes: BoolProperty(
        name="Geometry Nodes",
        description="Show the geometry nodes in the node editor",
        default=True,
    )  # type: ignore

    show_compositor: BoolProperty(
        name="Compositor",
        description="Show the compositor nodes in the node editor",
        default=True,
    )  # type: ignore
    
    show_pie_material: BoolProperty(
        name="Material",
        description="Show the material nodes in the node editor",
        default=True,
    )  # type: ignore

    show_pie_world: BoolProperty(
        name="World",
        description="Show the world nodes in the node editor",
        default=True,
    )  # type: ignore

    show_pie_line_style: BoolProperty(
        name="Line Style",
        description="Show the line style nodes in the node editor",
        default=False,
    )  # type: ignore

    show_pie_geometry_nodes: BoolProperty(
        name="Geometry Nodes",
        description="Show the geometry nodes in the node editor",
        default=True,
    )  # type: ignore

    show_pie_compositor: BoolProperty(
        name="Compositor",
        description="Show the compositor nodes in the node editor",
        default=True,
    )  # type: ignore

    pie_menu: EnumProperty(
        name="Pie Menu",
        description="Choose the pie menu to use for switching between different node editors",
        items=[
            ("ON", "On", "Enable the pie menu for switching between different node editors"),
            ("OFF", "Off", "Disable the pie menu for switching between different node editors"),
        ],
        default="ON",
    )  # type: ignore

    def draw(self, context):
        pref = context.preferences.addons[__package__].preferences

        layout = self.layout
        layout.row(align=True).prop(self, "button_location")

        if pref.button_location != "OFF":
            box = layout.box()
            box.label(text="Show Editor Button:")
            box.row(align=True).prop(self, "show_material")
            box.row(align=True).prop(self, "show_world")
            box.row(align=True).prop(self, "show_geometry_nodes")
            box.row(align=True).prop(self, "show_compositor")
            box.row(align=True).prop(self, "show_line_style")

        layout.row().prop(self, "pie_menu")

        if pref.pie_menu != "OFF":
            box = layout.box()
            box.label(text="Show Editor Pie Menu:")
            box.row(align=True).prop(self, "show_pie_material")
            box.row(align=True).prop(self, "show_pie_world")
            box.row(align=True).prop(self, "show_pie_geometry_nodes")
            box.row(align=True).prop(self, "show_pie_compositor")
            box.row(align=True).prop(self, "show_pie_line_style")

        box = layout.box()
        box.label(text="Hotkey")
        wm = context.window_manager
        kc = wm.keyconfigs.user
        km = kc.keymaps["Node Editor"]

        for operator in [
            "wm.call_menu_pie",
            "node.switch_to_geometry_editor",
            "node.switch_to_shader_editor",
            "node.switch_to_world_editor",
            "node.switch_to_compositor_editor",
            "node.switch_to_linestyle_editor",
        ]:
            kmi = find_keymap_item(km, operator)
            if kmi is None:
                continue
            box.context_pointer_set("keymap", km)
            rna_keymap_ui.draw_kmi([], kc, km, kmi, box, 0)


addon_keymaps = []


def find_keymap_item(km: bpy.types.KeyMap, operator: str) -> bpy.types.KeyMapItem | None:
    """Find the add-on shortcut of an operator.

    Args:
        km: Keymap to search.
        operator: Operator identifier.

    Returns:
        The shortcut, or None if the user removed it.
    """
    for kmi in km.keymap_items:
        if kmi.idname != operator:
            continue
        # Blender has its own pie menus in the Node Editor keymap
        if operator == "wm.call_menu_pie" and kmi.properties.name != NODE_MT_NODE_PIE_Menu.bl_idname:
            continue
        return kmi
    return None


def registerKeymaps():
    wm = bpy.context.window_manager
    if wm.keyconfigs.addon:
        km = wm.keyconfigs.addon.keymaps.get("Node Editor")
        if not km:
            km = wm.keyconfigs.addon.keymaps.new(name="Node Editor", space_type="NODE_EDITOR")

        for key, operator in [
            ("E", "wm.call_menu_pie"),
            ("ONE", "node.switch_to_geometry_editor"),
            ("TWO", "node.switch_to_shader_editor"),
            ("THREE", "node.switch_to_world_editor"),
            ("FOUR", "node.switch_to_compositor_editor"),
            ("FIVE", "node.switch_to_linestyle_editor"),
        ]:
            kmi = km.keymap_items.new(operator, key, "PRESS")
            if operator == "wm.call_menu_pie":
                kmi.properties.name = NODE_MT_NODE_PIE_Menu.bl_idname
            else:
                # Blender uses the number keys for viewer node shortcuts
                kmi.active = False
            addon_keymaps.append((km, kmi))


classes = (
    SwitchNodeEditor,
    SwitchCompositorEditor,
    SwitchWorldEditor,
    SwitchLineStyleEditor,
    SwitchGeometryEditor,
    NODE_MT_NODE_PIE_Menu,
    Preferences,
)


def unregisterKeymaps():
    for km, kmi in addon_keymaps:
        km.keymap_items.remove(kmi)
    addon_keymaps.clear()


def update_header_buttons():
    unregister_header_buttons()
    register_header_buttons()


def register_header_buttons():
    if bpy.context.preferences.addons[__package__].preferences.button_location == "LEFT":
        bpy.types.NODE_HT_header.prepend(draw_switch_buttons)
    else:
        bpy.types.NODE_HT_header.append(draw_switch_buttons)


def unregister_header_buttons():
    bpy.types.NODE_HT_header.remove(draw_switch_buttons)


def register():
    from bpy.utils import register_class

    for cls in classes:
        register_class(cls)
    register_header_buttons()
    registerKeymaps()


def unregister():
    unregisterKeymaps()
    unregister_header_buttons()
    from bpy.utils import unregister_class

    for cls in reversed(classes):
        unregister_class(cls)


if __name__ == "__main__":
    register()
