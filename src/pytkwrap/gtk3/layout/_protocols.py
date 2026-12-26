# pylint: disable=missing-function-docstring
"""The pytkwrap io protocols module.

.. moduleauthor:: Doyle "weibullguy" Rowland
"""

# Standard Library Imports
from collections.abc import Mapping, Sequence
from typing import Protocol

# pytkwrap Package Imports
from pytkwrap.gtk3._libs import Gdk, Gtk
from pytkwrap.gtk3.mixins import GTK3WidgetAttributes, GTK3WidgetProperties


class _FlowBoxHost(Protocol):

    dic_handler_id: dict[str, int]
    dic_properties: GTK3WidgetProperties

    # pytkwrap-specific methods.
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    def do_populate_flowbox(self, widgets: list[tuple[Gtk.Widget, int]]) -> None: ...
    def do_unpopulate_flowbox(self, index: list[int]) -> None: ...
    def do_get_child(
        self,
        index: int = 0,
        x: int = -1,
        y: int = -1,
    ) -> Gtk.FlowBoxChild: ...

    # pytkwrap-specific managed attributes.
    @property
    def selected_children(self) -> list[Gtk.FlowBoxChild]: ...

    # Gtk3 API methods.
    def get_child_at_index(self, index: int) -> Gtk.FlowBoxChild: ...
    def get_child_at_pos(self, x: int, y: int) -> Gtk.FlowBoxChild: ...
    def get_selected_children(self) -> list[Gtk.FlowBoxChild]: ...
    def insert(self, widget: Gtk.Widget, position: int) -> None: ...
    def remove(self, widget: Gtk.Widget) -> None: ...
    def set_activate_on_single_click(self, activate_on_single_click: bool) -> None: ...
    def set_column_spacing(self, column_spacing: int) -> None: ...
    def set_homogeneous(self, homogeneous: bool) -> None: ...
    def set_max_children_per_line(self, max_children_per_line: int) -> None: ...
    def set_min_children_per_line(self, min_children_per_line: int) -> None: ...
    def set_row_spacing(self, row_spacing: int) -> None: ...
    def set_selection_mode(self, selection_mode: Gtk.SelectionMode) -> None: ...


class _GLAreaHost(Protocol):

    dic_handler_id: dict[str, int]
    dic_properties: GTK3WidgetProperties

    # pytkwrap-specific methods.
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...

    # pytkwrap-specific managed attributes.
    @property
    def context(self) -> Gdk.GLContext | None: ...

    # Gtk3 API methods.
    def get_context(self) -> Gdk.GLContext | None: ...
    def set_auto_render(self, auto_render: bool) -> None: ...
    def set_has_alpha(self, has_alpha: bool) -> None: ...
    def set_has_depth_buffer(self, has_depth_buffer: bool) -> None: ...
    def set_has_stencil_buffer(self, has_stencil_buffer: bool) -> None: ...
    def set_use_es(self, use_es: bool) -> None: ...


class _GridHost(Protocol):

    dic_attributes: GTK3WidgetAttributes
    dic_properties: GTK3WidgetProperties

    # pytkwrap-specific methods.
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...
    def do_build_grid(
        self,
        columns: Sequence[int] | None = None,
        rows: Sequence[int] | None = None,
        siblings: Sequence[Gtk.Widget] | None = None,
        sides: Sequence[Sequence[Gtk.PositionType]] | None = None,
    ) -> None: ...
    def do_populate_grid(
        self,
        widgets: Sequence[Gtk.Widget],
        positions: Sequence[Sequence[int]],
        sizes: Sequence[Sequence[int]],
        siblings: Sequence[Gtk.Widget] | None = None,
        sides: Sequence[Gtk.PositionType] | None = None,
    ) -> None: ...
    def _build_grid_with_column_row_count(
        self,
        columns: Sequence[int] | None,
        rows: Sequence[int] | None,
    ) -> None: ...
    def _build_grid_with_siblings_and_sides(
        self,
        siblings: Sequence[Gtk.Widget],
        sides: Sequence[Sequence[Gtk.PositionType]],
    ) -> None: ...

    # Gtk3 API methods.
    def attach(
        self,
        widget: Gtk.Widget,
        left: int,
        top: int,
        width: int,
        height: int,
    ) -> None: ...
    def attach_next_to(
        self,
        child: Gtk.Widget,
        sibling: Gtk.Widget | None,
        side: Gtk.PositionType,
        width: int,
        height: int,
    ) -> None: ...
    def insert_column(self, position: int) -> None: ...
    def insert_next_to(self, sibling: Gtk.Widget, side: Gtk.PositionType) -> None: ...
    def insert_row(self, position: int) -> None: ...
    def set_baseline_row(self, baseline_row: int) -> None: ...
    def set_column_homogeneous(self, column_homogeneous: bool) -> None: ...
    def set_column_spacing(self, column_spacing: int) -> None: ...
    def set_row_homogeneous(self, row_homogeneous: bool) -> None: ...
    def set_row_spacing(self, row_spacing: int) -> None: ...


class _LayoutHost(Protocol):

    dic_properties: GTK3WidgetProperties

    # pytkwrap-specific methods.
    def do_set_properties(
        self,
        properties: (
            Mapping[str, object] | Sequence[list[str | object] | tuple[str, object]]
        ),
    ) -> None: ...

    # pytkwrap-specific managed attributes.
    @property
    def bin_window(self) -> Gdk.Window: ...

    # Gtk3 API methods.
    def get_bin_window(self) -> Gdk.Window | None: ...
    def set_hscroll_policy(self, hscroll_policy: Gtk.ScrollablePolicy) -> None: ...
    def set_property(self, property_name: str, value) -> None: ...
    def set_size(self, width: int, height: int) -> None: ...
    def set_vscroll_policy(self, vscroll_policy: Gtk.ScrollablePolicy) -> None: ...
