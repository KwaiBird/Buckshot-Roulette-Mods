"""Apply the item placement hook compatibility adjustment."""

HOOKS = "Buckshot Roulette_windows/mod-hooks.zip"
GENERATOR = "addons/mod_loader/internal/mod_hook_preprocessor.gd"
ITEM_SCRIPT = "scripts/ItemManager.gd"
NEW_CALL = b"_ModLoaderHooks.call_hooks(vanilla_2830361153_SetIntakeFocus, [state], 3443694249)"
OLD_GENERATOR = b"\t\tvar method_arg_string_names_only := get_function_arg_name_string(method.args)"
NEW_GENERATOR = OLD_GENERATOR + (
    b"\n\t\t# Buckshot 16736575 omits this parameter from exported method metadata."
    b'\n\t\tif path == "res://scripts/ItemManager.gd" and method.name == "SetIntakeFocus" and method_arg_string_names_only.is_empty():'
    b'\n\t\t\tmethod_arg_string_names_only = "state"'
)


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError("Expected exactly one occurrence of the original code")
    return source.replace(old, new, 1)
