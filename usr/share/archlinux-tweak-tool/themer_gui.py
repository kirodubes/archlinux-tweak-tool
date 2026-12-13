# ============================================================
# Authors: Brad Heffernan - Erik Dubois - Cameron Percival
# ============================================================
# pylint:disable=C0103,W0612

import functools
import functions as fn
from att_i18n import _

# Kiro TWM Tweak Tool switches the themes of the Kiro X11 tiling WMs (with a picture of each theme, the i3 polybar
# switch and more leftwm themes), and every kiro-<wm> package depends on it. Since 2026-12-13 this page only points
# there instead of keeping a second copy of that code (Erik).


def refresh_themer_page(self, themer):
    """Enable the launch button when Kiro TWM Tweak Tool is installed."""
    installed = themer.twm_tool_installed()
    fn.log_info(f"Themer: Kiro TWM Tweak Tool installed: {installed}")
    self.launch_twm_tt.set_sensitive(installed)
    self.lbl_twm_tt_missing.set_visible(not installed)


def gui(self, Gtk, vboxstack_themer, themer):
    """Create the Themer page: a pointer to Kiro TWM Tweak Tool."""
    hbox_themer_title = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
    hbox_themer_sep = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
    lbl_themer_title = Gtk.Label(xalign=0)
    lbl_themer_title.set_text(_("Themer"))
    lbl_themer_title.set_name("title")
    hseparator = Gtk.Separator(orientation=Gtk.Orientation.HORIZONTAL)
    hseparator.set_hexpand(True)
    hbox_themer_sep.append(hseparator)
    hbox_themer_title.append(lbl_themer_title)

    lbl_info = Gtk.Label(xalign=0)
    lbl_info.set_wrap(True)
    lbl_info.set_margin_start(10)
    lbl_info.set_margin_end(10)
    lbl_info.set_margin_top(10)
    lbl_info.set_markup(
        _(
            "Themes for the Kiro tiling window managers (awesome, bspwm, chadwm, dusk, herbstluftwm, i3, leftwm "
            "and qtile) are set in <b>Kiro TWM Tweak Tool</b> (<b>Ctrl + Alt + H</b>), on its Theme page: "
            "colour theme with a picture of each theme, gaps and border width, polybar or i3bar on i3, "
            "and more themes to install on leftwm.\n"
            "The Theme page shows the window manager you are logged in to."
        )
    )

    self.lbl_twm_tt_missing = Gtk.Label(xalign=0)
    self.lbl_twm_tt_missing.set_wrap(True)
    self.lbl_twm_tt_missing.set_margin_start(10)
    self.lbl_twm_tt_missing.set_margin_end(10)
    self.lbl_twm_tt_missing.set_markup(
        _("Kiro TWM Tweak Tool comes with every Kiro tiling window manager: install one via the Desktop page first.")
    )

    hbox_btns = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
    hbox_btns.set_margin_start(10)
    self.launch_twm_tt = Gtk.Button(label=_("Launch {name}").format(name="Kiro TWM Tweak Tool"))
    self.launch_twm_tt.connect("clicked", functools.partial(themer.twm_tool_launch_clicked, self))
    hbox_btns.append(self.launch_twm_tt)

    vboxstack_themer.append(hbox_themer_title)
    vboxstack_themer.append(hbox_themer_sep)
    vboxstack_themer.append(lbl_info)
    vboxstack_themer.append(self.lbl_twm_tt_missing)
    vboxstack_themer.append(hbox_btns)

    vboxstack_themer.connect("map", lambda _w: refresh_themer_page(self, themer))
    refresh_themer_page(self, themer)
