"""The pytkwrap GTK3TextView module.

Convenience wrapper for working with Gtk.TextView.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

from __future__ import annotations

# Standard Library Imports
from collections.abc import Mapping, Sequence
from datetime import date
from typing import TYPE_CHECKING, Any

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gdk, Gtk
from pytkwrap.gtk3.container.container import GTK3ContainerMixin
from pytkwrap.gtk3.mixins import GTK3WidgetAttributes, GTK3WidgetProperties
from pytkwrap.utilities import none_to_default

if TYPE_CHECKING:
    # pytkwrap Local Imports
    from ._protocols import _TextViewHost


class GTK3TextViewMixin(GTK3ContainerMixin):
    """Mixin class for GTK3TextView.

    Attributes
    ----------
    _GTK3_TEXTVIEW_ATTRIBUTES : GTK3WidgetAttributes
        Attributes specific to the GTK3TextView.
    _GTK3_TEXTVIEW_PROPERTIES : GTK3WidgetProperties
        Properties specific to the GTK3TextView.
    _GTK3_TEXTVIEW_SIGNALS : list[str]
        List of signals specific to the GTK3TextView.

    Notes
    -----
    The following Gtk.TextView methods are not wrapped in a convenience layer, but may
    be called directly:

        * add_child_at_anchor(child, anchor)
        * add_child_in_window(child, which_window, xpos, ypos)
        * backward_display_line(iter)
        * backward_display_line_start(iter)
        * buffer_to_window_coords(win, buffer_x, buffer_y)
        * forward_display_line(iter)
        * forward_display_line_end(iter)
        * get_border_window_size(type)
        * get_cursor_locations(iter)
        * get_iter_at_location(x, y)
        * get_iter_at_position(x, y)
        * get_iter_location(iter)
        * get_line_at_y(y)
        * get_line_yrange(iter)
        * get_window(win)
        * get_window_type(window)
        * im_context_filter_keypress(event)
        * move_child(child, xpos, ypos)
        * move_mark_onscreen(mark)
        * move_visually(iter, count)
        * reset_cursor_blink()
        * reset_im_context()
        * scroll_mark_on_screen(mark)
        * scroll_to_iter(iter, within_margin, use_align, xalign, yalign)
        * scroll_to_mark(mark, within_margin, use_align, xalign, yalign)
        * set_border_window_size(type, size)
        * starts_display_line(iter)
        * window_to_buffer_coords(win, window_x, window_y)

    Refer to https://lazka.github.io/pgi-docs/#Gtk-3.0/classes/TextView.html for
    details on these methods.
    """

    _GTK3_TEXTVIEW_ATTRIBUTES = GTK3WidgetAttributes(
        default_value="",
    )
    _GTK3_TEXTVIEW_PROPERTIES = GTK3WidgetProperties(
        accepts_tab=True,
        bottom_margin=0,
        buffer=None,
        cursor_visible=True,
        editable=True,
        im_module=None,
        indent=0,
        input_hints=Gtk.InputHints.NONE,  # pylint: disable=no-member
        input_purpose=Gtk.InputPurpose.FREE_FORM,
        justification=Gtk.Justification.LEFT,
        left_margin=0,
        monospace=False,
        overwrite=False,
        pixels_above_lines=0,
        pixels_below_lines=0,
        pixels_inside_wrap=0,
        populate_all=False,
        right_margin=0,
        tabs=None,
        top_margin=0,
        wrap_mode=Gtk.WrapMode.NONE,
    )
    _GTK3_TEXTVIEW_SIGNALS = [
        "backspace",
        "copy-clipboard",
        "cut-clipboard",
        "delete-from-cursor",
        "extend-selection",
        "insert-at-cursor",
        "insert-emoji",
        "move-cursor",
        "move-viewport",
        "paste-clipboard",
        "populate-popup",
        "preedit-changed",
        "select-all",
        "set-anchor",
        "toggle-cursor-visible",
        "toggle-overwrite",
    ]

    def __init__(self, **kwargs) -> None:
        """Initialize an instance of the GTK3TextView mixin."""
        super().__init__(**kwargs)

        # Initialize public instance attributes.
        self.dic_attributes.update(self._GTK3_TEXTVIEW_ATTRIBUTES)
        self.dic_handler_id.update(
            {_signal: -1 for _signal in self._GTK3_TEXTVIEW_SIGNALS}
        )
        self.dic_properties.update(self._GTK3_TEXTVIEW_PROPERTIES)

    def do_get_attribute(
        self: _TextViewHost,
        attribute: str,
    ) -> bool | date | float | int | object | str | None:
        """Get the value of the requested attribute.

        Parameters
        ----------
        attribute : str
            The name of the attribute to retrieve.

        Returns
        -------
        bool | date | float | int | object | str | None
            The value of the requested attribute.
        """
        if attribute in self._GTK3_TEXTVIEW_ATTRIBUTES:
            return self.dic_attributes.get(attribute)
        return super().do_get_attribute(attribute)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

    def do_set_properties(
        self: _TextViewHost,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None:
        """Set the values of the GTK3TextView-specific properties.

        Parameters
        ----------
        properties : GTK3WidgetProperties | dict | list[list | tuple]
            The typed dict (preferred), non-typed dict, list of lists, or list of
            tuples with the property values to set for the GTK3TextView.
        """
        # Update the property dictionary.
        super().do_set_properties(properties)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        self.set_accepts_tab(self.dic_properties["accepts_tab"])
        self.set_bottom_margin(self.dic_properties["bottom_margin"])

        if isinstance(self.dic_properties["buffer"], Gtk.TextBuffer):
            self.set_buffer(self.dic_properties["buffer"])

        self.set_cursor_visible(self.dic_properties["cursor_visible"])
        self.set_editable(self.dic_properties["editable"])
        self.set_indent(self.dic_properties["indent"])
        self.set_input_hints(self.dic_properties["input_hints"])
        self.set_input_purpose(self.dic_properties["input_purpose"])
        self.set_justification(self.dic_properties["justification"])
        self.set_left_margin(self.dic_properties["left_margin"])
        self.set_monospace(self.dic_properties["monospace"])
        self.set_overwrite(self.dic_properties["overwrite"])
        self.set_pixels_above_lines(self.dic_properties["pixels_above_lines"])
        self.set_pixels_below_lines(self.dic_properties["pixels_below_lines"])
        self.set_pixels_inside_wrap(self.dic_properties["pixels_inside_wrap"])
        self.set_right_margin(self.dic_properties["right_margin"])

        if self.dic_properties["tabs"] is not None:
            self.set_tabs(self.dic_properties["tabs"])

        self.set_top_margin(self.dic_properties["top_margin"])

        if isinstance(self.dic_properties["wrap_mode"], Gtk.WrapMode):
            self.set_wrap_mode(self.dic_properties["wrap_mode"])

        self.set_property("populate-all", self.dic_properties["populate_all"])

    def do_get_value(self: _TextViewHost) -> str:
        """Return the value displayed in the GTK3TextView text buffer.

        Returns
        -------
        _value : str
        """
        _buffer = self.dic_properties["buffer"]
        if isinstance(_buffer, Gtk.TextBuffer):
            _start = _buffer.get_start_iter()
            _end = _buffer.get_end_iter()

            return _buffer.get_text(_start, _end, True)
        return str(self.dic_attributes["default_value"])

    def do_set_value(
        self: _TextViewHost,
        value: bool | date | float | int | object | str | tuple | None,
    ) -> None:
        """Set the GTK3TextView displayed information.

        Parameters
        ----------
        value : bool | date | float | int | object | str | tuple | None
            The information to display for the GTK3TextView.
        """
        if not isinstance(value, (float, int, str)) or isinstance(value, bool):
            super().do_set_value(value)  # type: ignore[safe-super] # ty: ignore[invalid-super-argument] # pylint: disable=line-too-long

        _buffer = self.dic_properties["buffer"]
        if isinstance(_buffer, Gtk.TextBuffer):
            _buffer.set_text(str(value))

    def do_update(
        self: _TextViewHost,
        package: dict[str, bool | date | float | int | str | None],
    ) -> None:
        """Update the GTK3TextView with new text from the data package.

        Parameters
        ----------
        package : dict
            The data package to use to update the GTK3TextView.
        """
        _index, _value = next(iter(package.items()))
        _value = none_to_default(_value, self.dic_attributes["default_value"])

        if _index != self.dic_attributes["index"]:
            return

        self.do_set_value(_value)

    def do_add_mark(
        self: _TextViewHost,
        name: str | None,
        titer: Gtk.TextIter,
        mark: Gtk.TextMark | None,
        left_gravity: bool,
    ) -> Gtk.TextMark | None:
        """Add a Gtk.TextMark to the GTK3TextView's Gtk.TextBuffer.

        Parameters
        ----------
        name : str | None
            The name of the mark to add.  If the named mark doesn't exist, a new one
            with that name will be created.  When name is None, the mark is anonymous.
        titer : Gtk.TextIter
            The location to place the mark.
        mark : Gtk.TextMark | None
            The mark to add to the GTK3TextView's Gtk.TextBuffer.
        left_gravity : bool
            Whether the mark has left gravity.

        Returns
        -------
        Gtk.TextMark | None
            The Gtk.TextMark that was created or passed to this method.
        """
        _buffer = self.dic_properties["buffer"]
        if isinstance(_buffer, Gtk.TextBuffer):
            if mark is None:
                return _buffer.create_mark(name, titer, left_gravity)

            _buffer.add_mark(mark, titer)
        return mark

    def do_delete_mark(
        self: _TextViewHost,
        mark: Gtk.TextMark | None,
        name: str | None,
    ) -> None:
        """Delete the mark.

        Parameters
        ----------
        mark : Gtk.TextMark | None
            The Gtk.TextMark to remove.
        name : str | None
            The name of the Gtk.TextMark to remove.
        """
        _buffer = self.dic_properties["buffer"]
        if isinstance(_buffer, Gtk.TextBuffer):
            if isinstance(mark, Gtk.TextMark):
                _buffer.delete_mark(mark)

            if name is not None:
                _buffer.delete_mark_by_name(name)

    def do_move_mark(
        self: _TextViewHost,
        mark: Gtk.TextMark | None,
        name: str | None,
        titer: Gtk.TextIter,
    ) -> None:
        """Move a Gtk.TextMark in the GTK3TextView's Gtk.TextBuffer.

        Parameters
        ----------
        mark : Gtk.TextMark | None
            The Gtk.TextMark to move.
        name : str | None
            The name of the mark.
        titer : Gtk.TextIter
            The new location for the mark.
        """
        _buffer = self.dic_properties["buffer"]
        if isinstance(_buffer, Gtk.TextBuffer):
            if isinstance(mark, Gtk.TextMark):
                _buffer.move_mark(mark, titer)

            if name is not None:
                _buffer.move_mark_by_name(name, titer)

    def do_add_tag(
        self: _TextViewHost,
        tag: Gtk.TextTag | None,
        name: str | None,
        start: Gtk.TextIter,
        end: Gtk.TextIter,
        **properties: dict[str, Any] | None,
    ) -> Gtk.TextTag | None:
        """Add a Gtk.TextTag to the GTK3TextView's Gtk.TextBuffer's Gtk.TextTagTable.

        Parameters
        ----------
        tag : Gtk.TextTag | None
            The Gtk.TextTag to add to the Gtk.TextTagTable.
        name : str | None
            The name of the Gtk.TextTag to add to the Gtk.TextTagTable.
        start : Gtk.TextIter
            The starting bound of the range to be tagged.
        end : Gtk.TextIter
            The ending bound of the range to be tagged.

        Returns
        -------
        Gtk.TextTag
            The Gtk.TextTag created by the method or the one passed in.
        """
        _buffer = self.dic_properties["buffer"]
        if isinstance(_buffer, Gtk.TextBuffer):
            if tag is None:
                tag = _buffer.create_tag(name, **properties)
            else:
                _buffer.get_tag_table().add(tag)

            if name is not None:
                _buffer.apply_tag_by_name(name, start, end)
            else:
                _buffer.apply_tag(tag, start, end)
        return tag

    def do_delete_tag(
        self: _TextViewHost,
        tag: Gtk.TextTag | None,
        name: str | None,
        start: Gtk.TextIter,
        end: Gtk.TextIter,
        delete_all: bool = False,
    ) -> None:
        """Remove a tag from the GTK3TextView's Gtk.TextBuffer.

        Parameters
        ----------
        tag : Gtk.TextTag | None
            The tag to remove.
        name : str | None
            The name of the tag to remove.
        start : Gtk.TextIter
            The starting bound of the range to be untagged.
        end : Gtk.TextIter
            The ending bound of the range to be untagged.
        delete_all : bool
            Whether to remove all tags in the range set by siter and eiter.
        """
        _buffer = self.dic_properties["buffer"]
        if isinstance(_buffer, Gtk.TextBuffer):
            if delete_all:
                _buffer.remove_all_tags(start, end)

            if tag is not None:
                _buffer.remove_tag(tag, start, end)

            if name is not None:
                _buffer.remove_tag_by_name(name, start, end)

    def do_insert_text(
        self: _TextViewHost,
        titer: Gtk.TextIter | None,
        text: str,
        length: int = -1,
        markup: bool = False,
    ) -> None:
        """Insert text into the GTK3TextView's Gtk.TextBuffer.

        Parameters
        ----------
        titer : Gtk.TextIter
            A position in the buffer.
        text : str
            The text to insert.
        length : int
            The length of the text in bytes or -1.  If length is -1, text must be
            nul-terminated and will be inserted in its entirety.
        markup : bool
            Whether the text contains Pango markup.
        """
        _buffer = self.dic_properties["buffer"]
        if isinstance(_buffer, Gtk.TextBuffer):
            if titer is None:
                _buffer.insert_at_cursor(text, length)
            elif markup:
                _buffer.insert_markup(titer, text, length)
            else:
                _buffer.insert(titer, text, length)

    def do_delete_text(
        self: _TextViewHost,
        start: Gtk.TextIter,
        end: Gtk.TextIter,
    ) -> None:
        """Delete the text between the start and end Gtk.TextIter.

        Parameters
        ----------
        start : Gtk.TextIter
            The position in the Gtk.TextBuffer to start deleting text.
        end : Gtk.TextIter
            The position in the Gtk.TextBuffer to end deleting text.
        """
        _buffer = self.dic_properties["buffer"]
        if isinstance(_buffer, Gtk.TextBuffer):
            _buffer.delete(start, end)

    @property
    def default_attributes(self: _TextViewHost) -> Gtk.TextAttributes:
        """A copy of the default text attributes."""
        return self.get_default_attributes()

    @property
    def visible_rect(self: _TextViewHost) -> Gdk.Rectangle:
        """The currently visible region of the buffer."""
        return self.get_visible_rect()


class GTK3TextView(Gtk.TextView, GTK3TextViewMixin):
    """Wrapper for version 3.0 Gtk.TextView."""

    def __init__(self, buffer: Gtk.TextBuffer | None = None) -> None:
        """Initialize an instance of the GTK3TextView.

        Parameters
        ----------
        buffer : Gtk.TextBuffer, optional
            The text buffer to use with this instance of the GTK3TextView.  The
            default is None.
        """
        if isinstance(buffer, Gtk.TextBuffer):
            Gtk.TextView.__init__(self, buffer=buffer)
        else:
            Gtk.TextView.__init__(self)
            buffer = self.get_buffer()
        GTK3TextViewMixin.__init__(self)

        self.dic_properties["buffer"] = buffer
