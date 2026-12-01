# Standard Library Imports
from collections.abc import Mapping, Sequence

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3.container.box import GTK3BoxMixin as GTK3BoxMixin
from pytkwrap.gtk3.file.filechooser import GTK3FileChooserMixin as GTK3FileChooserMixin
from pytkwrap.gtk3.mixins import GTK3WidgetProperties as GTK3WidgetProperties

# pytkwrap Local Imports
from ._protocols import _FileChooserWidgetHost as _FileChooserWidgetHost

class GTK3FileChooserWidgetMixin(GTK3FileChooserMixin, GTK3BoxMixin):
    _GTK3_FILECHOOSERWIDGET_PROPERTIES: Incomplete
    _GTK3_FILECHOOSERWIDGET_SIGNALS: Incomplete
    def __init__(self, **kwargs) -> None: ...
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...

class GTK3FileChooserWidget(Gtk.FileChooserWidget, GTK3FileChooserWidgetMixin):
    def __init__(self, action: Gtk.FileChooserAction = ...) -> None: ...
