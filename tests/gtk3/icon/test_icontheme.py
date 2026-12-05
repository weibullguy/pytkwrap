"""Test module for the GTK3IconTheme class.

.. author:: Doyle Rowland
.. copyright:: Since 2007, all rights reserved.
"""

# Standard Library Imports
import os

# Third Party Imports
import pytest

# pytkwrap Package Imports
# noinspection PyProtectedMember
from pytkwrap.gtk3._libs import Gdk, Gtk
from pytkwrap.gtk3.icon import GTK3IconTheme
from tests.gtk3.conftest import BaseGTK3GObjectTests
from tests.gtk3.constants import (
    EXPECTED_GOBJECT_ATTRIBUTES,
    EXPECTED_GOBJECT_HANDLER_IDS,
    EXPECTED_GOBJECT_METHODS,
)
from tests.gtk3.icon.constants import (
    EXPECTED_ICONTHEME_HANDLER_IDS,
    EXPECTED_ICONTHEME_METHODS,
    EXPECTED_ICONTHEME_PROPERTIES,
)


@pytest.mark.usefixtures("suppress_stderr")
class TestGTK3IconTheme(BaseGTK3GObjectTests):
    """Test class for the GTK3IconTheme class."""

    widget_class = GTK3IconTheme
    expected_attributes = EXPECTED_GOBJECT_ATTRIBUTES
    expected_handler_id = EXPECTED_GOBJECT_HANDLER_IDS | EXPECTED_ICONTHEME_HANDLER_IDS
    expected_methods = EXPECTED_GOBJECT_METHODS + EXPECTED_ICONTHEME_METHODS
    expected_properties = EXPECTED_ICONTHEME_PROPERTIES

    @pytest.mark.unit
    def test_do_set_properties(self):
        """Should set the values of the GTK3IconTheme-specific properties."""
        dut = self.make_dut()

        dut.do_set_properties(
            {
                "theme": "Adwaita",
                "screen": Gdk.Screen.get_default(),
                "search_path": ["/usr/share/icons"],
            }
        )

        assert dut.dic_properties["theme"] == "Adwaita"
        assert dut.dic_properties["screen"] == Gdk.Screen.get_default()
        assert dut.dic_properties["search_path"] == ["/usr/share/icons"]

    @pytest.mark.unit
    @pytest.mark.usefixtures("image_file")
    def test_do_get_icon_name(self, image_file):
        """Should return a Gtk.IconInfo for the icon name."""
        _icon_name = os.path.basename(image_file).split(".")[0]
        _icon_dir = os.path.dirname(image_file)

        dut = self.make_dut()
        dut.prepend_search_path(_icon_dir)

        icon_name = dut.do_get_icon([_icon_name], 12, 16)

        assert isinstance(icon_name, Gtk.IconInfo)
        assert icon_name.get_filename() == image_file

    @pytest.mark.unit
    @pytest.mark.usefixtures("image_file")
    def test_do_get_icon_name_at_scale(self, image_file):
        """Should return a Gtk.IconInfo for the icon name."""
        _icon_name = os.path.basename(image_file).split(".")[0]
        _icon_dir = os.path.dirname(image_file)

        dut = self.make_dut()
        dut.prepend_search_path(_icon_dir)

        icon_name = dut.do_get_icon([_icon_name], 12, 16, 4)

        assert isinstance(icon_name, Gtk.IconInfo)
        assert icon_name.get_filename() == image_file
        assert icon_name.get_base_scale() == 1
        assert icon_name.get_base_size() == 12

    @pytest.mark.unit
    @pytest.mark.usefixtures("image_file")
    def test_do_get_icon_name_from_list(self, image_file):
        """Should return a Gtk.IconInfo for the icon name."""
        _icon_name = os.path.basename(image_file).split(".")[0]
        _icon_dir = os.path.dirname(image_file)

        dut = self.make_dut()
        dut.prepend_search_path(_icon_dir)

        icon_name = dut.do_get_icon(
            ["zoom-zoom", "zoom-zoom-zoom", _icon_name, None], 12, 16
        )

        assert isinstance(icon_name, Gtk.IconInfo)
        assert icon_name.get_filename() == image_file

    @pytest.mark.unit
    @pytest.mark.usefixtures("image_file")
    def test_do_get_icon_name_at_scale_from_list(self, image_file):
        """Should return a Gtk.IconInfo for the icon name."""
        _icon_name = os.path.basename(image_file).split(".")[0]
        _icon_dir = os.path.dirname(image_file)

        dut = self.make_dut()
        dut.prepend_search_path(_icon_dir)

        icon_name = dut.do_get_icon(
            ["zoom-zoom", "zoom-zoom-zoom", _icon_name, None], 12, 16, 4
        )

        assert isinstance(icon_name, Gtk.IconInfo)
        assert icon_name.get_filename() == image_file

    @pytest.mark.unit
    @pytest.mark.usefixtures("image_file")
    def test_do_get_icon_information(self, image_file):
        """Should return a dict of information about the passed Gtk.IconInfo."""
        _icon_name = os.path.basename(image_file).split(".")[0]
        _icon_dir = os.path.dirname(image_file)

        dut = self.make_dut()
        dut.prepend_search_path(_icon_dir)

        icon_name = dut.do_get_icon(
            ["zoom-zoom", "zoom-zoom-zoom", _icon_name, None], 12, 16, 4
        )

        _icon_info = dut.do_get_icon_info(icon_name)

        assert isinstance(_icon_info, dict)
        assert _icon_info["base_scale"] == 1
        assert _icon_info["base_size"] == 12
        assert _icon_info["filename"] == image_file
        assert not _icon_info["symbolic"]

    @pytest.mark.unit
    def test_contexts(self):
        """Should return a list of the contexts for the icon theme."""
        dut = self.make_dut()

        assert isinstance(dut.contexts, list)
        assert all(isinstance(context, str) for context in dut.contexts)
        assert "Actions" in dut.contexts
        assert "Animations" in dut.contexts
        assert "Applications" in dut.contexts
        assert "Categories" in dut.contexts
        assert "Devices" in dut.contexts
        assert "Emblems" in dut.contexts
        assert "Emotes" in dut.contexts
        assert "Legacy" in dut.contexts
        assert "MimeTypes" in dut.contexts
        assert "Places" in dut.contexts
        assert "Status" in dut.contexts
        assert "Stock" in dut.contexts
        assert "UI" in dut.contexts

    @pytest.mark.unit
    def test_example_icon_name(self):
        """Should return the name of an example icon or None."""
        dut = self.make_dut()

        assert isinstance(dut.example_icon_name, str) or dut.example_icon_name is None
        if dut.example_icon_name is not None:
            assert dut.example_icon_name == "folder"
