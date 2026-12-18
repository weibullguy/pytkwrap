# Standard Library Imports
from collections.abc import Mapping, Sequence
from datetime import date

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.exceptions import WrongTypeError as WrongTypeError
from pytkwrap.gtk3._libs import Gdk as Gdk
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3._libs import Pango as Pango
from pytkwrap.gtk3.mixins import GTK3WidgetAttributes as GTK3WidgetAttributes
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties
from pytkwrap.gtk3.style import GTK3CssProvider as GTK3CssProvider
from pytkwrap.gtk3.style import GTK3StyleContext as GTK3StyleContext
from pytkwrap.gtk3.widget import GTK3WidgetMixin as GTK3WidgetMixin
from pytkwrap.utilities import FontDescription as FontDescription

# pytkwrap Local Imports
from ._protocols import _EntryFontDescriptionHost as _EntryFontDescriptionHost
from ._protocols import _EntryHost as _EntryHost

class GTK3EntryMixin(GTK3WidgetMixin):
    _DEFAULT_HEIGHT: int
    _DEFAULT_WIDTH: int
    _GTK3_ENTRY_ATTRIBUTES: Incomplete
    _GTK3_ENTRY_PROPERTIES: Incomplete
    _GTK3_ENTRY_SIGNALS: list[str]
    def __init__(self, **kwargs) -> None: ...
    def do_set_attributes(self, attributes: Mapping[str, object]) -> None: ...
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
    def do_set_font_description(self, font: FontDescription | None = None) -> None: ...
    def do_delete_string(self, position: int, n_chars: int) -> None: ...
    def do_insert_string(self, position: int, chars: str, n_chars: int) -> None: ...
    @property
    def layout(self) -> Pango.Layout: ...
    @property
    def layout_offsets(self) -> tuple[int, int]: ...
    @property
    def text_area(self) -> Gdk.Rectangle: ...
    @property
    def bytes(self) -> int: ...
    @property
    def length(self) -> int: ...

class GTK3Entry(Gtk.Entry, GTK3EntryMixin):
    def __init__(
        self, buffer: Gtk.EntryBuffer | None = None, font: FontDescription | None = None
    ) -> None: ...
