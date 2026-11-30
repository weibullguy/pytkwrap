# Standard Library Imports
from collections.abc import Mapping, Sequence

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gio as Gio
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.container.box import GTK3BoxMixin as GTK3BoxMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties

# pytkwrap Local Imports
from ._protocols import _FileChooserButtonHost as _FileChooserButtonHost

class GTK3FileChooserButtonMixin(GTK3BoxMixin):
    _GTK3_FILECHOOSERBUTTON_PROPERTIES: Incomplete
    _GTK3_FILECHOOSERBUTTON_SIGNALS: Incomplete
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

class GTK3FileChooserButton(Gtk.FileChooserButton, GTK3FileChooserButtonMixin):
    def __init__(
        self,
        title: str = "Select a File",
        action: Gtk.FileChooserAction = ...,
        dialog: Gtk.FileChooser | None = None,
    ) -> None: ...
