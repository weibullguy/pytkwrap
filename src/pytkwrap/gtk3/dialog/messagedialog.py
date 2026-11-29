"""The pytkwrap GTK3MessageDialog module.

Convenience wrapper for working with Gtk.MessageDialog.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.dialog.dialog import GTK3DialogMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _MessageDialogHost


class GTK3MessageDialogMixin(GTK3DialogMixin):
    """Mixin class for GTK3MessageDialog.

    Attributes
    ----------
    _GTK3_MESSAGEDIALOG_PROPERTIES : GTK3WidgetProperties
        GTK3MessageDialog-specific properties.
    """

    _GTK3_MESSAGEDIALOG_PROPERTIES = GTK3WidgetProperties(
        buttons=Gtk.ButtonsType.NONE,
        message_type=Gtk.MessageType.INFO,
        secondary_text=None,
        secondary_use_markup=False,
        text="",
        use_markup=False,
    )

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3MessageDialog mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_properties.update(self._GTK3_MESSAGEDIALOG_PROPERTIES)

    def do_set_properties(
        self: _MessageDialogHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3MessageDialog-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3MessageDialog.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        if self.dic_properties["use_markup"]:
            self.set_markup(self.dic_properties["text"])

        self.set_property("message-type", self.dic_properties["message_type"])
        self.set_property("secondary-text", self.dic_properties["secondary_text"])
        self.set_property(
            "secondary-use-markup",
            self.dic_properties["secondary_use_markup"],
        )
        self.set_property("use-markup", self.dic_properties["use_markup"])

    @property
    def message_area(self: _MessageDialogHost) -> Gtk.Box:
        """The Gtk.Box that holds the dialog's labels.

        Returns
        -------
        Gtk.Box
            The Gtk.Box that holds the dialog's primary and secondary labels.
        """
        return self.get_message_area()


class GTK3MessageDialog(Gtk.MessageDialog, GTK3MessageDialogMixin):
    """Wrapper for version 3.0 Gtk.MessageDialog."""

    def __init__(
        self,
        buttons: Gtk.ButtonsType = Gtk.ButtonsType.NONE,
        message_type: Gtk.MessageType = Gtk.MessageType.INFO,
    ) -> None:
        """Initialize an instance of the GTK3MessageDialog.

        Parameters
        ----------
        buttons : Gtk.ButtonsType
            The buttons to display on the message dialog.  The default is none.
        message_type : Gtk.MessageType
            The type of message to display.  The default is Gtk.MessageType.INFO.
        """
        Gtk.MessageDialog.__init__(self, buttons=buttons, message_type=message_type)
        Gtk.Widget.set_has_window(self, False)
        GTK3MessageDialogMixin.__init__(self)

        self.dic_properties["buttons"] = buttons
        self.dic_properties["message_type"] = message_type
