"""The pytkwrap GTK3IconView module.

Convenience wrapper for working with Gtk.IconView.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.container import GTK3ContainerMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _IconViewHost


class GTK3IconViewMixin(GTK3ContainerMixin):
    """Mixin class for GTK3IconView.

    Attributes
    ----------
    _GTK3_ICONVIEW_PROPERTIES : GTK3WidgetProperties
        GTK3IconView-specific properties.
    _GTK3_ICONVIEW_SIGNALS : list[str]
        List of GTK3IconView-specific signals.

    Notes
    -----
    The following Gtk.IconView methods are not wrapped in a convenience layer, but may
    be called directly:

        * convert_widget_to_bin_window_coords(wx, wy)
        * create_drag_icon(path)
        * enable_model_drag_dest(targets, actions)
        * enable_model_drag_source(start_button_mask, targets, actions)
        * get_cell_rect(path)
        * get_dest_item_at_pos(wx, wy)
        * get_drag_dest_item()
        * get_item_at_pos(wx, wy)
        * get_item_column(path)
        * get_item_row(path)
        * get_path_at_pos(wx, wy)
        * get_tooltip_context(x, y, keyboard_tip)
        * item_activated(path)
        * path_is_selected(path)
        * scroll_to_path(path, use_align, row_align, col_align)
        * select_all()
        * select_path(path)
        * selected_foreach(func, *data)
        * set_cursor(path, cell, start_editing)
        * set_drag_dest_item(path, pos)
        * set_tooltip_cell(path, cell)
        * set_tooltip_item(tooltip, path)
        * unselect_all()
        * unselect_path(path)
        * unset_model_drag_dest()
        * unset_model_drag_source()

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/IconView.html for details
    on these methods.
    """

    _GTK3_ICONVIEW_PROPERTIES = GTK3WidgetProperties(
        activate_on_single_click=False,
        cell_area=None,
        column_spacing=6,
        columns=-1,
        item_orientation=Gtk.Orientation.VERTICAL,
        item_padding=6,
        item_width=-1,
        margin=0,
        markup_column=-1,
        model=None,
        pixbuf_column=-1,
        reorderable=False,
        row_spacing=6,
        selection_mode=Gtk.SelectionMode.SINGLE,
        spacing=0,
        text_column=-1,
        tooltip_column=-1,
    )
    _GTK3_ICONVIEW_SIGNALS = [
        "activate-cursor-item",
        "item-activated",
        "move-cursor",
        "select-all",
        "select-cursor-item",
        "selection-changed",
        "toggle-cursor-item",
        "unselect-all",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3IconView mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_ICONVIEW_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_ICONVIEW_PROPERTIES)

    def do_set_properties(
        self: _IconViewHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3IconView-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3IconView.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_activate_on_single_click(
            self.dic_properties["activate_on_single_click"]
        )
        self.set_column_spacing(self.dic_properties["column_spacing"])
        self.set_columns(self.dic_properties["columns"])
        self.set_item_orientation(self.dic_properties["item_orientation"])
        self.set_item_padding(self.dic_properties["item_padding"])
        self.set_item_width(self.dic_properties["item_width"])
        self.set_margin(self.dic_properties["margin"])
        self.set_markup_column(self.dic_properties["markup_column"])
        # Per the Gtk3 API documentation set_model() can take Gtk.TreeModel or None
        # as an argument.  We suppress the type checkers that get this wrong.
        self.set_model(self.dic_properties["model"])  # type: ignore[arg-type] # ty: ignore[invalid-argument-type] # pylint: disable=line-too-long
        self.set_pixbuf_column(self.dic_properties["pixbuf_column"])
        self.set_reorderable(self.dic_properties["reorderable"])
        self.set_row_spacing(self.dic_properties["row_spacing"])
        self.set_selection_mode(self.dic_properties["selection_mode"])
        self.set_spacing(self.dic_properties["spacing"])
        self.set_text_column(self.dic_properties["text_column"])
        self.set_tooltip_column(self.dic_properties["tooltip_column"])

    @property
    def cursor(
        self: _IconViewHost,
    ) -> tuple[bool, Gtk.TreePath | None, Gtk.CellRenderer | None]:
        """The path and cell of the current cursor.

        Returns
        -------
        tuple[bool, Gtk.TreePath | None, Gtk.CellRenderer | None]
            The path and cell of the current cursor or None if the cursor isn't
            currently set.
        """
        return self.get_cursor()

    @property
    def selected_items(self: _IconViewHost) -> list[Gtk.TreePath]:
        """The list of paths of all selected items.

        Returns
        -------
        list[Gtk.TreePath]
            The list of paths of all selected items.
        """
        return self.get_selected_items()

    @property
    def visible_range(self: _IconViewHost) -> tuple[Gtk.TreePath, Gtk.TreePath] | None:
        """The start and end path of the visible range.

        Returns
        -------
        tuple[Gtk.TreePath, Gtk.TreePath] | None
            A tuple with the start path and end path or None if nothing is selected.
        """
        return self.get_visible_range()


class GTK3IconView(Gtk.IconView, GTK3IconViewMixin):
    """Wrapper for version 3.0 Gtk.IconView."""

    def __init__(self, model: Gtk.TreeModel) -> None:
        """Initialize an instance of the GTK3IconView.

        Parameters
        ----------
        model : Gtk.TreeModel
            The Gtk.TreeModel to use for the GTK3IconView.
        """
        Gtk.IconView.__init__(self, model=model)
        GTK3IconViewMixin.__init__(self)

        self.dic_properties["model"] = model
