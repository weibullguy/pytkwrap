# pylint: disable=missing-function-docstring
"""The pytkwrap font protocols module.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import Protocol

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk, Pango
from pytkwrap.gtk3.mixins import GTK3WidgetProperties


class _FontChooserHost(Protocol):
    """Protocol for Gtk.FontChooser implementors."""

    dic_handler_id: dict[str, int]
    dic_properties: GTK3WidgetProperties

    # pytkwrap-specific methods.
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...

    # Gtk3 API methods.
    def get_font_face(self) -> Pango.FontFace | None: ...
    def get_font_family(self) -> Pango.FontFamily | None: ...
    def get_font_features(self) -> str: ...
    def get_font_size(self) -> int: ...
    def set_font(self, font: str) -> None: ...
    def set_font_desc(self, font_desc: Pango.FontDescription) -> None: ...
    def set_font_map(self, font_map: Pango.FontMap | None) -> None: ...
    def set_language(self, language: str) -> None: ...
    def set_level(self, level: Gtk.FontChooserLevel) -> None: ...
    def set_preview_text(self, preview_text: str) -> None: ...
    def set_show_preview_entry(self, show_preview_entry: bool) -> None: ...
