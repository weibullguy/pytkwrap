"""Test module for the GTK3FontButton class.

.. author:: Doyle Rowland
.. copyright:: Since 2007, all rights reserved.
"""

# Third Party Imports
import pytest
from pubsub import pub

# pytkwrap Package Imports
from pytkwrap.exceptions import WrongTypeError

# noinspection PyProtectedMember
from pytkwrap.gtk3._libs import Pango
from pytkwrap.gtk3.font import GTK3FontButton
from pytkwrap.gtk3.mixins import GTK3WidgetAttributes, GTK3WidgetProperties
from tests.gtk3.button.constants import (
    EXPECTED_BUTTON_HANDLER_IDS,
    EXPECTED_BUTTON_METHODS,
    EXPECTED_BUTTON_PROPERTIES,
)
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
    EXPECTED_BIN_METHODS,
    EXPECTED_CONTAINER_HANDLER_IDS,
    EXPECTED_CONTAINER_METHODS,
    EXPECTED_CONTAINER_PROPERTIES,
)
from tests.gtk3.font.constants import (
    EXPECTED_FONTBUTTON_ATTRIBUTES,
    EXPECTED_FONTBUTTON_HANDLER_IDS,
    EXPECTED_FONTBUTTON_METHODS,
    EXPECTED_FONTBUTTON_PROPERTIES,
    EXPECTED_FONTCHOOSER_HANDLER_IDS,
    EXPECTED_FONTCHOOSER_METHODS,
    EXPECTED_FONTCHOOSER_PROPERTIES,
)


@pytest.mark.usefixtures("suppress_stderr")
class TestGTK3FontButton(BaseGTK3DataWidgetTests):
    """Test class for the GTK3FontButton."""

    widget_class = GTK3FontButton
    expected_attributes = (
        EXPECTED_GOBJECT_ATTRIBUTES
        | EXPECTED_WIDGET_ATTRIBUTES
        | EXPECTED_FONTBUTTON_ATTRIBUTES
    )
    expected_default_height = 30
    expected_default_width = 60
    expected_get_value = [
        ["Sans 12", "Sans 12"],
        ["Helvetica 10", "Helvetica 10"],
    ]
    expected_handler_id = (
        EXPECTED_GOBJECT_HANDLER_IDS
        | EXPECTED_WIDGET_HANDLER_IDS
        | EXPECTED_CONTAINER_HANDLER_IDS
        | EXPECTED_BUTTON_HANDLER_IDS
        | EXPECTED_FONTCHOOSER_HANDLER_IDS
        | EXPECTED_FONTBUTTON_HANDLER_IDS
    )
    expected_methods = (
        EXPECTED_GOBJECT_METHODS
        + EXPECTED_WIDGET_METHODS
        + EXPECTED_CONTAINER_METHODS
        + EXPECTED_BIN_METHODS
        + EXPECTED_BUTTON_METHODS
        + EXPECTED_FONTCHOOSER_METHODS
        + EXPECTED_FONTBUTTON_METHODS
    )
    expected_properties = (
        EXPECTED_WIDGET_PROPERTIES
        | EXPECTED_CONTAINER_PROPERTIES
        | EXPECTED_BUTTON_PROPERTIES
        | EXPECTED_FONTCHOOSER_PROPERTIES
        | EXPECTED_FONTBUTTON_PROPERTIES
    )
    expected_set_value = [
        ["Sans 12", "Sans 12"],
        ["Helvetica 10", "Helvetica 10"],
    ]
    expected_set_value_wrong_type = [
        False,
        4.2,
        6,
        ("Sans", "16"),
    ]

    def make_dut(self, font="Sans 10"):
        return self.widget_class(font=font)

    @pytest.mark.unit
    def test_init_with_font(self):
        """Should create a GTK3FontButton with the passed font."""
        dut = self.make_dut(font="Sans 16")

        assert dut.get_font() == "Sans 16"
        assert dut.get_property("font") == "Sans 16"
        assert dut.do_get_property("font") == "Sans 16"

    @pytest.mark.unit
    def test_do_set_attributes_default(self):
        """Should set attributes to default values when passed an empty
        GTK3WidgetAttributes."""
        dut = self.make_dut()
        dut.do_set_attributes(GTK3WidgetAttributes())

        assert dut.do_get_attribute("default_value") == "Sans 10"
        assert dut.do_get_attribute("edit_signal") == "font-set"

    @pytest.mark.unit
    def test_do_set_attributes(self):
        """Should set attributes to the values passed in the GTK3WidgetAttributes."""
        dut = self.make_dut()
        dut.do_set_attributes(
            GTK3WidgetAttributes(
                default_value="Helvetica 16",
                edit_signal="font_changed",
            )
        )

        assert dut.do_get_attribute("default_value") == "Helvetica 16"
        assert dut.do_get_attribute("edit_signal") == "font_changed"

    @pytest.mark.unit
    def test_do_set_properties_default(self):
        """Should set properties to default values when passed an empty
        GTK3WidgetProperties."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties())

        assert dut.do_get_property("font") == "Sans 10"
        assert dut.do_get_property("show_size")
        assert dut.do_get_property("show_style")
        assert dut.do_get_property("title") == "Pick a Font"
        assert not dut.do_get_property("use_font")
        assert not dut.do_get_property("use_size")

    @pytest.mark.unit
    def test_do_set_properties(self):
        """Should set properties to the values passed in the GTK3WidgetProperties."""
        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(
                font="Sans 16",
                show_size=False,
                show_style=False,
                title="Choose a Font",
                use_font=True,
                use_size=True,
            )
        )

        assert dut.get_property("font") == "Sans 16"
        assert dut.get_font() == "Sans 16"
        assert not dut.get_property("show_size")
        assert not dut.get_show_size()
        assert not dut.get_property("show_style")
        assert not dut.get_show_style()
        assert dut.get_property("title") == "Choose a Font"
        assert dut.get_title() == "Choose a Font"
        assert dut.get_property("use_font")
        assert dut.get_use_font()
        assert dut.get_property("use_size")
        assert dut.get_use_size()

    @pytest.mark.unit
    def test_do_set_value(self):
        """Should set the font value."""
        dut = self.make_dut()
        dut.do_set_value("Arial 12")

        assert dut.do_get_property("font") == "Arial 12"
        assert dut.get_font() == "Arial 12"

    @pytest.mark.unit
    def test_do_set_value_wrong_type(self):
        """Should raise a WrongTypeError if passed a wrong type."""
        dut = self.make_dut()

        with pytest.raises(WrongTypeError):
            dut.do_set_value(12)

    @pytest.mark.unit
    def test_do_update(self):
        """Should update the GTK3FontButton with the data package value."""
        dut = self.make_dut()
        dut.dic_attributes["index"] = 1
        dut.do_set_callbacks(dut.dic_attributes["edit_signal"], dut.do_update)
        pub.subscribe(dut.do_update, "rootTopic")

        pub.sendMessage("rootTopic", package={1: "Serif 15"})

        assert dut.do_get_property("font") == "Serif 15"

    @pytest.mark.unit
    def test_on_changed(self):
        """on_changed() is called when the GTK3FontButton color is set."""
        dut = self.make_dut()
        dut.dic_attributes["index"] = 5
        dut.dic_attributes["send_topic"] = "font_changed"
        dut.do_set_callbacks(dut.dic_attributes["edit_signal"], dut.on_changed)

        pub.subscribe(self.mock_handler, dut.dic_attributes["send_topic"])

        dut.emit("font-set")

    @pytest.mark.unit
    def test_font_face(self):
        """Should return the current font face."""
        dut = self.make_dut()

        assert isinstance(dut.font_face, Pango.FontFace)
        assert dut.font_face.get_face_name() == "Regular"
        assert isinstance(dut.font_face.get_family(), Pango.FontFamily)
        assert isinstance(dut.font_face.get_family().get_face(), Pango.FontFace)
        assert dut.font_face.get_family().get_face().get_face_name() == "Regular"
        assert dut.font_face.get_family().get_name() == "Sans"

    @pytest.mark.unit
    def test_font_family(self):
        """Should return the current font family."""
        dut = self.make_dut()

        assert isinstance(dut.font_family, Pango.FontFamily)
        assert dut.font_family.get_name() == "Sans"
        assert isinstance(dut.font_family.get_face(), Pango.FontFace)
        assert dut.font_family.get_face().get_face_name() == "Regular"
        assert dut.font_family.get_name() == "Sans"

    @pytest.mark.unit
    def test_font_features(self):
        """Should return the current font features."""
        dut = self.make_dut()

        assert dut.font_features is None

    @pytest.mark.unit
    def test_font_size(self):
        """Should return the current font size."""
        dut = self.make_dut()

        assert dut.font_size == 10
