"""The pytkwrap GTK3FontChooserDialog module.

Shared convenience layer for working with Gtk.FontChooserDialog.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.dialog.dialog import GTK3DialogMixin
from pytkwrap.gtk3.font.fontchooser import GTK3FontChooserMixin


class GTK3FontChooserDialog(
    Gtk.FontChooserDialog,
    GTK3FontChooserMixin,
    GTK3DialogMixin,
):
    """Wrapper for version 3.0 Gtk.FontChooserDialog."""

    def __init__(
        self,
        title: str = "Choose a Font",
        transient_for: Gtk.Window | None = None,
    ) -> None:
        """Initialize an instance of the GTK3FontChooserDialog.

        Parameters
        ----------
        title : str
            The title of the dialog.
        transient_for : Gtk.Window | None
            Transient parent of the dialog or None.
        """
        Gtk.FontChooserDialog.__init__(self, title=title, transient_for=transient_for)
        GTK3DialogMixin.__init__(self)
        GTK3FontChooserMixin.__init__(self)

        self.dic_properties["title"] = title
        self.dic_properties["transient_for"] = transient_for

        self.do_set_properties(self.dic_properties)
