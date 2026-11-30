# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import Any

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gio as Gio
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties

# pytkwrap Local Imports
from ._protocols import _FileChooserHost as _FileChooserHost

class GTK3FileChooserMixin:
    _GTK3_FILECHOOSER_PROPERTIES: Incomplete
    _GTK3_FILECHOOSER_SIGNALS: Incomplete
    dic_handler_id: dict[str, int]
    dic_properties: Any
    def __init__(self, **kwargs) -> None: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    def do_get_current_folder(
        self, as_file: bool = False, as_uri: bool = False
    ) -> Gio.File | str | None: ...
    def do_get_file(
        self, as_file: bool = False, as_preview: bool = False, as_uri: bool = False
    ) -> Gio.File | str | None: ...
    def do_select_file(
        self, filename: Gio.File | str, as_file: bool = False, as_uri: bool = False
    ) -> bool: ...
    def do_set_current_folder(
        self, folder: Gio.File | str, as_file: bool = False, as_uri: bool = False
    ) -> bool: ...
    def do_set_file(
        self, filename: Gio.File | str, as_file: bool = False, as_uri: bool = False
    ) -> bool: ...
    def do_unselect_file(
        self, filename: Gio.File | str, as_file: bool = False, as_uri: bool = False
    ) -> bool: ...
    @property
    def filters(self) -> list[Gtk.FileFilter]: ...
