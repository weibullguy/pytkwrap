"""The pytkwrap GTK3NativeDialog module.

Convenience wrapper for working with Gtk.nativeDialog.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.mixins import GTK3GObjectMixin, GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _NativeDialogHost


class GTK3NativeDialogMixin(GTK3GObjectMixin):
    """Mixin class for GTK3NativeDialog.

    Attributes
    ----------
    _GTK3_NATIVEDIALOG_PROPERTIES : GTK3WidgetProperties
        GTK3NativeDialog-specific properties.
    _GTK3_NATIVEDIALOG_SIGNALS : list[str]
        List of GTK3NativeDialog-specific signals.
    """

    _GTK3_NATIVEDIALOG_PROPERTIES = GTK3WidgetProperties(
        modal=False,
        title=None,
        transient_for=None,
        visible=False,
    )
    _GTK3_NATIVEDIALOG_SIGNALS = [
        "response",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTKNativeDialog mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_NATIVEDIALOG_SIGNALS}
        )
        self.dic_properties = dict(self._GTK3_NATIVEDIALOG_PROPERTIES)

    def do_set_properties(
        self: _NativeDialogHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3NativeDialog-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3NativeDialog.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_modal(self.dic_properties["modal"])
        self.set_transient_for(self.dic_properties["transient_for"])

        if self.dic_properties["title"] is not None:
            self.set_title(self.dic_properties["title"])

        if self.dic_properties["visible"]:
            self.show()


class GTK3NativeDialog(Gtk.NativeDialog, GTK3NativeDialogMixin):
    """Wrapper for version 3.0 Gtk.NativeDialog."""

    def __init__(self) -> None:
        """Initialize an instance of the GTKNativeDialog."""
        Gtk.NativeDialog.__init__(self)
        GTK3NativeDialogMixin.__init__(self)
