"""The pytkwrap GTK3FontChooser module.

Shared convenience layer for working with Gtk.FontChooser implementors.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING, Any

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk, Pango
from pytkwrap.gtk3.mixins import GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _FontChooserHost


class GTK3FileChooserMixin:
    """Mixin class for implementations of the Gtk.FileChooser.

    Attributes
    ----------
    _GTK3_FONTCHOOSER_PROPERTIES : GTK3WidgetProperties
        Properties specific to the GTK3FontChooser.
    _GTK3_FONTCHOOSER_SIGNALS : list[str]
        List of signals specific to the GTK3FontChooser.

    Notes
    -----
    The following Gtk.FontChooser methods are not wrapped in a convenience layer, but
    may be called directly:

        * set_filter_func(filter, *user_data)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/FontChooser.html for
    details on these methods.
    """

    _GTK3_FONTCHOOSER_PROPERTIES = GTK3WidgetProperties(
        font="Sans 10",
        font_desc=None,
        font_features="",
        font_map=None,
        language="",
        level=Gtk.FontChooserLevel.STYLE | Gtk.FontChooserLevel.SIZE,
        preview_text="The quick brown fox jumps over the lazy dog.",
        show_preview_entry=True,
    )
    _GTK3_FONTCHOOSER_SIGNALS = [
        "font-activated",
    ]

    # Declared (not assigned) so type checkers know these exist.  They are created by
    # PyTkWrapMixin/GTK3GObjectMixin further along the MRO.
    dic_handler_id: dict[str, int]
    dic_properties: Any

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_FONTCHOOSER_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_FONTCHOOSER_PROPERTIES)

    def do_set_properties(
        self: _FontChooserHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3FontChooser-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3FileChooser.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_font(self.dic_properties["font"])
        self.set_font_map(self.dic_properties["font_map"])
        self.set_language(self.dic_properties["language"])
        self.set_level(self.dic_properties["level"])
        self.set_preview_text(self.dic_properties["preview_text"])
        self.set_show_preview_entry(self.dic_properties["show_preview_entry"])

        if self.dic_properties["font_desc"] is not None:
            self.set_font_desc(self.dic_properties["font_desc"])

    @property
    def font_face(self: _FontChooserHost) -> Pango.FontFace | None:
        """The current font face.

        Returns
        -------
        Pango.FontFace | None
            The current font face or None if the selected font is not installed.
        """
        return self.get_font_face()

    @property
    def font_family(self: _FontChooserHost) -> Pango.FontFamily | None:
        """The current font family.

        Returns
        -------
        Pango.FontFamily | None
            The current font family or None if the selected font is not installed.
        """
        return self.get_font_family()

    @property
    def font_features(self: _FontChooserHost) -> str:
        """The current font features.

        Returns
        -------
        str
            The current font features.
        """
        return self.get_font_features()

    @property
    def font_size(self: _FontChooserHost) -> int:
        """The current font size.

        Returns
        -------
        int
            The current font size.
        """
        return self.get_font_size()
