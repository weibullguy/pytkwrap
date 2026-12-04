EXPECTED_FONTCHOOSER_HANDLER_IDS = {
    "font-activated": -1,
}
EXPECTED_FONTCHOOSER_METHODS = [
    "get_font",
    "get_font_desc",
    "get_font_face",
    "get_font_family",
    "get_font_features",
    "get_font_map",
    "get_font_size",
    "get_language",
    "get_level",
    "get_preview_text",
    "get_show_preview_entry",
    "set_font",
    "set_font_desc",
    "set_font_map",
    "set_language",
    "set_level",
    "set_preview_text",
    "set_show_preview_entry",
]
EXPECTED_FONTCHOOSER_PROPERTIES = {
    "font": "Sans 10",
    "font_desc": None,
    "font_features": "",
    "font_map": None,
    "language": "",
    "level": 3,
    "preview_text": "The quick brown fox jumps over the lazy dog.",
    "show_preview_entry": True,
}

EXPECTED_FONTBUTTON_ATTRIBUTES = {
    "default_value": "Sans 10",
    "edit_signal": "font-set",
}
EXPECTED_FONTBUTTON_HANDLER_IDS = {"font-activated": -1, "font-set": -1}
EXPECTED_FONTBUTTON_METHODS = [
    "get_show_size",
    "get_show_style",
    "get_title",
    "get_use_font",
    "get_use_size",
    "set_show_size",
    "set_show_style",
    "set_title",
    "set_use_font",
    "set_use_size",
]
EXPECTED_FONTBUTTON_PROPERTIES = {
    "font": "Sans 10",
    "font_desc": None,
    "font_features": "",
    "font_map": None,
    "language": "",
    "level": 3,
    "preview_text": "The quick brown fox jumps over the lazy dog.",
    "show_preview_entry": True,
    "show_size": True,
    "show_style": True,
    "title": "Pick a Font",
    "use_font": False,
    "use_size": False,
}

EXPECTED_FONTCHOOSERDIALOG_PROPERTIES = {"title": "Choose a Font"}
