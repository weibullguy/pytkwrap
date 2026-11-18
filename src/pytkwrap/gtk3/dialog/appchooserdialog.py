"""The pytkwrap GTK3AppChooserDialog module.

Convenience wrapper for working with Gtk.AppChooserDialog.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gio, Gtk
from pytkwrap.gtk3.dialog.dialog import GTK3DialogMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _AppChooserDialogHost


class GTK3AppChooserDialogMixin(GTK3DialogMixin):
    """Mixin class for GTK3AppChooserDialog.

    Attributes
    ----------
    _GTK3_APPCHOOSERDIALOG_PROPERTIES : GTK3WidgetProperties
        GTK3AppChooserDialog-specific properties.
    flags : Gtk.DialogFlags
        The Gtk.DialogFlags set for the GTK3AppChooserDialog.

    Notes
    -----
    The following Gtk.AppChooserDialog methods are not wrapped in a convenience layer,
    but may be called directly:

        * get_widget()

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/AppChooserDialog.html for
    details on these methods.
    """

    _GTK3_APPCHOOSERDIALOG_PROPERTIES = GTK3WidgetProperties(
        gfile=None,
        heading=None,
        transient_for=None,
    )

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3AppChooserDialog mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_properties.update(self._GTK3_APPCHOOSERDIALOG_PROPERTIES)

        self.flags = Gtk.DialogFlags.MODAL

    def do_set_properties(
        self: _AppChooserDialogHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3AppChoosertDialog-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3AppChooserDialog.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        if self.dic_properties["heading"] is not None:
            self.set_heading(self.dic_properties["heading"])


class GTK3AppChooserDialog(Gtk.AppChooserDialog, GTK3AppChooserDialogMixin):
    """Wrapper for version 3.0 Gtk.AppChooserDialog."""

    def __init__(
        self,
        transient_for: Gtk.Window | None,
        flags: Gtk.DialogFlags,
        gfile: Gio.File | None = None,
    ) -> None:
        """Initialize an instance of the GTK3AppChooserDialog.

        Parameter
        ---------
        transient_for : Gtk.Window | None
            The parent window for the Gtk.AppChooserDialog.
        flags : Gtk.DialogFlags
            THe flags to use for the Gtk.AppChooserDialog.
        gfile : Gio.File | None
            The Gio.File to be used by the Gtk.AppChooserDialog.
        """
        _destroy_with_parent = False
        _modal = False

        if flags == Gtk.DialogFlags.MODAL:
            _modal = True

        if flags == Gtk.DialogFlags.DESTROY_WITH_PARENT:
            _destroy_with_parent = True

        Gtk.AppChooserDialog.__init__(
            self,
            transient_for=transient_for,
            modal=_modal,
            destroy_with_parent=_destroy_with_parent,
            gfile=gfile,
        )
        GTK3AppChooserDialogMixin.__init__(self)

        self.dic_properties["gfile"] = gfile
        self.dic_properties["transient_for"] = transient_for

        self.flags = flags
