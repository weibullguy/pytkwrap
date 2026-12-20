"""Test module for the GTK3TextView class.

.. author:: Doyle Rowland
.. copyright:: Since 2007, all rights reserved.
"""

# Standard Library Imports
from datetime import date

# Third Party Imports
import pytest
from pubsub import pub

# pytkwrap Package Imports
from pytkwrap.exceptions import UnkSignalError
from pytkwrap.gtk3._libs import Gdk, Gtk, Pango
from pytkwrap.gtk3.io import GTK3TextView
from pytkwrap.gtk3.mixins import GTK3WidgetAttributes, GTK3WidgetProperties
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
from tests.gtk3.container.constants import (
    EXPECTED_CONTAINER_HANDLER_IDS,
    EXPECTED_CONTAINER_METHODS,
    EXPECTED_CONTAINER_PROPERTIES,
)
from tests.gtk3.io.constants import (
    EXPECTED_TEXTVIEW_ATTRIBUTES,
    EXPECTED_TEXTVIEW_HANDLER_IDS,
    EXPECTED_TEXTVIEW_METHODS,
    EXPECTED_TEXTVIEW_PROPERTIES,
)

LONG_TEXT = (
    "This is some very long text to display in the GTK3TextView.  It's so "
    "long,  in fact, that it will need to be wrapped in the GTK3TextView "
    "buffer so everything can be displayed without having to scroll.\nI mean, "
    "can you imagine having to scroll?"
)


class TestGTK3TextView(BaseGTK3DataWidgetTests):
    """Test class for the GTK3TextView class."""

    widget_class = GTK3TextView
    expected_attributes = (
        EXPECTED_GOBJECT_ATTRIBUTES
        | EXPECTED_WIDGET_ATTRIBUTES
        | EXPECTED_TEXTVIEW_ATTRIBUTES
    )
    expected_default_height = -1
    expected_default_width = -1
    expected_handler_id = (
        EXPECTED_GOBJECT_HANDLER_IDS
        | EXPECTED_WIDGET_HANDLER_IDS
        | EXPECTED_CONTAINER_HANDLER_IDS
        | EXPECTED_TEXTVIEW_HANDLER_IDS
    )
    expected_methods = (
        EXPECTED_GOBJECT_METHODS
        + EXPECTED_WIDGET_METHODS
        + EXPECTED_CONTAINER_METHODS
        + EXPECTED_TEXTVIEW_METHODS
    )
    expected_properties = (
        EXPECTED_WIDGET_PROPERTIES
        | EXPECTED_CONTAINER_PROPERTIES
        | EXPECTED_TEXTVIEW_PROPERTIES
    )
    expected_set_value = [
        [14.92, "14.92"],
        [1492, "1492"],
        ["Test TextView Value", "Test TextView Value"],
    ]
    expected_set_value_wrong_types = [
        True,
        date(2020, 1, 1),
        Gtk.Label(),
        ("A", "Tuple"),
        None,
    ]

    def make_dut(self, buffer=None):
        return self.widget_class(buffer)

    @pytest.mark.unit
    def test_init(self):
        """Should create a GTK3TextView with a default buffer."""
        dut = self.make_dut()

        assert isinstance(dut.get_buffer(), Gtk.TextBuffer)

    @pytest.mark.unit
    def test_init_with_buffer(self):
        """Should create a GTK3TextView with default attribute values."""
        _buffer = Gtk.TextBuffer()

        dut = self.make_dut(buffer=_buffer)

        assert dut.get_property("buffer") == _buffer
        assert dut.get_buffer() == _buffer

    @pytest.mark.unit
    def test_do_set_attributes_default(self):
        """Should set attributes to default values when passed an empty
        GTK3WidgetAttributes."""
        dut = self.make_dut()
        dut.do_set_attributes(GTK3WidgetAttributes())

        assert dut.dic_attributes == self.expected_attributes
        assert dut.do_get_attribute("axis") is None
        assert dut.do_get_attribute("canvas") is None
        assert dut.do_get_attribute("column_types") is None
        assert dut.do_get_attribute("data_type") == str
        assert dut.do_get_attribute("default_value") == ""
        assert dut.do_get_attribute("edit_signal") is None
        assert dut.do_get_attribute("figure") is None
        assert dut.do_get_attribute("font_description") is None
        assert dut.do_get_attribute("format") is None
        assert dut.do_get_attribute("index") == -1
        assert dut.do_get_attribute("listen_topic") == "listen-topic"
        assert dut.do_get_attribute("n_columns") is None
        assert dut.do_get_attribute("n_rows") is None
        assert dut.do_get_attribute("send_topic") == "send-topic"
        assert dut.do_get_attribute("x_pos") == 0
        assert dut.do_get_attribute("y_pos") == 0

    @pytest.mark.unit
    def test_do_set_attributes(self):
        """Should set attributes to the values passed in a GTK3WidgetAttributes dict."""
        dut = self.make_dut()
        dut.do_set_attributes(
            GTK3WidgetAttributes(
                data_type=str,
                default_value="Default TextView Value",
                edit_signal="apply-tag",
                font_description=None,
                format="",
                index=10,
                listen_topic="tvw_changed",
                send_topic="txtvw_changed",
                x_pos=50,
                y_pos=100,
            )
        )

        assert dut.do_get_attribute("data_type") == str
        assert dut.do_get_attribute("default_value") == "Default TextView Value"
        assert dut.do_get_attribute("edit_signal") == "apply-tag"
        assert dut.do_get_attribute("font_description") is None
        assert dut.do_get_attribute("format") == ""
        assert dut.do_get_attribute("index") == 10
        assert dut.do_get_attribute("listen_topic") == "tvw_changed"
        assert dut.do_get_attribute("send_topic") == "txtvw_changed"
        assert dut.do_get_attribute("x_pos") == 50
        assert dut.do_get_attribute("y_pos") == 100

    @pytest.mark.unit
    def test_do_set_properties_default(self):
        """Should set properties to default values when passed an empty
        GTK3WidgetProperties."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties())

        assert dut.do_get_property("accepts_tab")
        assert dut.do_get_property("bottom_margin") == 0
        assert isinstance(dut.do_get_property("buffer"), Gtk.TextBuffer)
        assert dut.do_get_property("cursor_visible")
        assert dut.do_get_property("editable")
        assert dut.do_get_property("im_module") is None
        assert dut.do_get_property("indent") == 0
        assert dut.do_get_property("input_hints") == Gtk.InputHints.NONE
        assert dut.do_get_property("input_purpose") == Gtk.InputPurpose.FREE_FORM
        assert dut.do_get_property("justification") == Gtk.Justification.LEFT
        assert dut.do_get_property("left_margin") == 0
        assert not dut.do_get_property("monospace")
        assert not dut.do_get_property("overwrite")
        assert dut.do_get_property("pixels_above_lines") == 0
        assert dut.do_get_property("pixels_below_lines") == 0
        assert dut.do_get_property("pixels_inside_wrap") == 0
        assert not dut.do_get_property("populate_all")
        assert dut.do_get_property("right_margin") == 0
        assert dut.do_get_property("tabs") is None
        assert dut.do_get_property("top_margin") == 0
        assert dut.do_get_property("wrap_mode") == Gtk.WrapMode.NONE

    @pytest.mark.unit
    def test_do_set_properties(self):
        """Should set properties to the values passed in the GTK3WidgetProperties."""
        _buffer = Gtk.TextBuffer()
        _tab_array = Pango.TabArray(0)

        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(
                accepts_tab=False,
                bottom_margin=10,
                buffer=_buffer,
                cursor_visible=False,
                editable=False,
                im_module=None,
                indent=20,
                input_hints=Gtk.InputHints.SPELLCHECK,
                input_purpose=Gtk.InputPurpose.ALPHA,
                justification=Gtk.Justification.CENTER,
                left_margin=30,
                monospace=True,
                overwrite=True,
                pixels_above_lines=40,
                pixels_below_lines=50,
                pixels_inside_wrap=60,
                populate_all=True,
                right_margin=70,
                tabs=_tab_array,
                top_margin=80,
                wrap_mode=Gtk.WrapMode.WORD_CHAR,
            )
        )

        assert not dut.get_property("accepts_tab")
        assert not dut.get_accepts_tab()
        assert dut.get_property("bottom_margin") == 10
        assert dut.get_bottom_margin() == 10
        assert dut.get_property("buffer") == _buffer
        assert dut.get_buffer() == _buffer
        assert not dut.get_property("cursor_visible")
        assert not dut.get_cursor_visible()
        assert not dut.get_property("editable")
        assert not dut.get_editable()
        assert dut.get_property("im_module") is None
        assert dut.get_property("indent") == 20
        assert dut.get_indent() == 20
        assert dut.get_property("input_hints") == Gtk.InputHints.SPELLCHECK
        assert dut.get_input_hints() == Gtk.InputHints.SPELLCHECK
        assert dut.get_property("input_purpose") == Gtk.InputPurpose.ALPHA
        assert dut.get_input_purpose() == Gtk.InputPurpose.ALPHA
        assert dut.get_property("justification") == Gtk.Justification.CENTER
        assert dut.get_justification() == Gtk.Justification.CENTER
        assert dut.get_property("left_margin") == 30
        assert dut.get_left_margin() == 30
        assert dut.get_property("monospace")
        assert dut.get_monospace()
        assert dut.get_property("overwrite")
        assert dut.get_overwrite()
        assert dut.get_property("pixels_above_lines") == 40
        assert dut.get_pixels_above_lines() == 40
        assert dut.get_property("pixels_below_lines") == 50
        assert dut.get_pixels_below_lines() == 50
        assert dut.get_property("pixels_inside_wrap") == 60
        assert dut.get_pixels_inside_wrap() == 60
        assert dut.get_property("populate_all")
        assert dut.get_property("right_margin") == 70
        assert dut.get_right_margin() == 70
        assert isinstance(dut.get_property("tabs"), Pango.TabArray)
        assert isinstance(dut.get_tabs(), Pango.TabArray)
        assert dut.get_property("top_margin") == 80
        assert dut.get_top_margin() == 80
        assert dut.get_property("wrap_mode") == Gtk.WrapMode.WORD_CHAR
        assert dut.get_wrap_mode() == Gtk.WrapMode.WORD_CHAR

    @pytest.mark.unit
    def test_do_set_callbacks_no_signal(self):
        """Should raise an UnkSignalError when the signal name does not exist."""
        _buffer = Gtk.TextBuffer()
        dut = self.make_dut(buffer=_buffer)
        pub.subscribe(self.no_signal_error_handler, "do_log_error")

        with pytest.raises(UnkSignalError):
            dut.do_set_callbacks("unk_signal", self.mock_callback)

    @pytest.mark.unit
    def test_do_set_value(self):
        """Should set the value of the GTK3TextView to the value passed in."""
        _buffer = Gtk.TextBuffer()
        dut = self.make_dut(buffer=_buffer)

        for _value in self.expected_set_value:
            dut.do_set_value(_value[0])
            assert dut.do_get_value() == _value[1]

    @pytest.mark.unit
    def test_do_update_none_value(self):
        """Should update the properties with the default values when passed a data
        package with a value of None."""
        _buffer = Gtk.TextBuffer()
        dut = self.make_dut(buffer=_buffer)
        dut.dic_attributes["edit_signal"] = "insert-at-cursor"
        dut.dic_attributes["index"] = "test_field"
        dut.do_set_value("Test text")
        dut.do_set_callbacks(dut.dic_attributes["edit_signal"], dut.do_update)

        assert dut.do_get_value() == "Test text"

        pub.subscribe(dut.do_update, "rootTopic")
        pub.sendMessage("rootTopic", package={"test_field": None})

        assert dut.do_get_value() == ""

    @pytest.mark.unit
    def test_do_add_mark_created(self):
        """Should create and add a mark to the GTK3TextView's Gtk.TextBuffer."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _iter = _buffer.get_iter_at_offset(10)

        _mark = dut.do_add_mark("test_mark", _iter, None, True)

        assert isinstance(_mark, Gtk.TextMark)
        assert _mark.get_left_gravity()
        assert _buffer.get_iter_at_mark(_mark).get_offset() == 10

    @pytest.mark.unit
    def test_do_add_existing_mark(self):
        """Should create and add an existing mark to the GTK3TextView's
        Gtk.TextBuffer."""
        _mark = Gtk.TextMark.new("Mark2", False)

        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _iter = _buffer.get_iter_at_offset(10)

        dut.do_add_mark(None, _iter, _mark, True)

        assert _buffer.get_mark("Mark2") is _mark
        assert not _mark.get_left_gravity()
        assert _buffer.get_iter_at_mark(_mark).get_offset() == 10

    @pytest.mark.unit
    def test_do_delete_mark(self):
        """Should delete a mark in the GTK3TextView's Gtk.TextBuffer."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _iter = _buffer.get_iter_at_offset(10)

        _mark = dut.do_add_mark("test_mark", _iter, None, True)

        assert _buffer.get_mark("test_mark") is _mark

        dut.do_delete_mark(_mark, None)

        assert _buffer.get_mark("test_mark") is None

    @pytest.mark.unit
    def test_do_delete_mark_by_name(self):
        """Should delete a mark in the GTK3TextView's Gtk.TextBuffer."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _iter = _buffer.get_iter_at_offset(10)

        _mark = dut.do_add_mark("test_mark", _iter, None, True)

        assert _buffer.get_iter_at_mark(_mark).get_offset() == 10

        dut.do_delete_mark(None, "test_mark")

        assert _buffer.get_mark("test_mark") is None

    @pytest.mark.unit
    def test_do_move_mark(self):
        """Should move a mark in the GTK3TextView's Gtk.TextBuffer."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _iter = _buffer.get_iter_at_offset(10)

        _mark = dut.do_add_mark("test_mark", _iter, None, True)

        assert _buffer.get_mark("test_mark") is _mark

        _iter = _buffer.get_iter_at_offset(30)
        dut.do_move_mark(_mark, None, _iter)

        assert _buffer.get_iter_at_mark(_mark).get_offset() == 30

    @pytest.mark.unit
    def test_do_move_mark_by_name(self):
        """Should move a mark in the GTK3TextView's Gtk.TextBuffer."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _iter = _buffer.get_iter_at_offset(10)

        _mark = dut.do_add_mark("test_mark", _iter, None, True)

        assert _buffer.get_mark("test_mark") is _mark

        _iter = _buffer.get_iter_at_offset(30)
        dut.do_move_mark(None, "test_mark", _iter)

        assert _buffer.get_iter_at_mark(_mark).get_offset() == 30

    @pytest.mark.unit
    def test_do_add_tag_create_tag(self):
        """Should add a Gtk.TextTag to the GTK3TextView's Gtk.TextBuffer."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _start = _buffer.get_iter_at_offset(10)
        _end = _buffer.get_iter_at_offset(30)
        _tag = dut.do_add_tag(
            None,
            "test_tag",
            _start,
            _end,
            **{"foreground": "Blue", "weight": Pango.Weight.BOLD},
        )

        assert isinstance(_tag, Gtk.TextTag)
        assert _tag.get_property("name") == "test_tag"
        assert _tag.get_property("weight") == Pango.Weight.BOLD

    @pytest.mark.unit
    def test_do_add_existing_tag(self):
        """Should add a Gtk.TextTag to the GTK3TextView's Gtk.TextBuffer."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _start = _buffer.get_iter_at_offset(10)
        _end = _buffer.get_iter_at_offset(30)
        _tag = Gtk.TextTag.new("Tag2")
        _tag = dut.do_add_tag(
            _tag,
            None,
            _start,
            _end,
        )

        assert isinstance(_tag, Gtk.TextTag)
        assert _tag.get_property("name") == "Tag2"
        assert _buffer.get_iter_at_offset(15).has_tag(_tag)
        assert not _buffer.get_iter_at_offset(35).has_tag(_tag)

    @pytest.mark.unit
    def test_do_add_existing_tag_by_name(self):
        """Should add a Gtk.TextTag to the GTK3TextView's Gtk.TextBuffer."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _start = _buffer.get_iter_at_offset(10)
        _end = _buffer.get_iter_at_offset(30)
        _tag = Gtk.TextTag.new("Tag2")
        _tag = dut.do_add_tag(
            None,
            "Tag2",
            _start,
            _end,
        )

        assert isinstance(_tag, Gtk.TextTag)
        assert _tag.get_property("name") == "Tag2"
        assert _buffer.get_iter_at_offset(15).has_tag(_tag)
        assert not _buffer.get_iter_at_offset(35).has_tag(_tag)

    @pytest.mark.unit
    def test_do_remove_existing_tag(self):
        """Should remove a Gtk.TextTag to the GTK3TextView's Gtk.TextBuffer."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _start = _buffer.get_iter_at_offset(10)
        _end = _buffer.get_iter_at_offset(30)
        _tag = Gtk.TextTag.new("Tag1")
        _tag = dut.do_add_tag(
            None,
            "Tag1",
            _start,
            _end,
        )

        assert isinstance(_tag, Gtk.TextTag)
        assert _tag.get_property("name") == "Tag1"
        assert _buffer.get_iter_at_offset(10).has_tag(_tag)
        assert _buffer.get_iter_at_offset(29).has_tag(_tag)

        _start = _buffer.get_iter_at_offset(15)
        _end = _buffer.get_iter_at_offset(20)
        dut.do_delete_tag(_tag, None, _start, _end)

        assert _buffer.get_iter_at_offset(10).has_tag(_tag)
        assert _buffer.get_iter_at_offset(14).has_tag(_tag)
        assert not _buffer.get_iter_at_offset(15).has_tag(_tag)
        assert not _buffer.get_iter_at_offset(19).has_tag(_tag)
        assert _buffer.get_iter_at_offset(20).has_tag(_tag)
        assert _buffer.get_iter_at_offset(29).has_tag(_tag)

    @pytest.mark.unit
    def test_do_remove_existing_tag_by_name(self):
        """Should remove a Gtk.TextTag to the GTK3TextView's Gtk.TextBuffer."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _start = _buffer.get_iter_at_offset(10)
        _end = _buffer.get_iter_at_offset(30)
        _tag = Gtk.TextTag.new("Tag1")
        _tag = dut.do_add_tag(
            None,
            "Tag1",
            _start,
            _end,
        )

        assert isinstance(_tag, Gtk.TextTag)
        assert _tag.get_property("name") == "Tag1"
        assert _buffer.get_iter_at_offset(10).has_tag(_tag)
        assert _buffer.get_iter_at_offset(29).has_tag(_tag)

        _start = _buffer.get_iter_at_offset(15)
        _end = _buffer.get_iter_at_offset(20)
        dut.do_delete_tag(None, "Tag1", _start, _end)

        assert _buffer.get_iter_at_offset(10).has_tag(_tag)
        assert _buffer.get_iter_at_offset(14).has_tag(_tag)
        assert not _buffer.get_iter_at_offset(15).has_tag(_tag)
        assert not _buffer.get_iter_at_offset(19).has_tag(_tag)
        assert _buffer.get_iter_at_offset(20).has_tag(_tag)
        assert _buffer.get_iter_at_offset(29).has_tag(_tag)

    @pytest.mark.unit
    def test_do_remove_all_tags(self):
        """Should remove a Gtk.TextTag to the GTK3TextView's Gtk.TextBuffer."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _start = _buffer.get_iter_at_offset(10)
        _end = _buffer.get_iter_at_offset(30)
        _tag1 = Gtk.TextTag.new("Tag1")
        _tag2 = Gtk.TextTag.new("Tag2")
        _tag1 = dut.do_add_tag(
            None,
            "Tag1",
            _start,
            _end,
        )
        _tag2 = dut.do_add_tag(
            None,
            "Tag2",
            _start,
            _end,
        )

        assert isinstance(_tag1, Gtk.TextTag)
        assert isinstance(_tag2, Gtk.TextTag)
        assert _tag1.get_property("name") == "Tag1"
        assert _tag2.get_property("name") == "Tag2"
        assert _buffer.get_iter_at_offset(10).has_tag(_tag1)
        assert _buffer.get_iter_at_offset(10).has_tag(_tag2)
        assert _buffer.get_iter_at_offset(29).has_tag(_tag1)
        assert _buffer.get_iter_at_offset(29).has_tag(_tag2)

        _start = _buffer.get_iter_at_offset(15)
        _end = _buffer.get_iter_at_offset(20)
        dut.do_delete_tag(None, None, _start, _end, True)

        assert _buffer.get_iter_at_offset(10).has_tag(_tag1)
        assert _buffer.get_iter_at_offset(10).has_tag(_tag2)
        assert _buffer.get_iter_at_offset(14).has_tag(_tag1)
        assert _buffer.get_iter_at_offset(14).has_tag(_tag2)
        assert not _buffer.get_iter_at_offset(15).has_tag(_tag1)
        assert not _buffer.get_iter_at_offset(15).has_tag(_tag2)
        assert not _buffer.get_iter_at_offset(19).has_tag(_tag1)
        assert not _buffer.get_iter_at_offset(19).has_tag(_tag2)
        assert _buffer.get_iter_at_offset(20).has_tag(_tag1)
        assert _buffer.get_iter_at_offset(20).has_tag(_tag2)
        assert _buffer.get_iter_at_offset(29).has_tag(_tag1)
        assert _buffer.get_iter_at_offset(29).has_tag(_tag2)

    @pytest.mark.unit
    def test_insert_text(self):
        """Should insert text."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]

        dut.do_insert_text(None, "  Jumpy, jumpy cow, cow.", 24, False)

        assert dut.do_get_value() == f"{LONG_TEXT}  Jumpy, jumpy cow, cow."

    @pytest.mark.unit
    def test_insert_text_at_iter(self):
        """Should insert text."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _titer = _buffer.get_iter_at_offset(10)

        dut.do_insert_text(_titer, "  Jumpy, jumpy cow, cow.", 24, False)

        assert dut.do_get_value() == (
            "This is so  Jumpy, jumpy cow, cow.me very long text to display in the "
            "GTK3TextView.  It's so long,  in fact, that it will need to be wrapped "
            "in the GTK3TextView buffer so everything can be displayed without having "
            "to scroll.\nI mean, can you imagine having to scroll?"
        )

    @pytest.mark.unit
    def test_insert_markup(self):
        """Should insert text."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _titer = _buffer.get_iter_at_offset(10)

        dut.do_insert_text(
            _titer,
            "<a href='https:\\www.coolkids.com'>Cool Kids</a>",
            40,
            False,
        )

        assert dut.do_get_value() == (
            "This is so<a href='https:\\www.coolkids.com'>Cool Kme very long text to "
            "display in the GTK3TextView.  It's so long,  in fact, that it will need "
            "to be wrapped in the GTK3TextView buffer so everything can be displayed "
            "without having to scroll.\nI mean, can you imagine having to scroll?"
        )

    @pytest.mark.unit
    def test_do_delete_text(self):
        """Should remove the text between start and end."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties(wrap_mode=Gtk.WrapMode.WORD_CHAR))
        dut.do_set_value(LONG_TEXT)

        _buffer = dut.dic_properties["buffer"]
        _start = _buffer.get_iter_at_offset(10)
        _end = _buffer.get_iter_at_offset(30)

        dut.do_delete_text(_start, _end)

        assert dut.do_get_value() == (
            "This is so display in the GTK3TextView.  It's so long,  in fact, "
            "that it will need to be wrapped in the GTK3TextView buffer so everything "
            "can be displayed without having to scroll.\nI mean, can you imagine "
            "having to scroll?"
        )

    @pytest.mark.unit
    def test_default_attributes(self):
        dut = self.make_dut()

        assert isinstance(dut.default_attributes, Gtk.TextAttributes)
        assert not dut.default_attributes.editable
        assert dut.default_attributes.invisible
        assert dut.default_attributes.justification == Gtk.Justification.LEFT
        assert dut.default_attributes.left_margin == 0
        assert dut.default_attributes.pixels_above_lines == 0
        assert dut.default_attributes.pixels_below_lines == 0
        assert dut.default_attributes.pixels_inside_wrap == 0
        assert dut.default_attributes.right_margin == 0
        assert dut.default_attributes.wrap_mode == Gtk.WrapMode.NONE

    @pytest.mark.unit
    def test_visible_rect(self):
        dut = self.make_dut()

        assert isinstance(dut.visible_rect, Gdk.Rectangle)
        assert dut.visible_rect.height == 200
        assert dut.visible_rect.width == 200
        assert dut.visible_rect.x == 0
        assert dut.visible_rect.y == 0
