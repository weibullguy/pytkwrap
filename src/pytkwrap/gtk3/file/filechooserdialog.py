"""The pytkwrap GTK3FileChooserDialog module.

Convenience wrapper for working with Gtk.FileChooserDialog.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.dialog.dialog import GTK3DialogMixin
from pytkwrap.gtk3.file.filechooser import GTK3FileChooserMixin


class GTK3FileChooserDialog(
    Gtk.FileChooserDialog,
    GTK3FileChooserMixin,
    GTK3DialogMixin,
):
    """Wrapper for version 3.0 Gtk.FileChooserDialog."""

    def __init__(self) -> None:
        """Initialize an instance of the GTK3FileChooserDialog."""
        Gtk.FileChooserDialog.__init__(self)
        GTK3DialogMixin.__init__(self)
        GTK3FileChooserMixin.__init__(self)
