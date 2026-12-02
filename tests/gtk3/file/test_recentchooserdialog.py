"""Test module for the GTK3RecentChooserDialog class.

.. author:: Doyle Rowland
.. copyright:: Since 2007, all rights reserved.
"""

# Third Party Imports
import pytest

# pytkwrap Package Imports
# noinspection PyProtectedMember
from pytkwrap.gtk3._libs import Gtk
from pytkwrap.gtk3.file import GTK3RecentChooserDialog
from pytkwrap.gtk3.mixins import GTK3WidgetProperties
from tests.gtk3.conftest import BaseGTK3GObjectTests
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
from tests.gtk3.dialog.constants import (
    EXPECTED_DIALOG_HANDLER_IDS,
    EXPECTED_DIALOG_METHODS,
    EXPECTED_DIALOG_PROPERTIES,
)
from tests.gtk3.file.constants import (
    EXPECTED_RECENTCHOOSER_HANDLER_IDS,
    EXPECTED_RECENTCHOOSER_METHODS,
    EXPECTED_RECENTCHOOSER_PROPERTIES,
)
from tests.gtk3.window.constants import (
    EXPECTED_WINDOW_HANDLER_IDS,
    EXPECTED_WINDOW_METHODS,
    EXPECTED_WINDOW_PROPERTIES,
)


@pytest.mark.usefixtures("suppress_stderr")
class TestGTK3RecentChooserDialog(BaseGTK3GObjectTests):
    """Test class for the GTK3RecentChooserDialog class."""

    widget_class = GTK3RecentChooserDialog
    expected_attributes = EXPECTED_GOBJECT_ATTRIBUTES | EXPECTED_WIDGET_ATTRIBUTES
    expected_handler_id = (
        EXPECTED_GOBJECT_HANDLER_IDS
        | EXPECTED_WIDGET_HANDLER_IDS
        | EXPECTED_CONTAINER_HANDLER_IDS
        | EXPECTED_WINDOW_HANDLER_IDS
        | EXPECTED_DIALOG_HANDLER_IDS
        | EXPECTED_RECENTCHOOSER_HANDLER_IDS
    )
    expected_methods = (
        EXPECTED_GOBJECT_METHODS
        + EXPECTED_WIDGET_METHODS
        + EXPECTED_CONTAINER_METHODS
        + EXPECTED_BIN_METHODS
        + EXPECTED_WINDOW_METHODS
        + EXPECTED_DIALOG_METHODS
        + EXPECTED_RECENTCHOOSER_METHODS
    )
    expected_properties = (
        EXPECTED_WIDGET_PROPERTIES
        | EXPECTED_CONTAINER_PROPERTIES
        | EXPECTED_WINDOW_PROPERTIES
        | EXPECTED_DIALOG_PROPERTIES
        | EXPECTED_RECENTCHOOSER_PROPERTIES
    )

    @pytest.mark.unit
    @pytest.mark.filterwarnings("ignore:Gtk.Window.set_opacity is deprecated")
    def test_do_set_properties_default(self):
        """Should set properties to default values when passed an empty
        GTK3WidgetProperties."""
        dut = self.widget_class()
        dut.do_set_properties(GTK3WidgetProperties())

        assert dut.do_get_property("filter") is None
        assert dut.do_get_property("limit") == 50
        assert dut.do_get_property("local_only")
        assert not dut.do_get_property("select_multiple")
        assert dut.do_get_property("show_icons")
        assert dut.do_get_property("show_not_found")
        assert not dut.do_get_property("show_private")
        assert not dut.do_get_property("show_tips")
        assert dut.do_get_property("sort_type") == Gtk.RecentSortType.NONE

    @pytest.mark.unit
    def test_do_set_properties(self):
        """Should set the properties to the values passed in the
        GTK3WidgetProperties."""
        dut = self.widget_class()
        dut.do_set_properties(
            GTK3WidgetProperties(
                filter=Gtk.RecentFilter(),
                limit=100,
                local_only=False,
                select_multiple=True,
                show_icons=False,
                show_not_found=False,
                show_private=True,
                show_tips=True,
                sort_type=Gtk.RecentSortType.MRU,
            )
        )

        assert isinstance(dut.do_get_property("filter"), Gtk.RecentFilter)
        assert dut.do_get_property("limit") == 100
        assert not dut.do_get_property("local_only")
        assert dut.do_get_property("select_multiple")
        assert not dut.do_get_property("show_icons")
        assert not dut.do_get_property("show_not_found")
        assert dut.do_get_property("show_private")
        assert dut.do_get_property("show_tips")
        assert dut.do_get_property("sort_type") == Gtk.RecentSortType.MRU

    @pytest.mark.unit
    def test_current_item(self):
        """Should return the current item."""
        dut = self.widget_class()

        assert dut.current_item is None

    @pytest.mark.unit
    def test_current_uri(self):
        """Should return the current URI."""
        dut = self.widget_class()

        assert dut.current_uri is None

    @pytest.mark.unit
    def test_filters(self):
        """Should return the list of filters."""
        dut = self.widget_class()

        assert isinstance(dut.filters, list)
        assert len(dut.filters) == 0

    @pytest.mark.unit
    def test_items(self):
        """Should return the list of items."""
        dut = self.widget_class()

        assert isinstance(dut.items, list)
        assert isinstance(dut.items[0], Gtk.RecentInfo) if dut.items else True

    @pytest.mark.unit
    def test_uris(self):
        """Should return the list of URIs."""
        dut = self.widget_class()

        assert isinstance(dut.uris, list)
        assert isinstance(dut.uris[0], str) if dut.uris else True
