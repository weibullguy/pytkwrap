# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import Any

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3._libs import Pango as Pango
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties

# pytkwrap Local Imports
from ._protocols import _FontChooserHost as _FontChooserHost

class GTK3FontChooserMixin:
    _GTK3_FONTCHOOSER_PROPERTIES: Incomplete
    _GTK3_FONTCHOOSER_SIGNALS: Incomplete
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
    def font_face(self) -> Pango.FontFace | None: ...
    @property
    def font_family(self) -> Pango.FontFamily | None: ...
    @property
    def font_features(self) -> str: ...
    @property
    def font_size(self) -> int: ...
