"""The pytkwrap GTK3Fixed module.

Convenience wrapper for working with Gtk.Fixed.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.container.container import GTK3ContainerMixin


class GTK3Fixed(Gtk.Fixed, GTK3ContainerMixin):
    """Wrapper for version 3.0 Gtk.Fixed.

    Notes
    -----
    The following Gtk.Fixed methods are not wrapped in a convenience layer, but may be
    called directly:

        * move(widget, x, y)
        * put(widget, x, y)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/Fixed.html for details
    on these methods.
    """

    def __init__(self) -> None:
        """Initialize an instance of the GTK3Fixed."""
        Gtk.Fixed.__init__(self)
        GTK3ContainerMixin.__init__(self)
