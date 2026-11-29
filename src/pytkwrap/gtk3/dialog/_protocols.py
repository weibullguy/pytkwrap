# pylint: disable=missing-function-docstring
"""The pytkwrap container protocols module.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import Protocol

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import GdkPixbuf, Gtk
from pytkwrap.gtk3.mixins import GTK3WidgetProperties


class _AboutDialogHost(Protocol):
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
    def set_artists(self, artists: list[str]) -> None: ...
    def set_authors(self, authors: list[str]) -> None: ...
    def set_comments(self, comments: str | None) -> None: ...
    def set_copyright(
        self, copyright: str | None  # pylint: disable=redefined-builtin, line-too-long
    ) -> None: ...
    def set_documenters(self, documenters: list[str]) -> None: ...
    def set_license(
        self, license: str | None  # pylint: disable=redefined-builtin, line-too-long
    ) -> None: ...
    def set_license_type(self, license_type: Gtk.License) -> None: ...
    def set_logo(self, logo: GdkPixbuf.Pixbuf | None) -> None: ...
    def set_logo_icon_name(self, logo_icon_name: str | None) -> None: ...
    def set_program_name(self, program_name: str) -> None: ...
    def set_translator_credits(self, translator_credits: str | None) -> None: ...
    def set_version(self, version: str | None) -> None: ...
    def set_website(self, website: str | None) -> None: ...
    def set_website_label(self, website_label: str) -> None: ...
    def set_wrap_license(self, wrap_license: bool) -> None: ...


class _AppChooserDialogHost(Protocol):
    """Methods the mixin expects the concrete widget to provide."""

    dic_properties: GTK3WidgetProperties
    flags: Gtk.DialogFlags

    # pytkwrap-specific methods.
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...

    # Gtk3 API methods.
    def set_heading(self, heading: str) -> None: ...


class _DialogHost(Protocol):
    """Methods the mixin expects the concrete widget to provide."""

    dic_handler_id: dict[str, int]
    dic_properties: GTK3WidgetProperties

    # pytkwrap-specific managed attributes.
    @property
    def content_area(self) -> Gtk.Box: ...
    @property
    def header_bar(self) -> Gtk.HeaderBar: ...

    # Gtk3 API methods.
    def get_content_area(self) -> Gtk.Box: ...
    def get_header_bar(self) -> Gtk.HeaderBar: ...


class _MessageDialogHost(Protocol):
    """Methods the mixin expects the concrete widget to provide."""

    dic_properties: GTK3WidgetProperties

    # pytkwrap-specific methods.
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...

    # pytkwrap-specific managed attributes.
    @property
    def message_area(self) -> Gtk.Box: ...

    # Gtk3 API methods.
    def get_message_area(self) -> Gtk.Box: ...
    def set_markup(self, markup: str | None) -> None: ...
    def set_property(self, property_name: str, value) -> None: ...


class _NativeDialogHost(Protocol):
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
    def set_modal(self, modal: bool) -> None: ...
    def set_transient_for(self, transient_for: Gtk.Window | None) -> None: ...
    def set_title(self, title: str) -> None: ...
    def show(self) -> None: ...
