# ============================================================
# Authors: Brad Heffernan - Erik Dubois - Cameron Percival
# ============================================================
# pylint:disable=C0103,W0612

import os
import threading

import functions as fn
from att_i18n import _

# Kiro TWM Tweak Tool switches the themes of the Kiro X11 tiling WMs, and every kiro-<wm> package depends on it. Since
# 2026-12-13 this page only points there (Erik): a gallery of the tool in each WM, and its Premium version on Ko-fi.

GALLERY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "twm_gallery")
TILE_W, TILE_H = 320, 180
# (picture, label) per Kiro X11 tiling WM, alphabetical like the tool's own Window managers page
WMS = [("awesome", "awesome"), ("bspwm", "bspwm"), ("chadwm", "chadwm"), ("dusk", "dusk"),
       ("herbstluftwm", "herbstluftwm"), ("i3", "i3"), ("leftwm", "leftwm"), ("qtile", "qtile")]
# The Ko-fi shop until the Premium app has its own product page (same link as the free tool's PREMIUM_URL).
PREMIUM_URL = "https://ko-fi.com/erikdubois/shop"


def refresh_themer_page(self, themer):
    """Launch button when Kiro TWM Tweak Tool is installed, Install button (and why) when it is not."""
    installed = themer.twm_tool_installed()
    installable = installed or themer.twm_tool_installable()
    fn.log_info(f"Themer: Kiro TWM Tweak Tool installed: {installed}, installable: {installable}")
    name = "Kiro TWM Tweak Tool"
    self.launch_twm_tt.set_label(_("Launch {name}").format(name=name) if installed
                                 else _("Install {name}").format(name=name))
    self.launch_twm_tt.set_sensitive(installable)
    self.twm_gallery.set_sensitive(installable)
    self.lbl_twm_tt_missing.set_visible(not installed)
    self.lbl_twm_tt_missing.set_markup(
        _("Kiro TWM Tweak Tool is not installed yet. Install it here; every Kiro tiling window manager also brings it.")
        if installable
        else _("<i>It installs from the Nemesis repo — enable it on the Pacman page first.</i>")
    )


def _load_tiles(pictures):
    # Off the GTK thread: scaling eleven JPGs at page build made the Themer page open slowly.
    from gi.repository import Gdk, GdkPixbuf, GLib  # noqa: PLC0415

    for path, picture in pictures:
        try:
            pixbuf = GdkPixbuf.Pixbuf.new_from_file_at_scale(path, TILE_W, TILE_H, True)
        except GLib.Error as error:
            fn.log_warn(f"Themer: no picture {path}: {error.message}")
            continue
        GLib.idle_add(picture.set_paintable, Gdk.Texture.new_for_pixbuf(pixbuf))


def _tile(Gtk, label, pictures, name):
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
    picture = Gtk.Picture(content_fit=Gtk.ContentFit.SCALE_DOWN)
    picture.set_size_request(TILE_W, TILE_H)
    box.append(picture)
    box.append(Gtk.Label(label=label))
    pictures.append((os.path.join(GALLERY, f"{name}.jpg"), picture))
    return box


def _zoom(self, Gtk, themer, name, title, premium, refresh):
    """A picture at full size (1280x720, fitted to the window) with what to do next: install, launch or Ko-fi."""
    fn.log_info(f"Themer: showing {name} full size")
    win = Gtk.Window(title=title, transient_for=self, modal=True)
    win.set_default_size(1320, 860)
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
    for side in ("top", "bottom", "start", "end"):
        getattr(box, f"set_margin_{side}")(12)
    picture = Gtk.Picture.new_for_filename(os.path.join(GALLERY, f"{name}.jpg"))
    picture.set_content_fit(Gtk.ContentFit.CONTAIN)
    picture.set_can_shrink(True)
    picture.set_vexpand(True)
    box.append(picture)
    row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
    caption = Gtk.Label(xalign=0, hexpand=True)
    caption.set_markup(f"<b>{fn.GLib.markup_escape_text(title)}</b>")
    row.append(caption)
    action = Gtk.Button()
    if premium:
        action.set_label(_("Get Premium on Ko-fi"))
        action.add_css_class("support-button")
        action.connect("clicked", lambda _w: (win.close(), themer.open_premium(self, PREMIUM_URL)))
    else:
        installed = themer.twm_tool_installed()
        tool = "Kiro TWM Tweak Tool"
        action.set_label(_("Launch {name}").format(name=tool) if installed else _("Install {name}").format(name=tool))
        action.set_sensitive(installed or themer.twm_tool_installable())
        action.add_css_class("suggested-action")
        action.connect("clicked", lambda _w: (win.close(), themer.twm_tool_button(self, refresh)))
    close = Gtk.Button(label=_("Close"))
    close.connect("clicked", lambda _w: win.close())
    row.append(action)
    row.append(close)
    box.append(row)
    keys = Gtk.EventControllerKey()
    keys.connect("key-pressed", lambda _c, keyval, _code, _state: keyval == fn.Gdk.KEY_Escape and (win.close() or True))
    win.add_controller(keys)
    win.set_child(box)
    win.present()


def _flow(Gtk):
    flow = Gtk.FlowBox(selection_mode=Gtk.SelectionMode.NONE, homogeneous=True, max_children_per_line=4)
    flow.set_column_spacing(12)
    flow.set_row_spacing(12)
    flow.set_margin_start(10)
    flow.set_margin_end(10)
    flow.set_valign(Gtk.Align.START)
    return flow


def gui(self, Gtk, vboxstack_themer, themer):
    """Create the Themer page: a gallery that points to Kiro TWM Tweak Tool and its Premium version on Ko-fi."""
    hbox_themer_title = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
    hbox_themer_sep = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
    lbl_themer_title = Gtk.Label(xalign=0)
    lbl_themer_title.set_text(_("Themer"))
    lbl_themer_title.set_name("title")
    hseparator = Gtk.Separator(orientation=Gtk.Orientation.HORIZONTAL)
    hseparator.set_hexpand(True)
    hbox_themer_sep.append(hseparator)
    hbox_themer_title.append(lbl_themer_title)

    vbox_page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
    pictures = []

    def refresh():
        refresh_themer_page(self, themer)

    # ── Kiro TWM Tweak Tool ──────────────────────────────────────────
    hbox_intro = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
    hbox_intro.set_margin_start(10)
    hbox_intro.set_margin_end(10)
    hbox_intro.set_margin_top(10)
    lbl_info = Gtk.Label(xalign=0, hexpand=True)
    lbl_info.set_wrap(True)
    lbl_info.set_markup(
        _(
            "Themes for the Kiro tiling window managers are set in <b>Kiro TWM Tweak Tool</b> "
            "(<b>Ctrl + Alt + H</b>): colour theme with a picture of each theme, gaps, border width, "
            "screen resolution and wallpaper. It opens on the window manager you are logged in to."
        )
    )
    self.launch_twm_tt = Gtk.Button(label=_("Launch {name}").format(name="Kiro TWM Tweak Tool"))
    self.launch_twm_tt.set_valign(Gtk.Align.CENTER)
    self.launch_twm_tt.connect("clicked", lambda _w: themer.twm_tool_button(self, refresh))
    hbox_intro.append(lbl_info)
    hbox_intro.append(self.launch_twm_tt)
    vbox_page.append(hbox_intro)

    self.lbl_twm_tt_missing = Gtk.Label(xalign=0)
    self.lbl_twm_tt_missing.set_wrap(True)
    self.lbl_twm_tt_missing.set_margin_start(10)
    vbox_page.append(self.lbl_twm_tt_missing)

    self.twm_gallery = _flow(Gtk)
    for name, label in WMS:
        button = Gtk.Button(child=_tile(Gtk, label, pictures, name))
        button.add_css_class("flat")
        button.set_tooltip_text(_("Click to see it full size"))
        button.connect("clicked", lambda _w, n=name, t=label: _zoom(self, Gtk, themer, n, t, False, refresh))
        self.twm_gallery.append(button)
    vbox_page.append(self.twm_gallery)

    # ── Premium on Ko-fi ─────────────────────────────────────────────
    lbl_premium = Gtk.Label(xalign=0)
    lbl_premium.set_markup("<b>Kiro TWM Tweak Tool Premium</b>")
    lbl_premium.set_margin_start(10)
    lbl_premium.set_margin_top(12)
    vbox_page.append(lbl_premium)
    lbl_pitch = Gtk.Label(xalign=0)
    lbl_pitch.set_wrap(True)
    lbl_pitch.set_margin_start(10)
    lbl_pitch.set_margin_end(10)
    lbl_pitch.set_text(
        _(
            "Everything of the free tool, plus: border colours for every window manager, polybar in the place of "
            "i3bar, and more leftwm themes with the packages they need. Kiro TWM Tweak Tool Premium keeps growing; "
            "it is how you support Kiro."
        )
    )
    vbox_page.append(lbl_pitch)
    flow_premium = _flow(Gtk)
    for name, label in (("premium-borders", _("Border colours")), ("premium-polybar", _("Polybar on i3")),
                        ("premium-leftwm", _("More leftwm themes"))):
        button = Gtk.Button(child=_tile(Gtk, label, pictures, name))
        button.add_css_class("flat")
        button.set_tooltip_text(_("Click to see it full size"))
        button.connect("clicked", lambda _w, n=name, t=label: _zoom(self, Gtk, themer, n, t, True, refresh))
        flow_premium.append(button)
    vbox_page.append(flow_premium)
    btn_kofi = Gtk.Button(label=_("Get Premium on Ko-fi"))
    btn_kofi.add_css_class("support-button")
    btn_kofi.set_halign(Gtk.Align.START)
    btn_kofi.set_margin_start(10)
    btn_kofi.set_margin_bottom(10)
    btn_kofi.connect("clicked", lambda _widget: themer.open_premium(self, PREMIUM_URL))
    vbox_page.append(btn_kofi)

    scrolled = Gtk.ScrolledWindow(vexpand=True, hexpand=True)
    scrolled.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
    scrolled.set_child(vbox_page)
    vboxstack_themer.append(hbox_themer_title)
    vboxstack_themer.append(hbox_themer_sep)
    vboxstack_themer.append(scrolled)

    threading.Thread(target=_load_tiles, args=(pictures,), daemon=True).start()
    vboxstack_themer.connect("map", lambda _w: refresh_themer_page(self, themer))
    refresh_themer_page(self, themer)
