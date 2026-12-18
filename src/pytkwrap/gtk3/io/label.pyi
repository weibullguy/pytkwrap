# Standard Library Imports
from collections.abc import Mapping, Sequence
from datetime import date

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3._libs import Pango as Pango
from pytkwrap.gtk3.mixins import GTK3WidgetAttributes as GTK3WidgetAttributes
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties
from pytkwrap.gtk3.widget import GTK3WidgetMixin as GTK3WidgetMixin
from pytkwrap.utilities import none_to_default as none_to_default

# pytkwrap Local Imports
from ._protocols import _LabelHost as _LabelHost

class GTK3LabelMixin(GTK3WidgetMixin):
    _DEFAULT_HEIGHT: int
    _DEFAULT_WIDTH: int
    _GTK3_LABEL_ATTRIBUTES: Incomplete
    _GTK3_LABEL_PROPERTIES: Incomplete
    _GTK3_LABEL_SIGNALS: Incomplete
    def __init__(self, **kwargs) -> None: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    def do_get_value(self) -> float | int | str | None: ...
    def do_set_value(
        self, value: bool | date | float | int | object | str | tuple | None = None
    ) -> None: ...
    def do_update(
        self, package: dict[str, bool | date | float | int | str | None]
    ) -> None: ...
    @property
    def layout(self) -> Pango.Layout: ...
    @property
    def layout_offsets(self) -> tuple[int, int]: ...
    @property
    def mnemonic_keyval(self) -> int: ...
    @property
    def selection_bounds(self) -> tuple[bool, int, int]: ...

class GTK3Label(Gtk.Label, GTK3LabelMixin):
    def __init__(self, label: float | int | str = "") -> None: ...
