"""The pytkwrap GTK3AboutDialog module.

Convenience wrapper for working with Gtk.AboutDialog.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.dialog.dialog import GTK3DialogMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _AboutDialogHost


class GTK3AboutDialogMixin(GTK3DialogMixin):
    """Mixin class for GTK3AboutDialog.

    Notes
    -----
    The following Gtk.AboutDialog methods are not wrapped in a convenience layer, but
    may be called directly:

        * add_credit_section(section_name, people)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/AboutDialog.html for
    details on these methods.
    """

    _GTK3_ABOUTDIALOG_PROPERTIES = GTK3WidgetProperties(
        artists=[],
        authors=[],
        comments=None,
        copyright=None,
        documenters=[],
        license=None,
        license_type=Gtk.License.UNKNOWN,
        logo=None,
        logo_icon_name="image-missing",
        program_name=None,
        translator_credits=None,
        version=None,
        website=None,
        website_label=None,
        wrap_license=False,
    )
    _GTK3_ABOUTDIALOG_SIGNALS = [
        "activate-link",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3AboutDialog mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_ABOUTDIALOG_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_ABOUTDIALOG_PROPERTIES)

    def do_set_properties(
        self: _AboutDialogHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3AboutDialog-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3AboutDialog.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_artists(self.dic_properties["artists"])
        self.set_authors(self.dic_properties["authors"])
        self.set_comments(self.dic_properties["comments"])
        self.set_copyright(self.dic_properties["copyright"])
        self.set_documenters(self.dic_properties["documenters"])
        self.set_license(self.dic_properties["license"])
        self.set_license_type(self.dic_properties["license_type"])
        self.set_logo(self.dic_properties["logo"])
        self.set_logo_icon_name(self.dic_properties["logo_icon_name"])

        if self.dic_properties["program_name"] is not None:
            self.set_program_name(self.dic_properties["program_name"])

        self.set_translator_credits(self.dic_properties["translator_credits"])
        self.set_version(self.dic_properties["version"])
        self.set_website(self.dic_properties["website"])

        if self.dic_properties["website_label"] is not None:
            self.set_website_label(self.dic_properties["website_label"])

        self.set_wrap_license(self.dic_properties["wrap_license"])


class GTK3AboutDialog(Gtk.AboutDialog, GTK3AboutDialogMixin):
    """Wrapper for version 3.0 Gtk.AboutDialog."""

    def __init__(self) -> None:
        """Initialize an instance of the GTK3AboutDialog."""
        Gtk.AboutDialog.__init__(self)
        GTK3AboutDialogMixin.__init__(self)
