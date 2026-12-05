# pylint: disable=missing-function-docstring
"""The pytkwrap icon protocols module.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import Protocol

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gio, Gtk
from pytkwrap.gtk3.mixins import GTK3WidgetProperties


class _IconThemeHost(Protocol):
    """Protocol for GTK3IconTheme host classes."""

    dic_handler_id: dict[str, int]
    dic_properties: GTK3WidgetProperties

    # pytkwrap-specific methods.
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    def do_get_icon(
        self,
        icons: list[str],
        size: int,
        flags: Gtk.IconLookupFlags,
        scale: int = 0,
        gicon: Gio.Icon | None = None,
    ) -> Gtk.IconInfo: ...
    @staticmethod
    def do_get_icon_info(icon: Gtk.IconInfo) -> dict[str, bool | int | str | None]: ...

    # pytkwrap-specific managed attributes.
    @property
    def contexts(self) -> list[str]: ...
    @property
    def example_icon_name(self) -> str | None: ...

    # Gtk3 API methods.
    def choose_icon(self, icons: list[str], size: int, flags: Gtk.IconLookupFlags): ...
    def choose_icon_for_scale(
        self, icons: list[str], size: int, scale: int, flags: Gtk.IconLookupFlags
    ): ...
    def get_custom_theme(self) -> str | None: ...
    def get_example_icon_name(self) -> str | None: ...
    def list_contexts(self) -> list[str]: ...
    def lookup_by_gicon_for_scale(
        self, gicon: Gio.Icon, size: int, scale: int, flags: Gtk.IconLookupFlags
    ) -> Gtk.IconInfo: ...
    def lookup_by_gicon(
        self, gicon: Gio.Icon, size: int, flags: Gtk.IconLookupFlags
    ) -> Gtk.IconInfo: ...
    def lookup_icon(self, icon: str, size: int, flags: Gtk.IconLookupFlags): ...
    def lookup_icon_for_scale(
        self, icon: str, size: int, scale: int, flags: Gtk.IconLookupFlags
    ): ...
    def set_custom_theme(self, theme_name: str | None) -> None: ...
    def set_screen(self, screen: object | None) -> None: ...
    def set_search_path(self, search_path: list[str] | None) -> None: ...
