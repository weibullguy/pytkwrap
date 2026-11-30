"""The pytkwrap GTK3FileChooserButton module.

Convenience wrapper for working with Gtk.FileChooserButton.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gio, Gtk
from pytkwrap.gtk3.container.box import GTK3BoxMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _FileChooserButtonHost


class GTK3FileChooserButtonMixin(GTK3BoxMixin):
    """Mixin class for GTK3FileChooserButton.

    Attributes
    ----------
    _GTK3_FILECHOOSERBUTTON_PROPERTIES : GTK3WidgetProperties
        GTK3FileChooserButton-specific properties.
    _GTK3_FILECHOOSERBUTTON_SIGNALS : list[str]
        List of GTK3FileChooserButton-specific signals.

    Notes
    -----
    The following Gtk.FileChooser methods are inherited by the GTK3FileChooserButton,
    but not wrapped in a convenience layer.  They may be called directly:

        * add_choice(id, label, options, option_labels)
        * add_filter(filter)
        * add_shortcut_folder(folder)
        * add_shortcut_folder_uri(uri)
        * get_choice(id)
        * get_current_name()
        * get_filenames() +
        * get_files() +
        * get_uris() +
        * list_shortcut_folder_uris()
        * list_shortcut_folders()
        * remove_choice(id)
        * remove_filter(filter)
        * remove_shortcut_folder(folder)
        * remove_shortcut_folder_uri(uri)
        * select_all() +
        * set_current_name(name)
        * set_select_multiple(select_multiple) +
        * unselect_all() +

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/FileChooser.html for
    details on these methods.

    The GTK3FileChooserButton cannot select multiple files, thus all the
    Gtk.FileChooser methods that deal with multiply selected files (those marked with
    a +) should not be used.
    """

    _GTK3_FILECHOOSERBUTTON_PROPERTIES = GTK3WidgetProperties(
        action=Gtk.FileChooserAction.OPEN,
        create_folders=True,
        dialog=None,
        do_overwrite_confirmation=False,
        extra_widget=None,
        filter=None,
        local_only=True,
        preview_widget=None,
        preview_widget_active=True,
        select_multiple=False,
        show_hidden=False,
        title="Select a File",
        use_preview_label=True,
        width_chars=-1,
    )
    _GTK3_FILECHOOSERBUTTON_SIGNALS = [
        "confirm-overwrite",
        "current-folder-changed",
        "file-activated",
        "file-set",
        "selection-changed",
        "update-preview",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3FileChooserButton mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_FILECHOOSERBUTTON_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_FILECHOOSERBUTTON_PROPERTIES)

    def do_set_properties(
        self: _FileChooserButtonHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3FileChooserButton-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3FileChooserButton.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_title(self.dic_properties["title"])
        self.set_width_chars(self.dic_properties["width_chars"])

        # These are Gtk.FileChooser methods inherited by the GTK3FileChooserButton.
        self.set_create_folders(self.dic_properties["create_folders"])
        self.set_do_overwrite_confirmation(
            self.dic_properties["do_overwrite_confirmation"]
        )
        self.set_local_only(self.dic_properties["local_only"])
        self.set_preview_widget_active(self.dic_properties["preview_widget_active"])
        self.set_show_hidden(self.dic_properties["show_hidden"])
        self.set_use_preview_label(self.dic_properties["use_preview_label"])

        if self.dic_properties["action"] is not None:
            self.set_action(self.dic_properties["action"])

        if self.dic_properties["extra_widget"] is not None:
            self.set_extra_widget(self.dic_properties["extra_widget"])

        if self.dic_properties["filter"] is not None:
            self.set_filter(self.dic_properties["filter"])

        if self.dic_properties["preview_widget"] is not None:
            self.set_preview_widget(self.dic_properties["preview_widget"])

    def do_get_current_folder(
        self: _FileChooserButtonHost,
        as_file: bool = False,
        as_uri: bool = False,
    ) -> Gio.File | str | None:
        """Return the current folder of the GTK3FileChooserButton.

        Parameters
        ----------
        as_file : bool
            Whether to return the current folder as a Gio.File.
        as_uri : bool
            Whether to return the current folder as a URI string.

        Returns
        -------
        Gio.File | str | None
            The current folder in the format requested or None if the current folder
            is not set.
        """
        if as_file:
            return self.get_current_folder_file()

        if as_uri:
            return self.get_current_folder_uri()
        return self.get_current_folder()

    def do_get_file(
        self: _FileChooserButtonHost,
        as_file: bool = False,
        as_preview: bool = False,
        as_uri: bool = False,
    ) -> Gio.File | str | None:
        """Return the currently selected file.

        Parameters
        ----------
        as_file : bool
            Whether to return the currently selected file or preview file as a Gio.File.
        as_preview : bool
            Whether to return the file that should be previewed.
        as_uri : bool
            Whether to return the currently selected or preview file as a URI.

        Returns
        -------
        Gio.File | str | None
            The Gio.File, filename, or URI of the currently selected file.
        """
        if as_preview:
            if as_file:
                return self.get_preview_file()
            if as_uri:
                return self.get_preview_uri()
            return self.get_preview_filename()

        if as_file:
            return self.get_file()
        if as_uri:
            return self.get_uri()
        return self.get_filename()

    def do_select_file(
        self: _FileChooserButtonHost,
        filename: Gio.File | str,
        as_file: bool = False,
        as_uri: bool = False,
    ) -> bool:
        """Select a file by filename, URI, or Gio.File.

        Parameters
        ----------
        filename : Gio.File | str
            The Gio.File, filename, or URI to select.
        as_file : bool
            Whether to select the file using the Gio.File.
        as_uri : bool
            Whether the filename is a URI.

        Returns
        -------
        bool
        """
        if as_file:
            return self.select_file(filename)

        if as_uri:
            return self.select_uri(filename)
        return self.select_filename(filename)

    def do_set_current_folder(
        self: _FileChooserButtonHost,
        folder: Gio.File | str,
        as_file: bool = False,
        as_uri: bool = False,
    ) -> bool:
        """Set the current folder by Gio.File, filename, or URI.

        Parameters
        ----------
        folder : Gio.File | str
            The Gio.File or name of the file or URI to select.
        as_file : bool
            Whether to set the file by Gio.File.
        as_uri : bool
            Whether to set the file by URI.

        Returns
        -------
        bool
        """
        if as_file:
            return self.set_current_folder_file(folder)

        if as_uri:
            return self.set_current_folder_uri(folder)
        return self.set_current_folder(folder)

    def do_set_file(
        self: _FileChooserButtonHost,
        filename: Gio.File | str,
        as_file: bool = False,
        as_uri: bool = False,
    ) -> bool:
        """Set a file by Gio.File, filename, or URI.

        Parameters
        ----------
        filename : Gio.File | str
            The Gio.File or name of the file or URI to select.
        as_file : bool
            Whether to set the file by Gio.File.
        as_uri : bool
            Whether to set the file by URI.

        Returns
        -------
        bool
        """
        if as_uri:
            return self.set_uri(filename)

        if as_file:
            return self.set_file(filename)
        return self.set_filename(filename)

    def do_unselect_file(
        self: _FileChooserButtonHost,
        filename: Gio.File | str,
        as_file: bool = False,
        as_uri: bool = False,
    ) -> bool:
        """Unselect a file by filename, URI, or Gio.File.

        Parameters
        ----------
        filename : Gio.File | str
            The Gio.File, filename, or URI to select.
        as_file : bool
            Whether to select the file using the Gio.File.
        as_uri : bool
            Whether the filename is a URI.

        Returns
        -------
        bool
        """
        if as_file:
            return self.unselect_file(filename)

        if as_uri:
            return self.unselect_uri(filename)
        return self.unselect_filename(filename)

    @property
    def filters(self: _FileChooserButtonHost) -> list[Gtk.FileFilter]:
        """The list of current user-selectable filters.

        Returns
        -------
        list[Gtk.FileFilter]
            The list of the current set of user-selectable filters.
        """
        return self.list_filters()


class GTK3FileChooserButton(Gtk.FileChooserButton, GTK3FileChooserButtonMixin):
    """Wrapper for version 3.0 Gtk.FileChooserButton."""

    def __init__(
        self,
        title: str = "Select a File",
        action: Gtk.FileChooserAction = Gtk.FileChooserAction.OPEN,
        dialog: Gtk.FileChooser | None = None,
    ) -> None:
        """Initialize an instance of the GTK3FileChooserButton.

        Parameters
        ----------
        title : str
            The title of the browse dialog.
        action : Gtk.FileChooserAction
            The action mode for the widget.  Options are:
                * Gtk.FileChooserAction.OPEN
                * Gtk.FileChooserAction.SAVE
                * Gtk.FileChooserAction.SELECT_FOLDER
                * Gtk.FileChooserAction.CREATE_FOLDER
        dialog : Gtk.FileChooser | None
            The widget to use as the dialog.
        """
        Gtk.FileChooserButton.__init__(self, title=title, action=action, dialog=dialog)
        GTK3FileChooserButtonMixin.__init__(self)

        self.dic_properties["action"] = action
        self.dic_properties["dialog"] = dialog
        self.dic_properties["title"] = title

        self.set_action(action)
