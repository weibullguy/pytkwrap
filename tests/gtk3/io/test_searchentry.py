"""Test module for the GTK3SearchEntry class.

.. author:: Doyle Rowland
.. copyright:: Since 2007, all rights reserved.
"""

# Standard Library Imports

# Third Party Imports
import pytest

# pytkwrap Package Imports
from pytkwrap.exceptions import WrongTypeError
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.io import GTK3SearchEntry
from pytkwrap.gtk3.mixins import GTK3WidgetProperties
from tests.gtk3.conftest import BaseGTK3DataWidgetTests
from tests.gtk3.constants import (
    EXPECTED_GOBJECT_ATTRIBUTES,
    EXPECTED_GOBJECT_HANDLER_IDS,
    EXPECTED_GOBJECT_METHODS,
    EXPECTED_WIDGET_ATTRIBUTES,
    EXPECTED_WIDGET_HANDLER_IDS,
    EXPECTED_WIDGET_METHODS,
    EXPECTED_WIDGET_PROPERTIES,
)
from tests.gtk3.io.constants import (
    EXPECTED_ENTRY_ATTRIBUTES,
    EXPECTED_ENTRY_HANDLER_IDS,
    EXPECTED_ENTRY_METHODS,
    EXPECTED_ENTRY_PROPERTIES,
    EXPECTED_SEARCHENTRY_HANDLER_IDS,
    EXPECTED_SEARCHENTRY_METHODS,
)


@pytest.mark.usefixtures("suppress_stderr")
class TestGTK3SearchEntry(BaseGTK3DataWidgetTests):
    """Test class for the GTK3SearchEntry class."""

    widget_class = GTK3SearchEntry
    expected_attributes = (
        EXPECTED_GOBJECT_ATTRIBUTES
        | EXPECTED_WIDGET_ATTRIBUTES
        | EXPECTED_ENTRY_ATTRIBUTES
    )
    expected_default_height = 25
    expected_default_width = 200
    expected_handler_id = (
        EXPECTED_GOBJECT_HANDLER_IDS
        | EXPECTED_WIDGET_HANDLER_IDS
        | EXPECTED_ENTRY_HANDLER_IDS
        | EXPECTED_SEARCHENTRY_HANDLER_IDS
    )
    expected_methods = (
        EXPECTED_GOBJECT_METHODS
        + EXPECTED_WIDGET_METHODS
        + EXPECTED_ENTRY_METHODS
        + EXPECTED_SEARCHENTRY_METHODS
    )
    expected_properties = EXPECTED_WIDGET_PROPERTIES | EXPECTED_ENTRY_PROPERTIES

    @pytest.mark.unit
    def test_do_set_properties_default(self):
        """Set the default properties of a GTK3Entry when passed an empty
        GTK3WidgetProperties."""
        dut = self.make_dut()
        with pytest.raises(WrongTypeError):
            dut.do_set_properties(GTK3WidgetProperties())

        assert not dut.do_get_property("activates_default")
        assert dut.do_get_property("attributes") is None
        assert dut.do_get_property("buffer") is None
        assert dut.do_get_property("caps_lock_warning")
        assert dut.do_get_property("completion") is None
        assert dut.do_get_property("cursor_hadjustment") is None
        assert dut.do_get_property("editable")
        assert not dut.do_get_property("editing_canceled")
        assert not dut.do_get_property("enable_emoji_completion")
        assert dut.do_get_property("has_frame")
        assert dut.do_get_property("height_request") == -1
        assert dut.do_get_property("im_module") is None
        assert dut.do_get_property("input_hints") == Gtk.InputHints.NONE
        assert dut.do_get_property("input_purpose") == Gtk.InputPurpose.FREE_FORM
        assert dut.do_get_property("invisible_char") == "•"
        assert not dut.do_get_property("invisible_char_set")
        assert dut.do_get_property("max_length") == 0
        assert dut.do_get_property("max_width_chars") == -1
        assert not dut.do_get_property("overwrite_mode")
        assert dut.do_get_property("placeholder_text") is None
        assert not dut.do_get_property("populate_all")
        assert dut.do_get_property("primary_icon_activatable")
        assert dut.do_get_property("primary_icon_gicon") is None
        assert dut.do_get_property("primary_icon_name") is None
        assert dut.do_get_property("primary_icon_pixbuf") is None
        assert dut.do_get_property("primary_icon_sensitive")
        assert dut.do_get_property("primary_icon_tooltip_markup") is None
        assert dut.do_get_property("primary_icon_tooltip_text") is None
        assert dut.do_get_property("progress_fraction") == 0.0
        assert dut.do_get_property("progress_pulse_step") == 0.1
        assert dut.do_get_property("scroll_offset") == 0
        assert dut.do_get_property("secondary_icon_activatable")
        assert dut.do_get_property("secondary_icon_gicon") is None
        assert dut.do_get_property("secondary_icon_name") is None
        assert dut.do_get_property("secondary_icon_pixbuf") is None
        assert dut.do_get_property("secondary_icon_sensitive")
        assert dut.do_get_property("secondary_icon_tooltip_markup") is None
        assert dut.do_get_property("secondary_icon_tooltip_text") is None
        assert not dut.do_get_property("show_emoji_icon")
        assert dut.do_get_property("tabs") is None
        assert dut.do_get_property("text") == ""
        assert dut.do_get_property("tooltip_markup") == (
            "Missing tooltip, please file an issue to have one added."
        )
        assert not dut.do_get_property("truncate_multiline")
        assert dut.do_get_property("visibility")
        assert dut.do_get_property("width_chars") == -1
        assert dut.do_get_property("width_request") == -1
        assert dut.do_get_property("xalign") == 0.0
