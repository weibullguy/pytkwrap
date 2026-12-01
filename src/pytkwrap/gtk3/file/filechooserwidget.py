"""The pytkwrap GTK3FileChooserWidget module.

Convenience wrapper for working with Gtk.FileChooserWidget.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.container.box import GTK3BoxMixin
from pytkwrap.gtk3.file.filechooser import GTK3FileChooserMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _FileChooserWidgetHost


class GTK3FileChooserWidgetMixin(GTK3FileChooserMixin, GTK3BoxMixin):
    """Mixin class for GTK3FileChooserWidget.

    Attributes
    ----------
    _GTK3_FILECHOOSERWIDGET_PROPERTIES : GTK3WidgetProperties
        Properties specific to the GTK3FileChooserWidget.
    _GTK3_FILECHOOSERWIDGET_SIGNALS : list[str]
        Signals specific to the GTK3FileChooserWidget.

    Notes
    -----
    GTK3FileChooserWidget can not use the methods that directly control user navigation:

        * set_current_folder()
        * set_current_folder_file()
        * set_current_folder_uri()
        * set_file()
        * set_filename()
        * set_uri()
        * select_all()
        * unselect_all()
        * unselect_filename()
    """

    _GTK3_FILECHOOSERWIDGET_PROPERTIES = GTK3WidgetProperties(
        search_mode=False,
    )
    _GTK3_FILECHOOSERWIDGET_SIGNALS = [
        "desktop-folder",
        "down-folder",
        "home-folder",
        "location-popup",
        "location-popup-on-paste",
        "location-toggle-popup",
        "places-shortcut",
        "quick-bookmark",
        "recent-shortcut",
        "search-shortcut",
        "show-hidden",
        "up-folder",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3FileChooserWidget mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_FILECHOOSERWIDGET_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_FILECHOOSERWIDGET_PROPERTIES)

    def do_set_properties(
        self: _FileChooserWidgetHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3FileChooserWidget-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTKFileChooserWidget.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_property(
            "search-mode",
            self.dic_properties["search_mode"],
        )


class GTK3FileChooserWidget(Gtk.FileChooserWidget, GTK3FileChooserWidgetMixin):
    """Wrapper for version 3.0 Gtk.FileChooserWidget."""

    def __init__(
        self,
        action: Gtk.FileChooserAction = Gtk.FileChooserAction.OPEN,
    ) -> None:
        """Initialize an instance of the GTK3FileChooserWidget.

        Parameters
        ----------
        action : Gtk.FileChooserAction
            The open or save mode for the widget.
        """
        Gtk.FileChooserWidget.__init__(self, action=action)
        GTK3FileChooserWidgetMixin.__init__(self)
