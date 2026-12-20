# ============================================================
# Authors: Brad Heffernan - Erik Dubois - Cameron Percival
# ============================================================
# pylint:disable=C0301,R1705

import functions as fn
from att_i18n import _

TWM_TOOL = "kiro-twm-tweak-tool"
TWM_TOOL_NAME = "Kiro TWM Tweak Tool"
GAMING_TOOL = "gaming-tweak-tool"
GAMING_TOOL_NAME = "Gaming Tweak Tool"


# ── Shared Install / Launch helpers for the tweak tools ATT points to (Nemesis repo) ──


def tool_installed(package):
    """Return True when the tweak tool package is installed."""
    return fn.check_package_installed(package)


def tool_installable():
    """Return True when a tweak tool can be installed: they all come from the Nemesis repo."""
    return fn.check_nemesis_repo_active()


def launch_tool(self, package, name):
    """Launch a tweak tool as the real user, never as root."""
    fn.log_subsection(f"Launch {name}")
    if not tool_installed(package):
        fn.log_warn(f"{package} is not installed")
        fn.show_in_app_notification(self, _("{name} is not installed").format(name=package))
        return
    fn.subprocess.Popen(
        "sudo -E -u " + fn.sudo_username + " env HOME=" + fn.home + " " + package + " &",
        shell=True,
        stdout=fn.subprocess.PIPE,
        stderr=fn.subprocess.STDOUT,
    )
    fn.log_success(f"{name} launched")
    fn.show_in_app_notification(self, _("{name} launched").format(name=name))


def install_tool(self, package, name, on_done=None):
    """Install a tweak tool in a terminal; on_done() on the GTK thread once the terminal is closed."""
    fn.log_subsection(f"Installing {name}...")
    if not tool_installable():
        fn.log_warn(f"{package} needs the Nemesis repo — not enabled")
        fn.show_in_app_notification(
            self, _("{name} needs the {repo} repo — enable it on the Pacman page").format(name=package, repo="nemesis_repo")
        )
        return
    # a space-separated string: the helper puts it into a bash for-loop as is ([..] became "[kiro-twm-tweak-tool]")
    process = fn.launch_pacman_install_in_terminal(package)
    fn.GLib.idle_add(fn.show_in_app_notification, self, _("{name} installation started").format(name=name))

    def wait_install():
        if process is not None:
            process.communicate()
        fn.invalidate_pkg_cache()
        if tool_installed(package):
            fn.log_success(f"{name} installed")
            fn.GLib.idle_add(fn.show_in_app_notification, self, _("{name} installed").format(name=name))
        else:
            fn.log_warn(f"{name} install did not complete")
            fn.check_missing_repo_error(self, "", package)
        if on_done:
            fn.GLib.idle_add(on_done)

    fn.threading.Thread(target=wait_install, daemon=True).start()


def tool_button(self, package, name, on_done, _widget=None):
    """The Launch / Install button: launch when installed, else install (its label already says Install)."""
    if tool_installed(package):
        launch_tool(self, package, name)
    else:
        install_tool(self, package, name, on_done)


def make_tool_button(self, package, name, note=None):
    """Return an Install / Launch button for a tweak tool; it re-checks its state each time it is shown."""
    # note: optional "enable the Nemesis repo" label, visible only while the tool cannot be installed
    btn = fn.Gtk.Button()
    # A row whose text wraps would otherwise stretch the button taller than the other buttons
    btn.set_valign(fn.Gtk.Align.CENTER)

    def refresh(*_args):
        installed = tool_installed(package)
        installable = installed or tool_installable()
        btn.set_label(_("Launch") if installed else _("Install"))
        btn.set_sensitive(installable)
        btn.set_tooltip_text(
            None
            if installable
            else _("{name} needs the {repo} repo — enable it on the Pacman page").format(name=package, repo="nemesis_repo")
        )
        if note is not None:
            note.set_visible(not installable)

    btn.connect("clicked", lambda _w: tool_button(self, package, name, refresh))
    btn.connect("map", refresh)
    refresh()
    return btn


# ── Kiro TWM Tweak Tool (thin wrappers kept for the existing callers) ──


def twm_tool_installed():
    """Return True when Kiro TWM Tweak Tool is installed."""
    return tool_installed(TWM_TOOL)


def twm_tool_launch_clicked(self, _widget):
    """Launch Kiro TWM Tweak Tool as the real user; its Theme page switches the tiling-WM themes."""
    launch_tool(self, TWM_TOOL, TWM_TOOL_NAME)


def open_premium(self, url):
    """Open the Ko-fi page of Kiro TWM Tweak Tool Premium in the real user's browser."""
    fn.log_subsection("Kiro TWM Tweak Tool Premium on Ko-fi")
    fn.open_url_as_user(url)
    fn.show_in_app_notification(self, _("Opening Ko-fi in your browser"))


def twm_tool_installable():
    """Return True when kiro-twm-tweak-tool can be installed: it comes from the Nemesis repo."""
    return tool_installable()


def install_twm_tool(self, on_done=None):
    """Install Kiro TWM Tweak Tool in a terminal; on_done() on the GTK thread once the terminal is closed."""
    install_tool(self, TWM_TOOL, TWM_TOOL_NAME, on_done)


def twm_tool_button(self, on_done, _widget=None):
    """The Launch / Install button: launch when installed, else install (its label already says Install)."""
    tool_button(self, TWM_TOOL, TWM_TOOL_NAME, on_done, _widget)
