# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.dialog.dialog import GTK3DialogMixin as GTK3DialogMixin
from pytkwrap.gtk3.file.recentchooser import (
    GTK3RecentChooserMixin as GTK3RecentChooserMixin,
)

class GTK3RecentChooserDialog(
    Gtk.RecentChooserDialog, GTK3RecentChooserMixin, GTK3DialogMixin
):
    def __init__(self) -> None: ...
