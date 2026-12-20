# Standard Library Imports
from collections.abc import Mapping, Sequence
from datetime import date
from typing import Any

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gdk as Gdk
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.container.container import GTK3ContainerMixin as GTK3ContainerMixin
from pytkwrap.gtk3.mixins import GTK3WidgetAttributes as GTK3WidgetAttributes
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties
from pytkwrap.utilities import none_to_default as none_to_default

# pytkwrap Local Imports
from ._protocols import _TextViewHost as _TextViewHost

class GTK3TextViewMixin(GTK3ContainerMixin):
    _GTK3_TEXTVIEW_ATTRIBUTES: Incomplete
    _GTK3_TEXTVIEW_PROPERTIES: Incomplete
    _GTK3_TEXTVIEW_SIGNALS: Incomplete
    def __init__(self, **kwargs) -> None: ...
    def do_get_attribute(
        self, attribute: str
    ) -> bool | date | float | int | object | str | None: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    def do_get_value(self) -> str: ...
    def do_set_value(
        self, value: bool | date | float | int | object | str | tuple | None
    ) -> None: ...
    def do_update(
        self, package: dict[str, bool | date | float | int | str | None]
    ) -> None: ...
    def do_add_mark(
        self,
        name: str | None,
        titer: Gtk.TextIter,
        mark: Gtk.TextMark | None,
        left_gravity: bool,
    ) -> Gtk.TextMark | None: ...
    def do_delete_mark(self, mark: Gtk.TextMark | None, name: str | None) -> None: ...
    def do_move_mark(
        self, mark: Gtk.TextMark | None, name: str | None, titer: Gtk.TextIter
    ) -> None: ...
    def do_add_tag(
        self,
        tag: Gtk.TextTag | None,
        name: str | None,
        start: Gtk.TextIter,
        end: Gtk.TextIter,
        **properties: dict[str, Any] | None,
    ) -> Gtk.TextTag | None: ...
    def do_delete_tag(
        self,
        tag: Gtk.TextTag | None,
        name: str | None,
        start: Gtk.TextIter,
        end: Gtk.TextIter,
        delete_all: bool = False,
    ) -> None: ...
    def do_insert_text(
        self,
        titer: Gtk.TextIter | None,
        text: str,
        length: int = -1,
        markup: bool = False,
    ) -> None: ...
    def do_delete_text(self, start: Gtk.TextIter, end: Gtk.TextIter) -> None: ...
    @property
    def default_attributes(self) -> Gtk.TextAttributes: ...
    @property
    def visible_rect(self) -> Gdk.Rectangle: ...

class GTK3TextView(Gtk.TextView, GTK3TextViewMixin):
    def __init__(self, buffer: Gtk.TextBuffer | None = None) -> None: ...
