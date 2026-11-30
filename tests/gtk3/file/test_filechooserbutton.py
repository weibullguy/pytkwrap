"""Test module for the GTK3FileChooserButton class.

.. author:: Doyle Rowland
.. copyright:: Since 2007, all rights reserved.
"""

# Third Party Imports
import pytest

# pytkwrap Package Imports
# noinspection PyProtectedMember
from pytkwrap.gtk3 import GTK3Image
from pytkwrap.gtk3._libs import Gio, Gtk
from pytkwrap.gtk3.dialog import GTK3Dialog
from pytkwrap.gtk3.file import GTK3FileChooserButton, GTK3FileChooserDialog
from pytkwrap.gtk3.io import GTK3Label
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
    EXPECTED_BOX_METHODS,
    EXPECTED_BOX_PROPERTIES,
    EXPECTED_CONTAINER_HANDLER_IDS,
    EXPECTED_CONTAINER_METHODS,
    EXPECTED_CONTAINER_PROPERTIES,
)
from tests.gtk3.file.constants import (
    EXPECTED_FILECHOOSER_HANDLER_IDS,
    EXPECTED_FILECHOOSER_METHODS,
    EXPECTED_FILECHOOSER_PROPERTIES,
    EXPECTED_FILECHOOSERBUTTON_HANDLER_IDS,
    EXPECTED_FILECHOOSERBUTTON_METHODS,
    EXPECTED_FILECHOOSERBUTTON_PROPERTIES,
)


@pytest.mark.usefixtures("skip_if_not_isolated")
class TestGTK3FileChooserButton(BaseGTK3GObjectTests):
    """Test class for the GTK3FileChooserButton class."""

    widget_class = GTK3FileChooserButton
    expected_attributes = EXPECTED_GOBJECT_ATTRIBUTES | EXPECTED_WIDGET_ATTRIBUTES
    expected_default_height = -1
    expected_default_width = -1
    expected_handler_id = (
        EXPECTED_GOBJECT_HANDLER_IDS
        | EXPECTED_WIDGET_HANDLER_IDS
        | EXPECTED_CONTAINER_HANDLER_IDS
        | EXPECTED_FILECHOOSER_HANDLER_IDS
        | EXPECTED_FILECHOOSERBUTTON_HANDLER_IDS
    )
    expected_methods = (
        EXPECTED_GOBJECT_METHODS
        + EXPECTED_WIDGET_METHODS
        + EXPECTED_CONTAINER_METHODS
        + EXPECTED_BOX_METHODS
        + EXPECTED_FILECHOOSER_METHODS
        + EXPECTED_FILECHOOSERBUTTON_METHODS
    )
    expected_properties = (
        EXPECTED_WIDGET_PROPERTIES
        | EXPECTED_CONTAINER_PROPERTIES
        | EXPECTED_BOX_PROPERTIES
        | EXPECTED_FILECHOOSER_PROPERTIES
        | EXPECTED_FILECHOOSERBUTTON_PROPERTIES
    )

    def make_dut(
        self, title="Select a File", action=Gtk.FileChooserAction.OPEN, dialog=None
    ):
        return self.widget_class(title, action, dialog)

    @staticmethod
    def on_update_preview(file_chooser):
        assert isinstance(file_chooser, GTK3FileChooserButton)

    @pytest.mark.unit
    def test_init_with_title(self):
        """Should create a GTK3FileChooserButton with the passed title."""
        dut = self.make_dut(title="Test Title")

        assert dut.get_property("title") == "Test Title"
        assert dut.do_get_property("title") == "Test Title"
        assert dut.get_title() == "Test Title"

    @pytest.mark.unit
    def test_init_with_action(self):
        """Should create a GTK3FileChooserButton with the passed action."""
        dut = self.make_dut(action=Gtk.FileChooserAction.SELECT_FOLDER)

        assert dut.get_action() == Gtk.FileChooserAction.SELECT_FOLDER

    @pytest.mark.unit
    def test_init_with_dialog(self):
        """Should create a GTK3FileChooserButton with the passed dialog."""
        _dialog = GTK3FileChooserDialog()
        dut = self.make_dut(dialog=_dialog)

        assert isinstance(dut, GTK3FileChooserButton)

    @pytest.mark.unit
    @pytest.mark.filter_gtk_messages("do not support selecting multiple files.")
    def test_do_set_properties_default(self, filter_gtk_messages):
        """Should set properties to default values when passed an empty
        GTK3WidgetProperties."""
        dut = self.make_dut()
        dut.do_set_properties(GTK3WidgetProperties())

        assert dut.dic_properties == self.expected_properties
        assert dut.do_get_property("action") == Gtk.FileChooserAction.OPEN
        assert dut.do_get_property("create_folders")
        assert dut.do_get_property("dialog") is None
        assert not dut.do_get_property("do_overwrite_confirmation")
        assert dut.do_get_property("extra_widget") is None
        assert dut.do_get_property("filter") is None
        assert dut.do_get_property("local_only")
        assert dut.do_get_property("preview_widget") is None
        assert dut.do_get_property("preview_widget_active")
        assert not dut.do_get_property("show_hidden")
        assert dut.do_get_property("title") == "Select a File"
        assert dut.do_get_property("use_preview_label")
        assert dut.do_get_property("width_chars") == -1

    @pytest.mark.unit
    @pytest.mark.filter_gtk_messages("do not support selecting multiple files.")
    def test_do_set_properties(self, filter_gtk_messages):
        """Should set properties to the values passed in the GTK3WidgetProperties."""
        _dialog = GTK3Dialog()
        _extra_widget = GTK3Label()
        _filter = Gtk.FileFilter()
        _preview_widget = GTK3Label()

        dut = self.make_dut()
        dut.do_set_properties(
            GTK3WidgetProperties(
                action=Gtk.FileChooserAction.SELECT_FOLDER,
                create_folders=False,
                dialog=_dialog,
                do_overwrite_confirmation=True,
                extra_widget=_extra_widget,
                filter=_filter,
                local_only=False,
                preview_widget=_preview_widget,
                preview_widget_active=False,
                show_hidden=True,
                title="Test Title",
                use_preview_label=False,
                width_chars=25,
            )
        )

        assert dut.get_property("action") == Gtk.FileChooserAction.SELECT_FOLDER
        assert dut.get_action() == Gtk.FileChooserAction.SELECT_FOLDER
        assert not dut.get_property("create_folders")
        assert not dut.get_create_folders()
        assert dut.get_property("do_overwrite_confirmation")
        assert dut.get_do_overwrite_confirmation()
        assert dut.do_get_property("dialog") == _dialog
        assert dut.get_property("extra_widget") == _extra_widget
        assert dut.get_extra_widget() == _extra_widget
        assert dut.get_property("filter") == _filter
        assert dut.get_filter() == _filter
        assert not dut.get_property("local_only")
        assert not dut.get_local_only()
        assert dut.get_property("preview_widget") == _preview_widget
        assert dut.get_preview_widget() == _preview_widget
        assert not dut.get_property("preview_widget_active")
        assert not dut.get_preview_widget_active()
        assert dut.get_property("show_hidden")
        assert dut.get_show_hidden()
        assert dut.get_property("title") == "Test Title"
        assert dut.get_title() == "Test Title"
        assert not dut.get_property("use_preview_label")
        assert not dut.get_use_preview_label()
        assert dut.get_property("width_chars") == 25
        assert dut.get_width_chars() == 25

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
        """Should get the currently selected folder."""
        dut = self.make_dut()
        dut.do_set_current_folder(data_folder)

        assert dut.do_get_current_folder() == data_folder

    @pytest.mark.unit
    @pytest.mark.usefixtures("data_folder")
    def test_do_get_current_folder_by_file(self, data_folder):
        """Should get the currently selected folder."""
        _folder = Gio.File.new_for_path(data_folder)

        dut = self.make_dut()
        dut.do_set_current_folder(_folder, as_file=True)

        assert dut.do_get_current_folder(as_file=True) == _folder

    @pytest.mark.unit
    @pytest.mark.usefixtures("data_folder")
    def test_do_get_current_folder_by_uri(self, data_folder):
        """Should get the currently selected folder."""
        _uri = f"file://{data_folder}"

        dut = self.make_dut()
        dut.do_set_current_folder(_uri, as_uri=True)

        assert dut.do_get_current_folder(as_uri=True) == _uri

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_get_file(self, text_file):
        """Should get the currently selected file."""
        dut = self.make_dut()
        dut.do_set_file(text_file)

        assert dut.do_get_file() == text_file

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_get_file_as_file(self, text_file):
        """Should get the currently selected file."""
        _file = Gio.File.new_for_path(text_file)

        dut = self.make_dut()
        dut.do_set_file(_file, as_file=True)

        assert dut.do_get_file(as_file=True) == _file

    @pytest.mark.unit
    @pytest.mark.usefixtures("text_file")
    def test_do_get_file_as_uri(self, text_file):
        """Should get the currently selected file."""
        _uri = f"file://{text_file}"

        dut = self.make_dut()
        dut.do_set_file(_uri, as_uri=True)

        assert dut.do_get_file(as_uri=True) == _uri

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
