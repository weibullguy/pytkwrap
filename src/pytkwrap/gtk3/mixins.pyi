# Standard Library Imports
# Standard Library Imports
# Standard Library Imports
# Standard Library Imports
from datetime import date
from types import EllipsisType, FunctionType
from typing import TypedDict

# Third Party Imports
from _typeshed import Incomplete

# pytkwrap Package Imports
from pytkwrap.common import PyTkWrapAttributes as PyTkWrapAttributes
from pytkwrap.common import PyTkWrapMixin as PyTkWrapMixin
from pytkwrap.gtk3._libs import Gdk as Gdk
from pytkwrap.gtk3._libs import GdkPixbuf as GdkPixbuf
from pytkwrap.gtk3._libs import Gio as Gio
from pytkwrap.gtk3._libs import GLib as GLib
from pytkwrap.gtk3._libs import GObject as GObject
from pytkwrap.gtk3._libs import Gtk as Gtk
from pytkwrap.gtk3._libs import Pango as Pango
from pytkwrap.gtk3._libs import cairo as cairo

_GdkScreen = object
_GdkWindow = object

class GTK3WidgetAttributes(PyTkWrapAttributes, total=False):
    column_types: list[EllipsisType] | list[GObject.GType] | None
    orientation: Gtk.Orientation | None

class GTK3WidgetProperties(TypedDict, total=False):
    accel_group: Gtk.AccelGroup
    accel_path: str | None
    accel_size_group: Gtk.SizeGroup | None
    accelerator: str | None
    accept_focus: bool
    accept_label: str | None
    accepts_tab: bool
    action: Gtk.FileChooserAction | None
    action_name: str | None
    action_target: GLib.Variant | None
    activate_on_single_click: bool
    activates_default: bool
    active: bool | int
    active_id: str | None
    activatable: bool
    adjustment: Gtk.Adjustment
    align_set: bool
    align_widget: Gtk.Container | None
    alignment: float | Pango.Alignment | None
    allow_async: bool
    alpha: int
    always_show_image: bool
    anchor_hints: Gdk.AnchorHints
    angle: float
    app_paintable: bool
    application: Gtk.Application | None
    artists: list
    attach_widget: Gtk.Widget | None
    attached_to: Gtk.Widget | None
    attributes: Pango.AttrList | None
    authors: list
    auto_render: bool
    background: str | None
    background_rgba: Gdk.RGBA | None
    background_set: bool
    baseline_position: Gtk.BaselinePosition
    baseline_row: int
    bold: bool
    border_width: int
    bottom_margin: int
    buffer: Gtk.EntryBuffer | Gtk.TextBuffer | None
    button_sensitivity: Gtk.SensitivityType | None
    buttons: Gtk.ButtonsType
    can_default: bool
    can_focus: bool
    can_target: bool
    cancel_label: str | None
    caps_lock_warning: bool
    cell_area: Gtk.CellArea | None
    cell_area_context: Gtk.CellAreaContext | None
    cell_background: str | None
    cell_background_rgba: Gdk.RGBA | None
    cell_background_set: bool
    cell_foreground_rgba: Gdk.RGBA | None
    center_widget: Gtk.Widget | None
    child: Gtk.Widget | None
    child_pack_direction: Gtk.PackDirection
    clickable: bool
    climb_rate: float
    collapsed: bool
    column_homogeneous: bool
    column_spacing: int
    column_span_column: int
    columns: int
    comments: str | None
    completion: Gtk.EntryCompletion | None
    composite_child: bool
    constrain_to: Gtk.PopoverConstraint
    copyright: str | None
    create_folders: bool
    current_alpha: int
    current_page: int
    current_rgba: Gdk.RGBA | None
    cursor_position: int
    cursor_visible: bool
    custom_tab_label: str | None
    custom_title: str | None
    day: int
    decorated: bool
    decoration_layout: str | None
    decoration_layout_set: bool
    default_height: int
    default_page_setup: Gtk.PageSetup | None
    default_response: int
    default_width: int
    deletable: bool
    destroy_with_parent: bool
    detail_height_rows: int
    detail_width_chars: int
    dialog: Gtk.Dialog | None
    digits: int
    direction: Gtk.ArrowType
    disabled_text: str | None
    do_overwrite_confirmation: bool
    documenters: list
    draw: bool
    draw_as_radio: bool
    draw_indicator: bool
    draw_sensitive: bool
    draw_value: bool
    editable: bool
    editable_set: bool
    editing_canceled: bool
    ellipsize: Pango.EllipsizeMode | None
    ellipsize_set: bool
    embed_page_setup: bool
    enable_emoji_completion: bool
    enable_grid_lines: Gtk.TreeViewGridLines | None
    enable_popup: bool
    enable_search: bool
    enable_tree_lines: bool
    entry_text_column: int
    events: int | None
    expand: bool
    expanded: bool
    expander_column: Gtk.TreeViewColumn | None
    export_filename: str | None
    extra_widget: Gtk.Widget | None
    family: str | None
    family_set: bool
    file: str | None
    filename: str | None
    fill_level: float
    filter: Gtk.FileFilter | Gtk.RecentFilter | None
    fit_model: bool
    fixed_height_mode: bool
    fixed_width: int
    focus_on_click: bool
    focus_on_map: bool
    focus_visible: bool
    font: str
    font_desc: Pango.FontDescription | None
    font_features: str
    font_map: Pango.FontMap | None
    foreground: str | None
    foreground_rgba: Gdk.RGBA | None
    foreground_set: bool
    fraction: float
    frame_clock: Gdk.FrameClock | None
    gfile: Gio.File | None
    gicon: Gio.Icon | None
    gravity: Gdk.Gravity
    group: Gtk.RadioButton | None
    group_name: str | None
    hadjustment: Gtk.Adjustment | None
    halign: Gtk.Align | None
    has_alpha: bool
    has_default: bool
    has_depth_buffer: bool
    has_entry: bool
    has_focus: bool
    has_frame: bool
    has_opacity_control: bool
    has_origin: bool
    has_palette: bool
    has_resize_grip: bool
    has_selection: bool
    has_stencil_buffer: bool
    has_subtitle: bool
    has_tooltip: bool
    has_toplevel_focus: bool
    header_relief: Gtk.ReliefStyle
    headers_clickable: bool
    headers_visible: bool
    heading: str | None
    height: int
    height_request: int
    hexpand: bool
    hexpand_set: bool
    hide_titlebar_when_maximized: bool
    hhomogeneous: bool
    homogeneous: bool
    horizontal_alignment: str
    hover_expand: bool
    hover_selection: bool
    hscroll_policy: Gtk.ScrollablePolicy | None
    hscrollbar_policy: Gtk.PolicyType | None
    icon: str | None
    icons: list[str] | None
    icon_name: str | None
    icon_set: bool
    icon_size: Gtk.IconSize | int
    icon_size_set: bool
    icon_widget: Gtk.Widget | None
    id_column: int
    image: Gtk.Widget | None
    image_position: Gtk.PositionType
    im_module: str | None
    inconsistent: bool
    indent: int
    inline_completion: bool
    inline_selection: bool
    inner_border: Gtk.Border | None
    input_hints: Gtk.InputHints | None
    input_purpose: Gtk.InputPurpose | None
    interpolate_size: bool
    inverted: bool
    invisible_char: int | str
    invisible_char_set: bool
    is_active: bool
    is_expanded: bool
    is_expander: bool
    is_focus: bool
    is_important: bool
    is_maximized: bool
    item_orientation: Gtk.Orientation | None
    item_padding: int
    item_width: int
    job_name: str
    justification: Gtk.Justification | None
    justify: Gtk.Justification | None
    kinetic_scrolling: bool
    label: str | None
    label_fill: bool
    label_widget: Gtk.Widget | None
    label_xalign: float
    label_yalign: float
    language: str
    language_set: bool
    layout_style: Gtk.ButtonBoxStyle
    left_gravity: bool
    left_margin: int
    level: Gtk.FontChooserLevel
    level_indentation: int
    license: str | None
    license_type: Gtk.License
    limit: int
    lines: int
    local_only: bool
    location: Gio.File | None
    logo: GdkPixbuf.Pixbuf | None
    logo_icon_name: str
    lower: float
    margin: int
    margin_bottom: int
    margin_end: int
    margin_start: int
    margin_top: int
    markup: str | None
    markup_column: int
    max_children_per_line: int
    max_content_height: int
    max_content_width: int
    max_height: int
    max_length: int
    max_value: float | int
    max_width: int
    max_width_chars: int
    menu: Gtk.Menu | None
    menu_model: Gio.MenuModel | None
    menu_type_hint: int
    message_area: Gtk.Widget
    message_type: Gtk.MessageType
    min_children_per_line: int
    min_content_height: int
    min_content_width: int
    min_width: int
    min_value: float | int
    minimum_key_length: int
    mnemonic_widget: Gtk.Widget | None
    mnemonics_visible: bool
    modal: bool
    mode: Gtk.CellRendererMode | Gtk.LevelBarMode
    model: Gtk.TreeModel | None
    monitor: int
    monospace: bool
    month: int
    n_pages: int
    name: str | None
    no_month_change: bool
    no_show_all: bool
    numeric: bool
    opacity: float
    open_flags: Gtk.PlacesOpenFlags
    overlay_scrolling: bool
    overwrite: bool
    overwrite_mode: bool
    pack_direction: Gtk.PackDirection
    page: int
    page_increment: float
    page_size: float
    parent: Gtk.Container | Gtk.StyleContext | None
    path: Gtk.WidgetPath | None
    pattern: str | None
    pixbuf: GdkPixbuf.Pixbuf | None
    pixbuf_animation: GdkPixbuf.PixbufAnimation | None
    pixbuf_column: int
    pixbuf_expander_closed: GdkPixbuf.Pixbuf | None
    pixbuf_expander_open: GdkPixbuf.Pixbuf | None
    pixel_size: int
    pixels_above_lines: int
    pixels_below_lines: int
    pixels_inside_wrap: int
    placeholder_text: str | None
    pointing_to: Gdk.Rectangle | None
    popover: Gtk.Popover | None
    populate_all: bool
    popup: Gtk.Menu | None
    popup_completion: bool
    popup_fixed_width: bool
    popup_set_width: bool
    popup_shown: bool
    popup_single_match: bool
    position: Gtk.PositionType | int
    position_set: bool
    preview_text: str
    preview_widget: Gtk.Widget | None
    preview_widget_active: bool
    primary_icon_activatable: bool
    primary_icon_gicon: Gio.Icon | None
    primary_icon_name: str | None
    primary_icon_pixbuf: GdkPixbuf.Pixbuf | None
    primary_icon_sensitive: bool
    primary_icon_storage_type: Gtk.ImageType | None
    primary_icon_tooltip_markup: str | None
    primary_icon_tooltip_text: str | None
    print_settings: Gtk.PrintSettings | None
    program_name: str | None
    progress_fraction: float
    progress_pulse_step: float
    propagate_natural_height: bool
    propagate_natural_width: bool
    pulse: int
    pulse_step: float
    radio: bool
    receives_default: bool
    recent_manager: Gtk.RecentManager | None
    rect_anchor_dx: int
    rect_anchor_dy: int
    relative_to: Gtk.Widget | None
    relief: Gtk.ReliefStyle
    reorderable: bool
    reserve_toggle_size: bool
    resizable: bool
    resize_toplevel: bool
    resource: str | None
    restrict_to_fill_level: bool
    reveal_child: bool
    revealed: bool
    rgba: Gdk.RGBA | None
    right_margin: int
    rise: int
    rise_set: bool
    role: str | None
    rotation: float
    round_digits: int
    row_homogeneous: bool
    row_spacing: int
    row_span_column: int
    rubber_banding: bool
    scale: float | int
    scale_factor: int
    scale_set: bool
    screen: _GdkScreen | None
    scroll_offset: int
    scrollable: bool
    search_column: int
    search_mode: bool
    search_mode_enabled: bool
    search_path: list[str] | None
    secondary_icon_activatable: bool
    secondary_icon_gicon: Gio.Icon | None
    secondary_icon_name: str | None
    secondary_icon_pixbuf: GdkPixbuf.Pixbuf | None
    secondary_icon_sensitive: bool
    secondary_icon_storage_type: Gtk.ImageType | None
    secondary_icon_tooltip_markup: str | None
    secondary_icon_tooltip_text: str | None
    secondary_text: str | None
    secondary_use_markup: bool
    section_name: str | None
    selectable: bool
    select_multiple: bool
    selection_bound: int
    selection_mode: Gtk.SelectionMode
    sensitive: bool
    shadow_type: Gtk.ShadowType
    shortcut_type: Gtk.ShortcutType | None
    show_arrow: bool
    show_border: bool
    show_close_button: bool
    show_day_names: bool
    show_default_item: bool
    show_desktop: bool
    show_details: bool
    show_dialog_item: bool
    show_editor: bool
    show_emoji_icon: bool
    show_enter_location: bool
    show_expanders: bool
    show_fill_level: bool
    show_heading: bool
    show_hidden: bool
    show_icons: bool
    show_menubar: bool
    show_not_found: bool
    show_numbers: bool
    show_other_locations: bool
    show_preview_entry: bool
    show_private: bool
    show_progress: bool
    show_recent: bool
    show_size: bool
    show_starred_location: bool
    show_style: bool
    show_tabs: bool
    show_text: bool
    show_tips: bool
    show_trash: bool
    show_week_numbers: bool
    sides: Gtk.JunctionSides | None
    single_line_mode: bool
    single_paragraph_mode: bool
    size: Gtk.IconSize | int | None
    size_points: float
    size_set: bool
    sizing: Gtk.TreeViewColumnSizing | None
    skip_pager_hint: bool
    skip_taskbar_hint: bool
    snap: bool | None
    snap_to_ticks: bool
    sort_column_id: int
    sort_indicator: bool
    sort_order: Gtk.SortType | None
    sort_type: Gtk.RecentSortType
    spacing: int
    stack: Gtk.Stack | None
    startup_id: str | None
    state: bool | Gtk.StateFlags | None
    step_increment: float
    stock_detail: str | None
    stock_size: int
    stretch: Pango.Stretch | None
    stretch_set: bool
    strikethrough: bool
    strikethrough_set: bool
    style: Gtk.Style | Pango.Style | None
    style_set: bool
    submenu: Gtk.Menu | None
    subtitle: str | None
    subtitle_set: bool
    support_selection: bool
    surface: cairo.Surface | None
    tabs: Pango.TabArray | None
    tab_pos: Gtk.PositionType
    tag_table: Gtk.TextTagTable | None
    take_focus: bool
    text: str | None
    text_column: int
    text_length: int
    text_xalign: float
    text_yalign: float
    theme: str | None
    title: str
    title_size_group: Gtk.SizeGroup | None
    tool_group: Gtk.RadioToolButton | None
    toolbar_style: Gtk.ToolbarStyle
    tooltip: str
    tooltip_column: int
    tooltip_markup: str
    tooltip_text: str
    top_margin: int
    track_print_status: bool
    track_visited_links: bool
    transient_for: Gtk.Window | None
    transition_duration: int
    transition_type: Gtk.RevealerTransitionType | Gtk.StackTransitionType
    translator_credits: str | None
    truncate_multiline: bool
    type: Gtk.WindowType
    type_hint: int
    underline: Pango.Underline | None
    underline_set: bool
    unit: Gtk.Unit
    update_policy: Gtk.SpinButtonUpdatePolicy
    upper: float
    urgency_hint: bool
    use_alpha: bool
    use_es: bool
    use_fallback: bool
    use_font: bool
    use_full_page: bool
    use_header_bar: bool | int
    use_markup: bool
    use_popover: bool
    use_preview_label: bool
    use_size: bool
    use_style: bool
    use_symbolic: bool
    use_underline: bool
    vadjustment: Gtk.Adjustment | None
    valign: Gtk.Align | None
    value: float | int
    value_pos: Gtk.PositionType
    variant: Pango.Variant | None
    variant_set: bool
    version: str | None
    vertical_alignment: str
    vexpand: bool
    vexpand_set: bool
    vhomogeneous: bool
    view: str | None
    view_name: str | None
    visible: bool
    visible_child: Gtk.Widget | None
    visible_child_name: str | None
    visible_horizontal: bool
    visible_submenu: str | None
    visible_vertical: bool
    visibility: bool
    vscroll_policy: Gtk.ScrollablePolicy | None
    vscrollbar_policy: Gtk.PolicyType | None
    website: str | None
    website_label: str | None
    weight: int
    weight_set: bool
    wide_handle: bool
    widget: object
    width: int
    width_chars: int
    width_request: int
    window: _GdkWindow | None
    window_placement: Gtk.CornerType | None
    window_position: Gtk.WindowPosition
    wrap: bool
    wrap_license: bool
    wrap_mode: Gtk.WrapMode | Pango.WrapMode | None
    wrap_width: int
    x_offset: int
    xalign: float
    xpad: int
    yalign: float
    year: int
    ypad: int

class GTK3GObjectMixin(GObject.Object, PyTkWrapMixin):
    _GTK3_GOBJECT_ATTRIBUTES: Incomplete
    _GTK3_GOBJECT_SIGNALS: list[str]
    dic_handler_id: dict[str, int]
    def __init__(self, **kwargs) -> None: ...
    def do_set_callbacks(
        self, signal: list[str] | str, callback: FunctionType, after: bool = False
    ) -> None: ...
    def do_update(
        self, package: dict[str, bool | date | float | int | str | None]
    ) -> None: ...
    def on_changed(self, /, __widget: object) -> None: ...
    def _block_edit_handlers(self): ...
    def _get_signal_owner(self) -> Gtk.Widget: ...

def set_widget_sensitivity(widgets: list, sensitive: bool = True) -> None: ...
