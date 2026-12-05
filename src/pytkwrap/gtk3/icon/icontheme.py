"""The pytkwrap GTK3IconTheme module.

Convenience wrapper for working with Gtk.IconTheme.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from _collections_abc import Mapping, Sequence
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gio, Gtk
from pytkwrap.gtk3.mixins import GTK3GObjectMixin, GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _IconThemeHost


class GTK3IconThemeMixin(GTK3GObjectMixin):
    """Mixin class for GTK3IconTheme.

    Notes
    -----
    The following Gtk.IconTheme methods are not wrapped in a convenience layer, but may
    be called directly:

        * add_resource_path(path)
        * append_search_path(path)
        * get_icon_sizes(icon_name)
        * has_icon(icon_name)
        * list_icons(context)
        * load_icon(icon_name, size, flags)
        * load_icon_for_scale(icon_name, size, scale, flags)
        * load_surface(icon_name, size, flags)
        * prepend_search_path(path)
        * rescan_if_needed()

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/IconTheme.html for
    details on these methods.
    """

    _GTK3_ICONTHEME_PROPERTIES = GTK3WidgetProperties(
        screen=None,
        search_path=None,
        theme=None,
    )
    _GTK3_ICONTHEME_SIGNALS = ["changed"]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3IconTheme mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_ICONTHEME_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_ICONTHEME_PROPERTIES)

    def do_set_properties(
        self: _IconThemeHost,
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

        self.set_custom_theme(self.dic_properties["theme"])

        if self.dic_properties["screen"] is not None:
            self.set_screen(self.dic_properties["screen"])

        if self.dic_properties["search_path"] is not None:
            self.set_search_path(self.dic_properties["search_path"])

    def do_get_icon(
        self: _IconThemeHost,
        icons: list[str],
        size: int,
        flags: Gtk.IconLookupFlags,
        scale: int = 0,
        gicon: Gio.Icon | None = None,
    ) -> Gtk.IconInfo:
        """Return a Gtk.IconInfo object for the icon name(s).

        Parameters
        ----------
        icons : list[str]
            A list of icon names to look up.
        size : int
            The desired icon size.
        flags : Gtk.IconLookupFlags
            Flags modifying the behavior of the icon lookup.
        scale : int, optional
            The desired scale factor.  The default is 0.
        gicon : Gio.Icon, optional
            A Gio.Icon to look up.  The default is None.

        Returns
        -------
        A Gtk.IconInfo object for the icon name(s).
        """
        if gicon is not None:
            if scale > 0:
                return self.lookup_by_gicon_for_scale(gicon, size, scale, flags)
            return self.lookup_by_gicon(gicon, size, flags)

        if scale > 0:
            if len(icons) > 1:
                return self.choose_icon_for_scale(icons, size, scale, flags)
            return self.lookup_icon_for_scale(icons[0], size, scale, flags)

        if len(icons) > 1:
            return self.choose_icon(icons, size, flags)
        return self.lookup_icon(icons[0], size, flags)

    @staticmethod
    def do_get_icon_info(icon: Gtk.IconInfo) -> dict[str, bool | int | str | None]:
        """Return a dict of information about the icon.

        Parameters
        ----------
        icon : Gtk.IconInfo
            The icon to get information about.

        Returns
        -------
        A dictionary containing the following keys:
            base_scale : int
            base_size : int
            filename : str
            symbolic : bool
        """
        return {
            "base_scale": icon.get_base_scale(),
            "base_size": icon.get_base_size(),
            "filename": icon.get_filename(),
            "symbolic": icon.is_symbolic(),
        }

    @property
    def contexts(self: _IconThemeHost) -> list[str]:
        """The names of all the contexts for the icon theme.

        Returns
        -------
        A list of strings representing the contexts.
        """
        return self.list_contexts()

    @property
    def example_icon_name(self: _IconThemeHost) -> str | None:
        """The name of an example icon or None.

        Returns
        -------
        The name of an example icon or None.
        """
        return self.get_example_icon_name()


class GTK3IconTheme(Gtk.IconTheme, GTK3IconThemeMixin):
    """Wrapper for version 3.0 Gtk.IconTheme."""

    def __init__(self) -> None:
        """Initialize an instance of the GTK3IconTheme."""
        Gtk.IconTheme.__init__(self)
        GTK3IconThemeMixin.__init__(self)
