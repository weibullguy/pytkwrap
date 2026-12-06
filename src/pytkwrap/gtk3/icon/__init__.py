"""The pytkwrap GTK3 icon management package.

NOTE: Sub-modules in this package must import siblings directly
(e.g. from pytkwrap.gtk3.combo import GTK3ComboBox)
and never through this __init__.py to avoid circular imports.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# pytkwrap Local Imports
from ._protocols import _IconThemeHost, _IconViewHost
from .icontheme import GTK3IconTheme
from .iconview import GTK3IconView

__all__ = [
    "GTK3IconTheme",
    "GTK3IconView",
    "_IconThemeHost",
    "_IconViewHost",
]
