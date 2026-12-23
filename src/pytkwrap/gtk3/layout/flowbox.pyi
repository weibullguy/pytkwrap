# Standard Library Imports
from collections.abc import Mapping, Sequence

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.container.container import GTK3ContainerMixin as GTK3ContainerMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties

# pytkwrap Local Imports
from ._protocols import _FlowBoxHost as _FlowBoxHost

class GTK3FlowBoxMixin(GTK3ContainerMixin):
    _GTK3_FLOWBOX_PROPERTIES: Incomplete
    _GTK3_FLOWBOX_SIGNALS: Incomplete
    def __init__(self, **kwargs) -> None: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    def do_populate_flowbox(self, widgets: list[tuple[Gtk.Widget, int]]) -> None: ...
    def do_unpopulate_flowbox(self, index: list[int]) -> None: ...
    def do_get_child(
        self, index: int = 0, x: int = -1, y: int = -1
    ) -> Gtk.FlowBoxChild: ...
    @property
    def selected_children(self) -> list[Gtk.FlowBoxChild]: ...

class GTK3FlowBox(Gtk.FlowBox, GTK3FlowBoxMixin):
    def __init__(self) -> None: ...
