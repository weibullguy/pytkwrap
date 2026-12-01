# pylint: disable=missing-function-docstring
"""The pytkwrap file protocols module.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import Protocol

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gio, Gtk
from pytkwrap.gtk3.mixins import GTK3WidgetProperties


# pylint: disable=too-many-public-methods
# ruff: disable[PLR0904]
class _FileChooserHost(Protocol):
    """Methods the mixin expects the concrete widget to provide."""

    dic_handler_id: dict[str, int]
    dic_properties: GTK3WidgetProperties

    # pytkwrap-specific methods.
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    def do_get_current_folder(
        self,
        as_file: bool = False,
        as_uri: bool = False,
    ) -> Gio.File | str | None: ...
    def do_get_file(
        self,
        as_file: bool = False,
        as_preview: bool = False,
        as_uri: bool = False,
    ) -> Gio.File | str | None: ...
    def do_select_file(
        self,
        filename: Gio.File | str,
        as_file: bool = False,
        as_uri: bool = False,
    ) -> bool: ...
    def do_set_current_folder(
        self,
        folder: Gio.File | str,
        as_file: bool = False,
        as_uri: bool = False,
    ) -> bool: ...
    def do_set_file(
        self,
        filename: Gio.File | str,
        as_file: bool = False,
        as_uri: bool = False,
    ) -> bool: ...
    def do_unselect_file(
        self,
        filename: Gio.File | str,
        as_file: bool = False,
        as_uri: bool = False,
    ) -> bool: ...

    # pytkwrap-specific managed attributes.
    @property
    def filters(self) -> list[Gtk.FileFilter]: ...

    # Gtk3 API methods.  Some of these are inherited from Gtk.FileChooser.
    def get_current_folder_file(self) -> Gio.File: ...
    def get_current_folder_uri(self) -> str: ...
    def get_current_folder(self) -> str: ...
    def get_file(self) -> Gio.File: ...
    def get_filename(self) -> str: ...
    def get_preview_file(self) -> Gio.File: ...
    def get_preview_filename(self) -> str: ...
    def get_preview_uri(self) -> str: ...
    def get_uri(self) -> str: ...
    def list_filters(self) -> list[Gtk.FileFilter]: ...
    def select_file(self, file: Gio.File | str) -> bool: ...
    def select_filename(self, filename: Gio.File | str) -> bool: ...
    def select_uri(self, uri: Gio.File | str) -> bool: ...
    def set_action(self, action: Gtk.FileChooserAction) -> None: ...
    def set_create_folders(self, create_folders: bool) -> None: ...
    def set_current_folder(self, filename: Gio.File | str) -> bool: ...
    def set_current_folder_file(self, file: Gio.File | str) -> bool: ...
    def set_current_folder_uri(self, uri: Gio.File | str) -> bool: ...
    def set_do_overwrite_confirmation(
        self,
        do_overwrite_confirmation: bool,
    ) -> None: ...
    def set_extra_widget(self, extra_widget: Gtk.Widget) -> None: ...
    def set_file(self, file: Gio.File | str) -> bool: ...
    def set_filename(self, filename: Gio.File | str) -> bool: ...
    def set_filter(self, filt: Gtk.FileFilter) -> None: ...
    def set_local_only(self, local_only: bool) -> None: ...
    def set_preview_widget(self, preview_widget: Gtk.Widget) -> None: ...
    def set_preview_widget_active(self, preview_widget_active: bool) -> None: ...
    def set_select_multiple(self, select_multiple: bool) -> None: ...
    def set_show_hidden(self, show_hidden: bool) -> None: ...
    def set_uri(self, uri: Gio.File | str) -> bool: ...
    def set_use_preview_label(self, use_preview_label: bool) -> None: ...
    def unselect_file(self, file: Gio.File | str) -> bool: ...
    def unselect_filename(self, filename: Gio.File | str) -> bool: ...
    def unselect_uri(self, uri: Gio.File | str) -> bool: ...


# pylint: enable=too-many-public-methods
# ruff: enable[PLR0904]


class _FileChooserButtonHost(Protocol):
    """Methods the mixin expects the concrete widget to provide."""

    dic_handler_id: dict[str, int]
    dic_properties: GTK3WidgetProperties

    # pytkwrap-specific methods.
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...

    # Gtk3 API methods.  Some of these are inherited from Gtk.FileChooser.
    def set_title(self, title: str | None) -> None: ...
    def set_width_chars(self, width_chars: int) -> None: ...


class _FileChooserNativeHost(Protocol):
    """Methods the mixin expects the concrete widget to provide."""

    dic_properties: GTK3WidgetProperties

    # pytkwrap-specific methods.
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...

    # Gtk3 API methods.  Some of these are inherited from Gtk.FileChooser.
    def set_accept_label(self, accept_label: str | None) -> None: ...
    def set_cancel_label(self, cancel_label: str | None) -> None: ...


class _FileChooserWidgetHost(Protocol):
    """Methods the mixin expects the concrete widget to provide."""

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
    def set_property(self, property_name: str, value) -> None: ...
