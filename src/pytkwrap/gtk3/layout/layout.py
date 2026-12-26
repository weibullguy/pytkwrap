"""The pytkwrap GTK3Layout module.

Convenience wrapper for working with Gtk.Layout.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gdk, Gtk
from pytkwrap.gtk3.adjustment import GTK3Adjustment
from pytkwrap.gtk3.container.container import GTK3ContainerMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _LayoutHost


class GTK3LayoutMixin(GTK3ContainerMixin):
    """Mixin class for GTK3Layout.

    Attributes
    ----------
    _GTK3_LAYOUT_PROPERTIES : GTK3WidgetProperties
        Properties specific to GTK3Layout and their default values.

    Notes
    -----
    The following Gtk.Layout methods are not wrapped in a convenience layer, but may
    be called directly:

        * move(child_widget, x, y)
        * put(child_widget, x, y)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/Layout.html for details
    on these methods.
    """

    _GTK3_LAYOUT_PROPERTIES = GTK3WidgetProperties(
        hadjustment=None,
        height=100,
        hscroll_policy=Gtk.ScrollablePolicy.MINIMUM,
        vadjustment=None,
        vscroll_policy=Gtk.ScrollablePolicy.MINIMUM,
        width=100,
    )

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3Layout mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_properties.update(self._GTK3_LAYOUT_PROPERTIES)

    def do_set_properties(
        self: _LayoutHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3Layout-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3Layout.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_hscroll_policy(self.dic_properties["hscroll_policy"])
        self.set_size(self.dic_properties["width"], self.dic_properties["height"])
        self.set_vscroll_policy(self.dic_properties["vscroll_policy"])

        # Gtk.Layout.set_hadjustment() and Gtk.Layout.set_vadjustment() are deprecated,
        # so the adjustments are set through the GObject properties instead.
        self.set_property("hadjustment", self.dic_properties["hadjustment"])
        self.set_property("vadjustment", self.dic_properties["vadjustment"])

    @property
    def bin_window(self: _LayoutHost) -> Gdk.Window | None:
        """The bin window of the layout."""
        return self.get_bin_window()


class GTK3Layout(Gtk.Layout, GTK3LayoutMixin):
    """Wrapper for version 3.0 Gtk.Layout."""

    def __init__(
        self,
        hadjustment: GTK3Adjustment | None = None,
        vadjustment: GTK3Adjustment | None = None,
    ) -> None:
        """Initialize an instance of the GTK3Layout.

        Parameters
        ----------
        hadjustment : GTK3Adjustment | None, optional
            The horizontal adjustment to use for the layout.  The default is None.
        vadjustment : GTK3Adjustment | None, optional
            The vertical adjustment to use for the layout.  The default is None.
        """
        Gtk.Layout.__init__(self, hadjustment=hadjustment, vadjustment=vadjustment)
        GTK3LayoutMixin.__init__(self)

        self.dic_properties["hadjustment"] = hadjustment
        self.dic_properties["vadjustment"] = vadjustment
