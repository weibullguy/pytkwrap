# Standard Library Imports
from collections.abc import Mapping, Sequence

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gio as Gio
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.dialog.dialog import GTK3DialogMixin as GTK3DialogMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties

# pytkwrap Local Imports
from ._protocols import _AppChooserDialogHost as _AppChooserDialogHost

class GTK3AppChooserDialogMixin(GTK3DialogMixin):
    _GTK3_APPCHOOSERDIALOG_PROPERTIES: Incomplete
    flags: Incomplete
    def __init__(self, **kwargs) -> None: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...

class GTK3AppChooserDialog(Gtk.AppChooserDialog, GTK3AppChooserDialogMixin):
    flags: Incomplete
    def __init__(
        self,
        transient_for: Gtk.Window | None,
        flags: Gtk.DialogFlags,
        gfile: Gio.File | None = None,
    ) -> None: ...
