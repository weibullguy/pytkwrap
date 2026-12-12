# Standard Library Imports
from collections.abc import Mapping, Sequence
from datetime import date

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.common.mixins import PyTkWrapAttributes as PyTkWrapAttributes
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties
from pytkwrap.gtk3.widget import GTK3WidgetMixin as GTK3WidgetMixin

# pytkwrap Local Imports
from ._protocols import _CalendarHost as _CalendarHost

class GTK3CalendarMixin(GTK3WidgetMixin):
    _GTK3_CALENDAR_ATTRIBUTES: Incomplete
    _GTK3_CALENDAR_PROPERTIES: Incomplete
    _GTK3_CALENDAR_SIGNALS: Incomplete
    def __init__(self, **kwargs) -> None: ...
    def do_get_value(self) -> date: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    def do_set_value(
        self, value: bool | date | float | int | object | str | tuple | None
    ) -> None: ...
    def do_mark_day(self, day: int) -> None: ...
    def do_unmark_day(self, day: int | None, unmark_all: bool) -> None: ...
    @property
    def display_options(self) -> Gtk.CalendarDisplayOptions: ...

class GTK3Calendar(Gtk.Calendar, GTK3CalendarMixin):
    def __init__(self) -> None: ...
