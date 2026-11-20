"""The pytkwrap GTK3Dialog module.

Convenience wrapper for working with Gtk.Dialog.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.mixins import GTK3WidgetProperties
from pytkwrap.gtk3.window.window import GTK3WindowMixin

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _DialogHost


class GTK3DialogMixin(GTK3WindowMixin):
    """Mixin class for GTK3Dialog.

    Attributes
    ----------
    _GTK3_DIALOG_PROPERTIES : GTK3WidgetProperties
        GTK3Dialog-specific properties.
    _GTK3_DIALOG_SIGNALS : list[str]
        List of GTK3Dialog-specific signals.

    Notes
    -----
    The following Gtk.Dialog methods are not wrapped in a convenience layer, but may be
    called directly:

        * get_response_for_widget(widget)
        * get_widget_for_response(response_id)
        * response(response_id)
        * run()
        * set_default_response(response_id)
        * set_response_sensitive(response_id, setting)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/Dialog.html for details
    on these methods.
    """

    _GTK3_DIALOG_PROPERTIES = GTK3WidgetProperties(
        use_header_bar=-1,
    )
    _GTK3_DIALOG_SIGNALS = [
        "close",
        "response",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3Dialog mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_DIALOG_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_DIALOG_PROPERTIES)

    @property
    def content_area(self: _DialogHost) -> Gtk.Box:
        """Get the content area of the GTK3Dialog.

        Returns
        -------
        Gtk.Box
            The content area of the GTK3Dialog.
        """
        return self.get_content_area()

    @property
    def header_bar(self: _DialogHost) -> Gtk.HeaderBar:
        """Get the header bar for the GTK3Dialog.

        Returns
        -------
        Gtk.HeaderBar
            The header bar for the GTK3Dialog.
        """
        return self.get_header_bar()


class GTK3Dialog(Gtk.Dialog, GTK3DialogMixin):
    """Wrapper for version 3.0 Gtk.Dialog."""

    def __init__(self, use_header_bar: bool = False) -> None:
        """Initialize an instance of the GTK3Dialog.

        Parameters
        ----------
        use_header_bar : bool
            Whether to use the header bar for action buttons.
        """
        Gtk.Dialog.__init__(self, use_header_bar=use_header_bar)
        GTK3DialogMixin.__init__(self)

        self.dic_properties["use_header_bar"] = use_header_bar
