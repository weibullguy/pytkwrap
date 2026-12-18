"""Test module for the GTK3Entry class.

.. author:: Doyle Rowland
.. copyright:: Since 2007, all rights reserved.
"""

# Standard Library Imports
from datetime import datetime

# Third Party Imports
import pytest
from pubsub import pub

# pytkwrap Package Imports
# noinspection PyProtectedMember
from pytkwrap.exceptions import UnkSignalError, WrongTypeError
from pytkwrap.gtk3._libs import Gdk, GdkPixbuf, Gtk, Pango
from pytkwrap.gtk3.adjustment import GTK3Adjustment
from pytkwrap.gtk3.io import GTK3Entry
from pytkwrap.gtk3.mixins import GTK3WidgetAttributes, GTK3WidgetProperties
from pytkwrap.utilities import FontDescription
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
)


class TestGTK3Entry(BaseGTK3DataWidgetTests):
    """Test class for the GTK3Entry class."""

    widget_class = GTK3Entry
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
    )
    expected_methods = (
        EXPECTED_GOBJECT_METHODS + EXPECTED_WIDGET_METHODS + EXPECTED_ENTRY_METHODS
    )
    expected_properties = EXPECTED_WIDGET_PROPERTIES | EXPECTED_ENTRY_PROPERTIES

    def make_dut(self, buffer=None, font_description=None):
        """Create a device under test for the GTK3Entry."""
        return self.widget_class(buffer, font_description)

    @pytest.mark.unit
    def test_init(self):
        """Should create a GTK3Entry with default values for attributes."""
        super().test_init()

        dut = self.make_dut()

        assert isinstance(dut, GTK3Entry)
        assert dut._DEFAULT_HEIGHT == 25
        assert dut._DEFAULT_WIDTH == 200
        # All handler IDs should start at -1.
        assert all(_hid == -1 for _hid in dut.dic_handler_id.values())
        # Entry-specific properties should be registered.
        for _property in GTK3Entry._GTK3_ENTRY_PROPERTIES:
            assert _property in dut.dic_properties
        # Entry-specific signals should be registered.
        for _signal in GTK3Entry._GTK3_ENTRY_SIGNALS:
            assert _signal in dut.dic_handler_id

    @pytest.mark.unit
    def test_init_with_buffer(self):
        """Should create a GTK3Entry with a buffer."""
        dut = self.make_dut(buffer=Gtk.EntryBuffer.new("Test Buffer", 20))

        assert isinstance(dut, GTK3Entry)
        assert isinstance(dut.get_property("buffer"), Gtk.EntryBuffer)
        assert dut.get_buffer() == dut.get_property("buffer")
        assert dut.get_property("buffer").get_text() == "Test Buffer"
        assert dut.get_buffer().get_text() == "Test Buffer"
        assert dut.get_property("buffer").get_length() == 20
        assert dut.get_buffer().get_length() == 20

    @pytest.mark.unit
    def test_init_with_font_description(self):
        """Should create a GTK3Entry with a font description."""
        dut = self.make_dut(
            font_description=FontDescription(
                family="Sans,Serif,Monospace",
                size=10,
                style="normal",
                weight="normal",
            )
        )

        assert isinstance(dut, GTK3Entry)
        assert isinstance(dut.do_get_attribute("font_description"), FontDescription)
        assert dut.do_get_attribute("font_description").family == "Sans,Serif,Monospace"
        assert dut.do_get_attribute("font_description").features == ""
        assert dut.do_get_attribute("font_description").size == 10
        assert dut.do_get_attribute("font_description").stretch == ""
        assert dut.do_get_attribute("font_description").style == "normal"
        assert dut.do_get_attribute("font_description").variant == "normal"
        assert dut.do_get_attribute("font_description").weight == "normal"

    @pytest.mark.unit
    def test_do_set_attributes_default(self):
        """Should set the default attributes of a GTK3Entry when passed an empty
        WidgetAttributes."""
        super().test_do_set_attributes_default()

        dut = self.make_dut()
        dut.do_set_attributes(GTK3WidgetAttributes())

        assert isinstance(dut.do_get_attribute("font_description"), FontDescription)
        assert dut.do_get_attribute("font_description").family == "Sans,Serif,Monospace"
        assert dut.do_get_attribute("font_description").features == ""
        assert dut.do_get_attribute("font_description").size == 10
        assert dut.do_get_attribute("font_description").stretch == ""
        assert dut.do_get_attribute("font_description").style == "normal"
        assert dut.do_get_attribute("font_description").variant == "normal"
        assert dut.do_get_attribute("font_description").weight == "normal"

    @pytest.mark.unit
    def test_do_set_attributes(self):
        """Should set the GTKEntry attributes to the values passed in a WidgetAttributes
        dict."""
        super().test_do_set_attributes()

        dut = self.make_dut()
        dut.do_set_attributes(
            GTK3WidgetAttributes(
                font_description=FontDescription(
                    family="Sans,Serif,Monospace",
                    size=10,
                    style="Normal",
                    weight="Bold",
                ),
            )
        )

        assert isinstance(dut.do_get_attribute("font_description"), FontDescription)
        assert dut.do_get_attribute("font_description").family == "Sans,Serif,Monospace"
        assert dut.do_get_attribute("font_description").features == ""
        assert dut.do_get_attribute("font_description").size == 10
        assert dut.do_get_attribute("font_description").stretch == ""
        assert dut.do_get_attribute("font_description").style == "Normal"
        assert dut.do_get_attribute("font_description").variant == "normal"
        assert dut.do_get_attribute("font_description").weight == "Bold"

    @pytest.mark.unit
    def test_do_set_attributes_preserves_font_description(self):
        """Should not override column_types set in __init__ when no column_types key is
        passed in WidgetAttributes."""
        dut = self.make_dut(
            font_description=FontDescription(
                family="Sans,Serif,Monospace",
                size=10,
                style="Normal",
                weight="Bold",
            )
        )
        dut.do_set_attributes(GTK3WidgetAttributes())

        assert dut.do_get_attribute("font_description").family == "Sans,Serif,Monospace"
        assert dut.do_get_attribute("font_description").features == ""
        assert dut.do_get_attribute("font_description").size == 10
        assert dut.do_get_attribute("font_description").stretch == ""
        assert dut.do_get_attribute("font_description").style == "Normal"
        assert dut.do_get_attribute("font_description").variant == "normal"
        assert dut.do_get_attribute("font_description").weight == "Bold"

    @pytest.mark.unit
    def test_do_set_attributes_overrides_font_description(self):
        """Should override column_types when explicitly passed."""
        dut = self.make_dut(
            font_description=FontDescription(
                family="Sans,Serif,Monospace",
                size=12,
                style="Normal",
                weight="Bold",
            )
        )
        dut.do_set_attributes(
            GTK3WidgetAttributes(
                font_description=FontDescription(
                    family="Helvetica",
                    size=16,
                    style="Italic",
                    weight="lighter",
                )
            )
        )

        assert dut.do_get_attribute("font_description").family == "Helvetica"
        assert dut.do_get_attribute("font_description").features == ""
        assert dut.do_get_attribute("font_description").size == 16
        assert dut.do_get_attribute("font_description").stretch == ""
        assert dut.do_get_attribute("font_description").style == "Italic"
        assert dut.do_get_attribute("font_description").variant == "normal"
        assert dut.do_get_attribute("font_description").weight == "lighter"

    @pytest.mark.unit
    def test_do_get_attribute(self):
        """Should retrieve the value of the passed attribute."""
        super().test_do_get_attribute()

        dut = self.make_dut()

        assert isinstance(dut.do_get_attribute("font_description"), FontDescription)
        assert dut.do_get_attribute("font_description").family == "Sans,Serif,Monospace"
        assert dut.do_get_attribute("font_description").features == ""
        assert dut.do_get_attribute("font_description").size == 10
        assert dut.do_get_attribute("font_description").stretch == ""
        assert dut.do_get_attribute("font_description").style == "normal"
        assert dut.do_get_attribute("font_description").variant == "normal"
        assert dut.do_get_attribute("font_description").weight == "normal"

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

    @pytest.mark.unit
    @pytest.mark.filter_gtk_messages("unknown IM context type")
    def test_do_set_properties(self, filter_gtk_messages):
        """Should set the properties of a GTK3Entry."""
        _hadjustment = GTK3Adjustment()

        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(
                activates_default=True,
                attributes=Pango.AttrList(),
                buffer=Gtk.EntryBuffer.new(
                    "New Buffer",
                    10,
                ),
                caps_lock_warning=False,
                completion=Gtk.EntryCompletion(),
                cursor_hadjustment=_hadjustment,
                editable=False,
                editing_canceled=True,
                enable_emoji_completion=True,
                has_frame=False,
                height_request=70,
                im_module="im-ibus",
                input_hints=Gtk.InputHints.SPELLCHECK,
                input_purpose=Gtk.InputPurpose.PASSWORD,
                invisible_char=":",
                invisible_char_set=True,
                max_length=30,
                max_width_chars=100,
                overwrite_mode=True,
                placeholder_text="Test Placeholder Text",
                populate_all=True,
                primary_icon_activatable=False,
                primary_icon_gicon=None,
                primary_icon_name="network-server",
                primary_icon_pixbuf=GdkPixbuf.Pixbuf(),
                primary_icon_sensitive=False,
                primary_icon_storage_type=Gtk.ImageType.EMPTY,
                primary_icon_tooltip_markup="<span foreground='blue'>Primary Icon Tooltip Text</span>",
                primary_icon_tooltip_text="Primary Icon Tooltip Text",
                progress_fraction=0.1,
                progress_pulse_step=0.5,
                scroll_offset=0,
                secondary_icon_activatable=False,
                secondary_icon_gicon=None,
                secondary_icon_name=None,
                secondary_icon_pixbuf=None,
                secondary_icon_sensitive=False,
                secondary_icon_storage_type=Gtk.ImageType.EMPTY,
                secondary_icon_tooltip_markup=None,
                secondary_icon_tooltip_text=None,
                selection_bound=3,
                show_emoji_icon=True,
                tabs=Pango.TabArray.from_string("100px 200px center:300px right:400px"),
                text="Test Entry Text",
                text_length=20,
                tooltip_markup="Test Entry Tooltip.",
                tooltip_text="Test Entry Tooltip.",
                truncate_multiline=True,
                visibility=False,
                width_chars=20,
                width_request=150,
                xalign=0.6,
            )
        )

        assert dut.get_property("activates_default")
        assert dut.get_activates_default()
        assert isinstance(dut.get_property("attributes"), Pango.AttrList)
        assert isinstance(dut.get_attributes(), Pango.AttrList)
        assert isinstance(dut.get_property("buffer"), Gtk.EntryBuffer)
        assert isinstance(dut.get_buffer(), Gtk.EntryBuffer)
        assert not dut.get_property("caps_lock_warning")
        assert isinstance(dut.get_property("completion"), Gtk.EntryCompletion)
        assert isinstance(dut.get_completion(), Gtk.EntryCompletion)
        assert dut.do_get_property("cursor_hadjustment") == _hadjustment
        assert dut.get_cursor_hadjustment() == _hadjustment
        assert not dut.get_property("editable")
        assert not dut.get_property("editing_canceled")
        assert dut.get_property("enable_emoji_completion")
        assert not dut.get_property("has_frame")
        assert not dut.get_has_frame()
        assert dut.get_property("height-request") == 70
        assert dut.get_property("im_module") == "im-ibus"
        assert dut.get_property("input_hints") == Gtk.InputHints.SPELLCHECK
        assert dut.get_property("input_purpose") == Gtk.InputPurpose.PASSWORD
        assert dut.get_property("invisible_char") == ":"
        assert dut.get_property("invisible_char_set")
        assert dut.get_property("max_length") == 30
        assert dut.get_max_length() == 30
        assert dut.get_property("max_width_chars") == 100
        assert dut.get_max_width_chars() == 100
        assert dut.get_property("overwrite_mode")
        assert dut.get_overwrite_mode()
        assert dut.get_property("placeholder_text") == "Test Placeholder Text"
        assert dut.get_placeholder_text() == "Test Placeholder Text"
        assert dut.get_property("populate_all")
        assert not dut.get_property("primary_icon_activatable")
        assert dut.get_property("primary_icon_gicon") is None
        assert dut.get_property("primary_icon_name") is None
        assert isinstance(dut.get_property("primary_icon_pixbuf"), GdkPixbuf.Pixbuf)
        assert not dut.get_property("primary_icon_sensitive")
        assert dut.get_property("primary_icon_storage_type") == Gtk.ImageType.PIXBUF
        assert (
            dut.get_property("primary_icon_tooltip_markup")
            == "Primary Icon Tooltip Text"
        )
        assert (
            dut.get_property("primary_icon_tooltip_text") == "Primary Icon Tooltip Text"
        )
        assert dut.get_property("progress_fraction") == 0.1
        assert dut.get_progress_fraction() == 0.1
        assert dut.get_property("progress_pulse_step") == 0.5
        assert dut.get_progress_pulse_step() == 0.5
        assert dut.get_property("scroll_offset") == 0
        assert dut.get_property("secondary_icon_activatable")
        assert dut.get_property("secondary_icon_gicon") is None
        assert dut.get_property("secondary_icon_name") == "face-smile-symbolic"
        # This causes GTK3 to seg fault.
        # assert isinstance(dut.get_property("secondary_icon_pixbuf"), GdkPixbuf.Pixbuf)
        assert dut.get_property("secondary_icon_sensitive")
        assert (
            dut.get_property("secondary_icon_storage_type") == Gtk.ImageType.ICON_NAME
        )
        assert dut.get_property("secondary_icon_tooltip_markup") == "Insert Emoji"
        assert dut.get_property("secondary_icon_tooltip_text") == "Insert Emoji"
        assert dut.get_property("selection_bound") == 0
        assert dut.get_property("show_emoji_icon")
        assert isinstance(dut.get_property("tabs"), Pango.TabArray)
        assert dut.get_property("tabs").get_size() == 4
        assert isinstance(dut.get_tabs(), Pango.TabArray)
        assert dut.get_property("text") == "Test Entry Text"
        assert dut.get_text() == "Test Entry Text"
        assert dut.get_property("text_length") == 15
        assert dut.get_text_length() == 15
        assert dut.get_property("tooltip-markup") == "Test Entry Tooltip."
        assert dut.get_property("truncate_multiline")
        assert not dut.get_property("visibility")
        assert not dut.get_visibility()
        assert dut.get_property("width_chars") == 20
        assert dut.get_width_chars() == 20
        assert dut.get_property("width-request") == 150
        assert dut.get_property("xalign") == pytest.approx(0.6)

    @pytest.mark.unit
    def test_do_set_buffer_none(self):
        """Should raise a WrongTypeError when attempting to set buffer = None."""
        dut = self.make_dut()

        with pytest.raises(WrongTypeError):
            dut.do_set_properties(GTK3WidgetProperties(buffer=None))

    @pytest.mark.unit
    def test_do_update(self):
        """Update the GTK3Entry with the data package value."""
        dut = self.make_dut()
        dut.dic_attributes["index"] = "test_field"
        dut.do_set_callbacks(dut.dic_attributes["edit_signal"], dut.do_update)
        pub.subscribe(dut.do_update, "rootTopic")

        pub.sendMessage("rootTopic", package={"test_field": "Test Package"})

        assert dut.get_text() == "Test Package"

    @pytest.mark.unit
    def test_do_update_date_value(self):
        """Update the GTK3Entry with the stringified version of a date."""
        dut = self.make_dut()
        dut.dic_attributes["index"] = "test_field"
        dut.do_set_callbacks(dut.dic_attributes["edit_signal"], dut.do_update)
        pub.subscribe(dut.do_update, "rootTopic")

        pub.sendMessage("rootTopic", package={"test_field": datetime.today()})

        assert dut.get_text() == datetime.strftime(
            datetime.today(),
            "%Y-%m-%d",
        )

    @pytest.mark.unit
    def test_do_update_none_value(self):
        """Update the GTK3Entry with a blank string."""
        dut = self.make_dut()
        dut.dic_attributes["index"] = "test_field"
        dut.do_set_callbacks(dut.dic_attributes["edit_signal"], dut.do_update)
        pub.subscribe(dut.do_update, "rootTopic")

        pub.sendMessage("rootTopic", package={"test_field": None})

        assert dut.get_text() == ""

    @pytest.mark.unit
    def test_do_update_unknown_signal(self):
        """Raise a KeyError with an unknown edit signal name."""
        dut = self.make_dut()
        dut.dic_attributes["index"] = "test_field"
        dut.do_set_callbacks(dut.dic_attributes["edit_signal"], dut.do_update)
        pub.subscribe(self.do_update_error_handler, "do_log_error")
        pub.subscribe(dut.do_update, "rootTopic")
        dut.dic_attributes["edit_signal"] = "unk_signal"

        with pytest.raises(UnkSignalError):
            pub.sendMessage("rootTopic", package={"test_field": "Test Package"})

        assert dut.get_text() == ""

    @pytest.mark.unit
    def test_do_update_wrong_field(self):
        """Do nothing when the package field doesn't match."""
        dut = self.make_dut()
        dut.dic_attributes["index"] = "test_field"
        dut.do_set_callbacks(dut.dic_attributes["edit_signal"], dut.on_changed)
        pub.subscribe(dut.do_update, "rootTopic")
        dut.set_text("Test Text")

        pub.sendMessage("rootTopic", package={"wrong_field": "Test Package"})

        assert dut.get_text() == "Test Text"

    @pytest.mark.unit
    def test_on_changed(self):
        """Called when the GTK3Entry text changes."""
        dut = self.make_dut()
        dut.dic_attributes["index"] = "test_field"
        dut.dic_attributes["record_id"] = 0
        dut.dic_attributes["send_topic"] = "entry_changed"
        dut.do_set_callbacks(dut.dic_attributes["edit_signal"], dut.on_changed)

        pub.subscribe(self.mock_handler, dut.dic_attributes["send_topic"])

        dut.set_text("Test Text")

    @pytest.mark.unit
    def test_on_changed_unknown_signal(self):
        """Raise a KeyError with an unknown edit signal name."""
        dut = self.make_dut()
        dut.dic_attributes["index"] = "test_field"
        dut.dic_attributes["record_id"] = 0
        dut.dic_attributes["send_topic"] = "entry_changed"
        dut.do_set_callbacks(dut.dic_attributes["edit_signal"], dut.on_changed)
        pub.subscribe(self.on_changed_error_handler, "do_log_error")
        dut.dic_attributes["edit_signal"] = "edit_signal"
        pub.subscribe(self.mock_handler, dut.dic_attributes["send_topic"])

        dut.set_text("Test Text")

    @pytest.mark.unit
    def test_do_get_value_float(self):
        """Return a float value when the datatype attribute is set to 'gfloat'."""
        dut = self.make_dut()
        dut.dic_attributes["data_type"] = float
        dut.set_text("38.235")

        assert isinstance(dut.do_get_value(), float)
        assert dut.do_get_value() == 38.235

    @pytest.mark.unit
    def test_do_get_value_int(self):
        """Return an integer value when the datatype attribute is set to 'gint'."""
        dut = self.make_dut()
        dut.dic_attributes["data_type"] = int
        dut.set_text("38")

        assert isinstance(dut.do_get_value(), int)
        assert dut.do_get_value() == 38

    @pytest.mark.unit
    def test_do_get_value_string(self):
        """Return a string value when the datatype attribute is set to 'gchararray'."""
        dut = self.make_dut()
        dut.dic_attributes["data_type"] = str
        dut.set_text("Some Text")

        assert isinstance(dut.do_get_value(), str)
        assert dut.do_get_value() == "Some Text"

    @pytest.mark.unit
    def test_do_set_font_description_default(self):
        """Set a new font description with default values when no arguments are
        passed."""
        dut = self.make_dut()
        dut.do_set_font_description()

        assert isinstance(dut.dic_attributes["font_description"], FontDescription)
        assert dut.dic_attributes["font_description"].family == "Sans,Serif,Monospace"
        assert dut.dic_attributes["font_description"].features == ""
        assert dut.dic_attributes["font_description"].size == 10
        assert dut.dic_attributes["font_description"].stretch == ""
        assert dut.dic_attributes["font_description"].style == "normal"
        assert dut.dic_attributes["font_description"].variant == "normal"
        assert dut.dic_attributes["font_description"].weight == "normal"

    @pytest.mark.unit
    def test_do_set_font_description(self):
        """Set a new font description with values passed as arguments."""
        dut = self.make_dut()
        dut.do_set_font_description(
            FontDescription(
                family="Helvetica",
                size=16,
                style="Oblique",
                variant="sMAll-Caps",
                weight="lighter",
            )
        )

        assert isinstance(dut.dic_attributes["font_description"], FontDescription)
        assert dut.dic_attributes["font_description"].family == "Helvetica"
        assert dut.dic_attributes["font_description"].features == ""
        assert dut.dic_attributes["font_description"].size == 16
        assert dut.dic_attributes["font_description"].stretch == ""
        assert dut.dic_attributes["font_description"].style == "Oblique"
        assert dut.dic_attributes["font_description"].variant == "sMAll-Caps"
        assert dut.dic_attributes["font_description"].weight == "lighter"

    @pytest.mark.unit
    def test_do_insert_string(self):
        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(
                buffer=Gtk.EntryBuffer(),
            )
        )
        dut.dic_properties["buffer"].set_text("Test Text", 9)

        dut.do_insert_string(4, " Sexy", 5)

        assert dut.do_get_value() == "Test Sexy Text"

    @pytest.mark.unit
    def test_do_insert_string_non_string(self):
        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(
                buffer=Gtk.EntryBuffer(),
            )
        )
        dut.dic_properties["buffer"].set_text("Test Text", 9)

        dut.do_insert_string(4, 8.6, 3)
        dut.do_insert_string(12, 12, 3)

        assert dut.do_get_value() == "Test8.6 Text12"

    @pytest.mark.unit
    def test_do_delete_string(self):
        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(
                buffer=Gtk.EntryBuffer(),
            )
        )
        dut.dic_properties["buffer"].set_text("Test Sexy Text", 14)

        dut.do_delete_string(4, 5)

        assert dut.do_get_value() == "Test Text"

    @pytest.mark.unit
    def test_layout(self):
        dut = self.make_dut()

        assert isinstance(dut.layout, Pango.Layout)

    @pytest.mark.unit
    def test_layout_offsets(self):
        dut = self.make_dut()

        assert dut.layout_offsets == (1, -8)

    @pytest.mark.unit
    def test_text_area(self):
        dut = self.make_dut()

        assert isinstance(dut.text_area, Gdk.Rectangle)
        assert dut.text_area.height == 0
        assert dut.text_area.width == 0
        assert dut.text_area.x == 0
        assert dut.text_area.y == 0

    @pytest.mark.unit
    def test_bytes(self):
        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(
                buffer=Gtk.EntryBuffer(),
            )
        )
        dut.dic_properties["buffer"].set_text("Test Text", 9)

        assert dut.bytes == 9

    @pytest.mark.unit
    def test_length(self):
        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(
                buffer=Gtk.EntryBuffer(),
            )
        )
        dut.dic_properties["buffer"].set_text("Test Text", 9)

        assert dut.length == 9
