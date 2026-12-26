# Standard Library Imports
from collections.abc import Mapping, Sequence

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gdk as Gdk
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.adjustment import GTK3Adjustment as GTK3Adjustment
from pytkwrap.gtk3.container.container import GTK3ContainerMixin as GTK3ContainerMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties

# pytkwrap Local Imports
from ._protocols import _LayoutHost as _LayoutHost

class GTK3LayoutMixin(GTK3ContainerMixin):
    _GTK3_LAYOUT_PROPERTIES: Incomplete
    def __init__(self, **kwargs) -> None: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    @property
    def bin_window(self) -> Gdk.Window | None: ...

class GTK3Layout(Gtk.Layout, GTK3LayoutMixin):
    def __init__(
        self,
        hadjustment: GTK3Adjustment | None = None,
        vadjustment: GTK3Adjustment | None = None,
    ) -> None: ...
