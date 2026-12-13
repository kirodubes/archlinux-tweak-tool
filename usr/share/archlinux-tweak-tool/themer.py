# ============================================================
# Authors: Brad Heffernan - Erik Dubois - Cameron Percival
# ============================================================
# pylint:disable=C0301,R1705

import functions as fn
from att_i18n import _

TWM_TOOL = "kiro-twm-tweak-tool"


def twm_tool_installed():
    """Return True when Kiro TWM Tweak Tool is installed."""
    return fn.check_package_installed(TWM_TOOL)


def twm_tool_launch_clicked(self, _widget):
    """Launch Kiro TWM Tweak Tool as the real user; its Theme page switches the tiling-WM themes."""
    fn.log_subsection("Launch Kiro TWM Tweak Tool")
    if not twm_tool_installed():
        fn.log_warn(f"{TWM_TOOL} is not installed")
        fn.show_in_app_notification(self, _("{name} is not installed").format(name=TWM_TOOL))
        return
    fn.subprocess.Popen(
        "sudo -E -u " + fn.sudo_username + " env HOME=" + fn.home + " " + TWM_TOOL + " &",
        shell=True,
        stdout=fn.subprocess.PIPE,
        stderr=fn.subprocess.STDOUT,
    )
    fn.log_success("Kiro TWM Tweak Tool launched")
    fn.show_in_app_notification(self, _("{name} launched").format(name="Kiro TWM Tweak Tool"))


def open_premium(self, url):
    """Open the Ko-fi page of Kiro TWM Tweak Tool Premium in the real user's browser."""
    fn.log_subsection("Kiro TWM Tweak Tool Premium on Ko-fi")
    fn.open_url_as_user(url)
    fn.show_in_app_notification(self, _("Opening Ko-fi in your browser"))


def twm_tool_installable():
    """Return True when kiro-twm-tweak-tool can be installed: it comes from the Nemesis repo."""
    return fn.check_nemesis_repo_active()


def install_twm_tool(self, on_done=None):
    """Install Kiro TWM Tweak Tool in a terminal; on_done() on the GTK thread once the terminal is closed."""
    fn.log_subsection("Installing Kiro TWM Tweak Tool...")
    if not twm_tool_installable():
        fn.log_warn("kiro-twm-tweak-tool needs the Nemesis repo — not enabled")
        fn.show_in_app_notification(
            self, _("{name} needs the {repo} repo — enable it on the Pacman page").format(name=TWM_TOOL, repo="nemesis_repo")
        )
        return
    # a space-separated string: the helper puts it into a bash for-loop as is ([..] became "[kiro-twm-tweak-tool]")
    process = fn.launch_pacman_install_in_terminal(TWM_TOOL)
    fn.GLib.idle_add(fn.show_in_app_notification, self, _("{name} installation started").format(name="Kiro TWM Tweak Tool"))

    def wait_install():
        if process is not None:
            process.communicate()
        fn.invalidate_pkg_cache()
        if twm_tool_installed():
            fn.log_success("Kiro TWM Tweak Tool installed")
            fn.GLib.idle_add(fn.show_in_app_notification, self, _("{name} installed").format(name="Kiro TWM Tweak Tool"))
        else:
            fn.log_warn("Kiro TWM Tweak Tool install did not complete")
            fn.check_missing_repo_error(self, "", TWM_TOOL)
        if on_done:
            fn.GLib.idle_add(on_done)

    fn.threading.Thread(target=wait_install, daemon=True).start()


def ask_install_twm_tool(self, on_done=None):
    """Popup before anything is installed: Install opens the install terminal, Cancel does nothing."""
    Gtk = fn.Gtk
    dialog = Gtk.Window(title="Kiro TWM Tweak Tool", transient_for=self, modal=True, resizable=False)
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
    for side in ("top", "bottom", "start", "end"):
        getattr(box, f"set_margin_{side}")(16)
    label = Gtk.Label(xalign=0, wrap=True, max_width_chars=50)
    label.set_markup(_("<b>Kiro TWM Tweak Tool</b> is not installed yet. Install it now?"))
    box.append(label)
    buttons = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8, halign=Gtk.Align.END)
    btn_cancel = Gtk.Button(label=_("Cancel"))
    btn_install = Gtk.Button(label=_("Install"))
    btn_install.add_css_class("suggested-action")
    buttons.append(btn_cancel)
    buttons.append(btn_install)
    box.append(buttons)
    dialog.set_child(box)

    def install(_widget):
        dialog.close()
        install_twm_tool(self, on_done)

    btn_cancel.connect("clicked", lambda _w: dialog.close())
    btn_install.connect("clicked", install)
    fn.log_info("Kiro TWM Tweak Tool not installed: asking before installing")
    dialog.present()


def twm_tool_button(self, on_done, _widget=None):
    """The Launch / Install button: launch when installed, else install (its label already says Install)."""
    if twm_tool_installed():
        twm_tool_launch_clicked(self, _widget)
    else:
        install_twm_tool(self, on_done)


def twm_tool_clicked(self, on_done, _widget=None):
    """A gallery picture: launch Kiro TWM Tweak Tool when installed, else ask in a popup whether to install it."""
    if twm_tool_installed():
        twm_tool_launch_clicked(self, _widget)
    else:
        ask_install_twm_tool(self, on_done)
