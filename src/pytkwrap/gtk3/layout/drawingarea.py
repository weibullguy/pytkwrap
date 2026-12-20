"""The pytkwrap GTK3DrawingArea module.

Convenience wrapper for working with Gtk.DrawingArea.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.widget import GTK3WidgetMixin


class GTK3DrawingArea(Gtk.DrawingArea, GTK3WidgetMixin):
    """Wrapper for version 3.0 Gtk.DrawingArea."""

    def __init__(self) -> None:
        """Initialize an instance of the GTK3DrawingArea."""
        Gtk.DrawingArea.__init__(self)
        GTK3WidgetMixin.__init__(self)
