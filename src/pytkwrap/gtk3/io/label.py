"""The pytkwrap GTK3Label module.

Convenience wrapper for working with Gtk.Label.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from datetime import date, datetime
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk, Pango
from pytkwrap.gtk3.mixins import GTK3WidgetAttributes, GTK3WidgetProperties
from pytkwrap.gtk3.widget import GTK3WidgetMixin
from pytkwrap.utilities import none_to_default

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _LabelHost


class GTK3LabelMixin(GTK3WidgetMixin):
    """Mixin class for GTK3Label.

    Attributes
    ----------
    _DEFAULT_HEIGHT : int
        The default height of a GTK3Label widget.
    _DEFAULT_WIDTH : int
        The default width of a GTK3Label widget.
    _GTK3_LABEL_ATTRIBUTES : GTK3DataWidgetAttributes
        Attributes specific to the GTK3Label.
    _GTK3_LABEL_PROPERTIES : GTK3WidgetProperties
        Properties specific to the GTK3Label.
    _GTK3_LABEL_SIGNALS : list[str]
        List of signal names specific to the GTK3Label.

    Notes
    -----
    The following Gtk.Label methods are not wrapped in a convenience layer, but may be
    called directly:

        * get_current_uri()
        * select_region()

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/Label.html for details
    on these methods.
    """

    _DEFAULT_HEIGHT = 30
    _DEFAULT_WIDTH = 200
    _GTK3_LABEL_ATTRIBUTES = GTK3WidgetAttributes(
        data_type=str,
        default_value="...",
    )
    _GTK3_LABEL_PROPERTIES = GTK3WidgetProperties(
        angle=0.0,
        attributes=None,
        ellipsize=Pango.EllipsizeMode.NONE,
        justify=Gtk.Justification.LEFT,
        label="",
        lines=-1,
        max_width_chars=-1,
        mnemonic_widget=None,
        pattern=None,
        selectable=False,
        single_line_mode=False,
        track_visited_links=True,
        use_markup=False,
        use_underline=False,
        width_chars=-1,
        wrap=False,
        wrap_mode=Pango.WrapMode.WORD,
        xalign=0.5,
        yalign=0.5,
    )
    _GTK3_LABEL_SIGNALS = [
        "activate-current-link",
        "activate-link",
        "copy-clipboard",
        "move-cursor",
        "populate-popup",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3Label mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_attributes.update(self._GTK3_LABEL_ATTRIBUTES)
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_LABEL_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_LABEL_PROPERTIES)

    def do_set_properties(
        self: _LabelHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3Label-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3Label.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_angle(self.dic_properties["angle"])
        self.set_attributes(self.dic_properties["attributes"])
        self.set_ellipsize(self.dic_properties["ellipsize"])
        self.set_justify(self.dic_properties["justify"])
        self.set_text(str(self.dic_properties["label"]))
        self.set_line_wrap(self.dic_properties["wrap"])

        if isinstance(self.dic_properties["wrap_mode"], Pango.WrapMode):
            self.set_line_wrap_mode(self.dic_properties["wrap_mode"])

        self.set_lines(self.dic_properties["lines"])
        self.set_max_width_chars(self.dic_properties["max_width_chars"])
        self.set_mnemonic_widget(self.dic_properties["mnemonic_widget"])

        if self.dic_properties["pattern"] is not None:
            self.set_pattern(self.dic_properties["pattern"])

        self.set_selectable(self.dic_properties["selectable"])
        self.set_single_line_mode(self.dic_properties["single_line_mode"])
        self.set_track_visited_links(self.dic_properties["track_visited_links"])
        self.set_use_markup(self.dic_properties["use_markup"])
        self.set_use_underline(self.dic_properties["use_underline"])
        self.set_width_chars(self.dic_properties["width_chars"])
        self.set_xalign(self.dic_properties["xalign"])
        self.set_yalign(self.dic_properties["yalign"])

    def do_get_value(self: _LabelHost) -> float | int | str | None:
        """Retrieve the text displayed in the GTK3Label.

        This method will return the correct datatype (float, int, str) for the
        information displayed in the GTK3Label.

        Returns
        -------
        float | int | str
            The text displayed in the GTK3Label.
        """
        _value: str = self.get_label()

        return self.dic_attributes["data_type"](_value)

    def do_set_value(
        self: _LabelHost,
        value: bool | date | float | int | object | str | tuple | None = None,
    ) -> None:
        """Set the GTK3Label active text.

        Parameters
        ----------
        value : bool | date | float | int | str | None
            The data to display in the GTK3Label.
        """
        if isinstance(value, tuple) or value is None:
            super().do_set_value(value)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        if isinstance(value, datetime):
            value = datetime.strftime(value, "%Y-%m-%d")

        if self.dic_properties["use_markup"]:
            if self.dic_properties["use_underline"]:
                self.set_markup_with_mnemonic(str(value))
            else:
                self.set_markup(str(value))
        elif self.dic_properties["use_underline"]:
            self.set_text_with_mnemonic(str(value))
        else:
            self.set_text(str(value))

    def do_update(
        self: _LabelHost,
        package: dict[str, bool | date | float | int | str | None],
    ) -> None:
        """Update the GTK3Label with new text from the data package.

        Parameters
        ----------
        package : dict
            The data package to use to update the GTK3Label.
        """
        _index, _value = next(iter(package.items()))
        _value = none_to_default(_value, self.dic_attributes["default_value"])

        if _index != self.dic_attributes["index"]:
            return

        self.do_set_value(_value)

    @property
    def layout(self: _LabelHost) -> Pango.Layout:
        """The Pango.Layout for this GTK3Label."""
        return self.get_layout()

    @property
    def layout_offsets(self: _LabelHost) -> tuple[int, int]:
        """The coordinates where the label will draw the Pango.Layout."""
        return self.get_layout_offsets()

    @property
    def mnemonic_keyval(self: _LabelHost) -> int:
        """The target of the mnemonic of this GTK3Label."""
        return self.get_mnemonic_keyval()

    @property
    def selection_bounds(self: _LabelHost) -> tuple[bool, int, int]:
        """The selected range of characters in the GTK3Label."""
        return self.get_selection_bounds()


class GTK3Label(Gtk.Label, GTK3LabelMixin):
    """Wrapper for version 3.0 Gtk.Label."""

    def __init__(self, label: float | int | str = "") -> None:
        """Initialize an instance of the GTK3Label.

        Parameters
        ----------
        label : float | int | str
            The text to display in the GTK3Label.  The default is an empty string.
        """
        if isinstance(label, (float, int, str)):
            Gtk.Label.__init__(self, label=str(label))
        else:
            Gtk.Label.__init__(self)
        GTK3LabelMixin.__init__(self)

        self.dic_properties["label"] = str(label)
        self.do_set_value(  # ty: ignore[invalid-argument-type] # pylint: disable=line-too-long
            str(label)
        )
