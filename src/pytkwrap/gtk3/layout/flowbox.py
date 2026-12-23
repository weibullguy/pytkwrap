"""The pytkwrap GTK3FlowBox module.

Convenience wrapper for working with Gtk.GlowBox.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.container.container import GTK3ContainerMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _FlowBoxHost


class GTK3FlowBoxMixin(GTK3ContainerMixin):
    """Mixin class for GTK3FlowBox.

    Notes
    -----
    The following Gtk.FlowBox methods are not wrapped in a convenience layer, but may
    be called directly:

        * bind_model(model, create_widget_func, *user_data)
        * invalidate_filter()
        * invalidate_sort()
        * select_all()
        * select_child(child)
        * selected_foreach(func, *data)
        * set_filter_func(filter_func, *user_data)
        * set_sort_func(sort_func, *user_data)
        * unselect_all()
        * unselect_child(child)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/FlowBox.html for details
    on these methods.
    """

    _GTK3_FLOWBOX_PROPERTIES = GTK3WidgetProperties(
        activate_on_single_click=True,
        column_spacing=0,
        homogeneous=False,
        max_children_per_line=7,
        min_children_per_line=0,
        row_spacing=0,
        selection_mode=Gtk.SelectionMode.SINGLE,
    )
    _GTK3_FLOWBOX_SIGNALS = [
        "activate-cursor-child",
        "child-activated",
        "move-cursor",
        "select-all",
        "selected-children-changed",
        "toggle-cursor-child",
        "unselect-all",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3FlowBox mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_FLOWBOX_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_FLOWBOX_PROPERTIES)

    def do_set_properties(
        self: _FlowBoxHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3FlowBox-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3FlowBox.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_activate_on_single_click(
            self.dic_properties["activate_on_single_click"]
        )
        self.set_column_spacing(self.dic_properties["column_spacing"])
        self.set_homogeneous(self.dic_properties["homogeneous"])
        self.set_max_children_per_line(self.dic_properties["max_children_per_line"])
        self.set_min_children_per_line(self.dic_properties["min_children_per_line"])
        self.set_row_spacing(self.dic_properties["row_spacing"])
        self.set_selection_mode(self.dic_properties["selection_mode"])

    def do_populate_flowbox(
        self: _FlowBoxHost,
        widgets: list[tuple[Gtk.Widget, int]],
    ) -> None:
        """Populate the GTK3FlowBox with the given widgets at the given positions.

        Parameters
        ----------
        widgets : list[tuple[Gtk.Widget, int]]
            A list of tuples containing the widget to add to the GTK3FlowBox and the
            position to add each widget.  Set position to -1 to append the widget.
        """
        for _widget in widgets:
            self.insert(_widget[0], _widget[1])

    def do_unpopulate_flowbox(self: _FlowBoxHost, index: list[int]) -> None:
        """Remove widget(s) at indices from the GTK3FlowBox.

        Parameters
        ----------
        index : list[int]
            A list of widget indices to remove from the GTK3FlowBox.  Indices should
            be listed in reverse order because the indices will update as each widget is
            removed.

        Examples
        --------
        do_unpopulate_flowbox([3, 2, 1]) will remove the first, second, and third
        widgets starting with index 3 in a GTK3FlowBox with four or more widgets.

        do_unpopulate_flowbox([2, 2]) will remove the last two widgets in a
        GTK3FlowBox with three or more widgets.
        """
        for _index in index:
            _child = self.do_get_child(_index)
            self.remove(_child)

    def do_get_child(
        self: _FlowBoxHost,
        index: int = 0,
        x: int = -1,
        y: int = -1,
    ) -> Gtk.FlowBoxChild:
        """Get the requested child by index or position.

        Parameters
        ----------
        index : int
            The position of the requested child.
        x : int
            The x coordinate of the child.
        y : int
            The y coordinate of the child.

        Returns
        -------
        Gtk.FlowBoxChild | None
            The requested child widget or None in case no child widget exists at
            index or the x, y coordinates.
        """
        if x > -1 and y > -1:
            return self.get_child_at_pos(x, y)
        return self.get_child_at_index(index)

    @property
    def selected_children(self: _FlowBoxHost) -> list[Gtk.FlowBoxChild]:
        """The list of selected children widgets."""
        return self.get_selected_children()


class GTK3FlowBox(Gtk.FlowBox, GTK3FlowBoxMixin):
    """Wrapper for version 3.0 Gtk.FlowBox."""

    def __init__(self) -> None:
        """Initialize an instance of the GTK3FlowBox."""
        Gtk.FlowBox.__init__(self)
        GTK3FlowBoxMixin.__init__(self)
