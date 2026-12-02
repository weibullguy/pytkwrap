# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import Any

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties

# pytkwrap Local Imports
from ._protocols import _RecentChooserHost as _RecentChooserHost

class GTK3RecentChooserMixin:
    _GTK3_RECENTCHOOSER_PROPERTIES: Incomplete
    _GTK3_RECENTCHOOSER_SIGNALS: Incomplete
    dic_handler_id: dict[str, int]
    dic_properties: Any
    def __init__(self, **kwargs) -> None: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    @property
    def current_item(self) -> Gtk.RecentInfo: ...
    @property
    def current_uri(self) -> str: ...
    @property
    def filters(self) -> list[Gtk.RecentFilter]: ...
    @property
    def items(self) -> list[Gtk.RecentInfo]: ...
    @property
    def uris(self) -> list[str]: ...
