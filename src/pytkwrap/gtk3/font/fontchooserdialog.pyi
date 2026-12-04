# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.dialog.dialog import GTK3DialogMixin as GTK3DialogMixin
from pytkwrap.gtk3.font.fontchooser import GTK3FontChooserMixin as GTK3FontChooserMixin

class GTK3FontChooserDialog(
    Gtk.FontChooserDialog, GTK3FontChooserMixin, GTK3DialogMixin
):
    def __init__(
        self, title: str = "Choose a Font", transient_for: Gtk.Window | None = None
    ) -> None: ...
