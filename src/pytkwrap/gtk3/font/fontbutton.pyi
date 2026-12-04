# Standard Library Imports
from collections.abc import Mapping, Sequence
from datetime import date

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.common.mixins import PyTkWrapAttributes as PyTkWrapAttributes
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.button.button import GTK3ButtonMixin as GTK3ButtonMixin
from pytkwrap.gtk3.font.fontchooser import GTK3FontChooserMixin as GTK3FontChooserMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties

# pytkwrap Local Imports
from ._protocols import _FontButtonHost as _FontButtonHost

class GTK3FontButtonMixin(GTK3FontChooserMixin, GTK3ButtonMixin):
    _DEFAULT_HEIGHT: int
    _DEFAULT_WIDTH: int
    _GTK3_FONT_BUTTON_ATTRIBUTES: PyTkWrapAttributes
    _GTK3_FONT_BUTTON_PROPERTIES: Incomplete
    _GTK3_FONT_BUTTON_SIGNALS: Incomplete
    def __init__(self, **kwargs) -> None: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    def do_get_value(self) -> bool | date | float | int | object | str | None: ...
    def do_set_value(
        self, value: bool | date | float | int | object | str | tuple | None
    ) -> None: ...

class GTK3FontButton(Gtk.FontButton, GTK3FontButtonMixin):
    def __init__(self, font: str = "Sans 10") -> None: ...
