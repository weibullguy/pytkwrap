"""The pytkwrap GTK3RecentChooserDialog module.

Convenience wrapper for working with Gtk.RecentChooserDialog.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.dialog.dialog import GTK3DialogMixin
from pytkwrap.gtk3.file.recentchooser import GTK3RecentChooserMixin


class GTK3RecentChooserDialog(
    Gtk.RecentChooserDialog,
    GTK3RecentChooserMixin,
    GTK3DialogMixin,
):
    """Wrapper for version 3.0 Gtk.RecentChooserDialog."""

    def __init__(self) -> None:
        """Initialize an instance of the GTK3RecentChooserDialog."""
        Gtk.RecentChooserDialog.__init__(self)
        GTK3DialogMixin.__init__(self)
        GTK3RecentChooserMixin.__init__(self)
