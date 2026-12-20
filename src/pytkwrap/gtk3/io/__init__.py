"""The pytkwrap GTK3 input-output package.

NOTE: Sub-modules in this package must import siblings directly
(e.g. from pytkwrap.gtk3.io.combo import GTK3ComboBox)
and never through this __init__.py to avoid circular imports.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# pytkwrap Local Imports
from ._protocols import (
    _CalendarHost,
    _ComboBoxHost,
    _ComboBoxTextHost,
    _EntryHost,
    _LabelHost,
    _TextViewHost,
)
from .calendar import GTK3Calendar
from .combobox import GTK3ComboBox
from .comboboxtext import GTK3ComboBoxText
from .entry import GTK3Entry
from .label import GTK3Label
from .searchentry import GTK3SearchEntry
from .textview import GTK3TextView

__all__ = [
    "GTK3Calendar",
    "GTK3ComboBox",
    "GTK3ComboBoxText",
    "GTK3Entry",
    "GTK3Label",
    "GTK3SearchEntry",
    "GTK3TextView",
    "_CalendarHost",
    "_ComboBoxHost",
    "_ComboBoxTextHost",
    "_EntryHost",
    "_LabelHost",
    "_TextViewHost",
]
