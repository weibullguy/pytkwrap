"""The pytkwrap GTK3FileChooserNative module.

.. author:: Doyle Rowland
.. copyright:: Since 2007, all rights reserved.
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.dialog.nativedialog import GTK3NativeDialogMixin
from pytkwrap.gtk3.file.filechooser import GTK3FileChooserMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _FileChooserNativeHost


class GTK3FileChooserNativeMixin(GTK3FileChooserMixin, GTK3NativeDialogMixin):
    """Mixin class for GTK3FileChooserNative.

    Attributes
    ----------
    _GTK3_FILECHOOSERNATIVE_PROPERTIES : GTK3WidgetProperties
        Properties specific to the GTK3FileChooserNative

    Notes
    -----
    The GTK3FileChooserNative does not provide support for the signals that are
    emitted when the user navigates in the dialog, including:

        * current-folder-changed
        * selection-changed
        * file-activated
        * confirm-overwrite

    GTK3FileChooserNative can also not user the methods that directly control user
    navigation:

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

    _GTK3_FILECHOOSERNATIVE_PROPERTIES = GTK3WidgetProperties(
        accept_label=None,
        cancel_label=None,
    )

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3FileChooserNative mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_properties.update(self._GTK3_FILECHOOSERNATIVE_PROPERTIES)

    def do_set_properties(
        self: _FileChooserNativeHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3FileChooserNative-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTKFileChooserNative.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_accept_label(self.dic_properties["accept_label"])
        self.set_cancel_label(self.dic_properties["cancel_label"])


class GTK3FileChooserNative(Gtk.FileChooserNative, GTK3FileChooserNativeMixin):
    """Wrapper for version 3.0 Gtk.FileChooserNative."""

    def __init__(
        self,
        title: str = "",
        action: Gtk.FileChooserAction = Gtk.FileChooserAction.OPEN,
        accept_label: str | None = None,
        cancel_label: str | None = None,
    ) -> None:
        """Initialize an instance of the GTK3FileChooserNative.

        Parameters
        ----------
        title : str
            The title of the native.
        action : Gtk.FileChooserAction
            Open or save mode for the dialog.
        accept_label : str | None
            Text to go in the accept button or None for default.
        cancel_label : str | None
            Text to go in the cancel button or None for default.
        """
        Gtk.FileChooserNative.__init__(
            self,
            title=title,
            action=action,
            accept_label=accept_label,
            cancel_label=cancel_label,
        )
        GTK3FileChooserNativeMixin.__init__(self)

        self.dic_properties["accept_label"] = accept_label
        self.dic_properties["action"] = action
        self.dic_properties["cancel_label"] = cancel_label
        self.dic_properties["title"] = title
