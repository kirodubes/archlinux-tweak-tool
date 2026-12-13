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
