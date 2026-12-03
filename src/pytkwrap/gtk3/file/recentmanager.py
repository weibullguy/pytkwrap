"""The pytkwrap GTK3RecentManager module.

Convenience wrapper for working with Gtk.RecentManager.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.mixins import GTK3GObjectMixin, GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _RecentManagerHost


class GTK3RecentManagerMixin(GTK3GObjectMixin):
    """Mixin class for GTK3RecentManager.

    Attributes
    ----------
    _GTK3_RECENTMANAGER_PROPERTIES : GTK3WidgetProperties
        List of properties specific to the GTK3RecentManager.
    _GTK3_RECENTMANAGER_SIGNALS : list[str]
        List of signals specific to the GTK3RecentManager.

    Notes
    -----
    The following Gtk.RecentManager methods are not wrapped in a convenience layer,
    but may be called directly:

        * has_item(uri)
        * lookup_item(uri)
        * move_item(uri, new_uri)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/RecentManager.html for
    details on these methods.
    """

    _GTK3_RECENTMANAGER_PROPERTIES = GTK3WidgetProperties(filename=None)
    _GTK3_RECENTMANAGER_SIGNALS = [
        "changed",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3RecentManager mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_RECENTMANAGER_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_RECENTMANAGER_PROPERTIES)

    def do_add_recent(
        self: _RecentManagerHost,
        uri: str,
        recent_data: Gtk.RecentData | None = None,
    ) -> bool:
        """Add a recent file.

        Parameters
        ----------
        uri : str
            A valid URI pointing to the file to add to the manager.
        recent_data : Gtk.RecentData, optional
            Metadata to associate with the file.

        Returns
        -------
        bool
            True if the new item was successfully added, False otherwise.
        """
        if recent_data is None:
            return self.add_item(uri)
        return self.add_full(uri, recent_data)

    def do_remove_recent(
        self: _RecentManagerHost, uri: str, remove_all: bool = False
    ) -> bool:
        """Remove a recent file.

        Parameters
        ----------
        uri : str
            The URI of the file to remove.
        remove_all : bool, optional
            True to remove all items, False to remove only the item with the given URI.

        Returns
        -------
        bool
            True if the item was successfully removed, False otherwise.
        """
        if remove_all:
            return bool(self.purge_items())
        return self.remove_item(uri)

    @property
    def recent_items(self: _RecentManagerHost) -> list[Gtk.RecentData]:
        """The list of Gtk.RecentData objects."""
        return self.get_items()


class GTK3RecentManager(Gtk.RecentManager, GTK3RecentManagerMixin):
    """Wrapper for version 3.0 Gtk.RecentManager."""

    def __init__(self, filename: str | None = None) -> None:
        """Initialize an instance of the GTK3RecentManager.

        Parameters
        ----------
        filename : str | None, optional
            The full path to the file to be used to store and read the recently used
            resources list.  Defaults to None.
        """
        Gtk.RecentManager.__init__(self, filename=filename)
        GTK3RecentManagerMixin.__init__(self)

        self.dic_properties["filename"] = filename
