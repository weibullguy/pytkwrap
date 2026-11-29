# Standard Library Imports
from collections.abc import Mapping, Sequence

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.mixins import GTK3GObjectMixin as GTK3GObjectMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties

# pytkwrap Local Imports
from ._protocols import _NativeDialogHost as _NativeDialogHost

class GTK3NativeDialogMixin(GTK3GObjectMixin):
    _GTK3_NATIVEDIALOG_PROPERTIES: Incomplete
    _GTK3_NATIVEDIALOG_SIGNALS: Incomplete
    dic_properties: Incomplete
    def __init__(self, **kwargs) -> None: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...

class GTK3NativeDialog(Gtk.NativeDialog, GTK3NativeDialogMixin):
    def __init__(self) -> None: ...
