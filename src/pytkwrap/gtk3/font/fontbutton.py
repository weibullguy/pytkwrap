"""The pytkwrap GTK3FontButton module.

Convenience wrapper for working with Gtk.FontButton.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from datetime import date
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.common.mixins import PyTkWrapAttributes
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.button.button import GTK3ButtonMixin
from pytkwrap.gtk3.font.fontchooser import GTK3FontChooserMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _FontButtonHost


class GTK3FontButtonMixin(GTK3FontChooserMixin, GTK3ButtonMixin):
    """Mixin class for GTK3FontButton.

    Attributes
    ----------
    _GTK3_FONT_BUTTON_ATTRIBUTES : PyTkWrapAttributes
        Attributes specific to the GTK3FontButton.
    _GTK3_FONT_BUTTON_PROPERTIES : GTK3WidgetProperties
        Properties specific to the GTK3FontButton.
    _GTK3_FONT_BUTTON_SIGNALS : list[str]
        Signals specific to the GTK3FontButton.
    """

    # Define private class attributes.
    _DEFAULT_HEIGHT = 30
    _DEFAULT_WIDTH = 60
    _GTK3_FONT_BUTTON_ATTRIBUTES: PyTkWrapAttributes = PyTkWrapAttributes(
        default_value="Sans 10",
        edit_signal="font-set",
    )
    _GTK3_FONT_BUTTON_PROPERTIES = GTK3WidgetProperties(
        show_size=True,
        show_style=True,
        title="Pick a Font",
        use_font=False,
        use_size=False,
    )
    _GTK3_FONT_BUTTON_SIGNALS = [
        "font-set",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3FontButton mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_attributes.update(self._GTK3_FONT_BUTTON_ATTRIBUTES)
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_FONT_BUTTON_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_FONT_BUTTON_PROPERTIES)

    def do_set_properties(
        self: _FontButtonHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3FontButton-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3FontButton.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_show_size(self.dic_properties["show_size"])
        self.set_show_style(self.dic_properties["show_style"])
        self.set_title(self.dic_properties["title"])
        self.set_use_font(self.dic_properties["use_font"])
        self.set_use_size(self.dic_properties["use_size"])

    def do_get_value(
        self: _FontButtonHost,
    ) -> bool | date | float | int | object | str | None:
        """Return the current value of the GTK3FontButton.

        Note
        ----
        We call the Gtk.FontChooser.get_font() method which is inherited by
        Gtk.FontButton.

        Returns
        -------
        str
            The name of the currently selected font in the GTK3FontButton.
        """
        return self.get_font()

    def do_set_value(
        self: _FontButtonHost,
        value: bool | date | float | int | object | str | tuple | None,
    ) -> None:
        """Set the current value of the GTK3FontButton.

        Note
        ----
        We call the Gtk.FontChooser.set_font() method which is inherited by
        Gtk.FontButton.

        Parameters
        ----------
        value : str
            The name of the font to set the GTK3FontButton active value.
        """
        if isinstance(value, (bool, date, float, int, tuple)):
            super().do_set_value(value)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long
        self.dic_properties["font"] = str(value)
        self.set_font(str(value))


class GTK3FontButton(Gtk.FontButton, GTK3FontButtonMixin):
    """Wrapper for version 3.0 Gtk.FontButton."""

    def __init__(self, font: str = "Sans 10") -> None:
        """Initialize an instance of the GTK3FontButton.

        Parameters
        ----------
        font : str
            The name of the font to display in the font chooser dialog.  The default
            is Sans 10.
        """
        Gtk.FontButton.__init__(self, font=font)
        GTK3FontButtonMixin.__init__(self)

        self.dic_properties["font"] = font
