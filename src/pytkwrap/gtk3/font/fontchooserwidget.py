"""The pytkwrap GTK3FontChooserWidget module.

Shared convenience layer for working with Gtk.FontChooserWidget.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.container.box import GTK3BoxMixin
from pytkwrap.gtk3.font.fontchooser import GTK3FontChooserMixin


class GTK3FontChooserWidget(Gtk.FontChooserWidget, GTK3FontChooserMixin, GTK3BoxMixin):
    """Wrapper for version 3.0 Gtk.FontChooserWidget."""

    def __init__(self) -> None:
        """Initialize an instance of the GTK3FontChooserWidget."""
        Gtk.FontChooserWidget.__init__(self)
        GTK3BoxMixin.__init__(self)
        GTK3FontChooserMixin.__init__(self)
