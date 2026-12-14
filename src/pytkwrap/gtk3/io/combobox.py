"""The pytkwrap GTK3ComboBox module.

Convenience wrapper for working with Gtk.ComboBox.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from datetime import date
from typing import TYPE_CHECKING, Any

# Third Party Imports
from gi.overrides.GdkPixbuf import Pixbuf  # type: ignore[import-untyped]

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.container.container import GTK3ContainerMixin
from pytkwrap.gtk3.mixins import GTK3WidgetAttributes, GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _ComboBoxHost


class GTK3ComboBoxMixin(GTK3ContainerMixin):
    """Mixin for GTK3ComboBox.

    Attributes
    ----------
    _DEFAULT_HEIGHT: int
        The default height of the GTK3ComboBox.
    _DEFAULT_WIDTH: int
        The default width of the GTK3ComboBox.
    _GTK3_COMBOBOX_ATTRIBUTES : GTK3WidgetAttributes
        Attributes specific to the GTK3ComboBox.
    _GTK3_COMBOBOX_PROPERTIES : GTK3WidgetProperties
        Properties specific to the GTK3ComboBox.
    _GTK3_COMBOBOX_SIGNALS : list[str]
        The list of signals specific to the GTK3ComboBox.

    Notes
    -----
    The following Gtk.ComboBOx methods are not wrapped in a convenience layer, but may
    be called directly:

        * get_active_iter()
        * get_has_entry()
        * get_popup_accessible()
        * popdown()
        * popup()
        * popup_for_device(device)
        * set_active_iter(iter)
        * set_row_separator_func(func, *data)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/ComboBox.html for details
    on these methods.
    """

    # Define private class attributes.
    _DEFAULT_HEIGHT: int = 30
    _DEFAULT_WIDTH: int = 200
    _GTK3_COMBOBOX_ATTRIBUTES = GTK3WidgetAttributes(
        default_value=-1,
        edit_signal="changed",
    )
    _GTK3_COMBOBOX_PROPERTIES = GTK3WidgetProperties(
        active=-1,
        active_id=None,
        border_width=0,
        button_sensitivity=Gtk.SensitivityType.AUTO,
        cell_area=None,
        column_span_column=-1,
        editing_canceled=False,
        entry_text_column=-1,
        has_entry=False,
        has_frame=True,
        id_column=-1,
        model=None,
        popup_fixed_width=True,
        popup_shown=False,
        row_span_column=-1,
        wrap_width=0,
    )
    _GTK3_COMBOBOX_SIGNALS: list[str] = [
        "changed",
        "editing-done",
        "format-entry-text",
        "move-active",
        "popdown",
        "popup",
        "remove-widget",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3ComboBox mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_attributes.update(self._GTK3_COMBOBOX_ATTRIBUTES)
        self.dic_properties.update(self._GTK3_COMBOBOX_PROPERTIES)
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_COMBOBOX_SIGNALS}
        )

        self.display_index = 0
        self.n_items = 0

    def do_set_properties(
        self: _ComboBoxHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3ComboBox-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3ComboBox.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_active(self.dic_properties["active"])
        self.set_active_id(self.dic_properties["active_id"])
        self.set_border_width(self.dic_properties["border_width"])
        self.set_button_sensitivity(self.dic_properties["button_sensitivity"])
        self.set_column_span_column(self.dic_properties["column_span_column"])
        self.set_entry_text_column(self.dic_properties["entry_text_column"])
        self.set_id_column(self.dic_properties["id_column"])
        self.set_popup_fixed_width(self.dic_properties["popup_fixed_width"])
        self.set_row_span_column(self.dic_properties["row_span_column"])
        self.set_wrap_width(self.dic_properties["wrap_width"])
        self.set_model(self.dic_properties["model"])

        self.set_property("has-frame", self.dic_properties["has_frame"])

    def do_get_options(self: _ComboBoxHost) -> dict[int, Any]:
        """Retrieve all the options in the GTK3ComboBox.

        Returns
        -------
        _options : dict[int, Any]
            A dict with the GTK3ComboBox index as the key and value at that position as
            the value.
        """
        _options = {}

        _model = self.get_model()
        if _model is None:
            return {}

        _iter = _model.get_iter_first()

        i = 0
        while _iter is not None:
            _options[i] = _model.get_value(_iter, self.display_index)
            _iter = _model.iter_next(_iter)
            i += 1

        return _options

    def do_load_combo(
        self: _ComboBoxHost,
        entries: list[
            str | list[str | int | Pixbuf | None] | tuple[str | int | Pixbuf | None],
        ],
    ) -> None:
        """Load the GTK3ComboBox.

        Parameters
        ----------
        entries : list
            The information to load into the GTK3ComboBox. This is always a list of
            lists where each internal list contains the information to be displayed,
            and there is one internal list for each ComboBox line.
        """
        if self.dic_properties["model"] is None or not isinstance(
            self.dic_properties["model"], Gtk.ListStore
        ):
            return

        self.dic_properties["model"].clear()

        _hid = self.dic_handler_id[str(self.dic_attributes["edit_signal"])]
        if _hid != -1:
            self.handler_block(_hid)
            try:
                self.dic_properties["model"].append([""] * self.n_items)
                for _entry in entries:
                    if isinstance(_entry, (list, tuple)):
                        self.dic_properties["model"].append(_entry)
                    else:
                        self.dic_properties["model"].append([_entry])
            finally:
                self.handler_unblock(_hid)

    def do_get_value(
        self: _ComboBoxHost, index: int | None = None, ident: str | None = None
    ) -> str:
        """Return the value in the index column for the active row or in the ident row.

        Parameters
        ----------
        index : int | None
            The column in the GTK3ComboBox model whose value is to be retrieved.
        ident : str | None
            The ID of the item in the GTK3ComboBox to retrieve.

        Returns
        -------
        _value : str
            The value of the item in the GTK3ComboBox.

        Notes
        -----
        When the on_changed() method calls this method, it will return the value of
        the active selection in the display_index column.
        """
        if ident is not None:
            return self.get_value_at_id(ident)

        # If no index is specified, default to the display index.
        index = self.display_index if index is None else index
        return self.get_value_at_index(index)

    def do_set_value(
        self: _ComboBoxHost,
        value: bool | date | float | int | object | str | tuple | None,
    ) -> None:
        """Set the GTK3ComboBox active selection.

        Parameters
        ----------
        value : bool | date | float | int | object | str | tuple | None
            The index of the item in the GTK3ComboBox to set active if value is a
            float or int.  The ID of the item in the GTK3ComboBox to set active if
            value is a str.
        """
        if isinstance(value, (float, int)):
            self.set_active(int(value))
        elif isinstance(value, str):
            self.set_active_id(value)
        else:
            super().do_set_value(  # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long
                value
            )

    def get_value_at_id(self: _ComboBoxHost, ident: str) -> str:
        """Return the value in the GTK3ComboBox model at display_index found with <id_>.

        Parameters
        ----------
        ident : str
            The ID of the item in the GTK3ComboBox to retrieve.

        Returns
        -------
        _value : str
            The value of the item in the GTK3ComboBox with the given id.

        Notes
        -----
        This will return the value that would be displayed in the GTK3ComboBox if the
        ident row was selected, not necessarily the currently active selection.
        """
        if self.dic_properties["model"] is None or not isinstance(
            self.dic_properties["model"], Gtk.ListStore
        ):
            return ""

        _iter = self.dic_properties["model"].get_iter_first()
        while _iter is not None:
            if (
                self.dic_properties["model"].get_value(
                    _iter, self.dic_properties["id_column"]
                )
                == ident
            ):
                return self.dic_properties["model"].get_value(_iter, self.display_index)
            _iter = self.dic_properties["model"].iter_next(_iter)

        return ""

    def get_value_at_index(self: _ComboBoxHost, display_index: int = -1) -> str:
        """Return the value in the GTk3ComboBox model found at <display_index> position.

        Parameters
        ----------
        display_index : int
            The column in the GTK3ComboBox model whose value is to be retrieved.

        Returns
        -------
        _value : str
            The value of the item in the GTK3ComboBox at the given index.
        """
        display_index = self.display_index if display_index == -1 else display_index

        if self.dic_properties["model"] is None or not isinstance(
            self.dic_properties["model"], Gtk.ListStore
        ):
            return ""

        _row = self.get_active_iter()
        if isinstance(_row, Gtk.TreeIter):
            return self.dic_properties["model"].get_value(_row, display_index)

        return ""


class GTK3ComboBox(Gtk.ComboBox, GTK3ComboBoxMixin):
    """Wrapper for version 3.0 Gtk.ComboBox."""

    def __init__(
        self,
        has_entry: bool = False,
        model: Gtk.TreeModel | None = None,
        id_column: int | None = None,
    ) -> None:
        """Initialize an instance of the GTK3ComboBox.

        Parameters
        ----------
        has_entry : bool
            Whether to create the ComboBox with an entry.
        model : Gtk.TreeModel | None
            The model to use for the ComboBox.
        id_column : int | None
            The column in the model that will contain the string ID.
        """
        Gtk.ComboBox.__init__(self, has_entry=has_entry, model=model)
        GTK3ComboBoxMixin.__init__(self)

        self.dic_properties["has_entry"] = has_entry
        self.dic_properties["model"] = model

        if model is not None:
            self.n_items = model.get_n_columns()

        if id_column is not None:
            self.dic_properties["id_column"] = id_column
            self.set_id_column(id_column)
