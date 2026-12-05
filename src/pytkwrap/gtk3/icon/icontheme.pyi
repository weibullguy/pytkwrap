# Standard Library Imports
from _collections_abc import Mapping, Sequence

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gio as Gio
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.mixins import GTK3GObjectMixin as GTK3GObjectMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties

# pytkwrap Local Imports
from ._protocols import _IconThemeHost as _IconThemeHost

class GTK3IconThemeMixin(GTK3GObjectMixin):
    _GTK3_ICONTHEME_PROPERTIES: Incomplete
    _GTK3_ICONTHEME_SIGNALS: Incomplete
    def __init__(self, **kwargs) -> None: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    def do_get_icon(
        self,
        icons: list[str],
        size: int,
        flags: Gtk.IconLookupFlags,
        scale: int = 0,
        gicon: Gio.Icon | None = None,
    ) -> Gtk.IconInfo: ...
    @staticmethod
    def do_get_icon_info(icon: Gtk.IconInfo) -> dict[str, bool | int | str | None]: ...
    @property
    def contexts(self) -> list[str]: ...
    @property
    def example_icon_name(self) -> str | None: ...

class GTK3IconTheme(Gtk.IconTheme, GTK3IconThemeMixin):
    def __init__(self) -> None: ...
