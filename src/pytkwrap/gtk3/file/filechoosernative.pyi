# Standard Library Imports
from collections.abc import Mapping, Sequence

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.dialog.nativedialog import (
    GTK3NativeDialogMixin as GTK3NativeDialogMixin,
)
from pytkwrap.gtk3.file.filechooser import GTK3FileChooserMixin as GTK3FileChooserMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties

# pytkwrap Local Imports
from ._protocols import _FileChooserNativeHost as _FileChooserNativeHost

class GTK3FileChooserNativeMixin(GTK3FileChooserMixin, GTK3NativeDialogMixin):
    _GTK3_FILECHOOSERNATIVE_PROPERTIES: Incomplete
    def __init__(self, **kwargs) -> None: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...

class GTK3FileChooserNative(Gtk.FileChooserNative, GTK3FileChooserNativeMixin):
    def __init__(
        self,
        title: str = "",
        action: Gtk.FileChooserAction = ...,
        accept_label: str | None = None,
        cancel_label: str | None = None,
    ) -> None: ...
