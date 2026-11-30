# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.dialog.dialog import GTK3DialogMixin as GTK3DialogMixin
from pytkwrap.gtk3.file.filechooser import GTK3FileChooserMixin as GTK3FileChooserMixin

class GTK3FileChooserDialog(
    Gtk.FileChooserDialog, GTK3FileChooserMixin, GTK3DialogMixin
):
    def __init__(self) -> None: ...
