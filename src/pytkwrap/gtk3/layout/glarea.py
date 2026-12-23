"""The pytkwrap GTK3GLArea module.

Convenience wrapper for working with Gtk.GLArea.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gdk, Gtk
from pytkwrap.gtk3.mixins import GTK3WidgetProperties
from pytkwrap.gtk3.widget import GTK3WidgetMixin

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _GLAreaHost


class GTK3GLAreaMixin(GTK3WidgetMixin):
    """Mixin class for GTK3GLArea.

    Attributes
    ----------
    _GTK3_GLAREA_PROPERTIES : GTK3WidgetProperties
        Properties specific to GTK3GLArea.
    _GTK3_GLAREA_SIGNALS : list[str]
        List of signals specific to GTK3GLArea.

    Notes
    -----
    The following Gtk.GLArea methods are not wrapped in a convenience layer, but may
    be called directly:

        * attach_buffers()
        * get_error()
        * get_required_version()
        * make_current()
        * queue_render()
        * set_error(error)
        * set_required_version(major, minor)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/GLArea.html for details
    on these methods.
    """

    _GTK3_GLAREA_PROPERTIES = GTK3WidgetProperties(
        auto_render=True,
        has_alpha=False,
        has_depth_buffer=False,
        has_stencil_buffer=False,
        use_es=False,
    )
    _GTK3_GLAREA_SIGNALS = [
        "create-context",
        "render",
        "resize",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3GLArea mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_GLAREA_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_GLAREA_PROPERTIES)

    def do_set_properties(
        self: _GLAreaHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3GLArea-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3GLArea.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_auto_render(self.dic_properties["auto_render"])
        self.set_has_alpha(self.dic_properties["has_alpha"])
        self.set_has_depth_buffer(self.dic_properties["has_depth_buffer"])
        self.set_has_stencil_buffer(self.dic_properties["has_stencil_buffer"])
        self.set_use_es(self.dic_properties["use_es"])

    @property
    def context(self: _GLAreaHost) -> Gdk.GLContext | None:
        """The Gdk.GLContext used by the GTK3GLArea."""
        return self.get_context()


class GTK3GLArea(Gtk.GLArea, GTK3GLAreaMixin):
    """Wrapper for version 3.0 Gtk.GLArea."""

    def __init__(self) -> None:
        """Initialize an instance of the GTK3GLArea."""
        Gtk.GLArea.__init__(self)
        GTK3GLAreaMixin.__init__(self)
