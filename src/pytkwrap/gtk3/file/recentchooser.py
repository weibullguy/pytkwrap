"""The pytkwrap GTK3RecentChooser module.

Shared convenience layer for working with Gtk.RecentChooser implementors.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING, Any

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.mixins import GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _RecentChooserHost


class GTK3RecentChooserMixin:
    """Mixin class for implementations of the Gtk.RecentChooser.

    Attributes
    ----------
    _GTK3_RECENTCHOOSER_PROPERTIES : GTK3WidgetProperties
        Properties specific to the GTK3RecentChooser.
    _GTK3_RECENTCHOOSER_SIGNALS : list[str]
        List of signals specific to the GTK3RecentChooser.

    Notes
    -----
    The following Gtk.RecentChooser methods are not wrapped in a convenience layer, but
    may be called directly:

        * add_filter(filter)
        * remove_filter(filter)
        * select_all()
        * select_uri(uri)
        * set_current_uri(uri)
        * set_sort_func(sort_func, *sort_data)
        * unselect_all()
        * unselect_uri(uri)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/RecentChooser.html for
    details on these methods.
    """

    _GTK3_RECENTCHOOSER_PROPERTIES = GTK3WidgetProperties(
        filter=None,
        limit=50,
        local_only=True,
        recent_manager=None,
        select_multiple=False,
        show_icons=True,
        show_not_found=True,
        show_private=False,
        show_tips=False,
        sort_type=Gtk.RecentSortType.NONE,
    )
    _GTK3_RECENTCHOOSER_SIGNALS = [
        "item-activated",
        "selection-changed",
    ]

    # Declared (not assigned) so type checkers know these exist.  They are created by
    # PyTkWrapMixin/GTK3GObjectMixin further along the MRO.
    dic_handler_id: dict[str, int]
    dic_properties: Any

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_RECENTCHOOSER_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_RECENTCHOOSER_PROPERTIES)

    def do_set_properties(
        self: _RecentChooserHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3RecentChooser-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3RecentChooser.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_limit(self.dic_properties["limit"])
        self.set_local_only(self.dic_properties["local_only"])
        self.set_select_multiple(self.dic_properties["select_multiple"])
        self.set_show_icons(self.dic_properties["show_icons"])
        self.set_show_not_found(self.dic_properties["show_not_found"])
        self.set_show_private(self.dic_properties["show_private"])
        self.set_show_tips(self.dic_properties["show_tips"])
        self.set_sort_type(self.dic_properties["sort_type"])

        if self.dic_properties["filter"] is not None:
            self.set_filter(self.dic_properties["filter"])  # type: ignore[arg-type] # ty: ignore[invalid-argument-type] # pylint: disable=line-too-long

    @property
    def current_item(self: _RecentChooserHost) -> Gtk.RecentInfo:
        """The currently selected Gtk.RecentInfo.

        Returns
        -------
        Gtk.RecentInfo
            The currently selected Gtk.RecentInfo.
        """
        return self.get_current_item()

    @property
    def current_uri(self: _RecentChooserHost) -> str | None:
        """The currently selected URI.

        Returns
        -------
        str | None
            The currently selected URI or None if no item is selected.
        """
        return self.get_current_uri()

    @property
    def filters(self: _RecentChooserHost) -> list[Gtk.RecentFilter]:
        """The list of current user-selectable filters.

        Returns
        -------
        list[Gtk.RecentFilter]
            The list of the current set of user-selectable filters.
        """
        return self.list_filters()

    @property
    def items(self: _RecentChooserHost) -> list[Gtk.RecentInfo]:
        """The list of recently used resources.

        Returns
        -------
        list[Gtk.RecentInfo]
            The list of recently used resources.
        """
        return self.get_items()

    @property
    def uris(self: _RecentChooserHost) -> list[str]:
        """The list of recently used resources URI.

        Returns
        -------
        list[str]
            The list of recently used resources URI.
        """
        return self.get_uris()
