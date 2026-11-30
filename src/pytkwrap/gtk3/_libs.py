# pylint: disable=unused-import
"""The pytkwrap GTK3 GObject library module.

Convenience wrapper for working with Gtk3 widgets.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# Standard Library Imports
import gettext
import sys

try:
    # Third Party Imports
    import gi

    gi.require_version("Gdk", "3.0")
    gi.require_version("GLib", "2.0")
    gi.require_version("Gtk", "3.0")

    # Third Party Imports
    from gi.repository import Gdk, GdkPixbuf, Gio, GLib, GObject, Gtk, Pango  # noqa

except (ImportError, ValueError):
    print("Failed to import package gi; exiting.")
    sys.exit(1)

# Third Party Imports
import cairo as cairo  # noqa: F401 # pylint: disable=useless-import-alias, line-too-long # ruff: ignore[PLC0414]

_ = gettext.gettext
