"""The pytkwrap GTK3Entry module.

Convenience wrapper for working with Gtk.Entry.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from datetime import date, datetime
from typing import TYPE_CHECKING

# pytkwrap Package Imports
from pytkwrap.exceptions import WrongTypeError
from pytkwrap.gtk3._libs import Gdk, Gtk, Pango
from pytkwrap.gtk3.mixins import GTK3WidgetAttributes, GTK3WidgetProperties
from pytkwrap.gtk3.style import GTK3CssProvider, GTK3StyleContext
from pytkwrap.gtk3.widget import GTK3WidgetMixin
from pytkwrap.utilities import FontDescription

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _EntryFontDescriptionHost, _EntryHost


class GTK3EntryMixin(GTK3WidgetMixin):
    """Mixin for GTK3Entry.

    Attributes
    ----------
    _DEFAULT_HEIGHT : int
        The default height of a GTK3Entry widget.
    _DEFAULT_WIDTH : int
        The default width of a GTK3Entry widget.
    _GTK3_ENTRY_ATTRIBUTES : GTK3DataWidgetAttributes
        Attributes specific to the GTK3Entry.
    _GTK3_ENTRY_PROPERTIES : GTK3WidgetProperties
        Properties specific to the GTK3Entry.
    _GTK3_ENTRY_SIGNALS : list[str]
        List of signal names specific to the GTK3Entry.

    Notes
    -----
    The following Gtk.Entry methods are not wrapped in a convenience layer, but may be
    called directly:

        * get_current_icon_drag_source()
        * grab_focus_without_selecting()
        * im_context_filter_keypress(event)
        * layout_index_to_text_index(layout_index)
        * progress_pulse()
        * reset_im_context()

        The following methods are not explicitly wrapped, but the property are kept
        in dic_properties.  For example, dic_properties["primary-icon-tooltip-markup"]
        contains the value that get_icon_tooltip_markup(
        Gtk.EntryIconPosition.PRIMARY) would return.

        * get_icon_activatable(icon_pos)
        * get_icon_area(icon_pos)
        * get_icon_at_pos(x, y)
        * get_icon_gicon(icon_pos)
        * get_icon_name(icon_pos)
        * get_icon_pixbuf(icon_pos)
        * get_icon_sensitive(icon_pos)
        * get_icon_storage_type(icon_pos)
        * get_icon_tooltip_markup(icon_pos)
        * get_icon_tooltip_text(icon_pos)

        The following methods are not explicitly wrapped, but the properties are set
        using the set_property() method in the do_set_properties() method.  For
        example:

            self.set_property(
                "primary-icon-tooltip-markup",
                self.dic_properties["primary_icon_tooltip_markup"],
            )
        * set_icon_activatable(icon_pos, activatable)
        * set_icon_drag_source(icon_pos, target_list, actions)
        * set_icon_from_gicon(icon_pos, icon)
        * set_icon_from_icon_name(icon_pos, icon_name)
        * set_icon_from_pixbuf(icon_pos, pixbuf)
        * set_icon_sensitive(icon_pos, sensitive)
        * set_icon_tooltip_markup(icon_pos, tooltip)
        * set_icon_tooltip_text(icon_pos, tooltip)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/Entry.html for details
    on these methods.
    """

    # Define private class attributes.
    _DEFAULT_HEIGHT: int = 25
    _DEFAULT_WIDTH: int = 200
    _GTK3_ENTRY_ATTRIBUTES = GTK3WidgetAttributes(
        data_type=str,
        default_value="",
        edit_signal="changed",
        font_description=FontDescription(),
        format=None,
    )
    _GTK3_ENTRY_PROPERTIES = GTK3WidgetProperties(
        activates_default=False,
        attributes=None,
        buffer=None,
        caps_lock_warning=True,
        completion=None,
        cursor_hadjustment=None,
        editable=True,
        editing_canceled=False,
        enable_emoji_completion=False,
        has_frame=True,
        im_module=None,
        input_hints=Gtk.InputHints.NONE,  # pylint: disable=no-member
        input_purpose=Gtk.InputPurpose.FREE_FORM,
        invisible_char="•",
        invisible_char_set=False,
        max_length=0,
        max_width_chars=-1,
        overwrite_mode=False,
        placeholder_text=None,
        populate_all=False,
        primary_icon_activatable=True,
        primary_icon_gicon=None,
        primary_icon_name=None,
        primary_icon_pixbuf=None,
        primary_icon_sensitive=True,
        primary_icon_tooltip_markup=None,
        primary_icon_tooltip_text=None,
        progress_fraction=0.0,
        progress_pulse_step=0.1,
        scroll_offset=0,
        secondary_icon_activatable=True,
        secondary_icon_gicon=None,
        secondary_icon_name=None,
        secondary_icon_pixbuf=None,
        secondary_icon_sensitive=True,
        secondary_icon_tooltip_markup=None,
        secondary_icon_tooltip_text=None,
        show_emoji_icon=False,
        tabs=None,
        text="",
        truncate_multiline=False,
        visibility=True,
        width_chars=-1,
        xalign=0.0,
    )
    _GTK3_ENTRY_SIGNALS: list[str] = [
        "activate",
        "backspace",
        "changed",
        "copy-clipboard",
        "cut-clipboard",
        "delete-from-cursor",
        "delete-text",
        "editing-done",
        "icon-press",
        "icon-release",
        "insert-at-cursor",
        "insert-emoji",
        "insert-text",
        "move-cursor",
        "paste-clipboard",
        "populate-popup",
        "preedit-changed",
        "remove-widget",
        "toggle-direction",
        "toggle-overwrite",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3Entry mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_attributes.update(self._GTK3_ENTRY_ATTRIBUTES)
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_ENTRY_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_ENTRY_PROPERTIES)

    def do_set_attributes(self: _EntryHost, attributes: Mapping[str, object]) -> None:
        """Set the attributes of the Entry.

        Parameters
        ----------
        attributes : GTK3WidgetAttributes
            The typed dict with the attribute values to set for the GTK3Entry.
        """
        # Update the attribute dictionary.
        super().do_set_attributes(  # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long
            attributes
        )

        self.do_set_font_description(self.dic_attributes["font_description"])

    # ruff: disable[too-many-statements]
    # pylint: disable=too-many-statements
    def do_set_properties(
        self: _EntryHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the properties of the GTK3Entry.

        Parameters
        ----------
        properties : GTK3WidgetProperties
            The typed dict with the property values to set for the GTK3Entry.

        Raises
        ------
        WrongTypeError
            When the buffer property is None.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_activates_default(self.dic_properties["activates_default"])
        self.set_alignment(self.dic_properties["xalign"])
        if self.dic_properties["attributes"] is not None:
            self.set_attributes(self.dic_properties["attributes"])
        if isinstance(self.dic_properties["buffer"], Gtk.EntryBuffer):
            self.set_buffer(self.dic_properties["buffer"])
        elif self.dic_properties["buffer"] is None:
            raise WrongTypeError("GTK3Entry requires a Gtk.EntryBuffer, not None.")
        self.set_completion(self.dic_properties["completion"])
        self.set_cursor_hadjustment(self.dic_properties["cursor_hadjustment"])  # type: ignore[arg-type] # ty: ignore[invalid-argument-type] # pylint: disable=line-too-long
        self.set_editable(self.dic_properties["editable"])
        self.set_has_frame(self.dic_properties["has_frame"])
        self.set_input_hints(self.dic_properties["input_hints"])
        self.set_input_purpose(self.dic_properties["input_purpose"])
        self.set_invisible_char(str(self.dic_properties["invisible_char"]))
        self.set_max_length(self.dic_properties["max_length"])
        self.set_max_width_chars(self.dic_properties["max_width_chars"])
        self.set_overwrite_mode(self.dic_properties["overwrite_mode"])
        self.set_placeholder_text(self.dic_properties["placeholder_text"])
        self.set_progress_fraction(self.dic_properties["progress_fraction"])
        self.set_progress_pulse_step(self.dic_properties["progress_pulse_step"])
        if self.dic_properties["tabs"] is not None:
            self.set_tabs(self.dic_properties["tabs"])
        self.set_text(str(self.dic_properties["text"]))
        self.set_visibility(self.dic_properties["visibility"])
        self.set_width_chars(self.dic_properties["width_chars"])

        self.set_property("caps-lock-warning", self.dic_properties["caps_lock_warning"])
        self.set_property(
            "enable-emoji-completion",
            self.dic_properties["enable_emoji_completion"],
        )
        self.set_property("im-module", self.dic_properties["im_module"])
        self.set_property(
            "invisible-char-set",
            self.dic_properties["invisible_char_set"],
        )
        self.set_property("populate-all", self.dic_properties["populate_all"])
        self.set_property(
            "primary-icon-activatable",
            self.dic_properties["primary_icon_activatable"],
        )
        self.set_property(
            "primary-icon-gicon",
            self.dic_properties["primary_icon_gicon"],
        )
        self.set_property("primary-icon-name", self.dic_properties["primary_icon_name"])
        self.set_property(
            "primary-icon-pixbuf",
            self.dic_properties["primary_icon_pixbuf"],
        )
        self.set_property(
            "primary-icon-sensitive",
            self.dic_properties["primary_icon_sensitive"],
        )
        self.set_property(
            "primary-icon-tooltip-markup",
            self.dic_properties["primary_icon_tooltip_markup"],
        )
        self.set_property(
            "primary-icon-tooltip-text",
            self.dic_properties["primary_icon_tooltip_text"],
        )
        self.set_property(
            "secondary-icon-activatable",
            self.dic_properties["secondary_icon_activatable"],
        )
        self.set_property(
            "secondary-icon-gicon",
            self.dic_properties["secondary_icon_gicon"],
        )
        self.set_property(
            "secondary-icon-name",
            self.dic_properties["secondary_icon_name"],
        )
        self.set_property(
            "secondary-icon-pixbuf",
            self.dic_properties["secondary_icon_pixbuf"],
        )
        self.set_property(
            "secondary-icon-sensitive",
            self.dic_properties["secondary_icon_sensitive"],
        )
        self.set_property(
            "secondary-icon-tooltip-markup",
            self.dic_properties["secondary_icon_tooltip_markup"],
        )
        self.set_property(
            "secondary-icon-tooltip-text",
            self.dic_properties["secondary_icon_tooltip_text"],
        )
        self.set_property("show-emoji-icon", self.dic_properties["show_emoji_icon"])
        self.set_property(
            "truncate-multiline",
            self.dic_properties["truncate_multiline"],
        )

        if isinstance(self.dic_properties["buffer"], Gtk.EntryBuffer):
            self.dic_properties["buffer"].set_max_length(
                self.dic_properties["max_length"]
            )
            self.dic_properties["buffer"].set_text(
                str(self.dic_properties["text"]),
                len(str(self.dic_properties["text"])),
            )

    def do_get_value(self: _EntryHost) -> float | int | str | None:
        """Retrieve the text displayed in the GTK3Entry.

        This method will return the correct datatype (float, int, str) associated with
        the GTK3Entry.

        Returns
        -------
        float | int | str | None
            The value displayed in the GTK3Entry.
        """
        _value: str | None = self.get_text()

        return self.dic_attributes["data_type"](_value)

    def do_set_value(
        self: _EntryHost,
        value: bool | date | float | int | object | str | tuple | None = None,
    ) -> None:
        """Set the GTK3Entry active value.

        Parameters
        ----------
        value : bool | date | float | int | object | str | tuple | None
            The data to display in the GTK3Entry.
        """
        if isinstance(value, tuple) or value is None:
            super().do_set_value(value)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        if isinstance(value, datetime):
            value = datetime.strftime(value, "%Y-%m-%d")

        self.set_text(str(value))

    def do_set_font_description(
        self: _EntryFontDescriptionHost,
        font: FontDescription | None = None,
    ) -> None:
        """Set the Pango.FontDescription for the GTK3Entry.

        Parameters
        ----------
        font : FontDescription | None
            The font description to apply. If None, the default FontDescription is used.
        """
        _font = font or FontDescription()

        self.dic_attributes["font_description"] = _font
        _name = self.get_name() or "custom_entry_font"

        _css_provider = GTK3CssProvider()
        _css_string = f"""#{_name} {{{_font.to_css()}}}"""
        _css_provider.load_from_data(_css_string)

        _style_context = GTK3StyleContext()
        _style_context.add_provider(
            _css_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
        )
        _style_context.add_class(_name)

        self.set_name(_name)

    def do_delete_string(self: _EntryHost, position: int, n_chars: int) -> None:
        """Delete a sequence of characters from the GTK3Entry's buffer.

        Parameters
        ----------
        position : int
            The position at which tto delete text.
        n_chars : int
            The number of characters to delete.
        """
        self.get_buffer().delete_text(position, n_chars)

    def do_insert_string(
        self: _EntryHost, position: int, chars: str, n_chars: int
    ) -> None:
        """Insert a sequence of characters to the GTK3Entry's buffer.

        Parameters
        ----------
        position : int
            The position at which to insert the text.
        chars : str
            The text to insert into the buffer.
        n_chars : int
            The length of the text in characters or -1.
        """
        self.get_buffer().insert_text(position, str(chars), n_chars)

    @property
    def layout(self: _EntryHost) -> Pango.Layout:
        """The Pango.Layout for the GTK3Entry."""
        return self.get_layout()

    @property
    def layout_offsets(self: _EntryHost) -> tuple[int, int]:
        """The position of the Pango.Layout used to render text."""
        return self.get_layout_offsets()

    @property
    def text_area(self: _EntryHost) -> Gdk.Rectangle:
        """The location for the text area."""
        return self.get_text_area()

    @property
    def bytes(self: _EntryHost) -> int:
        """The length in bytes of the buffer."""
        return self.get_buffer().get_bytes()

    @property
    def length(self: _EntryHost) -> int:
        """The length in characters of the buffer."""
        return self.get_buffer().get_length()


class GTK3Entry(Gtk.Entry, GTK3EntryMixin):
    """Wrapper class for version 3.0 Gtk.Entry."""

    def __init__(
        self,
        buffer: Gtk.EntryBuffer | None = None,
        font: FontDescription | None = None,
    ) -> None:
        """Initialize an instance of the GTK3Entry widget.

        Parameters
        ----------
        buffer : Gtk.EntryBuffer | None
            The buffer to use with this instance of the GTK3Entry.
        font : FontDescription | None
            The font description for the font used by the GTK3Entry.
        """
        if buffer is None:
            Gtk.Entry.__init__(self)
        else:
            Gtk.Entry.__init__(self, buffer=buffer)
        GTK3EntryMixin.__init__(self)

        self.dic_attributes["font_description"] = font
        self.do_set_font_description(font)

        self.dic_properties["buffer"] = buffer
