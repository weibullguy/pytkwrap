"""The pytkwrap GTK3SearchEntry module.

Convenience wrapper for working with Gtk.SearchEntry.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.io.entry import GTK3EntryMixin


class GTK3SearchEntryMixin(GTK3EntryMixin):
    """Mixin class for GTK3SearchEntry.

    Attributes
    ----------
    _GTK3_SEARCHENTRY_SIGNALS : list
        The list of signal names specifically associated with the GTK3SearchEntry.

    Notes
    -----
    The following Gtk.SearchEntry methods are not wrapped in a convenience layer,
    but may be called directly:

        * handle_event(event)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/SearchEntry.html for
    details on these methods.
    """

    _GTK3_SEARCHENTRY_SIGNALS: list[str] = [
        "next-match",
        "previous-match",
        "search-changed",
        "stop-search",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3SearchEntry mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_SEARCHENTRY_SIGNALS}
        )


class GTK3SearchEntry(Gtk.SearchEntry, GTK3SearchEntryMixin):
    """The GTK3SearchEntry class."""

    def __init__(self) -> None:
        """Initialize an instance of the GTK3SearchEntry widget."""
        Gtk.SearchEntry.__init__(self)
        GTK3SearchEntryMixin.__init__(self)
