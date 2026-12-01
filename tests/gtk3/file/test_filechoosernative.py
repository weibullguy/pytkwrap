"""Test module for the GTK3FileChooserNative class.

.. author:: Doyle Rowland
.. copyright:: Since 2007, all rights reserved.
"""

# Third Party Imports
import pytest

# pytkwrap Package Imports
# noinspection PyProtectedMember
from pytkwrap.gtk3._libs import Gio, Gtk
from pytkwrap.gtk3.file import GTK3FileChooserNative
from pytkwrap.gtk3.mixins import GTK3WidgetProperties
from tests.gtk3.conftest import BaseGTK3GObjectTests
from tests.gtk3.constants import (
    EXPECTED_GOBJECT_ATTRIBUTES,
    EXPECTED_GOBJECT_HANDLER_IDS,
    EXPECTED_GOBJECT_METHODS,
)
from tests.gtk3.dialog.constants import (
    EXPECTED_NATIVEDIALOG_HANDLER_IDS,
    EXPECTED_NATIVEDIALOG_METHODS,
    EXPECTED_NATIVEDIALOG_PROPERTIES,
)
from tests.gtk3.file.constants import (
    EXPECTED_FILECHOOSER_HANDLER_IDS,
    EXPECTED_FILECHOOSER_METHODS,
    EXPECTED_FILECHOOSER_PROPERTIES,
    EXPECTED_FILECHOOSERNATIVE_METHODS,
    EXPECTED_FILECHOOSERNATIVE_PROPERTIES,
)


@pytest.mark.usefixtures("skip_if_not_isolated")
@pytest.mark.usefixtures("suppress_stderr")
class TestGTK3FileChooserNative(BaseGTK3GObjectTests):
    """Test class for the GTK3FileChooserNative class."""

    widget_class = GTK3FileChooserNative
    expected_attributes = EXPECTED_GOBJECT_ATTRIBUTES
    expected_handler_id = (
        EXPECTED_GOBJECT_HANDLER_IDS
        | EXPECTED_NATIVEDIALOG_HANDLER_IDS
        | EXPECTED_FILECHOOSER_HANDLER_IDS
    )
    expected_methods = (
        EXPECTED_GOBJECT_METHODS
        + EXPECTED_NATIVEDIALOG_METHODS
        + EXPECTED_FILECHOOSER_METHODS
        + EXPECTED_FILECHOOSERNATIVE_METHODS
    )
    expected_properties = (
        EXPECTED_FILECHOOSERNATIVE_PROPERTIES
        | EXPECTED_NATIVEDIALOG_PROPERTIES
        | EXPECTED_FILECHOOSER_PROPERTIES
    )

    def make_dut(
        self,
        title: str | None = None,
        action: Gtk.FileChooserAction = Gtk.FileChooserAction.OPEN,
        accept_label: str | None = None,
        cancel_label: str | None = None,
    ):
        return self.widget_class(
            title=title,
            action=action,
            accept_label=accept_label,
            cancel_label=cancel_label,
        )

    @pytest.mark.unit
    def test_init(self):
        """Should create an instance of the widget class with attributes set to default
        values."""
        dut = self.make_dut()
        assert isinstance(dut, self.widget_class)

    @pytest.mark.unit
    def test_init_with_title(self):
        """Should create an instance of the widget class with the passed title."""
        dut = self.make_dut(title="Test Title")

        assert dut.get_property("title") == "Test Title"
        assert dut.do_get_property("title") == "Test Title"
        assert dut.get_title() == "Test Title"

    @pytest.mark.unit
    def test_init_with_action(self):
        """Should create an instance of the widget class with the passed action."""
        dut = self.make_dut(action=Gtk.FileChooserAction.SELECT_FOLDER)

        assert dut.get_action() == Gtk.FileChooserAction.SELECT_FOLDER

    @pytest.mark.unit
    def test_init_with_accept_label(self):
        """Should create an instance of the widget class with the passed accept
        label."""
        dut = self.make_dut(accept_label="Test Accept")

        assert dut.get_property("accept_label") == "Test Accept"
        assert dut.do_get_property("accept_label") == "Test Accept"
        assert dut.get_accept_label() == "Test Accept"

    @pytest.mark.unit
    def test_init_with_cancel_label(self):
        """Should create an instance of the widget class with the passed cancel
        label."""
        dut = self.make_dut(cancel_label="Test Cancel")

        assert dut.get_property("cancel_label") == "Test Cancel"
        assert dut.do_get_property("cancel_label") == "Test Cancel"
        assert dut.get_cancel_label() == "Test Cancel"

    @pytest.mark.unit
    def test_do_set_properties_default(self):
        """Should set properties to default values when passed an empty
        GTK3WidgetProperties."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties())

        assert dut.dic_properties == self.expected_properties
        assert dut.do_get_property("accept_label") is None
        assert dut.do_get_property("cancel_label") is None

    @pytest.mark.unit
    def test_do_set_properties(self):
        """Should set properties to the values passed in the GTK3WidgetProperties."""
        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(accept_label="Test Accept", cancel_label="Test Cancel")
        )

        assert dut.get_property("accept_label") == "Test Accept"
        assert dut.get_accept_label() == "Test Accept"
        assert dut.get_property("cancel_label") == "Test Cancel"
        assert dut.get_cancel_label() == "Test Cancel"

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_select_file(self, text_file):
        """Should select the file when passed a file name."""
        dut = self.make_dut()

        assert dut.do_select_file(text_file)

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_select_file_by_uri(self, text_file):
        """Should select the file when passed a URI."""
        _uri = f"file://{text_file}"

        dut = self.make_dut()

        assert dut.do_select_file(_uri, as_uri=True)

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_select_file_by_file(self, text_file):
        """Should select the file when passed a Gio.File."""
        _file = Gio.File.new_for_path(text_file)

        dut = self.make_dut()

        assert dut.do_select_file(_file, as_file=True)

    @pytest.mark.unit
    @pytest.mark.usefixtures("data_folder")
    def test_do_set_current_folder(self, data_folder):
        """Should set the file when passed a folder name."""
        dut = self.make_dut()

        assert dut.do_set_current_folder(data_folder)

    @pytest.mark.unit
    @pytest.mark.usefixtures("data_folder")
    def test_do_set_current_folder_by_uri(self, data_folder):
        """Should set the file when passed a URI."""
        _uri = f"file://{data_folder}"

        dut = self.make_dut()

        assert dut.do_set_file(_uri, as_uri=True)

    @pytest.mark.unit
    @pytest.mark.usefixtures("data_folder")
    def test_do_set_current_folder_by_file(self, data_folder):
        """Should set the file when passed a Gio.File."""
        _file = Gio.File.new_for_path(data_folder)

        dut = self.make_dut()

        assert dut.do_set_file(_file, as_file=True)

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_set_file(self, text_file):
        """Should set the file when passed a file name."""
        dut = self.make_dut()

        assert dut.do_set_file(text_file)

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_set_file_by_uri(self, text_file):
        """Should set the file when passed a URI."""
        _uri = f"file://{text_file}"

        dut = self.make_dut()

        assert dut.do_set_file(_uri, as_uri=True)

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_set_file_by_file(self, text_file):
        """Should set the file when passed a Gio.File."""
        _file = Gio.File.new_for_path(text_file)

        dut = self.make_dut()

        assert dut.do_set_file(_file, as_file=True)

    @pytest.mark.unit
    @pytest.mark.usefixtures("data_folder")
    def test_do_get_current_folder(self, data_folder):
        """Should return None when requesting the currently selected folder."""
        dut = self.make_dut()
        dut.do_set_current_folder(data_folder)

        assert dut.do_get_current_folder() is None

    @pytest.mark.unit
    @pytest.mark.usefixtures("data_folder")
    def test_do_get_current_folder_by_file(self, data_folder):
        """Should return None when requesting the currently selected folder."""
        _folder = Gio.File.new_for_path(data_folder)

        dut = self.make_dut()
        dut.do_set_current_folder(_folder, as_file=True)

        assert dut.do_get_current_folder(as_file=True) is None

    @pytest.mark.unit
    @pytest.mark.usefixtures("data_folder")
    def test_do_get_current_folder_by_uri(self, data_folder):
        """Should return None when requesting the currently selected folder."""
        _uri = f"file://{data_folder}"

        dut = self.make_dut()
        dut.do_set_current_folder(_uri, as_uri=True)

        assert dut.do_get_current_folder(as_uri=True) is None

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_get_file(self, text_file):
        """Should return None when requesting the currently selected file."""
        dut = self.make_dut()
        dut.do_set_file(text_file)

        assert dut.do_get_file() is None

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_get_file_as_file(self, text_file):
        """Should return None when requesting the currently selected file."""
        _file = Gio.File.new_for_path(text_file)

        dut = self.make_dut()
        dut.do_set_file(_file, as_file=True)

        assert dut.do_get_file(as_file=True) is None

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_get_file_as_uri(self, text_file):
        """Should return None when requesting the currently selected file."""
        _uri = f"file://{text_file}"

        dut = self.make_dut()
        dut.do_set_file(_uri, as_uri=True)

        assert dut.do_get_file(as_uri=True) is None

    @pytest.mark.skip
    @pytest.mark.usefixtures("image_file")
    def test_do_get_preview_file(self, image_file):
        """Should get the currently selected file."""
        _preview_widget = GTK3Image()

        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(
                preview_widget=_preview_widget,
                preview_widget_active=True,
            )
        )
        dut.do_select_file(image_file)
        dut.connect("update-preview", self.on_update_preview)
        dut.emit("update-preview")

        assert dut.do_get_file(as_preview=True) == image_file

    @pytest.mark.skip
    @pytest.mark.usefixtures("image_file")
    def test_do_get_preview_file_as_file(self, image_file):
        """Should get the currently selected file."""
        _file = Gio.File.new_for_path(image_file)

        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(
                preview_widget=_preview_widget,
                preview_widget_active=True,
            )
        )
        dut.do_select_file(_file, as_file=True)
        dut.connect("update-preview", self.on_update_preview)
        dut.emit("update-preview")

        assert dut.do_get_file(as_file=True, as_preview=True) == _file

    @pytest.mark.skip
    @pytest.mark.usefixtures("image_file")
    def test_do_get_preview_file_as_uri(self, image_file):
        """Should get the currently selected file."""
        _uri = f"file://{image_file}"

        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(
                preview_widget=_preview_widget,
                preview_widget_active=True,
            )
        )
        dut.do_select_file(_uri, as_uri=True)
        dut.connect("update-preview", self.on_update_preview)
        dut.emit("update-preview")

        assert dut.do_get_file(as_preview=True, as_uri=True) == _uri

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_unselect_file(self, text_file):
        """Should unselect the file when passed a file name."""
        dut = self.make_dut()
        dut.do_select_file(text_file)

        assert dut.do_unselect_file(text_file) is None

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_unselect_file_by_uri(self, text_file):
        """Should unselect the file when passed a URI."""
        _uri = f"file://{text_file}"

        dut = self.make_dut()
        dut.do_select_file(_uri, as_uri=True)

        assert dut.do_unselect_file(_uri, as_uri=True) is None

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_unselect_file_by_file(self, text_file):
        """Should unselect the file when passed a Gio.File."""
        _file = Gio.File.new_for_path(text_file)

        dut = self.make_dut()
        dut.do_select_file(_file, as_file=True)

        assert dut.do_unselect_file(_file, as_file=True) is None

    @pytest.mark.unit
    def test_filters(self):
        """Should return the list of active filters."""
        _filter1 = Gtk.FileFilter()
        _filter1.add_mime_type("text/plain")
        _filter2 = Gtk.FileFilter()
        _filter2.add_mime_type("*.png")

        dut = self.make_dut()
        dut.add_filter(_filter1)
        dut.add_filter(_filter2)

        assert dut.filters == [_filter1, _filter2]
