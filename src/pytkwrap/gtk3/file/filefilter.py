"""The pytkwrap GTK3FileFilter module.

Convenience wrapper for working with Gtk.FileFilter.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# Standard Library Imports
from collections.abc import Callable

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.mixins import GTK3GObjectMixin


class GTK3FileFilter(Gtk.FileFilter, GTK3GObjectMixin):
    """Wrapper for version 3.0 Gtk.FileFilter.

    Notes
    -----
    The following Gtk.FileFilter methods are not wrapped in a convenience layer, but
    may be called directly:

        * add_pixbuf_formats()
        * set_name(name)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/FileFilter.html for
    details on these methods.
    """

    def __init__(self, name: str | None = None) -> None:
        """Initialize an instance of the GTK3FileFilter.

        Parameters
        ----------
        name : str | None
            The human-readable name of the filter.
        """
        Gtk.FileFilter.__init__(self)
        GTK3GObjectMixin.__init__(self)

        self.set_name(name)

    def do_set_filter(
        self,
        *data: object | None,
        mime_types: list[str] | None = None,
        patterns: list[str] | None = None,
        needed: Gtk.FileFilterFlags | None = None,
        func: Callable | None = None,
    ):
        """Set the filter ruleset for this file filter.

        This method sets the filter for this file filter to use.  You can set a mime
        type, a shell style glob pattern, or a custom filter function.  The order of
        preference for setting the filter is: mime type, pattern, custom filter.
        Thus, if you pass in a mime type and a pattern, the filter will be set using
        the mime type.

        Parameters
        ----------
        *data : object | None
            Data to pass to the custom filter function.  Defaults to None.
        mime_types : list[str] | None
            A list of mime types to filter on.  Defaults to None.
        patterns : list[str] | None
            A list of shell style glob patterns to use as the filter rule.  Defaults to
            None.
        needed : Gtk.FileFilterFlags | None
            Bitfield of flags indicating the information needed by the custom filter.
            Defaults to None.
        func : Gtk.FileFilterFunc | None
            The callback function to use for filtering.  If the function returns
            True, the file(s) will be displayed.  Defaults to None.
        """
        if mime_types is not None:
            for _mime_type in mime_types:
                self.add_mime_type(_mime_type)
        elif patterns is not None:
            for _pattern in patterns:
                self.add_pattern(_pattern)
        elif func is not None:
            self.add_custom(needed, func, *data)  # type: ignore[arg-type] # ty: ignore[invalid-argument-type]  # pylint: disable=line-too-long

    @property
    def name(self) -> str | None:
        """The human-readable name of the GTK3FileFilter.

        Returns
        -------
        str | None
            The human-readable name of the GTK3FileFilter or None if the name is not
            set.
        """
        return self.get_name()
