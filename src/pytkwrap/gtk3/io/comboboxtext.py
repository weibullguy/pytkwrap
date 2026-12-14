"""The pytkwrap GTK3ComboBoxText module.

Convenience wrapper for working with Gtk.ComboBoxText.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from typing import TYPE_CHECKING

# Third Party Imports
from gi.overrides.GdkPixbuf import Pixbuf  # type: ignore[import-untyped]

# pytkwrap Package Imports
from pytkwrap.exceptions import WrongTypeError
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.io.combobox import GTK3ComboBoxMixin

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _ComboBoxTextHost


class GTK3ComboBoxTextMixin(GTK3ComboBoxMixin):
    """Mixin for GTK3ComboBoxText.

    Attributes
    ----------
    _DEFAULT_HEIGHT : int
        The default height of the GTK3ComboBoxText.
    _DEFAULT_WIDTH : int
        The default width of the GTK3ComboBoxText.

    Notes
    -----
    The following Gtk.ComboBoxText methods are not wrapped in a convenience layer,
    but may be called directly:

        * append(id, text)
        * append_text(text)
        * prepend(id, text)
        * prepend_text(text)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/ComboBoxText.html for
    details on these methods.
    """

    # Define private class attributes.
    _DEFAULT_HEIGHT: int = 30
    _DEFAULT_WIDTH: int = 200

    def do_add_entry(
        self: _ComboBoxTextHost, entry: str, position: int, ident: str | None = None
    ) -> None:
        """Add an entry to the GTK3ComboBoxText at index.

        Parameters
        ----------
        entry : str
            The entry to add to the GTK3ComboBoxText.
        position : int
            The position in the existing list to add the entry.  If the position is
            negative, then the entry is appended to the end of the list.
        ident : str | None
            The ID of the new entry to place in the ID column.
        """
        if isinstance(ident, str):
            self.insert(position, ident, entry)
        else:
            self.insert_text(position, entry)

    def do_clear_entry(self: _ComboBoxTextHost, index: int = -1) -> None:
        """Clear the GTK3ComboBoxText entry at the specified index.

        Parameters
        ----------
        index : int
            The index of the item to clear.  Set to -1 to clear all items,
            the default behavior.
        """
        if index == -1:
            self.remove_all()
        self.remove(index)

    def do_load_combo(
        self: _ComboBoxTextHost,
        entries: list[
            str | list[str | int | Pixbuf | None] | tuple[str | int | Pixbuf | None],
        ],
    ) -> None:
        """Load the GTK3ComboBoxText.

        Parameters
        ----------
        entries : list
            The information to load into the GTK3ComboBoxText.

        Raises
        ------
        WrongTypeError
            If passed anything other than a list of strings.
        """
        if not all(isinstance(_entry, str) for _entry in entries):
            raise WrongTypeError("All entries for a GTK3ComboBoxText must be strings.")

        self.remove_all()
        self.insert_text(-1, "")

        _hid = self.dic_handler_id[str(self.dic_attributes["edit_signal"])]
        if _hid != -1:
            self.handler_block(_hid)
            try:
                for _entry in entries:
                    self.insert_text(-1, str(_entry))
            finally:
                self.handler_unblock(_hid)

    @property
    def active_text(self: _ComboBoxTextHost) -> str:
        """The currently active text."""
        return self.get_active_text()


class GTK3ComboBoxText(Gtk.ComboBoxText, GTK3ComboBoxTextMixin):
    """Wrapper for version 3.0 Gtk.ComboBoxText."""

    def __init__(
        self,
        has_entry: bool = False,
        model: Gtk.ListStore | None = None,
        id_column: int | None = None,
    ) -> None:
        """Initialize an instance of the GTK3ComboBoxText.

        Parameters
        ----------
        has_entry : bool
            Indicates whether GTK3ComboBoxText will have an entry.
        model : Gtk.ListStore | None
            The model to use for the GTK3ComboBoxText.
        id_column : int | None
            The column in the model that will contain the string ID.
        """
        Gtk.ComboBoxText.__init__(
            self,
            has_entry=has_entry,
            model=model,
        )
        GTK3ComboBoxTextMixin.__init__(self)

        self.dic_properties["has_entry"] = has_entry
        self.dic_properties["model"] = model

        if model is not None:
            self.n_items = model.get_n_columns()

        if id_column is not None:
            self.dic_properties["id_column"] = id_column
            self.set_id_column(id_column)
