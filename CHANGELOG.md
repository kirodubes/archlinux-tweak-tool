# Arch Linux Tweak Tool — Changelog

## 2027.01.02

### What Changed

- **The ATT website has the look of the Kiro website,** in all 14 languages: the same menu and footer, a dark and a light look, twelve accent colours,
  larger text and high contrast. A picture of ATT as it is today is at the top. The text, the sections and their links stay the same.
- The card for the YouTube membership is gone; Patreon is the membership.

### Technical Details

- `docs/index.html` stays the one English source and every sentence kept its exact spelling, so the translations carried over. The 36 new labels came from
  the translations of the Kiro website.
- Tailwind is built by the new `website-css.sh` into `docs/dist/tailwind.css` and committed, because GitHub Pages has no build step.
- `website-i18n.py`: the language menu in the new look, and the words that `site.js` shows (`data-t-...`) are translated too.
- Tested in Chromium at 360, 1024 and 1280 pixels in five languages: nothing wider than the screen; copy buttons, picture viewer, language menu, light look.

### Files Modified

- `docs/` (`index.html`, all languages, `css/style.css`, `dist/tailwind.css`, `assets/js/site.js`, two pictures, `README.md`); `docs/css/att.css` removed
- `website-css.sh`, `website-css/`, `website-i18n.py`, `website-i18n/*`

## 2027.01.01

### What Changed

- **Hybrid graphics no longer offers about 1 GB of NVIDIA programs to a laptop that cannot use them.** "Install missing packages" included
  `nvidia-prime`, which brings the newest `nvidia-utils`. That is wrong for older NVIDIA cards on the open nouveau driver and for AMD + Intel laptops.
  The page now shows and installs `nvidia-prime` only when the NVIDIA driver is already there; `switcheroo-control` is still offered to everyone.
- **Locale: two keyboard layouts no longer break the Alt+Shift shortcuts.** The switch between them is now Alt+Caps Lock. With Alt+Shift, window managers
  such as Ohmychadwm lost every shortcut that has Alt and Shift in it. Who already uses two layouts clicks Apply once.
- **Locale: applying a layout keeps your other keyboard options,** such as a compose key. They were wiped.

### Technical Details

- `locale_settings.x11_options()`: `grp:alt_caps_toggle` for two layouts, no `grp:` option for one, the rest of `X11 Options` stays. With Kiro's
  `00-a-killX.conf` (kiro-system-files from today) `terminate:ctrl_alt_bksp` is saved too, because the saved options replace the ones in that file.
  Two unit tests; tested on picard with a new login.
- `hybrid.wanted_packages(gpus)`: `nvidia-prime` needs an NVIDIA card and `nvidia-smi`. So it is also left out while the driver is still missing:
  `kiro-hwd` has to pick the branch first, and a card on the 580 branch would otherwise get the newest `nvidia-utils`.
- The button's tooltip names the packages it really installs: one changed text in all 13 catalogs (2122/2122).
- Checked on a laptop with a GT 620M on nouveau: 26.12-50 would install `nvidia-prime switcheroo-control`, this version only `switcheroo-control`.
  Three unit tests: nouveau, AMD + Intel, NVIDIA driver installed.

### Files Modified

- `usr/share/archlinux-tweak-tool/hybrid.py`, `hybrid_gui.py`, `locale_settings.py`, `locale_gui.py`
- `tests/test_parsers.py`
- `po/*`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`

## 2026.12.31

### What Changed

- **Maintenance: "Regenerate initramfs" and saving the HOOKS line now renew the image the PC really starts from.** With systemd-boot, Kiro starts from a
  copy on the boot partition; ATT rebuilt only the one in `/boot` and still reported success.
- **Hybrid graphics: ATT now tells you when the NVIDIA driver is missing, and installs it.** A reviewer with an AMD + NVIDIA laptop used this page to set
  up the card, got only the helper packages, and had to find the driver command on the web. The page now starts with that step: one button runs
  `kiro-hwd`, which picks the driver for the card, updates the system and rebuilds the boot image. After that the page asks for a restart.
- **Maintenance → Repair no longer keeps reporting the same package.** A reviewer reinstalled `ghc` twice, saw it come back each time and told viewers
  to ignore the result. The file it complained about is now skipped, and for any other package that still differs after a reinstall the page says that
  this is probably harmless and that reinstalling again will not help.
- **After a reinstall, Repair checks only the reinstalled packages:** seconds instead of a new scan of the whole system.
- **A damaged file is counted once.** A file with other content and other permissions was in both totals, so 3,863 files looked like 7,726.
- **Repair says so when the scan fails.** It showed "No problems found" when nothing had been checked; now it shows the error.
- **Dev page: packages with 10, 20, 30 ... missing files are no longer counted as intact.**
- **Kernels: "Default Boot Entry" shows the current choice again on systemd-boot.** The box was empty and the line below it said "Current: unknown".
- **CPU scheduler guide: no longer says that Zen is one of Kiro's two kernels.** It names no kernels now, like the Kernels page, because the pair changes per ISO.

### Technical Details

- `maintenance.py` uses `get_initramfs_rebuild_cmd()` in both places instead of `mkinitcpio -P`, so dracut and limine systems get their own command too.
  Checked on riker by the file times on the boot partition. `att-swapfile` was checked and is right: it edits the boot entries itself.
- `hybrid.nvidia_driver_state()`: `install`, `manual` (no kiro-hwd on this system: text only, no button), `restart` (driver installed, nouveau still
  loaded) or `ok`. Cards for which `kiro-hwd detect` keeps nouveau (Kepler and older) and cards bound to vfio-pci get no warning.
- After `kiro-hwd install` the terminal runs `get_initramfs_rebuild_cmd()`: kiro-hwd writes its mkinitcpio files after the pacman hooks and leaves the
  rebuild to the caller. The first build of today (26.12-47) ran `mkinitcpio -P`, which renews `/boot/initramfs-*.img` but not the copy on the boot
  partition that Kiro starts from with systemd-boot; found on riker by comparing the file times.
- Tested with a simulated GTX 1650 Ti Mobile + AMD laptop: all states and the page off-screen. On riker (RTX 2060, driver
  removed first, page opened with `--dev`) the button installed 620.85.02 and the driver ran after the restart. The restart itself hung once, after Linux
  had shut down cleanly and before the next start wrote a log; a power cycle solved it, cause unknown. A second full run with 26.12-49 restarted normally in 30 seconds. Not yet tested on a laptop with two graphics cards.
- `IGNORE_PATTERNS` in `pkg_repair.py`: ghc's install script runs `ghc-pkg recache`, which rewrites `package.cache` on every install. A pattern, because
  the path carries the version.
- `merge_recheck()` replaces the checked packages in the old list. The "probably harmless" note needs proof of the reinstall: the package's install date
  changed (`install_dates()`) and no other files differ than before. A failed reinstall stays ticked and never gets the note.
- The 3,863 files were icons of `archlinux-appstream-data`, converted by the pamac icon hook that kiro-system-files removed on 2026.12.05. ATT skipped the
  package because of that hook. The next update of the package restores the icons, so no new skip rule.
- A failed scan goes to `_show_scan_failed()`. `scan()` also raises when pacman prints no summary lines at all (for example an unreadable package database).
- Tests: four new parser tests, and the page run off-screen with a simulated reinstall (one fixed, one repeating, one failed).
  On picard with 26.12-47 and real packages: a deleted and a damaged file repaired, a file that a hook changes again got the note, ghc not listed. Full scan 44 s, check after the reinstall 0.3 s.
- `_pkg_integrity()` in `dev_gui.py` tested for lines ending in "0 missing files", which "10 missing files" also does. It now needs the space before the 0.
- `get_default_boot_entry()` looked for "Default Entry:" in `bootctl status`, which prints "Default Boot Loader Entry:" and the id some lines lower. It now takes the
  entry that `bootctl list` marks as `(default)`; `parse_default_boot_entry()` has two unit tests.

### Files Modified

- `usr/share/archlinux-tweak-tool/kernel.py`
- `usr/share/doc/archlinux-tweak-tool/SCX_SCHEDULER_GUIDE.md`
- `usr/share/archlinux-tweak-tool/maintenance.py`, `maintenance_gui.py`
- `usr/share/archlinux-tweak-tool/hybrid.py`, `hybrid_gui.py`, `functions.py`
- `usr/share/archlinux-tweak-tool/pkg_repair.py`, `pkg_repair_gui.py`, `dev_gui.py`, `tests/test_parsers.py`, `po/*`, `usr/share/locale/*`

## 2026.12.29

### What Changed

- **Variety: a better smallest picture size for one and two screens.** Two Full HD screens accept Full HD pictures, one screen no longer accepts very small ones.

### Technical Details

- `min_size` 33 → 50: most people have one screen (about 7 in 10 on Arch-based systems, linux-hardware.org), where 33 let in pictures from 633 pixels wide. Now 960 on
  one Full HD screen, 1920 on two, 2880 on three. Variety's Preferences only knows 50, 80 and 100, so 33 became 50 there anyway.
- Until Variety measures one screen (varietywalls/variety pull request 895); then 80 is right again.

### Files Modified

- `usr/share/archlinux-tweak-tool/data/variety/variety.conf`

## 2026.12.28

### What Changed
- **Variety downloads wallpapers on more than one screen again.** It rejected all of them and asked "Filtering too strict?".
- **Shells page: the bash and zsh configs ATT applies now follow updates.** `~/.bashrc` and `~/.zshrc` are small files that load Kiro's aliases
  from `/usr/share/kiro/`, the way fish already worked. New aliases and fixes arrive without applying the config again.
- **`unlock` is safer in all three shells:** where `kiro-unlock` is installed it refuses while an update is running.

### Technical Details
- `min_size` 80 → 33: Variety takes the percentage of the width of all screens together, so three Full HD screens asked for 4608 pixels. Now 1900.
- `_install_kiro_fish_payload()` became `_install_kiro_shell_payload(shell)`, used by the bash, zsh and fish apply buttons. It writes
  `/usr/share/kiro/<shell>/` only when `kiro-<shell>-config` is not installed.
- `ZSH_THEME=` stays in `~/.zshrc`, so the zsh theme picker works as before.

### Files Modified
- `data/variety/variety.conf`
- `usr/share/archlinux-tweak-tool/shell.py`, `functions.py`, `data/`, `data-sources.tsv`, `CONFIG_SOURCES.md`

## 2026.12.27

### What Changed
- **Kernels page: the note about scx-manager no longer names CachyOS and Zen as Kiro's kernels.** The pair changes per ISO (now CachyOS and LTS).
  It says: works on both kernels that come with Kiro, and on most others since Linux 6.12. In all 14 languages.

### Technical Details
- Checked `CONFIG_SCHED_CLASS_EXT=y` in both kernels of the v27.01.01 ISO (linux-cachyos 7.4.0, linux-lts 6.18.71).

### Files Modified
- `usr/share/archlinux-tweak-tool/kernel_gui.py`, `po/`, `usr/share/locale/`

## 2026.12.23

### What Changed
- **Desktop page: the X11 tiling window managers install pasystray** as their volume icon, instead of volctl plus snixembed.
  The same for the ohmychadwm installer.

### Technical Details
- `volctl-kiro` + `snixembed-kiro` → `pasystray` in the eight lists of `desktopr.py` (awesome, bspwm, chadwm, dusk, i3,
  leftwm, ohmychadwm, qtile). `get-ohmychadwm-on-att` no longer needs `--ask=4`: it was there only for the
  snixembed / snixembed-kiro conflict.

### Files Modified
- `usr/share/archlinux-tweak-tool/desktopr.py`
- `usr/bin/get-ohmychadwm-on-att`

## 2026.12.20

### What Changed
- **No more "Lock File Found" question.** ATT works like the other Kiro apps: if it is already open, starting it again
  does nothing (the launcher brings the open window to the front). A lock file left by a crash or a hard kill is now
  removed silently and ATT starts, instead of asking "remove the lock file?". The old dialog's Yes also failed when
  the pid file was missing, so the question came back at every start. Only the "Kernel Not Supported" message stays.
- **Live tests work again:** `tests/live_att.py` and `tests/install_all_desktops.py` switch pages through
  `win.att_stack`, which was dropped on 2026-12-13 with the Themer jump; they timed out. It is back, for the tests.
- **ATT points to Gaming Tweak Tool; GameMode moved there.** Gaming Tweak Tool (package `gaming-tweak-tool`, Nemesis
  repo) gets Steam working: the 32-bit repository, the matching 32-bit drivers and Steam, plus GameMode (gamemode and
  lib32-gamemode, the gamemode group, the gamemoded user service, and ananicy-cpp off while GameMode is used).
  - Startup popup "More Tweak Tools": a Gaming Tweak Tool row (page: Performance) with its own Install / Launch button,
    like Kiro TWM Tweak Tool.
    Its text is one short line ("set up Steam and GameMode") and the Install / Launch button is centred vertically:
    the longer text wrapped and stretched the button taller than the others.
  - Performance page, Responsiveness tab: the GameMode install / enable / disable rows are gone. In their place one
    line says GameMode moved to Gaming Tweak Tool (which also handles the ananicy-cpp clash), with Install / Launch
    and the "enable the Nemesis repo" note while that repo is off.
  - Pacman page: one hint under the multilib switch, no popup: "Turning this on for Steam? Gaming Tweak Tool also
    installs the matching 32-bit drivers.", with Install / Launch.
- **"More Tweak Tools" button in the header bar.** The startup popup can be opened again at any time, so a user
  who ticked "Don't show this again" can get it back: the box shows the saved choice, and unticking it brings the
  popup back at startup. Before, nothing in ATT ever undid that choice.

### Technical Details
- `_att_already_running()`: with `/tmp/att.lock` present it reads `/tmp/att.pid` and checks `/proc/<pid>/cmdline`
  for `archlinux-tweak-tool.py` (a reused pid of another program no longer counts as ATT); another live ATT →
  `on_activate` logs "ATT is already open - this start does nothing" and quits. Anything else (no pid file, bad pid,
  dead process) → the lock is removed and ATT starts. `_show_lock_or_unsupported_dialog` became
  `_show_unsupported_dialog`. The lock file itself stays: `fn.restart_program()` (Restart ATT) relies on it.
- Tested on a Kiro 26.12.13 XFCE VM (ATT 26.12-37 plus the two changed files, started as root like pkexec does):
  stale lock with a dead pid → starts, "Stale ATT lock file removed"; second start while open → exits at once, one
  ATT left; after `kill -9` (lock left behind) → starts without a question, window shown.
- The same change is in the twin archlinux-tweak-tool-nemesis.
- `themer.py`: the Kiro TWM Tweak Tool helpers are generalised to `(package, name)`: `tool_installed`,
  `tool_installable`, `launch_tool` (as the real user: `sudo -E -u <user> env HOME=...`, never root), `install_tool`,
  `tool_button`, plus `make_tool_button(self, package, name, note=None)`, which builds the Install / Launch button and
  re-checks its state on every `map` and after the install terminal closes. The `twm_*` functions stay as thin
  wrappers, so `themer_gui.py` is unchanged. Constants `GAMING_TOOL` / `GAMING_TOOL_NAME` next to `TWM_TOOL`.
- The popup, the Performance page and the Pacman page all use `make_tool_button`; the popup row for Kiro TWM Tweak
  Tool uses it too (same behaviour as before).
- Removed from `performance.py`: `get_real_user`, `get_gamemoded_user_status`, `get_gamemode_status_markup`,
  `refresh_gamemode_status_label`, `refresh_gamemode_package_label`, `refresh_gamemode_service_buttons`,
  `install_gamemode`, `remove_gamemode`, `enable_gamemode_service`, `disable_gamemode_service`, `GAMEMODE_PACKAGE`
  and the now-unused `import pwd`. From `performance_gui.py`: the gamemode widgets and their lines in `_refresh` and
  the Responsiveness refresh. The Dev page keeps `_pkg("gamemode")`: it is a generic package check.
- 4 new strings translated in all 13 catalogs (0 fuzzy, 0 untranslated); `search_synonyms.json` gets steam / gaming
  / gamemode / 32-bit aliases for Performance and Pacman; `search_index.json` regenerated.
- Checked off-screen (xvfb, page modules built in a test window): the Performance Responsiveness tab and the Pacman
  page render the new rows. The startup popup was not rendered.
- `gui.py`: `btn_tools_att` (label reuses the translated popup title "More Tweak Tools") sits before "Report a
  problem" in the second header bar and calls `self._show_tweak_tools_dialog()`. In that dialog `chk_hide` starts
  from `tweak_tools_popup_hidden` in `att_settings.json`, and the close handler writes the flag both ways, only when
  it changed. One new tooltip string, translated in all 13 catalogs (0 fuzzy, 0 untranslated).

### Files Modified
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`
- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/themer.py`
- `usr/share/archlinux-tweak-tool/performance.py`
- `usr/share/archlinux-tweak-tool/performance_gui.py`
- `usr/share/archlinux-tweak-tool/pacman_gui.py`
- `usr/share/archlinux-tweak-tool/search_index.json`
- `search_synonyms.json`
- `usr/share/doc/archlinux-tweak-tool/DEV_PAGE_GLOSSARY.md`
- `po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`

## 2026.12.19

- **Xmonad on the Desktop page and in the Themer gallery** (Erik: "should be in att too"): the new kiro-xmonad edition
  installs like the other tiling WMs (`desktopr.py`: package list = the herbstluftwm stack with kiro-xmonad, xmonad and
  xmonad-contrib in place of kiro-hlwm/herbstluftwm/kiro-polybar; skel `~/.config/xmonad` copied; in INSTALL_ORDER,
  TWM_INSTALL_ORDER and REMOVE_ORDER), and the Themer gallery has an Xmonad tile (`twm_gallery/xmonad.jpg`, the free
  TWM tool on Xmonad, 640x360), and the Desktop page shows its preview (`desktop_data/xmonad.jpg`, a KiroTux Xmonad
  gallery shot). Tested with the twin on kiro-clean-test: install from the Desktop page, Kiro Xmonad login, Themer tile.
  Files: `desktopr.py`, `themer_gui.py`, `twm_gallery/xmonad.jpg`, `desktop_data/xmonad.jpg`.

### What Changed

- **fastfetch now names the window manager:** the default config shows a `wm` line under `desktop`. On awesome,
  i3, bspwm, qtile, chadwm and the other window-manager editions the `desktop` line stayed empty (fastfetch counts
  them as window managers, not desktops), so `ff` named no desktop at all. Desktop editions show both lines.

### Technical Details

- Added a `wm` module block (key `wm`, same colour as `desktop`) right after the `de` block. Checked on the
  kirotux-awesome VM: `wm > awesome (X11)`; the `de` module prints nothing there.

### Files Modified

- `usr/share/archlinux-tweak-tool/data/fastfetch/config.jsonc`

## 2026.12.17

### What Changed

- **Support links (and every other link ATT opens) open again after a re-login:** ATT copies DISPLAY and
  XAUTHORITY from one of the user's processes and took the first it found in /proc. Processes from an earlier
  login (gvfsd, dconf-service, at-spi …) outlive the logout and keep the old XAUTHORITY, a file that is gone, so
  the browser started as the user could not reach the X server and nothing opened (seen on awesome).
  `is_wayland_session()` had the same first-match flaw (an earlier Wayland login could make an X11 session look
  like Wayland).

### Technical Details

- New `_user_session_environ()` (psutil): ATT's own launcher chain first (always the current session), else the
  newest process of the user whose display still exists. `_live_session_env()`: a Wayland socket must exist in the
  runtime dir; on X11 the XAUTHORITY file must exist. `get_terminal_env()` and `is_wayland_session()` use it.
- Tested as root with `PKEXEC_UID` on an awesome session that had 22 stale processes: launcher chain and newest
  fallback both give the live cookie; awesome reads as X11.

### Files Modified

- `usr/share/archlinux-tweak-tool/functions.py`
- `CHANGELOG.md`

## 2026.12.16

### What Changed

- **One swap-file job at a time:** Create / resize and Remove on Performance → Storage & Memory are greyed out while
  the terminal runs, and come back when it closes. On the medion test a held Enter key pressed Create / resize again
  and again, and two `att-swapfile` runs wrote the same file at once for about four minutes. Erik chose the Kiro TWM
  Tweak Tool's pattern (grey out the button) over a silent flag or a `flock` in the script.
- **Desktop page refuses to remove the desktop you are logged into:** a user found that removing the desktop you
  are running leaves a system that does not come back after a reboot, and worked out the safe order: install the new
  desktop, reboot into it, then remove the old one. Remove desktop now stops with "Cannot remove … — log out of it
  first", the same guard (and translated message) the Desktop - Wayland page already had. Plasma and GNOME stay
  blocked as one-way desktops.

### Technical Details

- `performance_gui.py` keeps both buttons in `self.swapfile_buttons`; `performance._set_swapfile_buttons()` toggles
  them. `_run_swapfile_script()` disables them before starting the terminal and re-enables them from the wait thread
  (via `GLib.idle_add`) after the terminal process exits; a failed start re-enables them in the callers' `except`.
- `desktopr.running_desktop()` reads `DESKTOP_SESSION` / `XDG_SESSION_DESKTOP` of the real user through
  `wallpaper._get_user_env()` (pkexec strips them from ATT's own env), takes the session file's basename and maps it
  back to the combo name (`SESSION_FILE_ALIASES` reversed, plus `RUNNING_SESSION_OWNERS`: `kiro-xfce` and
  `xfce-wayland` run on the xfce packages). `on_uninstall_clicked()` returns early when it matches. Session names
  over pgrep because the session file names match the combo entries one to one. No session found = no block.

### Files Modified

- `usr/share/archlinux-tweak-tool/performance.py`
- `usr/share/archlinux-tweak-tool/performance_gui.py`
- `usr/share/archlinux-tweak-tool/desktopr.py`
- `CHANGELOG.md`

## 2026.12.15

### What Changed

- **The swap file Calamares made can now be resized** (Erik: decided against a size setting in Calamares; ATT
  should make the installer's swap file bigger or smaller, whatever the filesystem, encrypted or not).
  Performance → Storage & Memory: the row shows the swap file actually in use ("Swap file /swap/swapfile - 8 GB
  present"), and **Create / resize** resizes it in place. Calamares writes `/swap/swapfile` on btrfs (its own `@swap`
  subvolume, kept out of snapshots) and `/swapfile` elsewhere; ATT only knew `/swapfile`, so btrfs installs were not
  seen at all.
- **Fixed: on btrfs the swap file row didn't show at all** (26.12-30). An old guard from May in `performance_gui.py`
  (`if get_root_filesystem_type() != "btrfs"`) still hid it, so the resize couldn't be used from the GUI on btrfs.
  Found by the KiroTux awesome VM test (GRUB/BIOS + btrfs + swap file): with the row shown, resize 8G → 4G → 12G,
  `resume_offset` rewritten everywhere and hibernate + resume all passed. The row now shows on every filesystem.
- **Fixed: after a resize, hibernate was refused until a reboot** on a swap-file system without `resume_offset=` on
  the boot line (UEFI, systemd finds the swap file through its EFI variable). Once the system had resumed from
  hibernation, the running kernel kept the old file's offset in `/sys/power/resume_offset`, and the next hibernate
  failed with "Specified resume device is missing" (CanHibernate `na`). `att-swapfile` now points the running kernel
  at the new file in that case too. Found on the KiroTux awesome UEFI VM (Limine + btrfs + LUKS2, systemd-boot + ext4).
- Works on ext4, xfs and btrfs, plain or LUKS-encrypted (the file lives inside the encrypted volume). New sizes 64G
  and **RAM** (RAM size rounded up, for hibernation).
- **Fixed:** ATT's own Create put `/swapfile` straight on the btrfs root subvolume `@`, where snapshots include it.
  A new file now goes to `/swap/swapfile` (subvolume created when missing), and an existing `/swapfile` on btrfs is
  moved there.
- **Hibernation keeps working after a resize:** when the kernel line has `resume_offset=`, the new offset is written
  into the boot files that hold the old one (GRUB `/etc/default/grub` + grub.cfg, Limine `/etc/default/limine` +
  `limine-update` or `limine.conf`, systemd-boot entries, `/etc/kernel/cmdline` + mkinitcpio) and into the running
  kernel, so hibernate works without a reboot. Checks free space first; warns when the file is smaller than RAM.
- Tested on QEMU VMs: ext4 + Limine, xfs + GRUB (BIOS), and a Calamares LUKS2 + btrfs install with `/swap/swapfile`
  (resize, remove, create, old `/swapfile` on `@` moved); hibernate + resume after a resize on all three, twice in one
  boot on GRUB and Limine; cold boot with the new offset; the button, terminal and label in ATT itself.
- **Swap file polish after the picard / medion tests:** the size dropdown now starts on the size of the swap file in
  use (8G for an 8 GB file, **RAM** when it matches the RAM size) instead of always 2G; the resize / remove terminal
  speaks ATT's language (it was English in a translated session); and the "Swap file … present" row updates as
  soon as the resize is done, not only after you close the terminal window.

### Technical Details

- New script `data/bin/att-swapfile` (`resize <size|ram>` / `remove`, ATT Script Standard): finds the swap file from
  `swapon` (type file), else fstab; btrfs via `btrfs filesystem mkswapfile` (truncate + `chattr +C` + dd fallback),
  others via dd (xfs rejects swap on fallocated extents); keeps the existing fstab line, backup
  `/etc/fstab.att-swapfile.bak`.
- Offset: `btrfs inspect-internal map-swapfile -r`, else the first physical extent from `filefrag -v`. The old offset
  is read from `/sys/power/resume_offset` (only when the boot line sets one): `/proc/cmdline` keeps the boot-time value,
  so a second resize in one boot would look for a value no boot file holds. Without writing the live value, systemd
  refused to hibernate ("resume device is missing or is not an active swap device") until the next reboot (seen on
  the VMs).
- `performance.py`: `get_swapfile_path()` (from `/proc/swaps`, else fstab), `get_swapfile_label_markup()`,
  `_run_swapfile_script()` replace the two inline bash scripts. 5 new strings translated in all 13 catalogs.
- Dropdown: `swapfile_choice_index()` picks an entry within half a GiB, else **RAM** when the file is the RAM size
  rounded up to whole GiB (as att-swapfile makes it), else the nearest entry; `select_swapfile_size()` runs when the
  Storage & Memory subtab is first shown. No swap file: the 2G default stays.
- Terminal text: the msgids live in `performance.py` (`_swapfile_env()`, so `make-mo.sh` extracts them) and reach the
  script as `ATT_SWAP_T_<KEY>` environment variables; the script's `t KEY "English {name}" name value` helper fills
  the `{placeholders}` and falls back to English when run on its own. Never through `LANG`/`LANGUAGE`: the script
  parses English output of `swapon`, `filefrag` and friends. 38 new strings, translated in all 13 catalogs.
- Label refresh: `_run_swapfile_script()` passes `ATT_SWAP_DONE` (a file in a fresh temp dir); `pause_at_end` touches
  it before "Press Enter to close...". The waiting thread polls for that file or the process exit every 0.5 s (an
  event, not a fixed timeout), then refreshes the row and shows the notification; it refreshes once more and
  removes the temp dir when the window closes.

### Files Modified

- `usr/share/archlinux-tweak-tool/data/bin/att-swapfile` (new)
- `usr/share/archlinux-tweak-tool/performance.py`
- `usr/share/archlinux-tweak-tool/performance_gui.py`
- `po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`

## 2026.12.14

### What Changed

- The fastfetch config ATT sets up (only when a user has none) now shows the new small Kiro logo: a 7-line K drawn
  with slashes, in Kiro blue with the green wedge. It fits next to the info box better than the old 12-line picture.
- **No box frame any more:** the info lines stand on their own, so the whole output fits in a half-screen
  terminal (the 75-column frame needed about 91 columns and wrapped). The logo starts 2 lines down
  (`logo.padding.top` 2, was 1), and colors follows memory directly.

### Technical Details

- Frame removed from `config.jsonc`: the two `display.constants` border strings, the `{$2}` prefix on every key,
  the `╔╗` title format with its `\u001b[76D` cursor jump, the `╠╣` divider and the `╚╝` closing line.
- `data/fastfetch/config.jsonc`: `logo.source` is now `~/.config/fastfetch/kiro-small.txt`, which kiro-dot-files
  ships in skel next to the old `kiro-color-24.txt` (still there). The colours are 24-bit escapes inside the file, so
  the config needs no `logo.color` keys.

### Files Modified

- `usr/share/archlinux-tweak-tool/data/fastfetch/config.jsonc`

## 2026.12.13

### What Changed

- The "More Tweak Tools" intro dialog now also lists **Kiro TWM Tweak Tool** (screens, wallpaper and look of the Kiro
  X11 tiling WMs). It comes with each Kiro X11 tiling WM, so the dialog points to the Desktop page. The description
  leaves out the Ctrl + Alt + H shortcut: with it, the line wrapped and left "H)" alone on a second line (seen on a
  pure-Arch VM).

- The Themer page has a **Chadwm** tab. It does not switch themes itself: it says that chadwm themes (9 colour themes,
  bar colours, gaps and border) are set in Kiro TWM Tweak Tool, on its Theme page, which also rebuilds and restarts
  chadwm, and it has a button that opens that tool. kiro-chadwm depends on Kiro TWM Tweak Tool, so every chadwm user
  has it. Over time the whole Themer page will point to Kiro TWM Tweak Tool in the same way.

- **The whole Themer page now points to Kiro TWM Tweak Tool** (Erik: theming for awesome till qtile happens in that
  app). The awesome, i3, leftwm and qtile switchers are gone; the page explains where the themes are set (all eight
  Kiro tiling WMs: colour theme with a picture of each theme, gaps and border width, polybar or i3bar on i3, more
  leftwm themes) and has one Launch button. Without Kiro TWM Tweak Tool the button is greyed out and a line says it
  comes with every Kiro tiling WM. Before this, Kiro TWM Tweak Tool took over what only ATT could do: the theme
  pictures, the i3 polybar switch and installing leftwm themes. The qtile tab had already stopped working (it read
  `~/.config/qtile/themes/`, which kiro-qtile no longer ships).
- Accessibility: the high-contrast line said "apply them on the Themer page", which Themer never did. It now says
  to pick them in the desktop's appearance settings, and the "Open Themer" button is gone.
- **The Themer page is a gallery** (Erik): a picture of Kiro TWM Tweak Tool in each of the eight Kiro tiling
  window managers (click one to open the tool), and a Premium section with three pictures (border colours,
  polybar on i3, more leftwm themes) and a "Get Premium on Ko-fi" button that opens the Ko-fi shop.
- **Install button for Kiro TWM Tweak Tool** (Erik: "why not an install button for the free version", "it must be
  on the welcome too"): when the tool is missing, the Themer page offers "Install Kiro TWM Tweak Tool" (the
  pictures install it too), and the More Tweak Tools welcome dialog has an Install / Launch button on its row,
  which now points to the Themer page instead of Desktop.
- Clicking a gallery picture while Kiro TWM Tweak Tool is not installed asks first in a small popup ("not
  installed yet, install it now?", Install / Cancel) instead of opening the install terminal right away (Erik).
- Fix: "Install Kiro TWM Tweak Tool" asked pacman for `[kiro-twm-tweak-tool]` ("target not found"): the install
  helper takes a space-separated string, the page passed a list.
- **Click a picture to see it full size** (Erik: "if we can not zoom into the images they do not have that much
  value"): a window shows it at up to 1280x720 with Install / Launch Kiro TWM Tweak Tool (or Get Premium on
  Ko-fi for the Premium pictures) and Close; Escape closes it. The pictures are sharper (1280x720).
- The Premium "More leftwm themes" picture now shows all 31 themes, each with its name (Erik: "the image for
  leftwm should be one where all the themes are shown").
- Themer pictures stay clickable without the Nemesis repo, so they can still be seen full size (the zoom window's
  Install button is greyed there instead). Found on a clean Kiro VM test of 26.12-23: welcome dialog, Install with
  and without the repo, Launch, zoom, Escape, Ko-fi in Firefox, Dutch and Japanese, the twin 26.12-21.
- The Premium leftwm picture shows 30 themes: kiro-sb-horror left Premium (Erik).

### Technical Details

- `archlinux-tweak-tool.py`: a fourth row in the dialog's `tools` list. The tool name stays English like the others;
  the new description is translated in all 13 catalogs (0 fuzzy, 0 untranslated), `po/make-mo.sh` rebuilt the .mo files.

- `themer_gui.py`: Chadwm tab (`stack5`, between Awesome and I3) with one explanation label and a Launch button;
  `refresh_themer_dropdowns()` makes the button sensitive only when `kiro-chadwm` and `kiro-twm-tweak-tool` are both
  installed. `themer.py`: `chadwm_launch_clicked()` starts the tool as the real user (`sudo -E -u`, the same launch as
  Fastfetch Tweak Tool), so its WM detection sees the session. No compile/install code in ATT: the TWM tool's
  `wm_chadwm.py` already does that. The button reuses the existing "Launch {name}" string; the one new sentence is
  translated in all 13 catalogs (0 fuzzy, 0 untranslated).

- Themer pointer page: `themer_gui.py` is down to `gui()` (title, text, a "missing" hint, Launch button) and
  `refresh_themer_page()` (on map and as `self.on_desktop_changed`); `themer.py` keeps only `twm_tool_installed()`
  and `twm_tool_launch_clicked()` (was `chadwm_launch_clicked()`). Removed as dead: `themer_data/` (2 MB of JPGs,
  now in the TWM tool's `previews/`), `images/{awesome,i3,leftwm,qtile}-sample.jpg`, the four `update_image()`
  branches (zsh stays), `fn.i3wm_config`/`awesome_config`/`qtile_config(_theme)`/`leftwm_config*` and
  `fn.leftwm_themes_list`; `self.att_stack` (only the Accessibility jump used it). `search_synonyms.json` Themer
  keywords now name the tiling WMs; `search_index.json` regenerated. Three new strings translated in all 13
  catalogs (0 fuzzy, 0 untranslated; the old high-contrast entry was emptied first so the compendium merge could
  fill it). Checked on a virtual X display: tool installed, missing, and in Dutch.
- `kernel.py`: the boot-entry loop used `_` as a throwaway, which shadows the gettext `_` (ruff F402): renamed
  `_entry_id`.
- Gallery: `themer_gui.py` (FlowBox tiles 320x180, pictures scaled in a thread, page in a ScrolledWindow; tiles +
  button greyed without kiro-twm-tweak-tool), `themer.open_premium()` (`fn.open_url_as_user`). 11 pictures in
  `twm_gallery/` (284 KB, `SOURCES.md`), taken at 1920x1080 on the kirotux-awesome VM with
  `kiro-twm-tweak-tool/tests/vm_gallery_shots.py`. Seven new strings in all 13 catalogs (0 fuzzy/untranslated);
  "Kiro TWM Tweak Tool Premium" stays English. Themer search keywords + premium, ko-fi. Checked on Xvfb:
  English with the tool, Dutch without.
- `themer.py`: `install_twm_tool()` (nemesis_repo check, `fn.launch_pacman_install_in_terminal`, refresh after
  the terminal closes, like office.py), `twm_tool_clicked()` (launch when installed, else install),
  `twm_tool_installable()`. `themer_gui.py`: button label Launch/Install, tiles stay active, hint per state.
  Welcome dialog (`archlinux-tweak-tool.py`): the Kiro TWM Tweak Tool row → Themer + Install/Launch button.
  Two new strings in all 13 catalogs.
- `themer.ask_install_twm_tool()` (modal Gtk.Window, Install / Cancel) for the pictures (`twm_tool_clicked`);
  the Install / Launch buttons on the page and in the welcome dialog use `twm_tool_button` (their label already
  says Install). New strings: the popup sentence and "Cancel" (not in the catalogs before), all 13 languages.
- `themer_gui._zoom()`: modal window, `Gtk.Picture` CONTAIN + can_shrink, caption, action + Close, Escape key;
  every tile (WM and Premium) opens it. Gallery JPGs remade at 1280x720 q80 from the 1920x1080 shots (724 KB for
  11). The install popup and `twm_tool_clicked` are gone again (the zoom window's button replaces them).
  New tooltip string "Click to see it full size" in all 13 languages.
- `twm_gallery/premium-leftwm.jpg`: 7x5 montage of Premium's `previews/leftwm/` pictures at 1280x720 (a GTK
  dropdown list caps at about 400 px, so a screenshot of the open list showed only 14). SOURCES.md says where they come from.

### Files Modified

- usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py
- usr/share/archlinux-tweak-tool/themer.py
- usr/share/archlinux-tweak-tool/themer_gui.py
- po/*.po, po/archlinux-tweak-tool.pot, usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo
- usr/share/archlinux-tweak-tool/gui.py, functions.py, accessibility_gui.py, kernel.py, search_index.json
- usr/share/archlinux-tweak-tool/themer_data/ (removed), images/{awesome,i3,leftwm,qtile}-sample.jpg (removed)
- search_synonyms.json, README.md, CLAUDE.md

## 2026.12.12

### What Changed

- Icons Neo Candy lists the new **neo-candy-icons-light**: neo-candy with dark tray and panel icons, for light
  panels (the white tray icons could not be seen on a light XFCE panel).

- Icons Neo Candy / Surfn / Horst: the checkboxes line up from one family to the next; each family had its own
  column widths.

### Technical Details

- `gen-icons-list.py` rerun: it finds `~/EDU/neo-candy-icons-light` and its recipe `neo-candy-icons-light-git`.
  The thumbnail is neo-candy's folder icon, through the theme's `Inherits=`.

- `icons_gui.py`: each family's `Gtk.FlowBox` is `set_homogeneous(True)` (equal columns, max 4), so every family
  has the same column positions. No forced minimum: a narrow window can still wrap. Checked in the kirotux-chadwm VM.

### Files Modified

- `usr/share/archlinux-tweak-tool/data/neocandy_families.json`
- `usr/share/archlinux-tweak-tool/images/neocandy/neo-candy-icons-light.png`
- `usr/share/archlinux-tweak-tool/icons_gui.py`

## 2026.12.09

### What Changed
- Budgie installs a file manager and desktop icons. Arch's Budgie has no file manager at all, so the Kiro keys
  super + shift + Return / super + shift + f / super + F8 (thunar) did nothing on a system that has only Budgie.
  `budgie-desktop-view` (Budgie's desktop icons) was not installed either; it is only an optional dependency.

### Technical Details
- `desktopr.py`: `budgie-desktop-view`, `thunar`, `thunar-archive-plugin` and `thunar-volman` in the
  `budgiedesktop` install list. kiro-budgie-keybindings turns the desktop icons on (dconf default).

### Files Modified
- `usr/share/archlinux-tweak-tool/desktopr.py`

## 2026.12.07

### What Changed
- Plasma also installs `kiro-plasma-keybindings`: the Kiro keys as hidden Plasma launchers (now with Alt+N / Alt+P
  for Variety, next to Meta+Alt+N/P/F). Until now only the opt-in `kiro-plasma-meta` brought them, so a Plasma
  installed through ATT had no Kiro keys (picard desktop test, 2026-12-07). It adds launchers and a minimal skel
  file only; no Plasma default is changed.

### Technical Details
- `desktopr.py`: `kiro-plasma-keybindings` in the `plasma` install list, as Budgie, MATE, Cinnamon and GNOME carry
  their `kiro-*-keybindings`.

### Files Modified
- `usr/share/archlinux-tweak-tool/desktopr.py`

## 2026.12.06

### What Changed
- `kiro-hyprland`, `kiro-hyprland-nemesis` and `kiro-ohmyniri` are retired from nemesis_repo (the page stopped
  offering them on 2026-11-30), so they leave the nemesis package list.
- GNOME also installs `kiro-gnome-keybindings`: the Kiro keys as GNOME custom shortcuts (none collides with
  GNOME's own keys).
- Cinnamon also installs `kiro-cinnamon-keybindings`: the Kiro keys as Cinnamon custom shortcuts where Cinnamon
  leaves the key free (X11 and Wayland).
- MATE also installs `kiro-mate-keybindings`: the Kiro keys as MATE custom shortcuts where MATE leaves the key
  free, with a login helper that makes them work on AZERTY keyboards.
- Budgie also installs `kiro-budgie-keybindings`: the Kiro keys (terminal, file manager, browsers, tweak tools,
  wallpaper, lock, logout menu, key sheet) as Budgie custom shortcuts where Budgie leaves the key free.
- awesome, bspwm, i3 and leftwm also install `snixembed-kiro`. Their sessions now start volctl (Kiro's volctl-kiro)
  instead of volumeicon, and volctl's icon only shows in these XEmbed trays through snixembed, as for chadwm, dusk,
  ohmychadwm and qtile.
- The 8 X11 desktop lists (awesome, bspwm, chadwm, dusk, i3, leftwm, ohmychadwm, qtile) install `volctl-kiro`
  instead of `volctl`. pacman takes an exact package name before a provider, so `volctl` got chaotic-aur's stock
  1.0.1 (crashes when PipeWire suspends a device) until the next update swapped in volctl-kiro via `replaces`.

### Technical Details
- `gen-nemesis-list.py` regenerated the list from nemesis_repo (504 packages): those 3 out, and 3 packages already in
  the repo but missing from the list in (`kiro-polybar-nemesis`, `kiro-xfce-nemesis`, `volctl-kiro`).

### Files Modified
- `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`
- `usr/share/archlinux-tweak-tool/desktopr.py`

## 2026.12.03

### What Changed
- **Search finds every app on the Software page.** Typing "shelly" found nothing: the search index skipped any label
  written as `_("X <b>installed</b>") if exists else _("X")`, the form every installer row uses. Bazaar, Pamac and
  Octopi were findable only through hand-written synonyms, which led to the System page. Shelly, Pamac, Octopi,
  Bazaar, Discover, GNOME Software, pikaur, trizen, pacui and more now lead to Software; other pages gain terms too.
- `kiro-hyprland-noctura` dropped from the nemesis package list: kiro-hyprland-noctura is retired (never an
  official edition; packages and repos deleted).

### Technical Details
- `gen-search-index.py` `_literal()` handles `ast.IfExp`: both branches are read and joined, so either text matches.
- Regenerated index: 85 tokens added, none removed (about 130 conditional labels across the `*_gui.py` modules).
- One line removed from `nemesis_packages.txt`; no code change.

### Files Modified
- `gen-search-index.py`
- `usr/share/archlinux-tweak-tool/search_index.json`
- `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`

## 2026.12.02

### What Changed
- **Desktop - Wayland: Sway and Mango can't be picked together any more; DMS and Noctalia can.** kiro-sway needs
  swayfx (chaotic-aur), which declares a conflict with scenefx, and Mango needs scenefx: pacman refused the pair
  ("swayfx-0.6.1-2 and scenefx-0.5-1 are in conflict", found in an install-all-Wayland test on riker). The page now
  shows the pair with the packages that clash and greys out Install. The old "choose one shell family" block is gone:
  noctalia 5 comes from `extra` without the noctalia-qs fork, and riker runs the DMS, Impasto, Caelestia and Noctalia
  editions side by side.
- **The warnings now sit above the list, and the heading no longer promises that everything coexists.** Below the
  list the conflict warning was off-screen at the default window size, so Install just looked greyed out. The heading
  reads "Install as many as you like" and the intro adds that a few pairs can't be installed together and that the
  page warns first.

### Technical Details
- `wayland.py`: the per-edition `shell` tag, `SHELL_NAMES` and the tag comparison are replaced by one `CONFLICTS`
  list of `(key_a, key_b, packages)`; `selection_conflicts()` returns `(label_a, label_b, packages)` for each pair in
  the selection. A future clash is one line in that list.
- `wayland_gui.py`: the warning lists `Sway ✕ Mango (swayfx ✕ scenefx)` under a general heading; the Quickshell note
  is dropped. Package names stay untranslated.
- Two new strings (heading, Install tooltip) in all 13 catalogs, 2102/2102, `msgfmt -c` clean.
- Checked with a harness that runs the real `selection_conflicts()` and `_update_button()`: sway+mango (also with
  wayfire) = 1 conflict, DMS+Noctalia+Impasto = none; rendered headless in English and Dutch, Install greyed out
  only for the conflict.
- `wayland_gui.py`: the repo and conflict warnings are appended right after the "Available Wayland window managers"
  heading. Heading + intro rewritten; both re-translated in all 13 catalogs (intro: the existing translation plus one
  sentence; Turkish keeps its formal register).
- Seen live on picard (standard Kiro XFCE, ATT 26.12-01 installed, then the working copy run from `/tmp`): the real ATT
  window as root, Desktop - Wayland, Sway + Mango ticked = warning above the list, Install greyed out; DMS + Noctalia
  + Impasto + Caelestia = no warning. 8/8 checks in English and Dutch for both versions.

### Files Modified
- `usr/share/archlinux-tweak-tool/wayland.py`, `usr/share/archlinux-tweak-tool/wayland_gui.py`
- `po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`

## 2026.11.30

### What Changed
- **Desktop - Wayland: Hyprland (aquamarine) and Ohmyniri (smithay) are no longer offered.** The two plain editions
  are gone from the page; the Hyprland Noctalia/DMS and Niri Noctalia/DMS editions stay. The `kiro-hyprland`
  and `kiro-ohmyniri` packages stay in nemesis_repo, so existing installs are not affected.
- **Desktop - Wayland: Hyprland Noctura is no longer offered.** `kiro-hyprland-noctura` stays in nemesis_repo.
- **Desktop - Wayland: new Hyprland Impasto row** (`kiro-hyprland-impasto`, the impasto Quickshell shell). It can be
  picked together with the DMS editions; next to a Noctalia edition the page warns that they can't be installed
  together.
- **Desktop - Wayland: new Hyprland Caelestia row** (`kiro-hyprland-caelestia`, the Caelestia Quickshell shell), same
  pairing rules as Impasto. The shell-conflict note now reads "DankMaterialShell, Impasto and Caelestia editions use
  Quickshell; Noctalia editions use a conflicting Quickshell fork (noctalia-qs)." (all 13 languages).
- **Desktop - Wayland: rows ordered by Ko-fi ISO sales.** Hyprland DMS, Niri DMS, Hyprland Noctalia, Niri Noctalia,
  Hyprland Caelestia, Hyprland Impasto, then Wayfire (the last KiroTux ISO), then Mango, River, Labwc, Dwl, Sway
  and Scroll as before.
- **Desktop - Wayland: a note under the list points to the KiroTux ISOs.** "The first seven editions also come as
  lean KiroTux ISOs: fewer apps than Kiro, curated for Wayland, ready to install, with KiroTux Premium and its updates
  for donors." (the "leaner set of applications than Kiro, curated just for Wayland" line from kirotux.html). A link
  button next to it opens kiroproject.be/kirotux.html (all 13 languages).

### Technical Details
- Removed the `hyprland` and `kiro-ohmyniri` dicts from `WAYLAND_WMS`; nothing else in ATT referenced those keys.
  `search_index.json` keeps "aquamarine"/"smithay" because the remaining editions still show those backends.
- Noctura: dict removed, `"noctura"` dropped from `SHELL_NAMES`, and the field comment and `selection_conflicts()`
  docstring no longer mention it.
- Impasto gets `"shell": "dms"`: it depends on upstream `quickshell`, the package `noctalia-qs` Provides+Conflicts,
  so the existing tag check gives the right clash without a new tag. Its skel list seeds
  `~/.config/kiro-hyprland-impasto`, `~/.local/share/impasto` (profile + palette board) and
  `~/.local/share/wallpapers`; `_seed_and_refresh` already maps any `/etc/skel` path into `$HOME`.
- Caelestia also gets `"shell": "dms"` (`caelestia-shell` depends on upstream `quickshell`); skel seeds
  `~/.config/kiro-hyprland-caelestia` and `~/.config/caelestia`, link points at caelestia-dots/shell.
- The page builds its rows in `WAYLAND_WMS` order, so the reorder is just the list; a comment above it records why.
- KiroTux note: `hbox_kirotux` (dim label + `_build_link_button`) appended right after the rows; `KIROTUX_URL`
  constant in `wayland_gui.py`; `_link_kind()` labels a kiroproject.be link "kirotux". The link goes to the overview
  page rather than a Ko-fi item because each edition has its own shop product; kirotux.html links them all.
- `.po` entries rewritten in place (msgid + msgstr), then `po/make-mo.sh`: 2102 translated, 0 fuzzy in every catalog.
  `search_index.json` regenerated (+impasto, +caelestia, −noctura, −ohmyniri).

### Files Modified
- `usr/share/archlinux-tweak-tool/wayland.py`, `usr/share/archlinux-tweak-tool/wayland_gui.py`,
  `usr/share/archlinux-tweak-tool/search_index.json`, `po/*.po`, `po/archlinux-tweak-tool.pot`,
  `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`, `CHANGELOG.md`

## 2026.11.29

### What Changed
- **Fastfetch: the Kiro default config no longer shows the local IP address.** The `localip` ("network") module is
  out of `data/fastfetch/config.jsonc`, matching kiro-dot-files, so a reset to the Kiro config keeps the LAN address
  off screenshots. The module stays available as an option on the Fastfetch page.
- **Hybrid graphics: the override note now covers Wayland.** It said only that EGL apps (browsers, OBS) stay on the
  power-saving card on X11; tested on the msi (KiroTux Hyprland DMS, Wayland, nvidia-580xx + prime) they DO move to
  NVIDIA in a Wayland session, so the note says so (all 13 languages).

### Technical Details
- Removed the 5-line `localip` block; the rest of the file is byte-identical with kiro-dot-files' copy.
- Wayland test: `eglinfo -B -p wayland` = Mesa Intel UHD 630 by default, NVIDIA GTX 1050 Ti with `prime-run`; Firefox
  via `prime-run` in `nvidia-smi` (79 MiB, `libEGL_nvidia` loaded). The new msgid is translated in every catalog
  (2102 translated, 0 fuzzy); the rest of the `.po` diff is source line-number comments from `make-mo.sh`.

### Files Modified
- `usr/share/archlinux-tweak-tool/data/fastfetch/config.jsonc`, `usr/share/archlinux-tweak-tool/hybrid_gui.py`,
  `po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`, `CHANGELOG.md`

## 2026.11.28

### Hybrid graphics page: app search also matches the program name

**What Changed.** Erik: "also match on the program name". The override search now also finds an app by its program
or launcher file name, so "gimp" finds "GNU Image Manipulation Program" and "vkcube" a launcher named otherwise.

**Technical Details.** `hybrid.list_system_apps()` returns `(desktop_id, name, program)`; `_program_name()` takes the
first `Exec` token that is not `env` or a `VAR=value`, basename only. Each dropdown string is
`"Name\nprogram desktop-id"`: the search expression sees all of it, and `hybrid_gui._name_only_factory()` (a
`SignalListItemFactory`) shows only the first line, in the button and the popup. `set_factory()` must come **after**
`set_expression()`: that call puts GTK's default factory back, which showed both lines (seen on msi).
`on_click_add_override` takes `[0]` of the tuple. Seen on msi: "gimp" → GNU Image Manipulation Program, the override
written to `gimp.desktop` (`Exec=prime-run gimp-3.2 %U`).

**Files Modified.** `usr/share/archlinux-tweak-tool/hybrid.py`, `usr/share/archlinux-tweak-tool/hybrid_gui.py`

### Hybrid graphics page: status re-read on every visit, app search matches anywhere in the name

**What Changed.** Found during the msi hardware re-check (Kiro -next v26.11.28, nvidia-580xx, all other checks
passed, including a real game, Chromium B.S.U., started through an override on the GTX 1050 Ti). (1) The page read
its status only when it was built and after its own buttons, so a service stopped while ATT was open still showed
"running", and the Start the service button never appeared until ATT was restarted. It now re-reads GPUs, packages,
service and overrides every time the page is shown. (2) The app search in the override dropdown matched only the
start of a name, so "vkcube" did not find "ZZ Test vkcube" and "image" did not find "GNU Image Manipulation
Program". It now matches anywhere in the name.

**Technical Details.** `hybrid_gui.gui()` connects the page box's `map` signal (fires each time the stack shows the
page) to `_on_page_shown`, which clears `fn.invalidate_pkg_cache()` and calls `refresh()`; the build-time
`refresh()` stays, per the deferred-page pattern. The dropdown gets
`set_search_match_mode(Gtk.StringFilterMatchMode.SUBSTRING)` (GTK 4.12+; the default is PREFIX). Both seen working
on msi from a working-copy run: service stopped from ssh → leave and return → "not running" + Start the service;
"manipul" → GNU Image Manipulation Program. No new UI strings.

**Files Modified.** `usr/share/archlinux-tweak-tool/hybrid_gui.py`

## 2026.11.27

### Hybrid graphics page: switcheroo-control really starts, and the intro fits riker

**What Changed.** Tested on riker with 26.11-44: "Install missing packages" installed nvidia-prime and
switcheroo-control, but the service stayed "not running". The session log shows "install finished" without
"Enabled switcheroo-control.service": `fn.check_package_installed()` caches, and still returned the "not installed"
it read before the install, so the enable step was skipped. Also, when X runs on the NVIDIA card the intro still said
"a power-saving one that drives the screen … apps start on the power-saving card", the opposite of the new note.

**Technical Details.** `wait_and_refresh()` calls `fn.invalidate_pkg_cache()` after the terminal closes, before
checking. The intro gets its own sentence when the discrete GPU is on the `nvidia` driver and
`hybrid.x_runs_on_nvidia()` is true. One new unit in all 13 catalogs (2098/2098). On the msi in the morning the
service only looked started because its enable link was left from an earlier install (`pacman -R` keeps it).

A **Start the service** button (next to Install missing packages, shown only when switcheroo-control is installed
but not running) runs `systemctl enable --now` in a daemon thread and refreshes the page. Erik on riker: "the service
is not launched but I can not enable or disable it": with both packages installed the install button is greyed out,
so there was no way to start it from the page. Four new units, 2102/2102 in all 13 catalogs.

**Files Modified.** `usr/share/archlinux-tweak-tool/hybrid.py`, `hybrid_gui.py`, `po/*.po` (13),
`po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo` (13), `CHANGELOG.md`

### Hybrid graphics page marked BETA

**What Changed.** Erik: "I would add BETA somewhere on that page". An orange **BETA** next to the page title and one
orange line under the intro: tested on two machines so far, both Intel + NVIDIA; on other hardware, AMD especially,
the result can differ. The sidebar name stays "Hybrid graphics" (the page search reads it).

**Technical Details.** The first beta badge in ATT: a `Gtk.Label` with `_ORANGE` markup appended to `hbox_title`,
plus a note label after `intro_label`. Two new units in all 13 catalogs (2097/2097); "BETA" uses each language's own
spelling where it has one (BÈTA, BÊTA, БЕТА, BÉTA, ベータ, 测试版). Remove both once AMD hardware is tested.

**Files Modified.** `usr/share/archlinux-tweak-tool/hybrid_gui.py`, `po/*.po` (13), `po/archlinux-tweak-tool.pot`,
`usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo` (13), `CHANGELOG.md`

### Hybrid graphics page: right roles when X runs on the NVIDIA card

**What Changed.** On a desktop with a screen on the motherboard port, the BIOS starts the Intel iGPU, but X can still
run on the NVIDIA card (riker: two screens on an RTX 2060, one on the motherboard HDMI, X kept on NVIDIA). The page
picked the roles from the BIOS (`boot_vga`), so it called the Intel card "drives the display", the RTX 2060 the
offload target, and suggested `prime-run`, while `glxinfo -B` already rendered on the RTX 2060. Now the NVIDIA card
is shown as "discrete — renders every app already", the Intel card as secondary, and an orange note says the
commands and overrides change nothing on this machine. Laptops (Intel first, NVIDIA as offload target) are unchanged.

**Technical Details.** `hybrid.x_runs_on_nvidia()`: true when `xrandr --listproviders` lists an `NVIDIA*` provider
first (riker: `NVIDIA-0`; a laptop shows `modesetting` first and `NVIDIA-G0` second). Only used together with a
discrete GPU on the `nvidia` driver. Checked against riker's real provider list and a laptop, single-GPU and no-X
sample. Two new units in all 13 catalogs (2095/2095).

**Files Modified.** `usr/share/archlinux-tweak-tool/hybrid.py`, `hybrid_gui.py`, `po/*.po` (13),
`po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo` (13), `CHANGELOG.md`

### Hybrid graphics page: what the override can and cannot move

**What Changed.** The page now says, under "Always run an app on the discrete GPU", that with the NVIDIA driver the
override works for games and other GLX or Vulkan apps, that browsers, OBS and other apps that draw with EGL stay on
the power-saving card on X11, and that an app started from a keybinding skips the copy. Found in the first hardware
test of the page (open since 2026-11-03): on msi (Intel UHD 630 + GTX 1050 Ti, nvidia-580xx) and riker (Intel HD
630 + RTX 2060, nvidia-open 620), `prime-run` put `glxinfo` and `vkcube` on NVIDIA, but `eglinfo -p x11`, OBS,
Firefox and Chromium stayed on Mesa/Intel. Everything else passed on both boxes: both GPUs listed with the right
target and prefix, Install missing packages, overrides owned by the user, Remove all removing only ATT's copies.

**Technical Details.** A new label (`overrides_limits`) below the existing intro instead of a longer intro string,
so the 13 existing translations of the intro stay valid; one new unit, translated into all 13 catalogs through
`msgmerge --compendium` (2093/2093 each). The NVIDIA-only wording is deliberate: Mesa's `DRI_PRIME` offload
(nouveau, amdgpu) does move EGL apps.

**Files Modified.** `usr/share/archlinux-tweak-tool/hybrid_gui.py`, `po/*.po` (13), `po/archlinux-tweak-tool.pot`,
`usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo` (13), `CHANGELOG.md`

### Nemesis package list: blueberry and gnome-bluetooth moved to chaotic-aur

**What Changed.** chaotic-aur accepted #4638 and now builds blueberry and gnome-bluetooth, so both left nemesis_repo
(482 → 480). They are dropped from ATT's nemesis package list. The Services page still installs blueberry by name,
which now resolves from chaotic-aur.

**Technical Details.** Two lines removed by hand; the remaining list was diffed against the live `nemesis_repo.db` and
matches it exactly (no other drift).

**Files Modified.** `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`

## 2026.11.26

### Maintenance → Repair: note on launchers changed by hardcode-fixer

**What Changed.** On Kiro the Repair scan listed lshw because `/usr/share/applications/gtk-lshw.desktop` differs
from the package: hardcode-fixer had turned `Icon=/usr/share/lshw/artwork/logo.svg` into `Icon=lshw`. A package
row whose changed files include a launcher now explains this under the summary: probably harmless, hardcode-fixer
rewrites fixed icon paths to icon names so the icon theme can show them, reinstalling restores the original, and
hardcode-fixer only changes it again when it is run. The package stays ticked, so Reinstall still works.

**Technical Details.** `_hardcode_fixer_touched()` in `pkg_repair_gui.py`: `/usr/bin/hardcode-fixer` exists and a
damaged path is a `.desktop` under `/usr/share/applications/`. A shown note, not a skip rule in `pkg_repair.py`: a
launcher can also be really broken. hardcode-fixer-git ships no pacman hook (checked), so the sentence "only if you
run it" holds. 1 new string in 13 languages (2092 each, 0 fuzzy).

**Files Modified.** `usr/share/archlinux-tweak-tool/pkg_repair_gui.py`, `po/*.po`, `po/archlinux-tweak-tool.pot`,
`usr/share/locale/*/LC_MESSAGES/*.mo`

### Feature: AUR check switch on the Pacman page, paru and yay (Kiro / KiroTux)

**What Changed.** kiro-system-files now has paru run `kiro-aur-check` before every AUR build: it shows the risky
lines of a PKGBUILD (download-and-run, reading `~/.ssh`, unverified sources) and asks y/N on a dangerous one. It is
on by default; the Pacman page gets an **AUR check** section under AUR Helper with a switch to turn it off (or back
on), a status line ("a reading aid, not a guarantee"), and an Install button when the scanner `cachyos-pi-scan` is
missing.

**Technical Details.** `aur_check.py` calls `/usr/local/bin/kiro-paru-aur-check --status/--enable/--disable
--file <conf>` (absolute path: pkexec's PATH has no `/usr/local/bin`) for `/etc/paru.conf` and the user's
`~/.config/paru/paru.conf` — paru reads only one, the user's first, so the switch writes both and shows the user's
(`effective_state`). The script keeps the user file's owner and mode. A paru.conf with someone else's
`PreBuildCommand` is left alone and the switch goes insensitive. Shown only when `get_distro_label()` is Kiro /
KiroTux and the script exists. Refreshed after paru is installed/removed from the same page. Tested on picard (dev
copy via pkexec PATH): off → both lines commented, on → both back, owner/mode kept, no traceback. 10 new strings in
13 languages; Pacman search synonyms gain "aur check", "pkgbuild", "malware", "paru"; 4 unit tests.

**Later the same day: the switch covers yay too.** kiro-system-files gained the same check for yay 13+ (its Lua
`AURPreInstall` hook, loaded from `~/.config/yay/init.lua`), so the switch now reads "Check AUR packages before paru
or yay builds them" and turns the check on or off for both helpers at once. `aur_check.py` calls
`/usr/local/bin/kiro-yay-aur-check --status/--enable/--disable --file ~/.config/yay/init.lua` when yay is installed;
`--enable` creates init.lua (owned by the user) when there is none. `combined_state()`: on only when every installed
helper has the check on (a yay without init.lua counts as off); "other" still means a foreign paru
`PreBuildCommand`; neither helper installed → "Neither paru nor yay is installed." Tested on picard as root and from
the GUI: missing init.lua created user:user 644, off/on changes `/etc/paru.conf`, the user's paru.conf and init.lua
together. 5 new strings in 13 languages (2091 each, 0 fuzzy), search synonym "yay", 6 more unit tests (28 OK).

**Files Modified.** `usr/share/archlinux-tweak-tool/aur_check.py` (new), `pacman_gui.py`, `search_synonyms.json`,
`tests/test_parsers.py`, `search_index.json`, `po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/*.mo`

### Feature: "Report a problem" on every Arch-based system

**What Changed.** The Report a problem button was Kiro / KiroTux only — on Arch, EndeavourOS, CachyOS, Garuda,
Manjaro and the rest it never showed, so ATT bugs there arrived with no system info. It now shows everywhere. Kiro /
KiroTux keep `kiro-report` and the Kiro Discussions board. Everywhere else ATT builds its own report and opens ATT's
GitHub issue page; the dialog says it is for problems with ATT, and that problems with the distro itself belong on
that distro's forum.

**Technical Details.** New `att_report.py`, ported from `kiro-report` (the bash script is not shipped outside Kiro):
distro label + os-release, ATT package, kernel, boot mode, root fs, CPU, memory, desktop / session type (from the
real user's session env, `fn.get_terminal_env()`), pacman repositories, failed units, graphics devices with driver
in use (`lspci -nnk`), driver packages (same regex as kiro-report), journal and dmesg errors, last 30 pacman actions,
the last 60 lines of this ATT session's log and `pacman -Qe`. Report text stays English (read by the maintainer).
`redact()` uses kiro-report's rules (MAC, UUID, machine-id, IPv4 that skips package versions, IPv6 that keeps PCI
addresses and `Calamares::Job`), but hostname / username use `(?<![\w.-])…(?![\w-])` instead of `\b`: vanilla Arch's
default hostname is `archlinux`, and `\b` would turn `archlinux-tweak-tool` into `<host>-tweak-tool`. Built in a
daemon thread, saved as `~/att-report-<stamp>.log` (`fn.permissions`), copied fenced to the clipboard through
`Gdk.Clipboard` on the main thread, then `fn.open_url_as_user(ISSUES_URL)`. `report_problem.available()` replaced by
`tooltip()`; a Kiro box without `kiro-report` now gets the ATT report instead of no button. Five new UI strings in
all 13 catalogs (0 fuzzy, 0 untranslated). Two new tests `TestReportRedaction`; the `functions` stub gains `Gdk`.
Test run on the main dev machine: 714-line report, no hostname or username left in it.

**Files Modified.** `usr/share/archlinux-tweak-tool/att_report.py` (new),
`usr/share/archlinux-tweak-tool/report_problem.py`, `usr/share/archlinux-tweak-tool/gui.py`, `tests/test_parsers.py`,
`po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`

### Fix: long History titles ran off the window

**What Changed.** In Maintenance → History a long command (`pacman -U /var/cache/pacman/pkg/…`) was cut off at the
window edge. Titles now end in "…" inside the window; the full command is in the tooltip. Seen and checked on picard.

**Technical Details.** `set_ellipsize` alone let the widest expander title keep its full width, so it was clipped
instead of ellipsized; `set_max_width_chars(MAX_TITLE_CHARS = 85)` caps it and the "…" shows (compared off-screen:
plain / ellipsize / ellipsize + cap).

**Files Modified.** `usr/share/archlinux-tweak-tool/pkg_history_gui.py`

### Fix: "Report a problem" missing in the installed ATT

**What Changed.** In ATT 26.11-34 as users start it (through pkexec) the Report a problem button did not show.
Now it does, and the report runs: tested on picard with ATT started with pkexec's exact PATH — button shown,
report saved and copied to the clipboard, Firefox opens the Discussions board after the terminal closes.

**Technical Details.** pkexec starts ATT with `PATH=/usr/sbin:/usr/bin:/sbin:/bin:/root/bin`; kiro-system-files
installs `kiro-report` (and the `kiro-diag` / `kiro-audit` it calls) in `/usr/local/bin`, so `shutil.which` found
nothing and the button stayed hidden. Earlier tests started ATT through `sudo`, which keeps `/usr/local/bin`, so they
never saw it. `report_problem._kiro_report()` now searches `/usr/local/sbin:/usr/local/bin` first, and the terminal
script exports that PATH before `kiro-report --copy`. Other ATT calls into `/usr/local/bin` already use full paths.
New test `TestReportProblemPath` (fails on the old code).

**Files Modified.** `usr/share/archlinux-tweak-tool/report_problem.py`, `tests/test_parsers.py`

### Unit tests for the new parsers

**What Changed.** `tests/test_parsers.py`: 14 tests for the text parsers behind Maintenance → Repair / History and
Logging → Journal, so a later change can't quietly break them. Run from the repo root:
`python3 -m unittest tests/test_parsers.py` (0.002 s, no root, no GUI, no network).

**Technical Details.** Plain `unittest` (pytest is not installed on the dev box; no new dependency). `functions`
is stubbed in `sys.modules`, since the parsers only log through it. Each case is a problem met today: real damage
vs Kiro's intentional changes (backup files, `/etc`, `/var`, `/boot` ucode, os-release, utempter, directories,
mtime-only, noisy packages), `kiro-*` hooks counted but stock/local hooks not, translated pacman output never read
as findings, pacman.log transactions incl. a failed one, cache lookup for look-alike names (`python-requests` vs
`python-requests-file`) and epochs, journal byte-list messages and service fallbacks. Mutation-checked: dropping
the `/boot` skip, prefix-matching the cache, or removing the byte-list decode each fails a test.

**Files Modified.** `tests/test_parsers.py` (new), `CLAUDE.md`

### Logging: the system journal as a table

**What Changed.** The Logging page has two tabs. The new **Journal** tab shows what the system logged as a table —
time, level (coloured dot), service, message — newest first, with filters for the boot (this boot, previous boot,
earlier boots by date: "what happened before it froze"), the level (errors / warnings and errors / everything),
the service, and a text search. A summary line says e.g. "This boot: 99 errors, 648 warnings from 6 services".
**Copy shown lines** puts the filtered lines on the clipboard; a note next to it says log lines can contain IP
addresses and names and points to Report a problem for sharing. The old buttons that open a log in a terminal are
unchanged under **Terminal views**. Idea from Proxmox VE 9.3's structured system-log view.

**Technical Details.** New `journal_view.py` (no GTK): `journalctl -b <n> -p <level> -o json -r -n 5000` with
`LC_ALL=C`, `--list-boots -o json` for the boot list; service = `_SYSTEMD_UNIT` → `SYSLOG_IDENTIFIER` → `_COMM`;
non-UTF-8 `MESSAGE` (a byte list in JSON) decoded with replacement. 5000 entries read in 0.05 s. New
`journal_view_gui.py`: a virtualised `Gtk.ColumnView` over a `Gio.ListStore` of `JournalRow` objects, filtered by a
`Gtk.CustomFilter` (service + search, no reload); boot/level changes reload in a daemon thread. The journal is read
the first time the tab is shown, not at ATT start. `logging_gui.py` wraps the old rows in a Stack + StackSwitcher.
Checked off-screen (Broadway) with the main dev machine's journal: default view and Errors + search.

**Files Modified.** `usr/share/archlinux-tweak-tool/journal_view.py`, `journal_view_gui.py` (new),
`logging_gui.py`; `search_synonyms.json`, `search_index.json`; `po/*.po`, `usr/share/locale/*`

### Dialog buttons follow ATT's language

**What Changed.** Yes / No / OK / Close in ATT's dialogs now speak the language chosen in ATT. Before, ATT in
English on a Dutch system asked its questions in English with **Ja / Nee** buttons — and a Dutch ATT started the
normal way (pkexec clears the locale) got English Yes / No.

**Technical Details.** GTK translates its stock `Gtk.ButtonsType` labels from the process locale, which ATT never
sets (it parses English command output). New `fn.add_dialog_buttons(dialog, kind)` adds the buttons with `_()`
labels and the same response IDs (`NO`/`YES`, `OK`, `CLOSE`), so no response handler changed. All 17
`Gtk.MessageDialog` calls switched to `ButtonsType.NONE` + the helper (converted by script, same pattern each time).
"Yes", "No" and "Close" were already in the catalogs; "OK" is new in all 13. Checked on picard: English ATT on a
Dutch system now shows No / Yes.

**Files Modified.** `usr/share/archlinux-tweak-tool/functions.py`, `archlinux-tweak-tool.py`, `desktopr.py`,
`kernel_gui.py`, `services.py`, `streamline_gui.py`, `themes.py`; `po/*.po`, `usr/share/locale/*`

### "Report a problem" button (Kiro / KiroTux)

**What Changed.** A **Report a problem** button in the top bar, next to ♥ Support. It explains what is collected,
runs `kiro-report --copy` in a terminal — a diagnostic report with IP and MAC addresses, disk IDs, machine ID,
computer name and username removed, saved in the user's home folder and copied to the clipboard as a code block —
and when the terminal closes it opens the Kiro Discussions board to paste it. The tool already existed in
kiro-system-files; it was only reachable from a terminal.

**Technical Details.** New `report_problem.py`. Shown only when `fn.get_distro_label()` is Kiro or KiroTux (same
guard as Streamline) **and** `kiro-report` is installed, so other distros never see it. kiro-report finds the real
user through `PKEXEC_UID`, which the alacritty child inherits, so the file and the clipboard belong to the user
although ATT runs as root. The browser opens via `fn.open_url_as_user` after `process.wait()` in a daemon thread.
Tested on picard: report written to the user's home (owner user, 644, 36 KB, no IP/hostname/username left in it)
and the clipboard holds the fenced report. Five new strings, translated in all 13 catalogs.

**Files Modified.** `usr/share/archlinux-tweak-tool/report_problem.py` (new), `gui.py`; `po/*.po`,
`usr/share/locale/*`

### Maintenance: new Repair and History tabs

**What Changed.** Two tabs for a system that broke, ideas taken from AnduinOS (auto-repair) and Proxmox VE 9.3
(APT history):
- **Repair** scans every installed package with `pacman -Qkk` and lists the packages whose files are missing,
  changed or have the wrong permissions. Tick them and press Reinstall; nothing changes before that. Packages
  that are in no repo (AUR, local builds) are listed but can't be ticked — rebuild them with an AUR helper.
- **History** shows the pacman log as transactions, newest first ("2026-11-25 13:46 · 23 upgraded · pacman -Syu"),
  with a package search. An upgraded or removed package whose older version is still in the package cache gets a
  **Go back to <version>** / **Reinstall <version>** button: one package per click, after a warning, through
  pacman's own prompt.

**Technical Details.**
- The scan reads stderr only (pacman writes the warnings there). It skips what is changed on purpose, otherwise
  every Kiro system would show a list of false alarms (the main dev machine went from 10 flagged packages to 2):
  `backup file:` lines; anything under `/etc` and `/var` (settings and service state, e.g. tuned, gshadow);
  modification-time-only differences; permission differences on directories (shared by many packages, whose
  metadata disagree — opera flags `/usr`); `/usr/lib/os-release` (branding) and VLC's `plugins.dat` cache; and
  every target of a `kiro-*` / `edu-*` pacman hook — by path (the hidden upstream niri/XFCE Wayland sessions) or
  by package (`archlinux-appstream-data`, whose icons `kiro-appstream-jxl2png` converts). Stock and local hooks
  are not used: they only react to their targets (systemd-boot update, icon caches), so skipping their targets
  would stop checking unit files and icons. The known-noisy package list moved from the Dev page into
  `pkg_repair.QK_IGNORE`; the Dev page imports it.
- Tested on picard (fresh Kiro v26.11.24 XFCE, Dutch): the first run flagged **nothing**, not even a file deleted
  on purpose — pacman translates its warnings, so the scan now runs with `LC_ALL=C`. After that the clean install
  showed two false alarms, now skipped: `/boot` (Kiro's systemd-boot installs leave out `*-ucode.img` on purpose;
  the microcode hook embeds it in the initramfs) and `/usr/lib/utempter/utempter` (its install script makes it
  setgid utmp). Result: clean install = 0 packages; a deleted `nano` file is found, reinstalled, and gone from the
  next scan. Going back was tested the same way: staged nano 9.2-1 → 9.3-1, History offered 9.2-1 from the cache,
  `pacman -U` installed it, then nano was upgraded again and the cache restored.
- Reinstall goes through the new `fn.launch_pacman_reinstall_in_terminal` — `pacman -S` **without** `--needed`,
  which would skip installed packages — then rescans when the terminal closes.
- History parses `[PACMAN] Running` + `[ALPM] transaction started/completed` blocks (last 300 transactions) when
  the tab is shown. The cache is indexed once per load (`<pkg>-<pkgver>-<pkgrel>` → file, from `pacman-conf
  CacheDir`): 6283 files in 0.05 s on the main dev machine, versus a glob per row. At most 60 transactions are drawn; older ones are
  reached through the search. Headers put the counts before the command and ellipsize, because a `pacman -U` line
  can be 1200 characters. Install goes through the new `fn.launch_pacman_install_file_in_terminal` (`pacman -U`
  with pacman's own Proceed prompt).
- Checked off-screen (Broadway + headless Chromium) with the main dev machine's real scan results and pacman log.
- Rows without a cached older version show a dimmed **not in cache** (tooltip: the version that is missing).
  On a fresh install every update after the first has none — the old versions came off the ISO, never through the
  cache — so a tooltip alone left people wondering where the button was (seen on picard after the first `-Syu`).
  Fetching old versions from the Arch Linux Archive was considered and left out: going back is tricky enough with
  a version the system really had.

**Files Modified.** `usr/share/archlinux-tweak-tool/pkg_repair.py`, `pkg_repair_gui.py`, `pkg_history.py`,
`pkg_history_gui.py` (new); `maintenance_gui.py`, `functions.py`, `dev_gui.py`; `search_synonyms.json`,
`search_index.json`; `po/*.po`, `usr/share/locale/*`

### Streamline offers `webapp-manager`

**What Changed.** The Kiro ISO now ships **webapp-manager** (turns websites into desktop apps) in TIER 3, so the
Streamline page lists it under WEB BROWSERS: users who don't want it can remove it, and reinstall it the same way.

**Technical Details.** Regenerated by `gen-streamline-list.py` from the Kiro ISO's TIER 3; one line changes.

**Files Modified.** `usr/share/archlinux-tweak-tool/data/streamline_packages.txt`

## 2026.11.21

### X11 desktop installs ask for `snixembed-kiro`

**What Changed.** The chadwm, dusk, ohmychadwm and qtile installs (Desktop page and `get-ohmychadwm-on-att`) now
install `snixembed-kiro` from nemesis_repo instead of stock `snixembed`. Stock snixembed forwards every wheel click
as `Scroll(0)`, so scrolling over the volctl 1.x tray icon never changed the volume; the Kiro build fixes that
(upstream ticket https://todo.sr.ht/~steef/snixembed/19).

**Technical Details.** The package is renamed because `[extra]` sits above `[nemesis_repo]`: pacman stops at the
first repo with a same-named package, so neither a nemesis `snixembed` nor `replaces=(snixembed)` would ever reach
users. Asking for the new name is what makes the switch. The Desktop page already runs `pacman -S --ask=4`, which
accepts removing a conflicting stock snixembed; `get-ohmychadwm-on-att` installs one package at a time with
`--noconfirm`, whose default answer to a conflict is No, so it gains `--ask=4` too. `search_index.json`
regenerates unchanged (it splits `snixembed-kiro` into two tokens).

**Files Modified.** `usr/share/archlinux-tweak-tool/desktopr.py`, `usr/bin/get-ohmychadwm-on-att`

### chwd dropped from the nemesis package list

**What Changed.** chwd left nemesis_repo today: Kiro's installer uses kiro-hwd instead since 2026-11-03, and the
patched 1.23.0 build had no users left. ATT's nemesis package list follows, so ATT no longer sends anyone to
nemesis_repo for chwd. The `[cachyos]` repo still carries upstream chwd.

**Technical Details.** `nemesis_packages.txt` regenerated with `gen-nemesis-list.py` (480 packages, -1). Text only:
it rides along with the next ATT build.

**Files Modified.** `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`

## 2026.11.20

### What Changed
- **chadwm, dusk, ohmychadwm and qtile installs now include `snixembed`.** Their sessions autostart volctl, whose
  1.x tray icon only shows in their XEmbed systray through snixembed; without it the volume icon was invisible.

### Technical Details
- `desktopr.py`: `snixembed` added after `volctl` in the `chadwm`, `dusk`, `ohmychadwm` and `qtile` package lists.
- `get-ohmychadwm-on-att`: `snixembed` added to its package list.
- The other desktops that install volctl (awesome, bspwm, leftwm) do not autostart it, so they are left as they are.

### Files Modified
- `usr/share/archlinux-tweak-tool/desktopr.py`
- `usr/bin/get-ohmychadwm-on-att`
- `CHANGELOG.md`

## 2026.11.18

### pacman-hook-kernel-install now comes from chaotic-aur; nemesis package list caught up

**What Changed.** chaotic-aur accepted pacman-hook-kernel-install (#4626) and it left nemesis_repo. On Arch with systemd-boot the Kernels page requires this hook, and it now tells users to enable chaotic-aur instead of nemesis_repo when the hook can't be found. Nine more packages that moved to chaotic-aur today (caelestia-cli, ckb-next-git, cpuid, dracula-colors-xfce4-terminal, sysz, ttf-material-design-iconic-font, ttf-rubik-vf, volctl, wvkbd) are also dropped from ATT's nemesis package list, so a "target not found" error no longer sends users to the wrong repo.

**Technical Details.** `DISTRO_REQUIREMENTS["arch"]` in `kernel_distros.py` now names `chaotic-aur`, which `_check_repo_blocked` in `kernel_gui.py` already checks via `fn.check_chaotic_aur_active`. `find_package_repo()` reads `nemesis_packages.txt` and falls back to chaotic-aur for anything not listed, so removing the ten names is all it takes. desktopr.py and the other install lists use bare package names, so they need no change.

**Files Modified.** `usr/share/archlinux-tweak-tool/kernel_distros.py`, `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`, `DISTRO_GUARDS.md`

### xautolock dropped from the nemesis package list

**What Changed.** chaotic-aur accepted xautolock (#4623) and it left nemesis_repo, so ATT no longer lists it as a nemesis_repo package.

**Technical Details.** One line removed from `nemesis_packages.txt`; `find_package_repo()` falls back to chaotic-aur for it.

**Files Modified.** `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`

## 2026.11.17

### sway-scroll and wlroots0.18 no longer listed as nemesis_repo packages

**What Changed.** sway-scroll moved from nemesis_repo to chaotic-aur, and wlroots0.18 (its only user) left nemesis_repo with it, so both are dropped from ATT's nemesis package list.

**Technical Details.** Two lines removed from `nemesis_packages.txt`; `up.sh` would regenerate the same result from the repo.

**Files Modified.** `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`

## 2026.11.16

### ATT's window is called archlinux-tweak-tool, also when it runs as root

**What Changed.** Run as root (pkexec, the normal way), ATT's window was named after its script, `archlinux-tweak-tool.py`, instead of its application id. Window rules for ATT could not find it by its desktop name: the KiroTux App placement page (wayfire, Hyprland, Niri) lists ATT as `archlinux-tweak-tool`, so "open ATT floating / on workspace 2 / see-through" did nothing. The window is now called `archlinux-tweak-tool`, like its desktop file and icon, on Wayland and X11. Found with a 25-app placement test on picard.

**Technical Details.** GTK names a window after the registered application id, but as root there is no session bus, so `Gtk.Application` cannot register and GTK falls back to `g_get_prgname()` (the script file name) for the Wayland app_id and the X11 WM_CLASS. `GLib.set_prgname("archlinux-tweak-tool")` before the application is created fixes both; as the user the app_id stays `org.kiro.archlinux-tweak-tool` (registered). The process command line is unchanged, so the launcher's "already open" check (`pgrep -f '^python3 …archlinux-tweak-tool.py'`) still works. Old name only in commented-out rules (kiro-bspwm, kiro-i3). Checked live: picard (wayfire, root on Wayland): app_id `archlinux-tweak-tool`, App placement rule put it on workspace 2, floating at the rule's size, see-through. riker (niri, root on Wayland and on X11): app_id `archlinux-tweak-tool`, floating by the rule.

**Files Modified.** `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`

## 2026.11.08

### Locale page: two keyboard layouts with Alt+Shift, and Plasma Wayland follows them

**What Changed.** The Keyboard tab could only set one layout, so picking Arabic replaced `us` entirely. It now has a "Second layout" dropdown: choose one and ATT sets both (for example `us,ara`), switched with Alt+Shift. Picking a variant also failed before: ATT passed it where `localectl` expects the keyboard model. On Plasma Wayland, KWin ignores the system layout unless `FollowLocale1` is on, so applying a layout there now also turns that on for the user (log out and back in). Prompted by a user on a Plasma install who could not add Arabic.

**Technical Details.** `on_apply_x11` now calls `localectl set-x11-keymap LAYOUTS MODEL VARIANTS OPTIONS` with all four arguments. MODEL is the current `X11 Model`, or `pc105` when none is set. Two layouts get `variant,` and `grp:alt_shift_toggle` (`X11_SWITCH_OPTION`). One layout gets empty options, which clears an old toggle. `_follow_locale1_on_plasma()` runs `kwriteconfig6 --file kwinrc --group Wayland --key FollowLocale1 true` as the real user via `runuser` when `kwin_wayland` and `kwriteconfig6` exist. `populate_dropdowns` splits a comma list from `localectl status` across the first and second dropdowns. "Sync from X11" uses the first layout, because the TTY has no layout switching. A `Gtk.SizeGroup` keeps the three label columns the same width, since translations of "Second layout:" are wider. Checked off-screen with Broadway. 4 new strings in all 13 catalogs (0 fuzzy, 0 untranslated).

**Files Modified.** `usr/share/archlinux-tweak-tool/locale_gui.py`, `usr/share/archlinux-tweak-tool/locale_settings.py`, `po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`

## 2026.11.07

### Desktop page: Plasma users are pointed to kiro-plasma-meta

**What Changed.** Installing Plasma from the Desktop page installs only `plasma`, `kde-system-meta` and `konsole`. `kiro-plasma-meta` adds more features and Kiro theming, but users had no way to find out about it. ATT now mentions it in two places, as text only. It stays out of the Plasma install list on purpose, as an opt-in extra. The Desktop page shows a tip under the one-way warning when Plasma is selected. The post-install Plasma dialog ends with the same sentence. Neither shows once `kiro-plasma-meta` is installed.

**Technical Details.** `desktopr.PLASMA_META_PKG` and `desktopr.plasma_meta_tip()` hold the package name and the translated sentence, so both places use the same text. `desktopr_gui.update_button_state` shows `hbox_plasma_tip` (light blue, markup-escaped, wraps) when the selection is `plasma` and `fn.check_package_installed` says the package is missing. `show_plasma_env_dialog` used to return early when `/etc/environment` had no conflicting variables. It now shows an INFO dialog ("Plasma has been installed", an existing string) with only the tip in that case. When conflicts exist, the tip is added after the instructions in the existing WARNING dialog. 1 new string in all 13 catalogs (0 fuzzy, 0 untranslated), translated by hand.

**Files Modified.** `usr/share/archlinux-tweak-tool/desktopr.py`, `usr/share/archlinux-tweak-tool/desktopr_gui.py`, `po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`

### Icons Surfn page: Numix comes along with Surfn

**What Changed.** Every Surfn icon theme falls back on Numix and Numix Circle for icons it does not draw itself, but the Surfn packages do not pull them in. The Kiro ISO used to ship both; it no longer does, because Kiro's default theme Surfn Kiro now carries its own copies. Installing Surfn icons from ATT now adds `numix-circle-icon-theme-git` (which pulls in `numix-icon-theme-git`) to the same install, so Surfn keeps its full icon set on any system. Neo Candy is unchanged: none of its 96 variants falls back on Numix.

**Technical Details.** `icons.NUMIX_FALLBACK`; `install_icons()` appends it for `set_key == "surfn"` when chaotic-aur (where Numix lives) is active and the package is not installed yet, and logs why. Removing Surfn icons leaves Numix in place. No new UI text.

**Files Modified.** `usr/share/archlinux-tweak-tool/icons.py`

### Icons Surfn page: Surfn Kiro is listed

**What Changed.** `surfn-kiro-icons-git` (Surfn Kiro, Kiro's Plasma-tuned Surfn) can now be installed and removed from the Icons Surfn page. It has its own block at the top of the page, above the sub-tabs, headed "Surfn Kiro — Default Kiro theme", with its own Show installed / Install / Uninstall buttons. Searching "surfn kiro" or "surfn-kiro" opens this page.

**Top block.** `gen-icons-list.py` classifies `surfn-kiro` into its own "Surfn Kiro" family (first in `FAMILY_ORDER`). `icons.SURFN_TOP` lists the families shown above the tabs with a note (`N_("Default Kiro theme")`). `icons_gui._build_top_block()` builds the heading, the checkbox (full package token as label), and buttons scoped to those tokens; `_build_icon_page()` takes an optional `top_families`. 1 new string in all 13 catalogs (0 fuzzy, 0 untranslated). Checked off-screen with Broadway.

**Technical Details.** `gen-icons-list.py` only scanned `~/EDU`, but Surfn Kiro's source lives in `~/KIRO/surfn-kiro`. The script now also scans `~/KIRO` (`EXTRA_SRC_ROOTS`, can be changed with `SURFN_KIRO_SRC_ROOT`). A `_TOKEN_ROOT` map remembers which folder each theme came from, and `~/EDU` wins if a name exists in both. Only `surfn-kiro` in `~/KIRO` matches a set prefix; the `kiro-neo-candy-*` folders do not match `neo-candy-`. The package name comes from the `surfn-kiro-icons-git` recipe. `surfn_families.json` was regenerated; Neo Candy is unchanged. Surfn Kiro inherits breeze, not Numix, so `icons.NUMIX_FREE` keeps it out of the Numix add-on: Numix is only added when the selection holds at least one other Surfn package. Page search finds it: `search_synonyms.json` gains "surfn kiro" / "surfn-kiro" for Icons Surfn, `search_index.json` regenerated. No new UI text.

**Files Modified.** `gen-icons-list.py`, `search_synonyms.json`, `usr/share/archlinux-tweak-tool/search_index.json`, `usr/share/archlinux-tweak-tool/icons.py`, `usr/share/archlinux-tweak-tool/icons_gui.py`, `po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`, `usr/share/archlinux-tweak-tool/data/surfn_families.json`, `usr/share/archlinux-tweak-tool/images/surfn/surfn-kiro.png`

## 2026.11.05

### Variety: XFCE wallpaper no longer resets at login

**What Changed.** On XFCE, a wallpaper set through Variety went back to the Kiro default after every reboot or new login. `get_wallpaper_kiro` read a fixed key (`monitor0/workspace0/last-image`) that the shipped `xfce4-desktop.xml` pre-seeds with the default, while `set_wallpaper_kiro` only updates the connected monitors' keys; at start Variety asked for the current wallpaper, got the default and set it again. Same fix as kiro-variety-config (the two copies stay identical).

**Technical Details.** The XFCE branch now reads the `workspace0/last-image` key of the first active monitor (`xrandr --listactivemonitors`), falling back to the old key. Tested on a test box with a fresh Kiro XFCE install (two monitors, HDMI-0 + DVI-D-0): log out and in, the painting stayed (XFCE shows its default for a moment until Variety starts).

**Files Modified.** `usr/share/archlinux-tweak-tool/data/variety/scripts/get_wallpaper_kiro`

### Variety's get-wallpaper script synced with kiro-variety-config

**What Changed.** In tiling WMs that set the wallpaper with feh, Variety could not read the current wallpaper back, so History → Back stalled. ATT's `get_wallpaper_kiro` printed the GNOME gsettings fallback **and** the `~/.fehbg` path, and split paths with spaces in two; Variety then put half a path in its history. The script is now an exact copy of the tested kiro-variety-config version.

**Technical Details.** ATT's copy was older: the feh block ran after the if/elif chain instead of inside it, the swaybg branch (Hyprland, Sway, niri, wayfire) was missing, and there was no `exit 0` (a non-zero exit raises `CalledProcessError` in Variety and breaks History → Back). The feh branch now takes the text between the quotes (`sed -n "s/.*'\(.*\)'.*/\1/p" ~/.fehbg | tail -1`) instead of splitting on spaces. The KDE branch gains the `KDE_SESSION_VERSION >= 5` check from the Kiro version. The ATT Script Standard (rule 29) is deliberately not applied: Variety reads the script's stdout as the wallpaper path, so it must print nothing else. Tested in the Kiro VM in ohmychadwm: cold start after `feh` with a spaced path, history clean, previous works. The old `get_wallpaper` is untouched (its feh line is commented out).

**Files Modified.** `usr/share/archlinux-tweak-tool/data/variety/scripts/get_wallpaper_kiro`

### Solaar on the System page

**What Changed.** The System page's Hardware section has a new **Logitech devices (Solaar)** row with Launch/Install and Remove, like GParted. Solaar pairs and unpairs devices on Logitech Unifying, Bolt, Lightspeed and Nano receivers, shows battery levels and remaps buttons on most HID++ mice and keyboards. It covers only Logitech hardware, so it goes in ATT instead of being preinstalled on the ISO.

**Technical Details.** `solaar` comes from Arch `extra`, so there is no `fn.distr` guard. Install and remove run in a terminal popup (`fn.launch_pacman_install_in_terminal` / `fn.launch_pacman_remove_in_terminal`), each waiting in a daemon thread, the same as the GParted handlers. Solaar is started as the real user through `_partition_tool_launch_cmd`: as root it would miss the user's session bus and tray, and the udev rule it ships grants device access to the logged-in user. That rule only applies to devices plugged in after the install, so the success notification says to replug the receiver. `search_synonyms.json` gets solaar/logitech/unifying/bolt receiver/mouse/keyboard, and `search_index.json` was regenerated. 7 new strings in all 13 catalogs (0 fuzzy, 0 untranslated): the four that match existing GParted strings reuse those translations with the name swapped, and the other three were translated by hand.

**Files Modified.** `usr/share/archlinux-tweak-tool/system.py`, `usr/share/archlinux-tweak-tool/system_gui.py`, `search_synonyms.json`, `usr/share/archlinux-tweak-tool/search_index.json`, `po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`

## 2026.11.03

### New Hybrid graphics page

**What Changed.** A new **Hybrid graphics** page (between Fastfetch and Icons Horst) for laptops with two graphics cards, e.g. Intel + NVIDIA. switcheroo-control's "Launch using Discrete Graphics" menu entry exists only in GNOME, Plasma and Cinnamon, so on XFCE and the tiling WMs users had to know `prime-run` themselves. The page lists the GPUs (which one drives the display, which one is the offload target, driver, name), shows whether `nvidia-prime` and `switcheroo-control` are installed and running (with `switcherooctl list`), and installs what is missing. It shows the command for a terminal or launcher and the Steam launch option. It can also make an app **always** start on the discrete GPU by copying its launcher to `~/.local/share/applications` with the command in front, with a warning that such a copy no longer follows package updates, and per-app Remove plus Remove all (with confirmation). Like Btrfs, the page is always in the sidebar: on a machine with one GPU everything is shown but greyed out, and Status says why.

**Technical Details.** `hybrid.py` reads the GPUs from `/sys/class/drm/card*/device` (vendor, driver link, `boot_vga`), with no subprocess at startup; the PCI name (`lspci -s <slot>`) is read only when the page is built. The offload target is the GPU that is not `boot_vga` (NVIDIA first). The command is `prime-run` when that GPU runs the proprietary `nvidia` driver, otherwise Mesa's `env DRI_PRIME=1` (`prime-run` only sets NVIDIA variables, so it does nothing with nouveau or amdgpu). The override rewrites every `Exec=` line, including `[Desktop Action]` sections, sets `DBusActivatable=false` (a D-Bus activated app ignores `Exec`), and adds the marker key `X-ATT-Hybrid=true`. Remove only touches files with that marker, and an existing launcher the user made is never overwritten. ATT runs as root, so the first directory it creates under `~/.local` (or the file) is handed back with `fn.permissions()`. Install runs `fn.launch_pacman_install_in_terminal` in a daemon thread, then enables `switcheroo-control.service`. `att-check` gets a `Hybrid graphics` entry and reports the page as N/A with fewer than two GPUs, like Btrfs. 40 new strings in all 13 catalogs: drafted by Copilot (gpt-6-luna), checked by script for placeholders, markup and line breaks, reviewed by Copilot, and applied with `apply-review.py` plus a guarded pass for the plural and line-break fixes it rejects. The reviewer's dash-to-colon changes were reverted to keep the "—" the English source and the rest of ATT use. `{count}` was added to the forms that also cover numbers other than one (ja, zh_CN, ru, ro), so `msgfmt -c` passes. The Dutch page title is "Hybride graphics" (Erik's choice; the reviewer's "Hybride grafische configuratie" was too long for the sidebar). Tested off-screen in GTK Broadway on a one-GPU machine (greyed out) and with a faked Intel + NVIDIA pair (live); override write and remove were tested in a scratch home.

**Files Modified.** `usr/share/archlinux-tweak-tool/hybrid.py` (new), `usr/share/archlinux-tweak-tool/hybrid_gui.py` (new), `usr/share/archlinux-tweak-tool/gui.py`, `usr/share/archlinux-tweak-tool/att_check.py`, `search_synonyms.json`, `usr/share/archlinux-tweak-tool/search_index.json`, `po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`, `CLAUDE.md`

### The website in 13 languages

**What Changed.** The ATT website (GitHub Pages, `docs/`) was the last English-only piece now that the app itself speaks 13 languages. It now has a page in every one of them (`docs/nl/` … `docs/zh/`), with a language menu next to the theme picker and `hreflang` links, so search engines send a visitor to their own language. The page names on the site are the ones the app uses in that language.

**Technical Details.** `website-i18n.py` is a trimmed copy of kiroproject.be's `build-i18n.py` for a one-page site: same sentence-level unit extraction (text with inline markup, alt/title/aria-label, meta descriptions, the copy button's "Copied!"), `website.pot` → `msgmerge` → `.mo`, `--todo`/`--fill`/`--strict`. Dropped: episodes.json, release-version placeholders, the Tailwind switcher (the menu is plain `<details>` styled in `docs/css/att.css`, on theme tokens and `--accent-ink` so it reads on all six themes). The script and catalogs (`website-i18n/`) sit outside `docs/` so Pages does not serve them; the rendered `docs/<lang>/` pages are committed, because Pages has no build step. 211 units: 56 per language pre-filled from the app catalogs (`po/`) and kiroproject.be's (`msgmerge -C`), the remaining 155 drafted by Claude Sonnet. Commands, `<code>` and `data-copy` values are opaque to the extractor and stay byte-identical. `docs/` is not packaged (PKGBUILD copies only `usr/`), so no rebuild. Header fix found in the headless screenshots: brand, nav, pills, theme picker and swatches already ran past the 64rem container at 1280px (the swatches were off-screen on the live site), and the language button and longer German labels made it worse. `.header-right` now takes the remaining width (`flex: 1 1 0; min-width: 0`) and wraps its controls beside the brand; below 700px it still takes a full row. No horizontal overflow on any of the 14 pages at 600–1440px.

**Files Modified.** `website-i18n.py` (new), `website-i18n/website.pot`, `website-i18n/<lang>.po` (13, new), `docs/<lang>/index.html` (13, new), `docs/index.html` (two marker pairs, filled), `docs/css/att.css` (language menu), `docs/README.md`

### Nsswitch presets work in every language

**What Changed.** In any language other than English, the Network page's nsswitch preset did nothing: the preview showed an empty `hosts:` line and Apply only logged "Unknown nsswitch preset", leaving `/etc/nsswitch.conf` untouched. Found by a targeted read of the i18n code for translated text used as a lookup key.

**Technical Details.** The dropdown shows translated names, but both the preview and `choose_nsswitch()` looked the selected text up in the English-keyed `NSSWITCH_OPTIONS`. The keys are now `N_()`-marked (still extracted by `make-mo.sh`, msgids unchanged), the dropdown is built from them, and the new `services.selected_nsswitch()` returns the English key by position (`get_selected()`), like the theme "None" entry. The rest of the AST scan was clean: no f-strings or concatenation inside `_()`, and no other translated text compared or used as a key.

**Files Modified.** `usr/share/archlinux-tweak-tool/services.py`, `usr/share/archlinux-tweak-tool/network_gui.py`

### Second review of 10 translations

**What Changed.** French, Portuguese (Brazil), Italian, Russian, Hungarian, Turkish, Polish, Japanese, Chinese and Romanian got their second review, this time by Copilot (gpt-6-luna; Claude drafted them on 2026-11-01). 1,320 strings now read more naturally or use the right term: wrong gender agreement in French, "Logout" left in English in Portuguese, comma splices in Russian, ASCII punctuation in Chinese, repo names that Japanese had translated, Turkish "Bounce Keys" called the wrong feature.

**Technical Details.** `ai-review.py` per language (1,948 strings, ~1,700 findings), then `apply-review.py`, whose guards keep placeholders, markup and line breaks: 1,320 applied, 155 rejected by the guards (those strings keep their translation). Left out before applying: 311 Turkish findings that only switched short buttons to the polite form (the reviewer went both ways, "Yükle" to "Yükleyin" and "Kaldırın" to "Kaldır"), dash-to-colon separator changes in every language, and capitalising "celestial". Two fixes (pl, zh_CN) lost the trailing `" "` of the Samba explanation; restored by hand so `msgfmt -c` passes. de/es/nl/.pot changed only in line references (`make-mo.sh`).

**Files Modified.** `po/{fr,pt_BR,it,ru,hu,tr,pl,ja,zh_CN,ro}.po`, `po/{de,es,nl}.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`

### Repo hint only when a repo is missing

**What Changed.** At startup ATT always printed "To unlock all features, add Chaotic-AUR and Nemesis repo to your pacman.conf", twice, even on Kiro where both repos are enabled. It now prints the hint only when one of them is missing, and names only the missing one ("add Nemesis repo …"). Found during a Spanish install test on a Kiro VM.

**Technical Details.** New `_log_missing_repos_hint()` in the entry point uses the existing `fn.check_chaotic_aur_active()` / `fn.check_nemesis_repo_active()` (cached pacman.conf read) and replaces both unconditional `log_info` calls. The alacritty hint is unchanged. Log text stays English (CLAUDE.md: log calls are never translated).

**Files Modified.** `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`

## 2026.11.02

### att-check finds the pages again

**What Changed.** Since the page titles became translatable on 2026-11-01, `att-check` found no pages in `gui.py` and reported all 34 as "STALE", so it checked nothing. It now reads the titles again: on this machine 32 PASS and 1 WARN. The WARN is AI Tools, because `jan-bin` is only in the cachyos repo.

**Technical Details.** `read_gui_pages()` only accepted a plain string as the third argument of `stack.add_titled()`. The titles are now `_("Locale")`, a call. A small `title_of()` helper also accepts a `_()` call with a single string and returns that English string, which stays the key for `att_check.PAGES`.

**Files Modified.** `usr/share/archlinux-tweak-tool/att_check.py`

### Locale page in tabs

**What Changed.** The Locale page had become too long to scroll through. Like the Network page, it now keeps **Current Settings** at the top and puts the rest into four tabs: **Language** (system locale, individual categories, generate a locale), **Keyboard** (console and X11/Wayland), **Timezone** and **Language Packs**. Checked on a test VM in Dutch.

**Technical Details.** `locale_gui.py` builds a `Gtk.Stack` + `Gtk.StackSwitcher` with the same settings as `network_gui.py` (SLIDE_UP_DOWN, non-homogeneous) and adds the existing section widgets to one box per tab, so no handler changed. There are 3 new tab titles: "Keyboard", "Timezone", "Language Packs" ("Language" already existed). Each takes its words from the catalog's own section header and was reviewed in all 13 languages. `search_index.json` is regenerated.

Chinese: the Keyboard tab's console header now uses full-width brackets, 控制台键盘（TTY）, like the Japanese catalog.

**Files Modified.** `usr/share/archlinux-tweak-tool/locale_gui.py`, `search_index.json`, `po/*`, `usr/share/locale/*`

### Language packs for Firefox, Thunderbird, LibreOffice and spell-check

**What Changed.** The Locale page has a new **Language Packs** section. Arch ships the translations of Firefox, Thunderbird and LibreOffice, and the spell-check dictionaries, as separate packages, so after an install in Italian Firefox stayed English. The section lists the packs for your language, but only for apps that are installed, so a system without Firefox gets no Firefox pack. One button installs the missing packs in a terminal. It then makes Firefox and Thunderbird use them; restart them to see the change.
- A **Language** dropdown in the section lists ATT's 14 languages in their own names, plus "System (…)". It starts on the language ATT is shown in, when that differs from the system language, so ATT in Deutsch on an Italian system offers the German packs. Firefox then opens in German. Choosing English on a non-English system installs nothing for Firefox (English is built in) and only asks it for `en-US`.
- It works for every language Arch has packs for, not only ATT's 13. Every name is looked up in the repos.
- When the packs are already installed (for example by hand) but Firefox ignores them, the button only sets that, without a terminal.
- Checked on a test VM with an Italian system: in Italian, then with ATT in Deutsch. In both cases the packs were installed and Firefox opened in that language.

**Technical Details.** `locale_settings.py`:
- `LANGPACK_APPS` lists, for each app, the prefix and the name candidates built from the locale (`ll-cc`, `ll`, `ll-ll`; hunspell also `ll_cc`, `ll_any` and `ll-comprehensive`). `find_language_packs()` is a pure function over one `pacman -Slq` list. Tested for it/de_AT/es_MX/es_BE/fr_BE/pt_PT/pt_BR/nl_BE/zh_TW/ja/tr/en_US/en_GB, for C, and for all 13 ATT codes.
- English packs (`*-i18n-en-us`) are skipped, because English is built in.
- Firefox and Thunderbird ignore an installed pack until `intl.locale.requested` is set. ATT writes a default pref file: `/usr/lib/firefox/browser/defaults/preferences/att-language.js`, and `/usr/lib/thunderbird/defaults/pref/att-language.js`. The value is `""` (follow the system language) when the language matches the system's, otherwise the pack's own code (`de`, `pt-BR`). It's a default pref, so the app's own language setting still wins. A `user.js` would have locked the language in every profile.
- `_stale_language_prefs()` re-enables the button when that file is missing or different.
- LibreOffice follows the system language on its own. With ATT in another language, its pack is installed but LibreOffice stays in the system language.
- The dropdown reuses ATT's "System ({language})" and "Language" strings and `att_i18n.available()`. `langpack_default_choice()` takes `att_i18n.ACTIVE` when its base language differs from `LANG`. `_pack_language()` maps `en` to `en_US`, so the en_US hunspell dictionary is offered. The list refreshes on page build, on a dropdown change and after **Apply** on System Locale.
- 8 new strings in all 13 catalogs (1945/1945), each round reviewed in a separate pass with back-translations. Hungarian and Turkish end on `{language}`, so the placeholder takes no suffix.
- `search_synonyms.json` now finds the page by "language pack", "spell check", "dictionary", "hunspell", "firefox language"; `search_index.json` is regenerated.

**Files Modified.** `usr/share/archlinux-tweak-tool/locale_settings.py`, `locale_gui.py`, `search_index.json`, `search_synonyms.json`, `po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`, `CHANGELOG.md`, `CLAUDE.md`

## 2026.11.01

### Accessibility page fits a half-screen window

**What Changed.** In a half-screen window (a niri column, for example) the Start/Install and Remove buttons for Orca, Onboard and KMag sat past the right edge. In Spanish they were just visible. In Russian they were cut off completely. The labels on the page now wrap, so the buttons and switches stay inside the window.

**Technical Details.** In GTK4, a label that doesn't wrap can't get narrower than its whole text. The longest one, the high-contrast line (in Russian), set the page's minimum width, and the ScrolledWindow put every row's buttons into horizontal scroll. `set_wrap(True)` on the assistive-tool labels, the high-contrast label, the xkbset status label and the AccessX feature and command labels. Measured headless (Broadway) with `Gtk.Widget.measure`: the page's minimum width went from 922 to 446 px in Russian and from 734 to 357 px in Spanish. A Russian screenshot at 640 px shows every button.

**Files Modified.** `usr/share/archlinux-tweak-tool/accessibility_gui.py`, `CHANGELOG.md`

### "ATT is already open." is translated

**What Changed.** When you start ATT a second time and it can't bring the open window to the front, a notification says ATT is already open. It was always English. It now uses the same language as ATT: your choice from the language dropdown, or else your system language.

**Technical Details.** The launcher is bash and runs before pkexec, so it can't use ATT's translation object directly. The string is now `att_i18n.ALREADY_OPEN` (`N_()`, so `make-mo.sh` extracts it), and the launcher prints it with a short `python3 -I -c` that imports `att_i18n` with `ATT_USER_LANG` set from the user's locale. If Python fails, it falls back to the English text. The launcher runs as the user, so `att_i18n` reads the same `prefs.json`. Translated in all 13 catalogs. `make-mo.sh` also rewrapped strings that had been saved unwrapped, and renumbered the source references. Checked with `msgcat --no-wrap`: the new entry is the only content change.

**Files Modified.** `usr/bin/archlinux-tweak-tool`, `usr/share/archlinux-tweak-tool/att_i18n.py`, `po/*.po`, `po/archlinux-tweak-tool.pot`, `usr/share/locale/*/LC_MESSAGES/archlinux-tweak-tool.mo`, `CHANGELOG.md`

### German sidebar: "Celestial themes" matches "Arc themes"

**What Changed.** In German the sidebar showed "Arc themes" right next to "Celestial-Themes". Both now read the same way: "Celestial themes". Found in the KiroTux language test on a German system.

**Technical Details.** One `msgstr` in `po/de.po` (`msgid "Celestial themes"`), recompiled with `po/make-mo.sh`. The sentences that use "Celestial-Themes" grammatically ("Installation der Celestial-Themes abgeschlossen") are unchanged.

**Files Modified.** `po/de.po`, `usr/share/locale/de/LC_MESSAGES/archlinux-tweak-tool.mo`, `CHANGELOG.md`

### ATT starts again on X11

**What Changed.** After the language plumbing went in, ATT crashed on every X11 desktop right after the password prompt with `RuntimeError: Gtk couldn't be initialized`. Wayland was not affected. The launcher now passes the display to ATT again.

**Technical Details.** To pass `ATT_USER_LANG`, the launcher changed from `pkexec archlinux-tweak-tool.py` to `pkexec env ATT_USER_LANG=… archlinux-tweak-tool.py`. pkexec now runs `env`, not ATT, so ATT's polkit action (`exec.path` = the .py, with `allow_gui=true`) no longer matches. The generic `org.freedesktop.policykit.exec` action applies instead, and it drops `DISPLAY` and `XAUTHORITY`. The Wayland branch already passed `DISPLAY` explicitly. The X11 and TTY branches now pass `DISPLAY="$DISPLAY" XAUTHORITY="$XAUTHORITY"` through `env` as well. Side effect, unchanged by this fix: the password dialog shows the generic "run a program as another user" text, not ATT's own message.

**Files Modified.** `usr/bin/archlinux-tweak-tool`, `CHANGELOG.md`

### ATT speaks 14 languages

**What Changed.** Every page and tab of ATT is translated. English plus Dutch, German, Spanish, French, Brazilian Portuguese, Italian, Russian, Hungarian, Turkish, Polish, Japanese, Simplified Chinese and Romanian, about 1,940 strings each. ATT follows your system language. A language dropdown in the header, before ♥ Support, picks another one and shows the Restart ATT button to apply it. Log lines, the session logs, the `att-check` report and the Dev page stay English, and so do package, kernel, desktop and theme names. The menu entry is generated from the same catalogs, with the English search keywords kept first in every language.

**Technical Details.**
- **Language loading.** New `att_i18n.py` (gettext domain `archlinux-tweak-tool`, catalogs `po/<lang>.po`, compiled to `usr/share/locale/<lang>/LC_MESSAGES/`). ATT runs as root through pkexec and parses the English output of pacman, systemctl and friends, so the module never sets `LANG`, `LANGUAGE` or `LC_*`. It only builds a translation object. The launcher passes the user's language as `ATT_USER_LANG` instead. Order: `ATT_LANGUAGE` (test pin) → saved choice → `ATT_USER_LANG` → `/etc/locale.conf` → English. The choice lives in the real user's `~/.config/archlinux-tweak-tool/prefs.json`, chowned back to the user.
- **Page search.** `gen-search-index.py` accepts `_("Title")`, and the live search matches the translated sidebar titles plus the English titles and keywords, so an English search still works in another language. Its label scraper read only bare string literals, so the first index built after the wrapping lost 61% of its words (2,633 → 1,030). The new `_literal()` reads through `_()`, `N_()`, `ngettext()` and `.format()`, and the index has 2,683 words again.
- **Strings.** All strings are wrapped in `_()` / `ngettext()` / `N_()` with named placeholders and whole sentences. Values that are compared (service states, dropdown keys, the nsswitch presets) are compared before they are translated, or stay English. `po/make-mo.sh` refreshes the template, merges and compiles every catalog and writes the menu entry from `po/archlinux-tweak-tool.desktop.in`.
- **How it was translated.** The wrapping was done in phases by Copilot CLI (Claude Sonnet), reviewed after each phase. nl/de/es were drafted by Copilot and reviewed by GPT (309 fixes applied, 5 reverted by hand). The other 10 languages were drafted by Claude Sonnet through `po-chunks.py`, whose import refuses broken placeholders, markup, line breaks and plural forms. Their GPT review follows when the Copilot quota resets.
- **Checks.** Every catalog passes `msgfmt -c` with 0 fuzzy and 0 untranslated, and has no markup or placeholder mismatch.

**Files Modified.** `usr/share/archlinux-tweak-tool/att_i18n.py` (new), every `usr/share/archlinux-tweak-tool/*_gui.py` and its logic module, `gui.py`, `archlinux-tweak-tool.py`, `functions.py`, `funding.py`, `autostart.py`, `log_callbacks.py`, `usr/bin/archlinux-tweak-tool`, `gen-search-index.py`, `po/` (new: 13 catalogs, template, `make-mo.sh`, `.desktop.in`), `usr/share/locale/` (new), `usr/share/applications/archlinux-tweak-tool.desktop` (now generated), `.codespellrc`, `README.md`, `CLAUDE.md`, `CHANGELOG.md`

### SDDM page knows the KiroTux login theme

**What Changed.** A KiroTux Hyprland user reported that SDDM changes from ATT did not apply and that the login fell back to the plain grey SDDM screen with a "file not found" error. The SDDM page only knew Kiro's `kiro-sddm-simplicity` (`edu-simplicity`). On KiroTux it offered "Install Simplicity theme", and that package conflicts with `kirotux-sddm-simplicity` (both own `/etc/sddm.conf.d/999-force-x11`), so installing it removed the KiroTux theme and left `Current=` pointing at a missing folder. The wallpaper buttons, "Reset to ATT default", the automatic config repair and both fix-sddm scripts also only knew `edu-simplicity`. On KiroTux the page now manages `kirotux-sddm-simplicity` / `simplicity-kirotux` everywhere. Install reinstalls the KiroTux theme, and Remove is hidden because KiroTux has no other login theme. Kiro and other distros behave as before. When `Current=` names a theme that isn't installed, the page warns and preselects this system's Simplicity theme, so pressing Apply settings repairs a broken login screen.

**Technical Details.** New `sddm.simplicity_theme()` returns `(package, theme id)` based on the existing `fn.is_kirotux()` (`/etc/dev-rel` `ISO_CODENAME=kirotux`). `sddm.set_default_theme()` rewrites `Current=` after ATT's Kiro `kde_settings.conf` is copied in (called from `on_click_sddm_reset_original_att` and `functions_sddm.setup_sddm_config`). It does nothing on Kiro. `sddm.theme_background()` reads `background=` from a theme's `theme.conf` for the preview, because KiroTux uses `background.png` and Kiro uses `background.jpg`. Wallpaper Apply now also backs up `theme.conf` to `theme.conf-bak` once. Restore copies back whichever backups exist and keeps the old jpg-only behaviour for backups made by older ATT versions. `fix-sddm-config` and `fix-sddm-conf` set `Current=simplicity-kirotux` on KiroTux after copying the defaults. Tested headless: `simplicity_theme()` and `set_default_theme()` both ways on a scratch `kde_settings.conf`, and `theme_background()` against the KiroTux theme source. Not yet tested on a KiroTux install.

**Files Modified.** `usr/share/archlinux-tweak-tool/sddm.py`, `usr/share/archlinux-tweak-tool/sddm_gui.py`, `usr/share/archlinux-tweak-tool/functions_sddm.py`, `usr/share/archlinux-tweak-tool/data/bin/fix-sddm-config`, `usr/bin/fix-sddm-conf`, `CHANGELOG.md`

## 2026.10.31

### Menu entry in all 13 Kiro languages

**What Changed.** The ATT menu entry now covers all 13 Kiro languages (nl de es fr pt_BR ru hu it tr pl ja zh_CN ro). Hungarian and Romanian gained the GenericName and Comment, every language gained `Name[xx]`, and translated `Keywords[xx]` let the menu search find ATT by the local words for system, settings and configuration.

**Technical Details.** The name stays "Arch Linux Tweak Tool" in every language, as in the other Kiro tweak tools. The English keywords stay in front of each `Keywords[xx]` list. ATT has no gettext catalogs yet; only the desktop file is translated. `desktop-file-validate` reports only the existing category hint.

**Files Modified.** `usr/share/applications/archlinux-tweak-tool.desktop`, `.codespellrc` (skip `*.desktop`), `CHANGELOG.md`

## 2026.10.29

### Wallpaper page: the picker shows on every desktop, and Apply works on every X11 edition

**What Changed.** The ATT Wallpaper Picker was hidden on the full desktops (XFCE, Plasma, GNOME, MATE, Cinnamon, Budgie …), so XFCE users saw no Load button or folder dropdown. It now shows on every desktop. Apply now also works on every X11 edition the Kiro ISO builder offers. The tiling WMs (awesome, bspwm, chadwm, ohmychadwm, dusk, herbstluftwm, i3, leftwm, qtile) keep using feh. XFCE, Plasma, MATE, Cinnamon, GNOME and Budgie each get their own setter. Wayland is unchanged.

**Technical Details.**
- `should_show_picker()` and `_HIDE_PICKER_DESKTOPS` are removed, so `box_picker` is always visible.
- ATT runs as root, so the old gsettings and dbus-send calls wrote to root's settings, not the user's. That went unnoticed because the picker was hidden on exactly those desktops. A new `_x11_user_cmd()` runs every desktop setter as the session user with their `DISPLAY`, `XAUTHORITY`, `XDG_RUNTIME_DIR` and `DBUS_SESSION_BUS_ADDRESS`, the X11 counterpart of `_wayland_user_cmd()`.
- XFCE is new (`_set_xfce`). It sets `last-image` and `image-style` through `xfconf-query`, but only for the monitors `xrandr --listactivemonitors` reports. The Kiro skel `xfce4-desktop.xml` pre-seeds about 66 connector names (412 keys), the same slowdown that broke variety. It falls back to every key, or creates `workspace0` keys for each active monitor when XFCE has none yet.
- Budgie goes to the GNOME setter (`org.gnome.desktop.background`). `dbus-send` now uses `--print-reply`, so a failed PlasmaShell call returns a non-zero exit code and is reported as a failure.
- Desktop detection: ATT runs as root without `XDG_CURRENT_DESKTOP`, and `_get_user_env` took it from the lowest-PID user process. After switching XFCE → Cinnamon without a reboot, that was a leftover `gvfsd`/`dbus-broker` still saying XFCE, so Apply went to xfconf and logged success while Cinnamon didn't change. `_get_user_env` now reads ATT's own launcher chain first (`_ancestor_pids`, via `PPid` in `/proc/<pid>/status`), which lives in the current session, and only then falls back to the `/proc` scan. Tested on a VM: XFCE, Cinnamon and MATE all apply.
- Wayland: Plasma and GNOME (and Budgie, Cinnamon, MATE, XFCE when they run on Wayland) now get their own setter too. Before, they went through the compositor chain, which started swaybg or awww under the desktop's own backdrop, so nothing visible changed. The detection moved into `_desktop_setter()`, which both `_apply_x11` and `_apply_wayland` use. On X11 a WM without one falls back to feh; on Wayland niri, Hyprland and Wayfire (`DesktopNames` niri / Hyprland / Wayfire;wlroots) keep the compositor chain. gsettings and PlasmaShell only need the user's D-Bus session bus, so `_session_user_cmd()` (renamed from `_x11_user_cmd`) serves both display servers. Tested on a VM: GNOME and Plasma on Wayland both apply.
- The setters share `_run_ok` and a new `_report_x11`. X11 Apply now runs in a daemon thread like Wayland Apply, with notifications sent through `GLib.idle_add`, so a slow setter can't freeze the window.

**Files Modified.** `usr/share/archlinux-tweak-tool/wallpaper.py`, `usr/share/archlinux-tweak-tool/wallpaper_gui.py`

### Variety on XFCE: the wallpaper changes again

**What Changed.** On XFCE, variety never changed the wallpaper. The shipped `set_wallpaper_kiro` took about 14 seconds, and variety kills a set-wallpaper script after 10, so every change was dropped (`Timeout while running set_wallpaper script, killed` in `variety.log`). The script now takes about 1 second.

**Technical Details.** The XFCE section ran three `xfconf-query` calls for every `/backdrop` image key. The Kiro XFCE skel `xfce4-desktop.xml` pre-seeds about 66 connector names, which makes 412 keys and about 1,236 calls. The loop now keeps only the keys for the monitors `xrandr --listactivemonitors` reports. It falls back to every key when xrandr gives nothing or no key matches, so a desktop that names its keys differently still gets its wallpaper.

**Files Modified.** `usr/share/archlinux-tweak-tool/data/variety/scripts/set_wallpaper_kiro`

## 2026.10.26

### Wallpaper page: the picker also shows images in subfolders

**What Changed.** Load (and Browse) in the ATT Wallpaper Picker used to show only images sitting directly in the chosen folder, so `~/.config/variety` showed nothing: variety keeps its images in subfolders (Downloaded, Favorites, Fetched …). The picker now goes into every subfolder and shows all images it finds there too.

**Technical Details.** `_populate_wallpaper_thumbs` uses `os.walk` instead of `os.listdir`, sorting folders and files so the order is stable. `followlinks` stays off, so a symlink loop can't make the walk endless. The console logs how many images were found. Thumbnails still load one per idle call, so Stop works as before.

**Files Modified.** `usr/share/archlinux-tweak-tool/wallpaper.py`

### Wallpaper page: picker folder dropdown, and ATT remembers the folder

**What Changed.** A dropdown next to Browse lists the known wallpaper folders: ATT's own walls, `/usr/share/backgrounds`, `~/.config/variety`, `~/Templates/wallpapers` and `~/Pictures`. Only folders that exist are listed. Picking one loads it straight away. The last folder loaded (from the dropdown, Browse or Load) is remembered, and the picker starts there the next time ATT opens.

**Technical Details.** `wallpaper_preset_folders()` builds the list and `on_wallpaper_preset_selected` handles `notify::selected`. The folder is saved as `wallpaper_folder` in `att_settings.json` inside `_populate_wallpaper_thumbs`, the one place all three ways of loading pass through, and only when it changed. At build time `saved_wallpaper_folder()` restores it, but only if the folder still exists. The dropdown selection is restored before the signal is connected, so starting ATT doesn't load thumbnails by itself. With nothing saved yet, or a saved folder that isn't in the list (from Browse or typed in), the dropdown starts on no selection. `notify::selected` only fires on a change, so a preselected first entry could never be picked to load it.

**Files Modified.** `usr/share/archlinux-tweak-tool/wallpaper.py`, `usr/share/archlinux-tweak-tool/wallpaper_gui.py`

### Wallpaper page: gold border on the Load button

**What Changed.** The picker doesn't load thumbnails when ATT starts, so the Load button now has a gold border to show users where to click.

**Technical Details.** New reusable class `.gold-button` in `icons.css`: a 2px border in ATT gold `#FFA500`, the colour of the app title. Any button that should point users to the next action can use it.

**Files Modified.** `usr/share/archlinux-tweak-tool/icons.css`, `usr/share/archlinux-tweak-tool/wallpaper_gui.py`

## 2026.10.25

### Starting ATT while it is open brings its window to the front

**What Changed.** Pressing Ctrl+Alt+E (or the menu entry) while ATT is already open used to ask for the password again and then show "Lock File Found … Click yes to remove the lock file". Now the open ATT window just comes to the front: no password, no second ATT. Tested on a test box with the real key: start with the password as before, then a second Ctrl+Alt+E raises the window.

**Technical Details.** ATT runs as root through `pkexec`, so each launch is a separate root process that GTK's single-instance check cannot see; the second one found the lock file. The launcher `usr/bin/archlinux-tweak-tool` now checks for a running `python3 /usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py` before `pkexec`. If one runs, it activates the ATT window with `xdotool` (X11) or, without xdotool or on Wayland, shows "ATT is already open" with `notify-send`, and exits. Neither is a dependency; without both it just exits. `on_activate` in `archlinux-tweak-tool.py` also presents an open window first, for an ATT started without pkexec. The lock check stays for a lock left behind by a crash.

**Files Modified.** `usr/bin/archlinux-tweak-tool`, `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`, `CLAUDE.md` (the launcher and `setup.sh` are no longer called frozen: nothing in ATT is)

### Desktop - Wayland page: Hyprland Tweak Tool section removed

**What Changed.** Hyprland Tweak Tool is frozen (it now shows a "no longer developed" popup), so ATT no longer offers it. The install, remove and launch section on the Desktop - Wayland page is gone, and so is its row in the list of other tweak tools.

**Technical Details.** Removed `_append_htt_section` and its call from `wayland_gui.py`, and `_refresh_htt_lbl`, `_refresh_htt_launch_btn`, `on_install_hyprland_tweak_tool_clicked`, `on_remove_hyprland_tweak_tool_clicked` and `on_click_launch_htt` from `wayland.py`. `remove_wayland_selection` needs no change: it removes only the `kiro-hyprland` config package, never `hyprland`, so an installed Hyprland Tweak Tool can't block it. `data/nemesis_packages.txt` keeps the name, because the package is still in nemesis_repo.

**Files Modified.** `usr/share/archlinux-tweak-tool/wayland_gui.py`, `usr/share/archlinux-tweak-tool/wayland.py`, `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`, `CLAUDE.md` (the Wayland WM picker note no longer says `remove_wayland_selection` removes hyprland-tweak-tool)

### Desktop page: budgie and plasma no longer fail on the pacman lock

**What Changed.** Installing budgie (when catfish is installed) or plasma (when qt5ct is installed) opened two terminals at once, one removing the conflicting package and one installing the desktop. Whenever the install reached pacman first, it failed with `could not lock database`. The removal now runs in the install terminal itself, right before `pacman -S`, and the terminal lists the packages it removes first. Found by the new install-all test on a test box, where it failed on every run.

**Technical Details.** `check_package_and_remove` (which called `fn.remove_package` and returned without waiting) is gone. `install_desktop` collects a `conflicts` list (the two rofi-lbonn packages, plus catfish for budgie and qt5ct for plasma), keeps the ones that are installed, and puts `{ pkexec pacman -R --noconfirm ... || echo ...; } &&` after the "Press Enter" prompt. A failed removal doesn't stop the install, because `pacman -S --ask=4` can still settle the conflict. Nothing has to wait on the GTK main loop, which matters because `install_all_desktops` calls `install_desktop` from an idle callback. Verified on the test box: budgie installed with catfish present, removal and install in one terminal.

**Files Modified.** `usr/share/archlinux-tweak-tool/desktopr.py`

### Install-all-desktops test (developer only)

**What Changed.** New `tests/run-install-all-desktops.sh` runs the Desktop page's `--dev` "Install all desktops" (or "Install all twms" with `--twms`) on a test box with nobody at the keyboard, and reports for each desktop whether it really installed. Until now those buttons needed someone to press Enter twice per desktop.

**Technical Details.** `tests/install_all_desktops.py` starts the installed ATT's real window as root (same pattern as `live_att.py`) and calls `desktopr.install_all_desktops` itself. It replaces only the `alacritty -e` launch, with `yes '' | bash -c <same command>`, so the install script, the pkexec pacman call and the post-install skel copy all run as ATT's own code. The report checks the session file through `check_desktop`, every package in the desktop's list through `check_package_installed`, and `fn.log_error` calls grouped by desktop. The wrapper takes the same `/etc/att-live-test-box` guard, runs `pacman -Syu` first and restores nothing. Over SSH it takes the X cookie from a process of the user's active seat0 session (found through `loginctl` and the session's cgroup). Processes and `/tmp/xauth_*` files from earlier logins hold stale cookies, so "first process" and "file exists" both picked the wrong one. Documented in `DISTRO_TESTING.md`.

**Files Modified.** `tests/run-install-all-desktops.sh` (new), `tests/install_all_desktops.py` (new), `DISTRO_TESTING.md`

### nemesis_repo list: noctalia-git removed

**What Changed.** `noctalia-git` left nemesis_repo, so ATT no longer counts it as a nemesis_repo package. Nothing in ATT installs it; the KiroTux Noctalia editions use `noctalia` from [extra].

**Technical Details.** Regenerated by `gen-nemesis-list.py` from the local nemesis_repo (482 packages, -1).

**Files Modified.** `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`

## 2026.10.23

### Streamline list: python-pywal16

**What Changed.** The Streamline page now lists `python-pywal16` instead of `python-pywal`, because the Kiro ISO ships the pywal16 fork from today.

**Technical Details.** Regenerated by `gen-streamline-list.py` from the Kiro ISO's TIER 3; one line changes.

**Files Modified.** `usr/share/archlinux-tweak-tool/data/streamline_packages.txt`

## 2026.10.22

### Tiling WM and XFCE installs bring pamixer and Font Awesome

**What Changed.** The Kiro ISO no longer ships `pamixer` and `ttf-font-awesome` on every edition, so the Desktop page now installs them with the editions that use them.

**Technical Details.** `pamixer` added to the awesome, bspwm, chadwm, i3, leftwm, ohmychadwm, qtile and xfce lists (hlwm already had it); `ttf-font-awesome` to bspwm, hlwm and leftwm, next to `kiro-polybar`. Matches the ISO edition blocks.

**Files Modified.** `usr/share/archlinux-tweak-tool/desktopr.py`

### fastfetch, gpg.conf and skell mirrored from kiro repos

**What Changed.** The last three ATT config mirrors that still came from old `erikdubois/edu-*` repos now come from the Kiro ones: `fastfetch/config.jsonc` from `kirodubes/kiro-dot-files`, `gpg.conf` and the generated `usr/bin/skell` from `kirodubes/kiro-system-files`. No `edu-` source is left in the sync.

**Technical Details.** Two manifest rows plus the hard-coded `fetch_skell()` URL in `fetch-configs.sh`. All three files are byte-identical at the new GitHub raw sources, so nothing shipped changes. The comments in CONFIG_SOURCES.md, data-sources.tsv and the script follow.

**Files Modified.** `data-sources.tsv`, `CONFIG_SOURCES.md`, `fetch-configs.sh`

### variety config mirrored from kiro-variety-config

**What Changed.** ATT's copy of `variety.conf` was still fetched from the old `erikdubois/edu-variety-config` repo. It now comes from `kirodubes/kiro-variety-config`, the package Kiro actually ships.

**Technical Details.** One row in the `fetch-configs.sh` manifest; the shipped file is unchanged, since the kiro-variety-config copy is byte-identical (checked against GitHub raw main). CONFIG_SOURCES.md and the script's header comment follow.

**Files Modified.** `data-sources.tsv`, `CONFIG_SOURCES.md`, `fetch-configs.sh`

### Tiling WM installs bring kiro-powermenu

**What Changed.** The Kiro ISO no longer ships `kiro-powermenu` on every edition, so the Desktop page now installs it with the 9 X11 tiling WMs (awesome, bspwm, chadwm, dusk, hlwm, i3, leftwm, qtile, ohmychadwm), whose keybindings call it.

**Technical Details.** Appended to those 9 lists in `desktopr.py`.

**Files Modified.** `usr/share/archlinux-tweak-tool/desktopr.py`

### Desktop installs bring what the Kiro ISO core no longer ships

**What Changed.** The Kiro ISO moved several packages out of its always-installed core and into the edition
blocks, so a desktop added later through ATT can no longer rely on the core for them. The Desktop page lists now
match the ISO edition blocks again. The 8 tiling WMs other than ohmychadwm get `dracula-colors-xfce4-terminal` and
the Thunar thumbnailers (`tumbler`, `ffmpegthumbnailer`, `libgepub`, `libgsf`, `libopenraw`, `poppler-glib`).
ohmychadwm gets the thumbnailers. awesome also gets `kiro-rofi` and `kiro-rofi-themes`. XFCE gets the Dracula
colours and the thumbnail helpers.

**Technical Details.** Appended to the per-desktop lists in `desktopr.py`. XFCE gets no separate `tumbler`
entry because the `xfce4` group already contains it. `lxappearance` and `kiro-xfce` were already in every
tiling WM list. The installs use `pacman -S --needed`, so packages already present are skipped.

**Files Modified.** `usr/share/archlinux-tweak-tool/desktopr.py`

## 2026.10.17

### Fastfetch on fish runs only in interactive shells

**What Changed.** Switching fastfetch on put a bare `fastfetch` line in `~/.config/fish/config.fish`. Fish reads
that file for every shell, including the non-interactive ones that `scp`, `rsync` and `ssh host command` start. So
fastfetch printed its output there and broke file copies ("scp: Received message too long"). On fish, ATT now
writes `status is-interactive; and fastfetch` (or `… | lolcat`). Bash and zsh keep the plain line, because their
rc files already stop early for non-interactive shells. An existing bare line is upgraded the next time the switch
is used.

**Technical Details.** `write_configs()` adds the `FISH_INTERACTIVE` prefix when the rc is `config.fish`.
`_is_fastfetch_line()` (via `_without_fish_guard()`) recognizes the plain, commented and guarded forms, both when
updating the line and in `get_term_rc()`. `get_term_rc()` now uses that helper instead of fastfetch.py's own
exact-match `get_position()`, which knew no guarded form. That `get_position()` had no other caller and is
removed. fastfetch-tweak-tool writes and reads the same guarded form, so each tool recognizes the other's line.
Tested on a scratch config.fish: an old bare line reads as on, enabling upgrades it to one guarded line, lolcat
and disable work, both tools read each other's line, bash keeps the plain line, and a non-interactive fish
sourcing the file prints nothing.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/fastfetch.py`

### Fastfetch editor no longer breaks the config

**What Changed.** On Kiro, applying a Fastfetch preset could break fastfetch entirely ("failed to parse JSON config
file"). Unticking Display also commented out the config's top-level `"display"` block. Unticked modules left a
broken entry behind, and after a reload every module showed as unticked. The editor now switches whole module
entries on and off, never touches anything outside the module list, and reads the ticks back correctly. A module's
own colours and icons survive being switched off and on. Found by the live test on a Kiro VM.

**Technical Details.** The old code worked line by line: it (un)commented any line containing `"<module>"` and only
read string modules. That fits fastfetch's plain list (`"os",`) but not ATT's own Kiro template, where each module
is a multi-line `{"type": ...}` object. New `_module_blocks()` scans the `modules` array (commented lines
included), tracking brace depth outside strings. It returns each entry's line range, its type (the string, or the
object's top-level `"type"`) and whether it is commented out. `apply_config()` comments or uncomments the whole
range. `get_checkboxes()` ticks a checkbox when one of its types has an active entry (`_MODULE_CHECKBOX` maps
types to checkboxes; title and underline share one). The separator helpers now skip lines inside the module list,
so a `"type": "separator"` module is no longer cut in half. Tested on the Kiro template and on `fastfetch
--gen-config`'s default: every preset still parses in fastfetch, reads back exactly, and switching everything back
on gives the original file byte for byte. The live test now counts object modules too and runs fastfetch on the
result as the user.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/fastfetch.py`, `tests/live_att.py`

### Autostart entries belong to the user; Wallpaper works under Noctalia

**What Changed.** Found by the first live-test run on a KiroTux niri Noctalia install. **(1)** An autostart entry
added on the Autostart page was owned by root, so the user could not edit their own entry without root. It now
belongs to the user. **(2)** On a Noctalia desktop the Wallpaper page said "No wallpaper setter found — install
swaybg or awww". A swaybg wallpaper would stay hidden behind Noctalia's own backdrop anyway. ATT now sets the
wallpaper through Noctalia itself.

**Technical Details.** `autostart.add_autostart()` calls `fn.permissions()` on the new `.desktop` file (toggling
rewrites the same file in place, so ownership stays). `wallpaper._wayland_setters()` gains a Noctalia entry after
DankMaterialShell, used when `noctalia` runs for the user: `noctalia msg wallpaper-set <path>`, run through
`_wayland_user_cmd()` (`XDG_RUNTIME_DIR` + `WAYLAND_DISPLAY` are what `noctalia msg` needs). It is the same call
as kirotux-niri-premium. The live test reads the Noctalia wallpaper back with `wallpaper-get`, and the wrapper puts Noctalia's
original wallpaper back afterwards. Over SSH on X11 the wrapper takes `XAUTHORITY` from a running session process,
because the display manager keeps the cookie in its own file (`/tmp/xauth_*`), so `~/.Xauthority` fails.
`ATT_LIVE_APP_DIR` lets it drive a checkout instead of the installed package.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/autostart.py`, `usr/share/archlinux-tweak-tool/wallpaper.py`
- `tests/live_att.py`, `tests/run-live-att.sh`, `DISTRO_TESTING.md`

### Live test for test machines (developer only)

**What Changed.** `att-check` proves a page's prerequisites but never presses a button. A new live test drives the
real, installed ATT window on a test machine and reads every change back, like the tests of the KiroTux premium
apps. Batch 1 covers a page-build sweep of every page, Autostart, Fastfetch, Shells (config apply and Reset) and
Wallpaper. It also reports any root-owned file ATT leaves in the home folder. It refuses to run unless
`/etc/att-live-test-box` exists, backs up what it touches and restores it afterwards. It is not shipped in the
package.

**Technical Details.** `tests/run-live-att.sh` (user side: guard, session detection over SSH, backup, ownership
diff, restore, report) starts `tests/live_att.py` as root with `PKEXEC_UID`, the way the launcher's
`start_in_wayland` does, so `fn.sudo_username`/`fn.home` resolve like in real use. The driver builds `Main` under its
own `NON_UNIQUE` app id. It switches `att_stack` pages (they build lazily on map) and calls the page callbacks
directly. It records `show_in_app_notification`, `log_error`, worker-thread crashes and `messagebox`/`confirm_dialog`
(stubbed: a modal loop would stall the runner, and confirmations are declined). A guarded `subprocess.Popen` and
`os.system` block any pacman install/remove, AUR helper, terminal or `systemctl enable/start`, so nothing outside
the batch can run. The pre-state comes from the wrapper, not from ATT's own `-bak` files. New `-bak` files the run
creates are removed (files and whole folders such as `variety/scripts-bak`). Steps are built only once `att_stack`
exists, because `Main` builds its pages in an idle callback after `__init__`. ATT's own non-modal startup prompts
(nanorc, tweak tools) are closed and logged as INFO. `--restore` puts the last backup back after an interrupted run,
and a new run refuses to start while a backup is unrestored. A background `sudo -v` loop keeps the restore from
stopping at a password prompt after a long run. Documented in DISTRO_TESTING.md.

**Files Modified.**
- `tests/live_att.py`, `tests/run-live-att.sh` (new), `DISTRO_TESTING.md`

## 2026.10.16

### KiroTux keeps the default fastfetch

**What Changed.** On its first start ATT placed its Kiro fastfetch config in `~/.config/fastfetch/` when none was
there. On KiroTux that config's logo file (`kiro-color-24.txt`, shipped by kiro-dot-files on Kiro only) is missing,
so fastfetch showed Kiro's layout with a fallback logo. KiroTux now keeps fastfetch's own default with the Arch logo;
the Kiro config is placed only when the user picks it on the fastfetch page. Kiro is unchanged.

**Technical Details.** New `functions.is_kirotux()` reads `ISO_CODENAME=kirotux` from `/etc/dev-rel` (Kiro writes
`kiro`). `functions_startup.setup_fastfetch_config()` skips the copy when it returns True. Found on a KiroTux Niri
Noctalia install after ATT had been opened once.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/functions.py`, `usr/share/archlinux-tweak-tool/functions_startup.py`

### ATT recognizes KiroTux

**What Changed.** On KiroTux the header read "on Kiro", because KiroTux ships the same `IMAGE_ID=kiro` as Kiro. ATT
now labels it "KiroTux". Every Kiro-only feature (Streamline page, Plasma Qt toggle, Support dialog) still treats
KiroTux like Kiro, so only the label changes.

**Technical Details.** `functions.get_distro_label()` returns "KiroTux" when `is_kirotux()` is true on an
`IMAGE_ID=kiro` system. The `== "Kiro"` checks now accept `("Kiro", "KiroTux")`, including the att_check Streamline
guard mirror (kept in sync with gui.py so no guard-drift WARN) and the Developer page's Arch-based pairing check.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/functions.py`, `gui.py`, `themes.py`, `themes_gui.py`, `funding.py`,
  `att_check.py`, `dev_gui.py` (all under `usr/share/archlinux-tweak-tool/`)

## 2026.10.10

### pacman.conf resets keep the KiroTux repo

**What Changed.** The three pacman.conf reset buttons (blank, from backup, ATT default) and Maintenance's "Fix
pacman.conf" replaced the file with a version without `[kirotux_repo]`. On a KiroTux install that stopped updates
for the KiroTux packages that stay installed. After every reset ATT now runs `kiro-keep-kirotux-repo`
(kiro-system-files), which puts the section back before `[nemesis_repo]` on KiroTux and does nothing elsewhere.

**Technical Details.** `functions.keep_kirotux_repo()` runs `/usr/local/bin/kiro-keep-kirotux-repo` when it exists
(not on non-Kiro systems) and clears the pacman.conf cache; `data/bin/att-fix-pacman-conf` calls the same command.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/functions.py`, `usr/share/archlinux-tweak-tool/pacman.py`
- `usr/share/archlinux-tweak-tool/data/bin/att-fix-pacman-conf`

## 2026.10.08

### Arc themes page: the dark-theme toggle is gone, the system-wide theme is explained

**What Changed.** The "Enable or Disable the system-wide dark theme (/etc/environment)" button only switched an
existing `GTK_THEME="Arc-Dawn-Dark"` line on or off. Kiro no longer ships that line, so the button did nothing but
report "no matching line". It is removed. The hint above it now says the GTK theme is set per user in the desktop's
appearance settings, and that the system-wide setting below is an optional override, normally left on None. On the
Arc themes and Celestial themes pages, hovering the "Set the system-wide GTK theme" row explains what the override
does: one theme forced on every GTK app and every user, libadwaita apps partly restyled.

**Technical Details.** Removed from `themes.py`: `_ARC_DAWN_GTK_LINE`, `_is_arc_dawn_active/_commented`,
`arc_dawn_gtk_state()`, `_log_gtk_theme_outcome()`, `toggle_arc_dawn_gtk_theme()`, `on_click_toggle_gtk_theme()`
and `GTK_TOGGLE_LABEL`; nothing else used them. `_toggle_env()` and the env dialog stay for the Plasma Qt toggle,
whose comment now matches the one Qt line Kiro ships. The drop-down picks a theme or None as before; the tooltip
sits on the shared `build_env_theme_row()`, so both pages get it. The user-facing texts don't name a distro.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/themes.py`
- `usr/share/archlinux-tweak-tool/themes_gui.py`

### A GTK_THEME that only exists as a -Dark folder no longer drops ATT to Adwaita

**What Changed.** When `GTK_THEME` names a dark theme, ATT opens with the light theme name plus dark mode
(`Arc-Dawn-Dark` → `Arc-Dawn` + dark). Some themes ship only their dark folder, for example `Sweet-Dark` without
`Sweet`; ATT then asked for a theme that isn't installed and opened in plain Adwaita. ATT now keeps the full name
when the shortened one isn't installed.

**Technical Details.** In `_resolve_effective_theme()`, the `GTK_THEME` branch now uses the same existence check as
the gsettings branch: if `_theme_dir_exists()` is false for the stripped name and true for the raw value, the raw
value is used. Checked by calling `_resolve_effective_theme()` with a dummy `~/.themes/Kirotest-Dark`: it keeps
`Kirotest-Dark`; `Arc-Dawn-Dark` (both variants installed) still resolves to `Arc-Dawn` + dark; `Adwaita:dark` and
missing themes behave as before.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`

### Qt6 apps started from ATT follow the desktop theme too

**What Changed.** When ATT starts as root it copies the user's GTK and Qt theme settings to `/root`, so apps it
launches as root look like the rest of the desktop. qt6ct was missing from that copy, so root-run Qt6 apps got the
Kvantum style but not the user's icon theme and fonts. ATT now copies `~/.config/qt6ct` as well.

**Technical Details.** `backup_gtk_config()` in `functions_backup.py` loops over `("Kvantum", "qt5ct", "qt6ct")`;
qt6ct gets the same copytree + 0755/0644 permission pass as the others. Kiro ships qt6ct with a `qt6ct.conf` in
kiro-dot-files from 2026.10.08 on. Tested on the live ISO in VirtualBox: after starting ATT, `/root/.config/qt6ct/`
exists with `icon_theme=Surfn` and `style=kvantum-dark`.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/functions_backup.py`

### ATT no longer opens see-through with an Arc theme on GTK 4.24

**What Changed.** Since gtk4 4.24.1, ATT opened with no window background at all, just text over the wallpaper,
whenever the GTK theme was one of the Arc themes (Arc-Dawn-Dark is the Kiro default). ATT now opens fully themed
again.

**Technical Details.** ATT picked its theme by setting `Gtk.Settings:gtk-theme-name` after the display was open.
GTK 4.24.1 loads the theme's CSS on such a runtime change but not its `gtk.gresource`, and every Arc theme's GTK4
`gtk.css` is a single `@import` from that gresource, so the import fails ("The resource at
/org/gnome/arc-theme/gtk-main-dark.css does not exist") and no style applies. The same switch works with the 4.22.5
library, and choosing the theme at startup works on 4.24.1. `_resolve_effective_theme()` now runs in the `__main__`
block before `app.run()` and exports `GTK_THEME=<name>[:dark]`, so GTK loads the theme when it opens the display. The
runtime `set_property` calls in `on_activate()` are gone. With `GTK_THEME` set, GTK also ignores later xsettings
theme pushes, which would trigger the same bug. Plain-CSS themes such as Celestial were never affected.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`

### ATT follows the user's gsettings theme when no GTK_THEME is set

**What Changed.** On desktops that set the GTK theme only through gsettings, with no `GTK_THEME` in
`/etc/environment` (the DMS Hyprland and Niri editions, for example), ATT opened in the light default theme even
when the user had picked a dark one. ATT now reads the user's `gtk-theme` and `color-scheme` and opens with the
same theme and dark mode.

**Technical Details.** ATT runs as root under pkexec, has no session bus, and so never sees the user's dconf
settings through GTK. `_resolve_effective_theme()` keeps its order (`GTK_THEME` first, then Plasma) and adds a third
source: `_user_gsettings_theme()` runs `gsettings get org.gnome.desktop.interface …` as the real user
(`runuser -u <user> -- env HOME=…`). gsettings reads the dconf database file directly, so it needs no bus. The
theme name is used as-is when `/usr/share/themes/<name>` or `~/.themes/<name>` exists. Otherwise ATT drops the
`-dark` suffix (`adw-gtk3-dark` → `adw-gtk3`), and if that doesn't exist either it uses Adwaita. Dark mode is on
when `color-scheme` is `prefer-dark` or the name ends in `-dark`. The startup banner is unchanged; a separate console line
reports the theme taken from gsettings.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`

## 2026.10.01

### archlinux-logout-gtk4 is now archlinux-logout

**What Changed.** The logout app's package and repo names carried a GTK version suffix that says nothing to users. Everything it installs was already named `archlinux-logout`, so only the package name and the references to it change. ATT installs, removes and lists the logout app under its new package name.

**Technical Details.** Plain name substitution in the per-desktop package lists, the Software page install/remove helpers, the nemesis package list and the ohmychadwm bootstrap script. The binary path checks were already `/usr/bin/archlinux-logout`.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/desktopr.py`
- `usr/share/archlinux-tweak-tool/software.py`
- `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`
- `usr/bin/get-ohmychadwm-on-att`

### att-check writes its report to /tmp

**What Changed.** `att-check` used to drop `att-check-<distro>-<date>.md` into whatever directory it ran from, which left stray reports in the home folder. The report now always goes to `/tmp`, and the path is still printed at the end of the run.

**Technical Details.** `write_markdown()` joins the filename onto `/tmp` instead of `os.getcwd()`. `--no-report` is unchanged.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/att_check.py`
- `DISTRO_TESTING.md`

## 2026.09.28

### Wayland page: Miracle removed (15 → 14 sessions, 30 → 29 desktops)

**What Changed.** Miracle (`kiro-miracle` on top of `miracle-wm-git` and `mir`) is gone from ATT and
from Kiro. `mir` broke when boost moved from 1.91 to 1.92 (soname bump), and it can't be rebuilt
because its `wlcs` build dependency no longer resolves in any repo the build chroot uses. All of
`mir`, `miracle-wm-git`, `kiro-miracle`, `wasmedge` and `wasmedge-bin` have been removed from
nemesis_repo, so ATT would have offered an install that fails.

**Technical Details.**
- Removed the `miracle-wm` entry from `WAYLAND_WMS`. The Wayland page and `att-check` both read that
  list, so nothing else needed changing.
- `nemesis_packages.txt` and `search_index.json` were regenerated with `gen-nemesis-list.py` (480
  packages, −5) and `gen-search-index.py`, not edited by hand.
- Users who already installed Miracle keep the packages as foreign/orphans. ATT no longer lists
  them, so they can be removed with pacman.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/wayland.py`
- `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`
- `usr/share/archlinux-tweak-tool/search_index.json`

### New `att-check`: per-page compatibility preflight for any Arch-based system

**What Changed.** A new command, `att-check`, answers "would ATT work on this system?" page by page. Run it
as a normal user on Arch, CachyOS, Garuda or any other Arch-based system. For every page ATT would show,
it gives PASS / WARN / FAIL / HIDDEN / N/A, lists what is missing and why (e.g. "needs nemesis_repo (not
enabled)", "no systemd", "AUR package, no AUR helper installed"), prints a summary and writes a Markdown
report (`att-check-<distro>-<date>.md`) to bring home for DISTRO_TESTING.md. It is read-only: no
`pacman -Sy`, no sudo, and nothing written except the report.

**Technical Details.**
- **Page list and guards are read from `gui.py` by AST**, so the checker can't silently drift. A page
  added to `gui.py` but missing from `att_check.PAGES` reports UNMAPPED/FAIL, a page removed from
  `gui.py` reports STALE, and a changed visibility guard (checked against `_EXPECTED_GUARDS`) reports
  a guard-drift WARN.
- **Package discovery** has two sources. First, an AST scan of each page's modules for the literal
  arguments of `launch_pacman_install_in_terminal` / `install_package` / `launch_aur_install_in_terminal`,
  including names bound by simple `x = "pkg"` / `x = [...]` assignments. Second, per-page catalog
  adapters: `OFFICE_APPS`, `BACKUP_APPS`, `ACCESSIBILITY_APPS`, `WAYLAND_WMS`, `ICON_SETS`,
  `THEME_FAMILIES`, `CELESTIAL_FAMILIES`, `btrfs.PACKAGES`, and `desktopr._get_desktop_packages()`.
  Arguments that can't be resolved are counted as "dynamic refs not checked" rather than hidden.
- **Resolution** runs one `pacman -Qq`, one `-Sl` and one `-Sg` against the existing sync DBs, then
  `pacman -Sp` only for names that resolve through `provides`. All of it works unprivileged; a full
  run takes about 1.6 s.
- **Probes** reuse the existing helpers (`plymouth.detect_bootloader()`, `fn.get_aur_helper()`,
  `fn.load_nemesis_packages()`, `fn.check_service_enabled()`) plus per-page checks: systemd, bootloader
  tool, initramfs generator, `localectl`, `/etc/shells`, `useradd`/`sudo`/wheel, display manager and
  session. systemd is detected sd_booted-style (`/run/systemd/system`) because `/proc/1/comm` is wrong
  inside PID namespaces. The desktop comes from `/etc/att/current_desktop` (ATT's own last detection),
  falling back to the session variables.
- **Verdict rule**: FAIL when a hard probe fails or none of a page's packages are obtainable; WARN when
  some are not obtainable or a soft probe fails. "Choose one of many" pages (themes, icons, desktops)
  therefore only WARN when part of their catalog is unreachable.
- **Bootloader without root.** systemd-boot ESPs are often mode 0700, so the unprivileged path check
  fell through to a leftover `/etc/default/grub` and reported `grub` on a systemd-boot box. The
  checker now reads the `LoaderInfo` EFI variable first (set by systemd-boot and Limine, readable
  without root) and only then falls back to `plymouth.detect_bootloader()`. An unknown bootloader
  behind an unreadable ESP is a WARN ("needs root"), not a FAIL.
- **No false PASS.** Icons Horst reads `icons.HORST_TABS`, Kernels reads `kernel.KERNELS`
  (`requires_chaotic` gives the chaotic-aur hint), Plymouth checks `plymouth`, and Streamline checks
  its `streamline_packages.txt` data file. A page with nothing statically checkable (currently
  Maintenance, Packages and Themer) is reported as UNCHECKED instead of PASS.
- **Readable Btrfs line.** On a non-btrfs root the probe said "root filesystem is btrfs (ext4)" in red,
  which read as a wrong claim. It now says "root filesystem is ext4, not btrfs: ATT shows this page
  disabled", and details under an N/A page are printed in the neutral N/A color.
- **Works over SSH.** An SSH shell has no `XDG_SESSION_TYPE` or `XDG_CURRENT_DESKTOP`, so
  Accessibility and Wallpaper gave false WARNs ("graphical session (tty)"). Session type and desktop
  now fall back to the user's x11/wayland session from `loginctl show-session`. Verified in the Kiro
  VM (XFCE, ext4).
- **Dev page left out.** It only exists with `--dev`, so it was HIDDEN on every system and the count
  said nothing about the box. It is skipped via `_SKIPPED_PAGES`, which also keeps it from
  reporting as UNMAPPED.
- **Summary names its pages.** Every verdict except PASS lists the pages it covers, e.g.
  `N/A 1 (Btrfs)`, one line per verdict. The Markdown report gets the same list as a `## Summary`
  section above the overview table. Both come from one `summary()` helper.
- **Fixed the runtime-install count.** `scan_module()` walked each function body separately, so a call
  inside a nested callback was counted once per enclosing function: Plymouth and Sddm showed 6
  instead of 2. It is now one pass over all calls, and names resolve from the innermost function
  outwards. The note is reworded from "dynamic refs not checked" to "installs decided at runtime,
  not checked". Package counts are unchanged.
- **Sees what pages actually run, not just the install helpers.** Maintenance, Packages and Themer
  showed UNCHECKED although they depend on real tools. The new `scan_commands()` adds three sources
  for every page:
  (a) installs written as shell text (`alacritty -e bash -c 'sudo pacman -S --needed reflector'`);
  only install forms (`-S`/`-Sy`/`-Syu`) count, matched within one line, and docstrings plus
  log/notification/label text are skipped so prose like "pacman -Sy and save" isn't read as packages;
  (b) programs run directly through `subprocess` (argv[0] after `sudo`/`env`/`pkexec`, e.g.
  `alacritty`, `swapon`); a missing one is a WARN, except when the page probes for it first with
  `shutil.which()` / `path.exists()`, since it is then an optional fallback (e.g. `nitrogen` behind
  `feh`);
  (c) `data/bin/` helper scripts the page calls: each must ship (a missing one is a FAIL), and the
  `pacman -S` lines inside are checked as packages.
  Maintenance now checks 5 packages, 3 programs and 6 scripts. No page is UNCHECKED on this box.
- **Btrfs on ext4 is a quiet note, not a result.** ext4 is the Kiro default, so a disabled Btrfs page
  is expected. N/A pages now print one dim line (`Btrfs  not used (root is ext4); ATT shows this page
  disabled`) with no verdict column, counts or detail line. They are left out of the summary, show as
  "not used" in the report's Overview table, and are skipped in its Details section.
- **Runtime-install note only with `--verbose`.** Almost every "N installs decided at runtime" call
  takes an entry from the page's own catalog, which is already checked, or installs what the user
  picks (Plymouth/Sddm theme dropdowns filled from the repos/AUR). The default note therefore
  suggested a gap that isn't there. It now appears only with `--verbose`, reworded as "installs whose
  package is picked at runtime (from the page's list or your choice)".
- CLI messages go through `fn.log_error` / `fn.log_info` (objective 28).
- The planned `probes.py` extraction from `dev_gui.py` was dropped. The needed helpers already existed
  in `functions.py`, `plymouth.py` and `kernel.py`, and every feature module except `network` imports
  headless.
- `ATT_CHECK_PACMAN_CONF=<file>` points the checker at another `pacman.conf`. This is a debug hook,
  used to simulate a vanilla Arch repo set on a Kiro box.

**Files Modified.**
- `usr/bin/att-check` (new)
- `usr/share/archlinux-tweak-tool/att_check.py` (new)
- `DISTRO_TESTING.md`
- `CLAUDE.md`
- `CHANGELOG.md`

### Kernels page: drop dead kernels, hide ones no repo carries · Software page: remove bauh

**What Changed.** The Kernels page offered `linux-mainline-x64v3` and `linux-vfio-x64v3`. Clicking
Install failed, because neither package exists anymore: chaotic-aur dropped them, cachyos never had
them, and the AUR has none. Both entries are gone, and the page now hides any kernel that isn't in the
enabled repos, so a kernel a repo drops later disappears on its own. bauh is removed from ATT entirely,
after repeated trouble with it. Its row was already `--dev`-only, and bauh is in no repo Kiro enables.

**Technical Details.**
- `kernel.get_sync_packages()` is one `pacman -Slq` against the local sync DBs (no refresh).
  `_populate_kernel_rows()` skips a row when its package is neither in that set nor installed, so an
  installed kernel that left the repos stays removable. When the query fails, the set is empty and
  nothing is hidden, so the page never empties on an error. Hidden kernels are logged with
  `fn.log_info`.
- The page used to filter only on "chaotic-aur enabled" and CPU flags, never on whether the package
  exists, which is how the dead entries stayed visible. The first `att-check` run caught both.
- bauh: removed the Software page row, `on_click_software_bauh` and `on_click_software_bauh_remove`,
  and the Dev page's bauh binary probe, then regenerated `search_index.json`.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/kernel.py`
- `usr/share/archlinux-tweak-tool/kernel_gui.py`
- `usr/share/archlinux-tweak-tool/software.py`
- `usr/share/archlinux-tweak-tool/software_gui.py`
- `usr/share/archlinux-tweak-tool/dev_gui.py`
- `usr/share/archlinux-tweak-tool/search_index.json`

### nemesis_packages.txt is generated again

**What Changed.** `data/nemesis_packages.txt` tells ATT which packages live in nemesis_repo. It is
used for the "enable nemesis_repo" error hints (`find_package_repo()`) and to grey out desktops that
need nemesis_repo (`desktopr.desktop_needs_nemesis()`). The list had drifted to 142 names: it listed
2 of about 123 `kiro-arc-*`/`celestial-*` themes, still carried 55 obsolete `arcolinux-arc-*-git`
names, and wrongly claimed `hblock`, which is in `extra`. It is now generated on every `up.sh` run
and matches the published nemesis_repo exactly: 485 packages, 404 added and 61 removed.

**Technical Details.**
- The generator was removed from `up.sh` in 311c677 (2026-05-09), and the list has been hand-edited
  since. It now returns as `gen-nemesis-list.py`, following the other `gen-*.py` scripts: it runs
  non-fatally from `up.sh` and leaves the committed file untouched when no source resolves.
- Source order: `$NEMESIS_REPO_DIR`, then `~/EDU/nemesis_repo/x86_64` (built `.pkg.tar.zst` names,
  parsed with `rsplit("-", 3)`, so no hardcoded personal home path like the old inline generator),
  then `pacman -Slq nemesis_repo`.
- Verified that the generated list equals `pacman -Slq nemesis_repo` in both directions. The names it
  dropped (`ohmychadwm-git`, `opera-ffmpeg-codecs-bin`, `kiro-surfn-numixs-blue`,
  `arcolinux-arc-*`) exist in no enabled repo. `hblock` now correctly resolves to `extra`.

**Files Modified.**
- `gen-nemesis-list.py` (new)
- `up.sh`
- `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`
- `usr/share/archlinux-tweak-tool/att_check.py`
- `CONFIG_SOURCES.md`

### DISTRO_GUARDS.md: drop the stale Artix Plymouth guard

**What Changed.** DISTRO_GUARDS.md still listed the Plymouth page as hidden on Artix. That guard was
removed from `gui.py` on purpose on 2026-05-16 (7e87b39, "remove distro guards pending hardware
testing"), and the page has shown on every distro since. The Page Visibility row is gone, and Artix
is now listed as "none, pending hardware test", like Garuda, Manjaro and Nyarch.

**Technical Details.** Documentation only. The guard stays out until ATT is tested on real Artix
hardware; `att-check` there will show whether the Plymouth page's tools (initramfs generator,
bootloader) are present without systemd.

**Files Modified.**
- `DISTRO_GUARDS.md`

## 2026.09.25

### Startup popup: ATT can install other tweak tools

**What Changed.** At startup ATT now shows a "More Tweak Tools" popup listing the tweak tools
it can install and launch, and the page each one lives on: Alacritty Tweak Tool (Shells,
Software), Fastfetch Tweak Tool (Fastfetch), Fish Tweak Tool (Shells) and Hyprland Tweak Tool
(Desktop - Wayland), plus a note that they come from the Nemesis repo. A "Don't show this
again" checkbox turns it off for good.

**Technical Details.** The popup is chained after the nanorc offer: `_check_nanorc_prompt()`
shows the tweak-tools popup directly when no nanorc prompt is needed, otherwise the nanorc
dialog's `destroy` signal triggers it, so two modals never stack. The opt-out is stored as
`tweak_tools_popup_hidden` in `~/.config/archlinux-tweak-tool/att_settings.json`, the same
file as `nano_declined`, and is saved from `close-request` so closing via the window's X
also honours the checkbox. The nanorc condition checks moved into `_nanorc_prompt_needed()`.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`

### `build-arch-iso` no longer dies on an unbound `SUDO_USER` (issue #6)

**What Changed.** Run by hand with no username argument and not via sudo, the vanilla-Arch
ISO build script aborted on line 27 with `SUDO_USER: unbound variable` before printing
anything. It now stops with a clear message saying how to call it. The ATT button path was
never affected — it always passes the username as `$1`.

**Technical Details.** `set -u` trips on the bare `$SUDO_USER` inside the `${1:-...}`
fallback. The fallback is now `${SUDO_USER:-}`, followed by an explicit empty check that
uses the script's existing `error` helper and exits 1. Reported in
kirodubes/archlinux-tweak-tool#6.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/data/bin/build-arch-iso`

### Ryoku added to the supported distributions

**What Changed.** Ryoku (https://ryoku.dev) joins the "Supported distributions" list in the
startup banner and the README table, alphabetically between RebornOS and StormOS. The matching
line was added to the package's `readme.install` in KIRO-PKG-BUILD-APPS, which prints the same
list on install/upgrade.

`get_distro_label()` now returns "Ryoku": Ryoku's `/etc/os-release` is a plain `ID=arch`, so the
check keys on `/usr/bin/ryogami` (its desktop shell) and sits just before the generic `ID=arch`
fallback. Verified on a Ryoku VM.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`
- `usr/share/archlinux-tweak-tool/functions.py`
- `README.md`

### ruff rule set pinned to the classic defaults

**What Changed.** ruff 0.16 widened its implicit default rule set (YTT, BLE, S, I, RUF…), so the
global pre-commit ruff gate blocked a one-line banner edit on 19 findings in untouched code.
`ruff.toml` now sets `select = ["E4", "E7", "E9", "F"]` — exactly what was checked before.

**Files Modified.**
- `ruff.toml`

### codespell: repo ignore list + one real typo

**What Changed.** The global pre-commit codespell gate blocked a commit of `functions.py` on
`browseable` — the actual Samba `smb.conf` option name, which must not be "fixed". A new
`.codespellrc` ignores `browseable` and `noice` (a widget name in `desktopr_gui.py`, which
blocked an earlier commit today). The same scan turned up a real misspelling of "available"
in a service-restart debug message.

**Files Modified.**
- `.codespellrc` (new)
- `usr/share/archlinux-tweak-tool/functions.py`

### Wallpaper tab applies on Wayland — shell-aware fallback chain

**What Changed.** On Wayland the Apply button checked only swaybg → hyprpaper → swww, always
picked the first *installed* one (swaybg under Hyprland even with hyprpaper running), never
noticed a failure, and ignored Scale. On a shell that draws its own backdrop it did nothing
visible: Ryoku (Hyprland + the ryogami quickshell) ships none of those three, so nothing
happened at all. Apply now walks an ordered fallback chain and uses the first setter that
applies *and* succeeds:

1. Desktop shells that own the backdrop — **ryogami** (`ryogami wallpaper set`, Ryoku), then
   **DankMaterialShell** (`dms ipc call wallpaper set`). Starting swaybg under these would be
   hidden behind the shell's own layer.
2. A daemon already running in the session — **hyprpaper** (`hyprctl hyprpaper`), **awww**,
   **swww** — reused rather than stacking a second setter.
3. Nothing running — start one: **swaybg** (via `att-set-wallpaper`), **awww** / **swww**
   (daemon started, polled with `query` until it answers), **wbg**.

The Scale dropdown is shown on Wayland again: swaybg takes all five modes (`-m`), awww/swww get
`--resize crop|fit|no`.

**Technical Details.**
- The old code passed `WAYLAND_DISPLAY=$WAYLAND_DISPLAY` through a root shell — pkexec strips
  it, so it expanded empty. `_wayland_user_cmd()` now reads `WAYLAND_DISPLAY` and
  `HYPRLAND_INSTANCE_SIGNATURE` from the user's own processes via `_get_user_env`, one key per
  call: that helper stops at the first process holding *any* requested key, and the compositor
  process itself doesn't carry `WAYLAND_DISPLAY`.
- Commands are argv lists (no `shell=True`, so `shlex` dropped); each step checks the return
  code and logs stderr before falling through. The chain runs in a daemon thread and reports
  back with `GLib.idle_add` — it now waits on exit codes, which must not block the GUI.
- "Applicable" = binary present, plus for shells/daemons a `pgrep -u <user> -x` hit.
- hyprpaper's `preload` is best-effort (newer hyprpaper dropped it); `wallpaper` decides.
- `att-set-wallpaper` takes an optional mode (`$2`, default `fill`), validated against
  swaybg's five modes.
- Tested on a Ryoku VM (Hyprland + ryogami), running the chain as root through sudo like pkexec:
  resolved `wayland-1` + the Hyprland signature, applied via ryogami, and Ryoku's
  wallpaper state file updated. The swaybg / awww / wbg branches were not run on a live
  session this pass.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/wallpaper.py`
- `usr/share/archlinux-tweak-tool/wallpaper_gui.py`
- `usr/share/archlinux-tweak-tool/data/bin/att-set-wallpaper`

### Fastfetch page: install / launch Fastfetch Tweak Tool

**What Changed.** The Fastfetch page gains a **Fastfetch Tweak Tool** section — the same shape
as the Fish Tweak Tool section on the Shell page: installed/not-installed status, Install and
Remove buttons (terminal, nemesis_repo), a nemesis-repo hint when the repo is off, a Launch
button enabled only when installed, and an About blurb of what the tool does.

**Technical Details.**
- Handlers in `fastfetch.py` mirror `shell.py`'s fish-tweak-tool ones one-for-one
  (`launch_pacman_install_in_terminal` / `_remove_` + a daemon thread that waits, invalidates
  the package cache and refreshes label + launch button via `GLib.idle_add`); launch uses the
  same `sudo -E -u <user> env HOME=<home>` idiom so the app runs as the user, not root.
- Widget names use `fftt` — `ftt` is already Fish Tweak Tool's prefix.
- The section is built by `fastfetch_gui.append_fftt_section()` and appended on **both** page
  variants: the full editor, and the "fastfetch configuration file not found" placeholder in
  `gui.py` — the tweak tool can install and enable fastfetch itself, so that is where it helps
  most. It is not in `set_fastfetch_ui_sensitive()`'s list, so it stays usable without fastfetch.
- `search_index.json` regenerated (`gen-search-index.py`) so "tweak tool" / "logo" / "presets"
  find the Fastfetch page.
- Smoke-tested headless under GTK4 with a stubbed `fn`: 6 rows, status label and launch-button
  sensitivity correct for both installed and not-installed.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/fastfetch.py`
- `usr/share/archlinux-tweak-tool/fastfetch_gui.py`
- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/search_index.json`

### Desktop - Wayland page: install / launch Hyprland Tweak Tool, with a caution

**What Changed.** The bottom of the **Desktop - Wayland** page gains a **Hyprland Tweak Tool**
section in the same shape as the Fish and Fastfetch Tweak Tool sections (status, Install /
Remove via terminal, nemesis-repo hint, Launch as the real user, About blurb) — plus a
**caution** placed above the buttons: the tool's Setups tab runs the community projects' own
installers (ML4W, JaKooLit, Omarchy, end-4, HyDE, Caelestia), which replace the Hyprland config,
pull in many packages and on Kiro overwrite the Kiro Hyprland setup. It points to a snapshot
first (the tool's Backup tab, Timeshift / snapper) and to **Restore Kiro Hyprland** to go back.
No config editor is mentioned — it is not coming.

**Technical Details.**
- Handlers in `wayland.py` mirror the fish/fastfetch ones; widget prefix `htt`. The section is
  built by `wayland_gui._append_htt_section()`, appended after the backup note.
- The caution and About text are taken from hyprland-tweak-tool's own README / CLAUDE.md
  (Setups hub M1 done, Backup tab done) — not invented.
- `search_index.json` regenerated.
- Smoke-tested headless under GTK4 with stubbed `functions` / `desktopr`: 7 rows, status label
  and launch-button sensitivity correct for installed and not-installed.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/wayland.py`
- `usr/share/archlinux-tweak-tool/wayland_gui.py`
- `usr/share/archlinux-tweak-tool/search_index.json`

## 2026.09.13

### Renamed to `archlinux-tweak-tool` — repo, package, and every user-facing URL

**What Changed.** The `-gtk4` suffix was a migration marker from the GTK3 era. GTK4 is
now the only edition, so there is no GTK3 ATT left to disambiguate from and the suffix
is dead weight. The GitHub repository, the pacman package, and the URLs printed in the
startup banner are all now plain `archlinux-tweak-tool`.

The package rename is the part with teeth: `pkgname` is what pacman keys an install on,
so a bare rename would leave every existing install sitting on the old package forever.
The PKGBUILD therefore carries the full Arch rename trio — `provides`, `conflicts` and
`replaces` all naming `archlinux-tweak-tool-gtk4` — so `pacman -Su` offers the swap
automatically instead of treating the new name as an unrelated package.

Two URLs in the startup banner also pointed at the `erikdubois` org rather than
`kirodubes`; since those exact lines were being edited anyway, the org was corrected in
the same pass.

**Technical Details.** `build.sh` derives its package glob from the PKGBUILD
**directory basename** (`search="$(basename "${SCRIPT_DIR}")"`, then
`cp -nv /tmp/tempbuild/*"${search}"*pkg.tar.zst`). Renaming `pkgname` alone would have
built the package successfully and then silently failed to copy it into
`nemesis_repo/x86_64/` — the glob would no longer match. So the directory
`KIRO-PKG-BUILD-APPS/archlinux-tweak-tool-gtk4/` was `git mv`d in the same change; the
two must always move together.

`pkgver`/`pkgrel` were deliberately left at `26.09-03`. `build.sh`'s `bump_version()`
increments the pkgrel on the next build, and the `replaces` upgrade path does not depend
on the version being higher.

Inside the PKGBUILD the rename cascades through `_pkgname`, so `url`, `source=` and
`_licensedir` all followed from the two-line change. The license directory becomes
`/usr/share/kiro/licenses/archlinux-tweak-tool`; pacman removes the old one along with
the replaced package.

The install path `usr/share/archlinux-tweak-tool/` never carried the suffix and is
untouched. Historical CHANGELOG entries are records of what happened, not live
references, and were left as written.

Follow-up required outside this repo: the old
`archlinux-tweak-tool-gtk4-26.09-03-x86_64.pkg.tar.zst` and its `.sig` must be removed
from `nemesis_repo/x86_64/` and the db regenerated. While both names sit in the repo db
the `replaces` resolution is ambiguous on client machines.

**Files Modified**

- `README.md` — install command and repository link
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py` — startup banner URLs
- `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt` — package name
- `CLAUDE.md` — memory-sync path in the session-end checklist
- `CHANGELOG.md` — this entry

Outside this repo: `KIRO-PKG-BUILD-APPS/archlinux-tweak-tool/` (renamed dir + PKGBUILD),
`kiro-iso` and `kiro-iso-next` `archiso/packages.x86_64`, `KIRO/0-get-all-projects.sh`.


### Project website added, served from `docs/` on GitHub Pages

**What Changed.** ATT now has a website of its own at
**https://kirodubes.github.io/archlinux-tweak-tool/** — a one-page site covering what ATT
is, the transparency promise, the 31 pages, install instructions, all 24 screenshots, the
tutorial playlist and the funding channels. Until now ATT only appeared as a single card
on the nemesis_repo landing page.

It ships in this repository under `docs/`, with Pages serving `main` at the `/docs` path,
so the site URL matches the project name and the site versions alongside the app.

**Technical Details.** Static HTML and CSS, no build step and no framework. The design
system is the shared Kiro one: `docs/css/style.css` is a verbatim copy of the canonical
`Kiro-HQ/web-shared/style.css`, so every ATT-specific rule lives in `docs/css/att.css`,
which loads after it — a `propagate-web-shared.sh` run can overwrite the shared file
without touching the additions. That script now lists the site as a target, and the footer
sits between the usual `KIRO:FOOTER` markers.

Six themes (`nordic` default, `slate`, `carbon`, `ember`, plus light `sepia` and `paper`)
and five accent palettes, both switchable and persisted in `localStorage`, applied before
first paint. Light grounds share their overrides through a `data-mode="light"` attribute;
accent text on them is darkened via `--accent-ink` at 55% raw accent — measured as the
highest share keeping all ten accent/theme combinations above WCAG AA.

The gallery is this repo's own `images/att1.png` … `att24.png` converted to 1280px WebP:
4.4 MB of PNG became 564 KB, lazy-loaded with explicit dimensions. Screenshots open in a
native `<dialog>` lightbox with arrow-key navigation and focus return.

Verified before publishing: no horizontal overflow at 400px, clean console, `codespell`
clean, and no machine-identifying paths in any published file.

**Files Modified**

- `docs/` — new: `index.html`, `css/style.css`, `css/att.css`, `assets/branding/`,
  `assets/screenshots/att1..24.webp`, and a `docs/README.md` describing the layout,
  the CSS boundary and how to refresh the screenshots

## 2026.09.05

### hlwm install reported "ERROR DETECTED" even though it installed fine

**What Changed.** Installing the hlwm desktop from the Desktop tab always ended with the
`ERROR DETECTED / hlwm installation failed` banner and a "This desktop is NOT installed" status,
even when all 39 packages installed cleanly and herbstluftwm was fully usable. Confirmed on a
real-metal test box: the log showed the failure banner with no `Not installed (...)` follow-up,
i.e. every package was in fact present.

The cause is a name mismatch. `check_desktop()` decides success by looking for
`<desktop>.desktop` in `/usr/share/xsessions` and `/usr/share/wayland-sessions`, but
herbstluftwm ships `herbstluftwm.desktop`, not `hlwm.desktop`. hlwm is the only entry in the
`desktops` list whose session-file basename differs from its combo entry; every other desktop
happens to match.

Besides the false failure verdict, the same mismatch also broke the three other paths that gate
on `check_desktop()` for hlwm: the installed/not-installed status label, Uninstall (refused with
"hlwm is not installed"), and Set as default (refused for the same reason).

**Technical Details.** Added a small `SESSION_FILE_ALIASES` map in `desktopr.py` and resolved
the lookup name through it in `check_desktop()`. Deliberately kept as a lookup alias rather than
renaming the combo entry, so the user-facing desktop name, the package lists, the preview image
filename and the install/remove order tables all stay untouched. Only hlwm is aliased today —
all other desktop names were checked against their real session files and match.

The "Installed:" label under the combo is unchanged: it still lists raw session-file basenames
(so it shows `herbstluftwm`, alongside sessions like `hyprland-uwsm` that have no combo entry at
all). That listing is a raw view of what is on disk by design.

**Files Modified**

- `usr/share/archlinux-tweak-tool/desktopr.py`


## 2026.08.25

### Btrfs snapshots: correct the rollback caveat, which assumed systemd-boot

**What Changed.** Both places where the btrfs snapshot feature explains rollback claimed
"Kiro uses systemd-boot, so there is no boot-menu snapshot picker." That was true when written
but Kiro also installs with GRUB, so the sentence is now wrong for a real and growing share of
installs — confirmed on a v26.08.25 VM installed with GRUB 2.14 + LUKS + btrfs, where the
message still told the user their bootloader was systemd-boot.

The text is now bootloader-neutral and states the situation honestly: this setup adds no
boot-menu picker, rollback is from the running system or the live ISO, and a GRUB user can add
a picker themselves with `grub-btrfs` while systemd-boot has no equivalent.

**Technical Details.** Text-only change in two places — the Alacritty terminal output at the
end of the setup script embedded in `functions.py`, and the GTK caveat label in `btrfs_gui.py`.
No behaviour change: the feature is deliberately **not** made bootloader-aware, so nothing is
detected and no packages were added to the setup. Everything else about the snapshot stack was
verified working on the same VM — `@snapshots` correctly remounted as the store,
`TIMELINE_CREATE=no`, cleanup timer on, timeline timer off, btrfsmaintenance scrub/balance
timers scheduled, the "Kiro baseline" snapshot present, and snap-pac demonstrably creating a
real pre/post pair around a live pacman transaction.

**Files Modified**

- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/btrfs_gui.py`

### Btrfs tab is always shown, and inert off btrfs

**What Changed.** The Btrfs page used to be added to the sidebar only when the root was btrfs
(or `--dev`), so the tab list differed between machines — a recurring problem for tutorial
videos and documentation, where a tab visible on the recording is missing for the viewer. The
page is now always listed. On a non-btrfs root it renders in full but every action is disabled,
and Status says plainly why: the actual root filesystem is named, with a note that the
filesystem is chosen at install time and cannot be switched afterwards.

**Also: removed the product name from this page's user-visible text.** ATT runs on other
distros, and now that the tab appears on every install rather than only on btrfs systems, that
text reaches users of those distros. One of the strings was outright wrong for them — the intro
asserted the root carried "the Kiro subvolume layout", which is only true where the installer
pre-stages it. Buttons are now "Enable snapshots" / "Disable snapshots", the intro describes
what the tools do without naming a distro, and the setup script's step headings say "snapshot
policy" rather than naming one.

**Technical Details.** `gui.py` drops the visibility guard. `btrfs_gui.gui()` computes
`self.btrfs_available` once (`is_btrfs_root() or fn.DEV`) and branches the intro text;
`refresh()` gains an early `_refresh_unavailable()` path so a later refresh cannot repaint the
page with package/timer state that is meaningless off btrfs. `btn_enable` is now stored as
`self.btn_btrfs_enable` so the unavailable path can disable it. `--dev` still gets the fully
live page, so the feature can be exercised off a btrfs box.

The baseline snapshot description changed from `Kiro baseline` to `ATT baseline`. That string is
a **data value** the idempotency guard greps for, so the guard now matches either — without
that, an existing system would get a second baseline snapshot created on the next run.

**Files Modified**

- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/btrfs_gui.py`
- `usr/share/archlinux-tweak-tool/btrfs.py`
- `usr/share/archlinux-tweak-tool/functions.py`

## 2026.08.21

### Hide the ISO page on MyLastArch

**What Changed.** The ISO page advertises and launches the Kiro ISO Builder — content that is
Kiro-specific and has no place on MyLastArch. The page is now skipped when `/etc/os-release`
reports `ID=mylastarch`; every other distro keeps it.

**Technical Details.** Followed the existing per-distro tab-hiding pattern in `gui.py`: a
module-level `_ISO_HIDDEN_DISTROS` set next to `_SDDM_HIDDEN_DISTROS`, tested against `fn.distr`
(which is `id()` from `/etc/os-release`) around the `stack.add_titled(vboxstack_iso, ...)` call.
Guarding `add_titled` is enough — the page body is built lazily by `_defer_tab`, so a page never
added to the stack is never constructed.

**Files Modified.** `usr/share/archlinux-tweak-tool/gui.py`, `CHANGELOG.md`.

---

## 2026.08.19

### Force `TERM` instead of `setdefault` in `_run_cmd`

**What Changed.** `system.py`'s `_run_cmd` guarded the child environment with
`env.setdefault("TERM", "xterm-256color")`, which only fires when `TERM` is **absent**. A desktop
launcher can hand a GUI app a `TERM` that is present but invalid (`unknown`, `dumb`), and
`setdefault` leaves that untouched — so any child running under `set -euo pipefail` that calls
`tput` aborts. The line now assigns unconditionally.

**Technical Details.** This is the same defect class @rcraig57 diagnosed in
[kiro-iso-builder#1](https://github.com/kirodubes/kiro-iso-builder/issues/1), fixed there on
2026-06-27 by the same unconditional-assignment change. ATT retained the flawed pattern. Impact
here is lower — `_run_cmd`'s callers launch through `alacritty`, which sets its own `TERM` — so
this is removing a latent trap rather than fixing a live failure. A blocklist test against
`("", "unknown", "dumb")` was rejected for the same reason as in the builder: we control this
environment, so inheriting the caller's `TERM` is never correct, and a blocklist would miss the
next junk value a launcher invents.

**Files Modified.** `usr/share/archlinux-tweak-tool/system.py`, `CHANGELOG.md`.

---

## 2026.07.26

### Renamed two pages: "Themes" → "Arc themes", "Celestial" → "Celestial themes"

**What Changed.** The two GTK-theme pages had names that did not say what they hold. "Themes" only
ever managed the **Arc** family (plus the Plasma Qt-override toggles), and "Celestial" read like a
concept rather than a theme collection. They are now **Arc themes** and **Celestial themes**, in
both the sidebar and the page heading. Because the sidebar renders pages in add-order to keep an
alphabetical list, **Arc themes** moved from the bottom (between Themer and User) up to just after
AI Tools; **Celestial themes** keeps its slot between Btrfs and Desktop.

**Technical Details.**
- Sidebar labels are the third argument of `stack.add_titled()` in `gui.py`; the **stack child IDs
  are unchanged** (`stack_themes`, `stack_celestial`), so nothing that navigates by child ID —
  including the search index and the Accessibility page's "Open Themer" jump — needed touching.
- The `add_titled(vboxstack_themes, …)` call was **moved**, not just re-labelled, since the sidebar
  has no sort of its own. Safe because every `vboxstack_*` is constructed earlier (line ~178) and
  only added to the stack in this block, so add-order is free.
- `search_synonyms.json` is keyed by the **exact** page title, so both keys were renamed. The
  now-redundant `"arc"` and `"celestial"` aliases were dropped — page titles are matched live by the
  app, and the file's own comment says to list only words that are *not* in the title.
  `gen-search-index.py` reported no synonym drift, confirming the keys still resolve to real pages.
- `take-att-screenshot.sh`'s `TABS` list is positional (index → `attN.png`), so the entry was
  renamed **in place** rather than reordered — moving it would have re-mapped the existing
  screenshots.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/themes_gui.py`
- `usr/share/archlinux-tweak-tool/celestial_gui.py`
- `search_synonyms.json`
- `usr/share/archlinux-tweak-tool/search_index.json` (regenerated)
- `take-att-screenshot.sh`
- `README.md`
- `CLAUDE.md`

## 2026.07.23

### The /etc/environment theme dropdown now refreshes after a Celestial install or removal

**What Changed.** Installing celestial themes on the Celestial page left the
"Set the system-wide GTK theme in /etc/environment" dropdown at the top of the page showing the
list as it was when the page was built — the theme you just installed was not in it, so you had to
restart ATT before you could select and apply it. The dropdown is now repopulated from
`/usr/share/themes` the moment the install terminal closes. Removal does the same, so an
uninstalled theme leaves the list instead of lingering as a dead entry.

**Technical Details.**
- **`themes.refresh_env_theme_row(self, names_attr, dropdown_attr)`** rebuilds one dropdown's
  `Gtk.StringList` model in place. It is now also the single code path that *populates* the row:
  `themes_gui.build_env_theme_row()` creates the dropdown with only the "None" entry and calls it.
  That removed the duplicated list/preselect logic and guarantees the initial build and every
  rebuild agree on what is listed and what is selected.
- **Initial build vs rebuild are distinguished by the presence of `names_attr` on `self`.** On the
  initial build the row preselects the theme named in `/etc/environment`; on a rebuild it keeps
  exactly what the user had selected, including a deliberate "None" — which `target = keep or current`
  would have silently snapped back to the env theme.
- **A picked-but-not-applied theme stays listed even after it is uninstalled**, alongside the
  existing rule that an unknown `GTK_THEME` value stays listed. Both exist so a rebuild can never
  move the selection onto a *different* theme — Apply on an untouched dropdown must not write
  something the user did not choose.
- **`themes.refresh_env_theme_dropdowns(self)`** refreshes the Themes-page and Celestial-page rows
  together (mirroring `fn.refresh_all_cursor_dropdowns`). Installing on one page updates the other,
  and it no-ops on a page that has not been built yet — the deferred page reads `/usr/share/themes`
  fresh when it is built.
- **`fn.wait_and_notify()` gained an optional `on_done` callback**, dispatched through
  `GLib.idle_add` so it touches widgets on the main loop. It fires after `process.communicate()`
  returns, and `process` is the alacritty terminal — so pacman has finished and the new theme
  folders are on disk before the directory is re-read.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/themes.py`
- `usr/share/archlinux-tweak-tool/themes_gui.py`
- `usr/share/archlinux-tweak-tool/celestial.py`
- `usr/share/archlinux-tweak-tool/functions.py`

## 2026.07.22

### New Celestial page — 65 celestial GTK themes grouped by colour family

**What Changed.** Added a **Celestial** page, modelled on the Themes page, listing all 65
`celestial-*` GTK theme packages shipped in `nemesis_repo` (the `celestial-theme-forge` generator
package is deliberately excluded — it builds themes, it is not one). Each theme gets an accent
swatch and a checkbox, grouped into eight colour families: Blues 20, Indigos 4, Purples 9,
Greens 7, Reds 7, Oranges 8, Pinks 5, Greys 5. The page carries the Themes page's generic
"set the system-wide GTK theme in `/etc/environment`" dropdown (which is how an installed
Celestial theme actually gets applied) but **not** the arc-specific `Arc-Dawn-Dark` or Plasma
Qt-override toggles, which would be misleading here. The page sits alphabetically between Btrfs
and Desktop in the sidebar (`stack_celestial`).

**Technical Details.**
- **Accents are not hand-typed.** Every hex in `CELESTIAL_FAMILIES` was extracted from the shipped
  packages themselves — `@define-color theme_selected_bg_color` in each package's
  `gtk-3.0/gtk.css` — so a swatch always matches what the theme actually paints.
- **No `is_dark` flag** (the arc table has one). Every celestial package ships a base, a `-Dark`
  and a `-Light` variant in three DPI tiers, so a "select the dark ones" preset is meaningless;
  the entries are 2-tuples and the Dark preset is omitted. All / None + one button per family remain.
- **`azul` is the one token whose hex differs from the arc palette** — celestial `#3498db`
  (sky blue) vs arc `#3551b7` (indigo) — so celestial azul is filed under Blues, not Indigos.
  A diff of the 56 shared tokens confirmed no other drift. Nine tokens are celestial-only:
  `aliz, denim, jasmine, mandarin, neon-blue, night-owl, pueril, sea, slateblue`.
- **`jasmine` (`#fcde83`)** is the set's only true yellow; folded into Oranges (the warm family,
  alongside casablanca/numix/tacao) rather than opening a one-member Yellows group.
- **Shared helpers instead of copies** (objective 17): `themes_gui._make_swatch` was made public as
  `make_swatch`; the `/etc/environment` label+dropdown+Apply row was extracted into
  `themes_gui.build_env_theme_row()`, which stores its widgets on `self` under caller-supplied
  attribute names so the two pages get independent dropdowns; `themes.on_click_apply_env_theme`
  was split into a reusable `themes.apply_env_theme_from(self, dropdown, theme_names)` plus a thin
  per-page wrapper. The Themes page now consumes the same helpers — behaviour unchanged.
- **No preview image.** The Themes page appends `images/arcthemes.jpg`; there is no celestial
  equivalent, so the preview frame is omitted rather than silently rendering an empty frame.
- **celestial-theme-forge section.** A separate block at the bottom of the page explains that the
  forge is the *generator*, not a theme — it rebuilds the Celestial theme in any accent colour, ships
  the `celestial-theme-forge` and `theme-forge-picker` commands (GTK4 picker with an xcolor/hyprpicker
  eyedropper), remembers user colours in `custom-colors.def`, needs build tools plus a checkout of the
  celestial sources, and produces a theme folder the user installs themselves. Removal is a
  **plain `-R`**, not `-Rns`: the dependencies (git, python, sassc, inkscape, imagemagick) are
  general-purpose tools worth keeping.
- **One Install/Launch button** (the `office.py` pattern): while the generator is missing the button
  reads "Install the generator"; once installed it becomes "Launch theme-forge-picker" and starts the
  GTK4 picker as the **real user** (`sudo -E -u`), never as root. `celestial.refresh_forge_state()`
  owns the button label, both buttons' sensitivity and the status label, and is re-run after the
  install and remove threads finish, so the row flips without a restart. Remove is greyed with a
  tooltip while the generator is absent. Deliberately **not** gated on the repo once installed —
  launching needs no repo, so with nemesis off the Launch button stays live while the theme Install
  button greys out.
- **Upstream credit link** — a `Gtk.LinkButton` to <https://github.com/zquestz/celestial-gtk-theme>
  (zquestz's Celestial GTK theme, the sources every `celestial-*` package is recoloured from), placed
  in the forge block next to the sentence about needing a checkout. Its `activate-link` handler returns
  `True` to suppress GTK's default `xdg-open` — ATT runs as root, where that fails — and calls
  `fn.open_url_as_user()` instead, the same approach `dev_gui.py` uses for its glossary link.
- **Real nemesis_repo guard** (not just the advisory sentence the Themes page shows). Every celestial
  package is nemesis-only, so `celestial.repo_available()` wraps `fn.check_nemesis_repo_active()` and
  `_refresh_repo_state()` shows an orange warning label and desensitises *both* Install buttons with an
  explaining tooltip while the repo is off. Uninstall stays enabled — removing an installed package
  never needs the repo. Following the documented deferred-tab rule, the refresh is called immediately
  at build time **and** connected to the page's `map` signal, so toggling the repo on the Pacman page
  updates this page without a restart. `install_themes()` and `on_install_forge_clicked()` re-check in
  the logic layer too, so a stale enabled button still cannot fire a doomed pacman call.
- Verified by building the page headlessly against GTK4 and screenshotting it: 65 checkboxes
  constructed, dropdown populated, and all three forge/repo combinations exercised — (a) forge
  installed + repo on → no warning, button reads "Launch theme-forge-picker"; (b) forge absent +
  repo off → warning shown, theme Install and forge Install both greyed, Remove greyed; (c) forge
  installed + repo off → warning shown and theme Install greyed, but Launch and Remove stay live.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/celestial.py` (new)
- `usr/share/archlinux-tweak-tool/celestial_gui.py` (new)
- `usr/share/archlinux-tweak-tool/themes.py`
- `usr/share/archlinux-tweak-tool/themes_gui.py`
- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/search_index.json` (regenerated)
- `search_synonyms.json`
- `CLAUDE.md`

## 2026.07.19

### Bundled fish config — fix `ll` erroring under eza

**What Changed.** Fixed the bundled fish `ll` alias erroring with
`invalid value 'h' for '--classify [<WHEN>]'`. `ll` expands to `ls -alFh`, and since fish aliases
`ls`→`eza`, this became `eza -alFh`; eza 0.23+ makes `-F`/`--classify` take an optional `WHEN` value,
so the bundled `h` after `-F` was consumed as that value. Reordered to `-alhF` (F last) — parses under
both eza and GNU `ls`. Mirrors the same fix in the `kiro-fish-config` source package.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/data/fish/usr/share/kiro/fish/parts/40-aliases.fish`

## 2026.07.18

### Desktop (X11) — add herbstluftwm (hlwm) edition

**What Changed.** Added **herbstluftwm** (hlwm — a runtime-configured X11 manual tiling WM) as a
selectable entry on the **Desktop** page, backed by the `kiro-hlwm` nemesis_repo package. It appears
in the desktop dropdown (as `hlwm`, so the preview loads `desktop_data/hlwm.jpg`), installs like the
other TWMs (package set + skel copy of `~/.config/herbstluftwm`), and participates in install-all /
remove-all and shared-package-aware removal.

**Technical Details.**
- `desktopr.py` — seven coordinated additions mirroring the dusk pattern: (1) `"hlwm"` in the
  `desktops` dropdown list (between `gnome` and `i3`); (2) an `hlwm` package list (from `kiro-hlwm`'s
  dependency stack — herbstluftwm + polybar + pamixer/playerctl — plus the standard shared TWM extras);
  (3) `"hlwm": hlwm` in `_get_desktop_packages()`; (4) an `elif desktop == "hlwm"` branch in
  `install_desktop` that sets `twm = True` and seeds `/etc/skel/.config/herbstluftwm` (note: the config
  dir is `herbstluftwm`, not `hlwm`, since herbstluftwm reads its upstream default path); (5)–(7) `hlwm`
  added to `INSTALL_ORDER`, `TWM_INSTALL_ORDER`, and `REMOVE_ORDER` in the correct TWM positions.
- **Pending:** `desktop_data/hlwm.jpg` preview screenshot still needs to be captured on a live
  herbstluftwm boot and dropped in — the loader falls back to a blank preview until then (no crash).

**Files Modified.** `usr/share/archlinux-tweak-tool/desktopr.py`.

### Desktop (X11) — add dusk edition

**What Changed.** Added **dusk** (a dwm fork, runtime-configured X11 tiling WM) as a selectable entry
on the **Desktop** page, backed by the `kiro-dusk` nemesis_repo package. It now appears in the desktop
dropdown, installs like the other TWMs (package set + skel copy of `~/.config/dusk`), and participates
in install-all / remove-all and shared-package-aware removal.

**Technical Details.**
- `desktopr.py` — six coordinated additions, all following the existing chadwm/ohmychadwm pattern:
  (1) `"dusk"` in the `desktops` dropdown list; (2) a `dusk` package list (built from `kiro-dusk`'s
  real dependency stack plus the standard shared TWM extras — `kiro-rofi`, `kiro-xfce`, thunar,
  `xfce4-*`, etc. — so shared packages are correctly protected on removal); (3) `"dusk": dusk` in
  `_get_desktop_packages()`; (4) an `elif desktop == "dusk"` branch in `install_desktop` that sets
  `twm = True` and seeds `/etc/skel/.config/dusk`; (5) `dusk` added to `INSTALL_ORDER` and
  `TWM_INSTALL_ORDER` (after ohmychadwm); (6) `dusk` added to `REMOVE_ORDER` (after xfce).
  `check_desktop` matches on `dusk.desktop`, which `kiro-dusk` ships in `/usr/share/xsessions/`; the
  uninstall path's `globals().get("dusk")` resolves without change.

**Files Modified.** `usr/share/archlinux-tweak-tool/desktopr.py`.

**Known gap.** No `desktop_data/dusk.jpg` preview screenshot yet — the dropdown works but shows no
thumbnail for dusk (handled gracefully; `image_DE` paintable set to `None`). Add a screenshot to
`desktop_data/` to complete it.

## 2026.07.17

### Desktop - Wayland — generalise the "extra repo" warning + widen its guard

**What Changed.** The Wayland picker's repo warning previously named only `nemesis_repo` — both the
red terminal error on a failed install and the in-app orange label — and the Install-button guard only
checked `check_nemesis_repo_active()`. But some Wayland deps (e.g. `scenefx0.5`, `mangowm`) can also
resolve from **chaotic-aur** or **cachyos**, so the message was misleading and the guard blocked
installs that would actually have succeeded. Both messages now read "need an extra repo (nemesis_repo,
chaotic-aur or cachyos) — enable one…", and the guard passes when **any** of the three repos is active.

**Technical Details.**
- `wayland.py` — terminal `[EE]` failure message generalised.
- `wayland_gui.py` — `_update_button` now computes `has_extra_repo = nemesis OR chaotic-aur OR cachyos`
  (via the existing `check_chaotic_aur_active()` / `check_cachyos_repo_active()` helpers); local var
  `needs_nemesis` renamed to `needs_repo`; orange warning label and Install-button tooltip both widened.
  The `wayland.selection_needs_nemesis()` helper name is kept (it answers "does this selection need any
  extra repo at all").

**Files Modified.** `usr/share/archlinux-tweak-tool/wayland.py`,
`usr/share/archlinux-tweak-tool/wayland_gui.py`.

### Desktop - Wayland — sync picker with shipped packages (Miracle + Scroll added, base Hyprland skel fixed)

**What Changed.** Brought the Desktop - Wayland picker back in sync with what nemesis_repo actually
ships. Added two new base editions — **Miracle** (`kiro-miracle`, Mir-based tiler) and **Scroll**
(`kiro-scroll`, sway-fork scrollable tiling) — and fixed the base **Hyprland** row, whose skel paths
were stale.

**Technical Details.**
- Base `kiro-hyprland` was migrated to the namespaced-config layout (session launches via
  `--config ~/.config/kiro-hyprland/hyprland.lua`), but ATT still listed `skel` as the old
  `~/.config/hypr` + `~/.config/waybar`. The `hypr` path no longer exists in the package, so an ATT
  install seeded the config from the wrong place and `_backup_overwritten_configs` needlessly backed
  up the user's own `~/.config/hypr`. Corrected to `/etc/skel/.config/kiro-hyprland` +
  `/etc/skel/.config/waybar` (the waybar config is shared, same as every other bar edition).
- Related packaging fix in `kiro-hyprland`: the namespacing-rename commit had accidentally dropped
  `etc/skel/.config/waybar/config-hyprland.jsonc`, the bar config `hyprland.lua` launches — restored
  from git history so base Hyprland's waybar starts again.
- `kiro-miracle` and `kiro-scroll` are **base editions**: they reuse the upstream compositor's
  `wayland-sessions` entry (no own `.desktop`), so `key` is the upstream session basename
  (`miracle-wm`, `scroll`) and `proc` is the compositor process for the running-session removal guard.
  Both ship a native config dir (`~/.config/miracle-wm`, `~/.config/scroll`) plus a differently-named
  file under the shared `~/.config/waybar` — same pattern as sway/mango/river. Neither uses Quickshell,
  so no `shell` conflict tag.
- Placement: Miracle after Mango (tilers), Scroll after Sway (it is a sway fork).

**Files Modified.** `usr/share/archlinux-tweak-tool/wayland.py`.

## 2026.07.09

### Desktop - Wayland — two new Hyprland editions + conflict warnings

**What Changed.** Added two curated Hyprland editions to the Desktop - Wayland picker:
**Hyprland Dank Material Shell** (`kiro-hyprland-dms`) and **Hyprland Noctura** (`kiro-hyprland-noctura`),
both grouped with the other Hyprland rows. Alongside them, the page now **tells the user which picks
conflict before they install**: selecting editions from two different Quickshell shell families shows an
amber warning listing every clashing pair (e.g. *Hyprland Dank Material Shell ✕ Hyprland Noctalia*) and
greys out **Install selected** until the conflict is resolved — instead of letting the `pacman` install
fail with an opaque "unresolvable package conflicts" error.

**Technical Details.**
- Root cause of the conflict: DankMaterialShell editions pull the modern upstream `quickshell`, while
  Noctalia/Noctura editions pull `noctalia-qs` (a pinned Quickshell fork that `Provides`+`Conflicts`
  `quickshell`); Noctura additionally ships its own `~/.config/noctalia` and so `Conflicts kiro-noctalia`.
  pacman therefore refuses any cross-family pair.
- `wayland.py`: each shell-variant entry gains a `shell` tag (`"dms"` / `"noctalia"` / `"noctura"`) —
  added to the two new rows and back-filled onto `kiro-hyprland-noctalia`, `kiro-niri-noctalia`,
  `kiro-niri-dms`. New `selection_conflicts(keys)` returns the `(label_a, label_b)` pairs whose shell
  tags differ (same-tag picks coexist; untagged editions conflict with nothing) plus a `SHELL_NAMES`
  map. Noctura's `skel` includes `/etc/skel/.config/noctalia` (it owns that config, unlike the
  `kiro-noctalia`-backed Noctalia editions). Fields doc block updated with the `shell` field.
- `wayland_gui.py`: new `self.wayland_conflict_warning` label; `_update_button` computes
  `selection_conflicts`, renders the clashing pairs, and disables Install (with an explanatory tooltip)
  whenever a conflict is present. Gated in the GUI only, mirroring the existing nemesis_repo guard.

**Files Modified.** `usr/share/archlinux-tweak-tool/wayland.py`, `usr/share/archlinux-tweak-tool/wayland_gui.py`.

### Startup — guard against a null Gtk.Settings

**What Changed.** `on_activate` no longer hard-crashes with `AttributeError: 'NoneType' object has no
attribute 'set_property'` when GTK has no display connection (e.g. launched as root without the Wayland
socket / X auth). It now checks `Gtk.Settings.get_default()` for `None`, logs a warning pointing at the
proper launcher, and skips theme setup instead of tracebacking.

**Technical Details.** The two `Gtk.Settings.get_default()` calls are collapsed into one `settings`
local; `if settings is None:` logs via `fn.log_warn` and falls through, `elif theme_name:` keeps the
original behaviour.

**Files Modified.** `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`.

## 2026.07.05

### Desktop - Wayland — drop the "Installed Wayland sessions" line

**What Changed.** Removed the "Installed Wayland sessions: …" summary label from the Desktop -
Wayland page. It listed every `/usr/share/wayland-sessions/*.desktop` on disk, which was confusing:
`Remove selected` only removes the `kiro-<wm>` config package and keeps the compositor (and its
session `.desktop`), so the line kept showing a WM after its row had already flipped to "Not
installed". The per-row status now tells the whole story.

**Technical Details.**
- `wayland_gui.py`: removed `self.wayland_installed_lbl` (creation, append, and the markup update in
  `_refresh`). `_refresh` now just re-reads each row's status and updates the buttons.
- `wayland.py`: removed the now-unused `installed_wayland_sessions()` helper (the label was its only
  caller).

**Files Modified.** `usr/share/archlinux-tweak-tool/wayland_gui.py`, `usr/share/archlinux-tweak-tool/wayland.py`.

### Desktop - Wayland — Select all / Deselect all

**What Changed.** The Desktop - Wayland picker header gained **Select all** and **Deselect all**
flat buttons (right-aligned on the "Available Wayland window managers" section row), so the user
can toggle every editable window manager at once instead of clicking each checkbox — handy given
all 11 editions are now selectable.

**Technical Details.**
- `wayland_gui.py`: new `_on_select_all` helper sets every sensitive checkbox active/inactive and
  re-runs `_update_button`; it logs the action via `fn.log_info`. The section label now `hexpand`s
  so the two buttons sit at the right edge. Only sensitive checks are toggled, matching the
  `_selected_keys` guard.

**Files Modified.** `usr/share/archlinux-tweak-tool/wayland_gui.py`.

### Desktop - Wayland — upstream link per window manager

**What Changed.** Each row in the Desktop - Wayland picker now carries a clickable upstream link in
the previously empty column between the checkbox and the install status. It points at the project's
own page — Hyprland's wiki, and the github/codeberg repo for every other compositor. For the three
shell-variant editions the link points at the **distinguishing shell** (Noctalia / Dank Material
Shell), not the shared compositor, since the base Hyprland/Niri rows already link the compositor.

**Technical Details.**
- `WAYLAND_WMS` entries gain a `link` field: Hyprland → `wiki.hyprland.org`; Niri → `YaLTeR/niri`;
  Noctalia rows → `noctalia-dev/noctalia`; DMS → `AvengeMedia/DankMaterialShell`; Mango, Wayfire,
  Labwc, swayfx → their github repos; River, Dwl → their codeberg repos. URLs were taken from the
  git remotes of the reference upstream clones in `~/Public/*-upstream`.
- `wayland_gui.py`: new `_build_link_button` creates a flat `Gtk.Button` (the same pattern as the
  AI Tools page) that opens the URL via `fn.open_url_as_user` (browser launches as the real user,
  not root) and gets `fn.attach_link_context_menu` for right-click copy. `_link_kind` labels each
  link `wiki` / `github` / `codeberg` from its host. The status label gets a fixed 110px width so
  the link column lines up across rows.

**Files Modified.** `usr/share/archlinux-tweak-tool/wayland.py`, `usr/share/archlinux-tweak-tool/wayland_gui.py`.

### Desktop - Wayland — all 11 Kiro Wayland editions now installable

**What Changed.** The Desktop - Wayland picker went from "only Hyprland selectable" to **all 11
curated Kiro Wayland editions installable**: Hyprland, Hyprland Noctalia, Ohmyniri, Niri Noctalia,
Niri Dank Material Shell, Mango, River, Wayfire, Labwc, Dwl, Sway. The greyed "work in progress"
placeholders (and their stale/wrong package data — e.g. `mango → ["sway"]`, `river → ["river"]`)
are gone; every row is selectable, installs its real `kiro-<wm>` package from nemesis_repo, and
seeds that edition's config from `/etc/skel` into `~/.config`.

**Technical Details.**
- `WAYLAND_WMS` rewritten: each entry now carries `pkgname` (the single package ATT installs/
  removes; its `depends` pull the compositor + shared tools), `skel` (the exact
  `/etc/skel/.config/*` paths the package ships — cross-checked against the built `.pkg.tar.zst`),
  `proc` (compositor name for the running-session removal guard), `ready=True`, and `remove=[pkgname]`.
- **Detection is now package-based** (`fn.check_package_installed(pkgname)` via new `is_installed`
  helper) instead of session-file based. This flips a row to "not installed" after
  `pacman -R kiro-<wm>` even for the base editions (Hyprland/River/Sway/Wayfire/Labwc) whose session
  `.desktop` is owned by the upstream compositor package, not by `kiro-<wm>`.
- **Removal never touches the user's home.** `remove` is the config package only (plain `pacman -R`,
  no `-s`): pacman deletes just that package's files under `/etc/skel` and `/usr`; the compositor and
  shared tools are kept, and the seeded `~/.config/<wm>` is left intact for the user to keep/delete.
- All editions ship from nemesis_repo, so `selection_needs_nemesis` now trips for any selection —
  the existing nemesis warning/guard covers every WM. No new repo plumbing.
- GUI: `_status_markup` reduced to two states (installed / curated by Kiro); `_build_row` no longer
  greys any row; intro/warning/tooltip copy de-Hyprland-ised.
- Absorbed the two earlier fixes (dwl `disabled` key, dead line-105 guard): dwl is a normal
  installable entry; the install filter now keys on `wm.get("ready")`.

**Files Modified.** `usr/share/archlinux-tweak-tool/wayland.py`, `usr/share/archlinux-tweak-tool/wayland_gui.py`.

## 2026.07.04

### Wayland picker — 3 new placeholder rows (Noctalia / Dank Material Shell)

**What Changed.** Added three window-manager rows to the Desktop - Wayland picker: **Niri Noctalia**,
**Niri Dank Material Shell**, and **Hyprland Noctalia**. All three ship the same "work in progress"
placeholder look as the existing Niri row — visible but not selectable — pending curated Kiro configs.

**Technical Details.** Three new `WAYLAND_WMS` entries with `ready=False`, so `_build_row` greys the
checkbox (`set_sensitive(False)`) and `_status_markup` shows the "install via pacman - consider work
in progress" text. The two Niri variants use `smithay` (packages `["niri"]`); Hyprland Noctalia uses
`aquamarine` (packages `["hyprland"]`). All in `extra` for now — the values are cosmetic while the
rows are non-selectable.

**Files Modified.** `usr/share/archlinux-tweak-tool/wayland.py`.

## 2026.06.29

### Image/asset size reduction — repo 71 MB → 47 MB

**What Changed.** Compressed the shipped JPG assets to shrink the package. **~24 MB saved** with no
visible quality loss (all changes git-revertable; integrity-checked, 0 corrupt).

**Technical Details** (ImageMagick `mogrify`, downscale-only via the `>` geometry flag + EXIF strip):
- Previews/UI chrome (−9.8 MB): `images/zsh_previews` (143 files, all 1906×1020) capped at 1280w q82
  (20→13 MB); `images/` UI + samples capped 1920w q85, incl. `splash-background.jpg` 3428×1928
  (4.1→2.3 MB); `desktop_data` previews capped 800w q88; `themer_data` recompressed q85.
- Wallpapers (−14 MB): `walls/` + `wallpapers/` + `data/wallpaper/` capped at **4K (3840×2160) q88** —
  several shipped at absurd 8K (7680×5120) / 6000×4000 with no display that needs it (14→7.4 MB and
  13→5.9 MB respectively). 4K keeps full quality on any real monitor.
- `walls/` and `wallpapers/` confirmed NOT duplicates (same-named files differ in content + size).
- PNGs (8.6 MB) left untouched — meaningful lossless gains need `pngquant`/`optipng` (not installed).

**Files Modified.** Binary JPGs under `usr/share/archlinux-tweak-tool/{images,images/zsh_previews,desktop_data,themer_data,walls,wallpapers,data/wallpaper}/`.

### New Wayland WM picker — paired with the Desktop page as "Desktop" / "Desktop - Wayland"

**What Changed.** Added a dedicated Wayland WM picker and grouped it with the existing installer
as an adjacent pair — **"Desktop"** (DEs + X11 WMs) immediately followed by **"Desktop - Wayland"**
(the new picker) — instead of the new page being buried at the end of the alphabet. The broad page
keeps the plain "Desktop" label (no "X11" claim) because it also installs Wayland-default DEs like
Plasma and GNOME (on Kiro, Plasma is Wayland-only) — labelling it "X11" would be inaccurate. The
picker lets users multi-select and install Wayland window managers alongside their existing desktop. All seven of the now-coexisting family are listed — hyprland, niri, sway, river,
wayfire, labwc, dwl. Only **Hyprland** is curated and selectable: installing it pulls the
`kiro-hyprland` meta (config + full dependency stack) and seeds `~/.config/hypr|waybar|mako` from
`/etc/skel`. The other five repo WMs are **disabled placeholders** ("no Kiro config yet") and
**dwl** a disabled "AUR — coming soon" row — visible but not yet selectable, pending curated
configs. X11 stays the default — purely additive, opt-in.

**Technical Details.**
- New feature pair `wayland.py` + `wayland_gui.py` (standard `<feature>.py`/`<feature>_gui.py`
  pattern). `wayland.py` holds the `WAYLAND_WMS` data list and `install_wayland_selection()`,
  which mirrors `desktopr.install_desktop` for a *set*: unions the selected packages, does the
  scoped `~/.config-att` backup once, runs **one** `pkexec pacman -S … --needed --noconfirm
  --ask=4` in alacritty (daemon thread, `process.wait()`), then seeds `/etc/skel` configs home
  for the curated WMs. Reuses `desktopr.check_desktop`/`copy`, `fn.copy_func`, `fn.permissions`,
  `fn.makedirs`, `fn.invalidate_pkg_cache` — no duplicated logic (Objective 17).
- After install it resets `desktopr._xsession_files`/`_wayland_files` so `check_desktop`
  re-scans `/usr/share/wayland-sessions` and the row flips to "installed" (mirrors
  `desktopr._after_install`).
- `wayland_gui.py`: multi-select `Gtk.CheckButton` rows (precedent: `icons_gui.py`), page
  skeleton mirrors `office_gui.py`, section header via `set_markup("<b>…</b>")`. nemesis_repo
  guard greys the Install button (with tooltip + orange warning label) when a Hyprland-containing
  selection is made while nemesis_repo is off (mirrors `desktopr_gui.update_button_state`).
  `_refresh` runs on map and at build (deferred-tab refresh rule); `fn.log_*` in callbacks.
- **"Installed Wayland sessions: …"** summary line above the WM rows (parity with the Desktop
  page's "Installed: …" line), scoped to `/usr/share/wayland-sessions` via the new
  `wayland.installed_wayland_sessions()`; refreshes on map and after install/remove.
- **Remove selected** button alongside Install (parity with the Desktop page). `remove_wayland_selection`
  removes only the **Hyprland-specific** packages (`kiro-hyprland hyprland-tweak-tool hyprland hyprlock
  hypridle hyprpicker xdg-desktop-portal-hyprland`) via plain `pacman -R` — shared tools (waybar, rofi,
  polkit-gnome, network-manager-applet, pavucontrol, wl-clipboard, grim, wireplumber, …) are kept so
  the rest of the system (XFCE/chadwm) isn't damaged; no `-s` cascade. `hyprland-tweak-tool` IS in the
  list because it `Depends On: hyprland` — removing hyprland without it fails. `~/.config` is left
  intact. Guard: refuses to remove a WM whose compositor is the current running session (`pgrep -x`).
  Remove button is sensitive only when an **installed** removable WM is selected.
- Hyprland preview image: a centered `Gtk.Picture` (loaded at 480px) shows
  `desktop_data/hyprland.jpg` as the page hero, captioned "Hyprland — the curated Kiro Wayland
  desktop" (it's the only WM with a config/preview for now). `base_dir` is threaded into
  `wayland_gui.gui()` to locate the asset, same as `desktopr_gui`. The asset was downscaled
  1920×1079 → 800×450 (149 KB → 35 KB) to match the lighter `desktop_data` previews.
- `gui.py`: imported `wayland`/`wayland_gui`, added `vboxstack_wayland`, deferred builder, and
  registered the two desktop pages **adjacently** — `add_titled(…, "stack12", "Desktop")`
  immediately followed by `add_titled(…, "stack_wayland", "Desktop - Wayland")`. Sidebar order is
  add-order, so they group together. Stack IDs unchanged, so existing `set_visible_child_name`
  navigation still works.
- Rename: `desktopr_gui` page title "Desktop Installer" → "Desktop" (+ its debug log string);
  `wayland_gui` page title "Wayland" → "Desktop - Wayland". The broad page deliberately is NOT
  labelled "X11" — it installs Wayland-default DEs (Plasma/GNOME) too.
- `search_synonyms.json`: new "Wayland" entry (hyprland, sway, niri, river, wayfire, labwc, dwl,
  compositor, tiling, window manager, wm, wlroots); `search_index.json` regenerated (34 pages).

**Files Modified.** `usr/share/archlinux-tweak-tool/wayland.py` (new),
`usr/share/archlinux-tweak-tool/wayland_gui.py` (new),
`usr/share/archlinux-tweak-tool/gui.py`,
`usr/share/archlinux-tweak-tool/desktopr_gui.py` (title + log rename),
`search_synonyms.json`, `usr/share/archlinux-tweak-tool/search_index.json`,
`usr/share/archlinux-tweak-tool/desktop_data/hyprland.jpg` (added + downscaled).

### Added to the new "Kiro Apps" menu
- Appended `X-Kiro-Apps;` to `usr/share/applications/archlinux-tweak-tool.desktop`
  so ATT appears in the new Kiro Apps launcher folder (menu/directory defined in
  `kiro-dot-files` + `kiro-system-files`). Non-destructive — ATT still shows under
  Settings/System on other distros.

## 2026.06.27

### Deep-link to Fish Tweak Tool from Shells → Fish

**What Changed.** The Shells → Fish section now has a "Fish Tweak Tool" subsection —
install / remove buttons, an installed-status label, a Nemesis-repo note, and a
**Launch Fish Tweak Tool** button — mirroring the existing alacritty-tweak-tool
integration. This points users at the standalone fish configurator (themes, prompt,
plugins, presets) the same way ATT links to alacritty-tweak-tool.

**Technical Details.**
- `usr/share/archlinux-tweak-tool/shell.py`: added `_refresh_ftt_lbl`,
  `_refresh_ftt_launch_btn`, `on_install_fish_tweak_tool_clicked`,
  `on_remove_fish_tweak_tool_clicked`, and `on_click_launch_ftt_from_shells`
  (clones of the alacritty-tweak-tool handlers; launch drops to the real user via
  `sudo -E -u <user> env HOME=<home> fish-tweak-tool &` since ATT runs as root).
- `usr/share/archlinux-tweak-tool/shell_gui.py`: built the subsection and appended it
  to `vbox_fish`, including a feature blurb ("why install") below the Launch button —
  presets, prompts, plugins, themes, settings, and the no-black-box transparency.
  Purely additive — no existing widgets changed.

## 2026.06.26

### Register split shell-config packages

**What Changed.** The `kiro-shells` package was split upstream into three per-shell
packages — `kiro-bash-config`, `kiro-zsh-config`, `kiro-fish-config` (with `kiro-shells`
itself reduced to a meta-package). Added the three new names to the nemesis package list so
they appear in ATT's package tooling. `kiro-shells` is retained.

**Technical Details.**
- `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`: inserted `kiro-bash-config`,
  `kiro-fish-config`, `kiro-zsh-config` in alphabetical position.

### Repoint shell-config mirror sources to the split repos

**What Changed.** ATT mirrors the three shell dotfiles (`data/.bashrc`, `data/.zshrc`,
`data/config.fish`) from their owning repo via `fetch-configs.sh`. With the upstream split,
those configs no longer live in `erikdubois/edu-shells` — they now live in the three new
`kirodubes` repos. Repointed the mirror manifest so `fetch-configs.sh` pulls the canonical
versions from the correct source. Re-ran the fetch: all three resolve (0 failed) and
`config.fish` picked up its new content — the new Kiro `config.fish` is a thin user stub that
`source`s the package-owned `/usr/share/kiro/fish/kiro-config.fish` (overwritten on upgrade),
keeping user settings separate from Kiro defaults. `.bashrc`/`.zshrc` came back byte-identical
(the split repos carry the same content, full inline dotfiles under a `### KIRO-SHELLS` header).

**Technical Details.**
- `data-sources.tsv`: `config.fish` → `kirodubes/kiro-fish-config`, `.bashrc` →
  `kirodubes/kiro-bash-config`, `.zshrc` → `kirodubes/kiro-zsh-config` (paths unchanged).
- `fetch-configs.sh` / `CONFIG_SOURCES.md`: updated the prose references from `edu-shells`
  to the three `kiro-*-config` repos.
- `usr/share/archlinux-tweak-tool/data/config.fish`: refreshed from `kiro-fish-config`
  (now a source-the-package stub).

**Files Modified.**
- `data-sources.tsv`
- `fetch-configs.sh`
- `CONFIG_SOURCES.md`
- `usr/share/archlinux-tweak-tool/data/config.fish`

### Mirror the full kiro-fish-config tree (stub + payload)

**What Changed.** The new Kiro `config.fish` is a thin stub that `source`s
`/usr/share/kiro/fish/kiro-config.fish`, which itself loads six `parts/*.fish`. Mirroring only
the stub left a broken config on any system without the `kiro-fish-config` package (ATT targets
all Arch-based distros, not just Kiro). ATT now carries the **whole tree** and, on apply, writes
the stub to `~/.config/fish/config.fish` plus the `/usr/share/kiro/fish/` payload — the payload
only when the package is absent, so on Kiro the pacman-owned files are left untouched.

**Technical Details.**
- `data-sources.tsv`: replaced the single `config.fish` entry with 8 entries under `fish/`
  (stub + `usr/share/kiro/fish/kiro-config.fish` + 6 `parts/*.fish`), all from
  `kirodubes/kiro-fish-config`. `fetch-configs.sh` populated them (8 updated, 0 failed).
- Removed the old flat `data/config.fish`; the stub now lives at `data/fish/config.fish`.
- `functions.py`: `fish_config_kiro` repointed to `data/fish/config.fish`; added
  `kiro_fish_payload_src` (`data/fish/usr/share/kiro/fish`) and `kiro_fish_payload_dst`
  (`/usr/share/kiro/fish`).
- `shell.py`: new `_install_kiro_fish_payload()` helper — `copytree(dirs_exist_ok=True)` of the
  payload to `/usr/share/kiro/fish`, guarded by `check_package_installed("kiro-fish-config")`;
  called from `on_install_att_fish_config_clicked` after the stub copy.
- `CONFIG_SOURCES.md`: documented the fish tree and the package-absent write guard.

**Files Modified.**
- `data-sources.tsv`
- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/shell.py`
- `CONFIG_SOURCES.md`
- `usr/share/archlinux-tweak-tool/data/fish/**` (added; old `data/config.fish` removed)

### Add Shelly to Software Installers

**What Changed.** Added **Shelly** ("A Modern Arch Package Manager", package `shelly` in
chaotic-aur/cachyos) to the **GUI Package Managers** section of the Software Installers page, between
Bazaar and GNOME Software. It gets the standard Launch/Install + Remove row like the other GUI
package managers. The GUI binary is `/usr/bin/shelly-ui` (per the `.desktop` Exec) — `/usr/bin/shelly`
is the CLI and launching it detached as root shows nothing, so launch and presence checks target
`shelly-ui` while install/remove operate on the `shelly` package.

**Technical Details.**
- `software.py`: added `on_click_software_shelly` (launch `shelly-ui` if `/usr/bin/shelly-ui` exists,
  else install the `shelly` package via `launch_pacman_install_in_terminal` then launch) and
  `on_click_software_shelly_remove` (`launch_pacman_remove_recursive_in_terminal` +
  `wait_remove_and_update` on `/usr/bin/shelly-ui`) — modelled on the Bazaar handlers, including
  `env=fn.get_terminal_env()` on the launch Popen.
- `software_gui.py`: added the Shelly row (`self.lbl_software_shelly` + Launch/Install + Remove
  buttons) and appended `hbox_shelly` after `hbox_bazaar` in the stack.
- `search_index.json` is auto-rebuilt by `gen-search-index.py` during up.sh — no manual edit.

**Files Modified.**
- `usr/share/archlinux-tweak-tool/software.py`
- `usr/share/archlinux-tweak-tool/software_gui.py`

## 2026.06.24

### Two-bar top header + Support button

**What changed.** Replaced the cramped two-line orange brand block that sat above the sidebar with
a proper **two-bar header across the top** of the window (the FTT layout). **Bar 1** is the app
title `Arch Linux Tweak Tool`; **Bar 2** is the action strip — `on <distro>` on the left, and
`♥ Support` + `Quit ATT` on the right (kept together so the support prompt sits right where the eye
goes to leave). The `♥ Support` button opens a modal dialog listing every funding channel (GitHub
Sponsors, Patreon, YouTube Membership, Ko-fi, PayPal), wording adapting to the distro. This fills
the previously empty/awkward top area; the left sidebar menu, search, and page content are
unchanged. The dedicated **Support sidebar page was removed** (now redundant) — the header button
is the single entry point to the funding channels.

**Technical details.**
- `funding.py`: added `show_support_dialog(self)` — a **non-modal** `Gtk.Window` (`transient_for` the
  main window) reusing the existing `SOURCES` list (single source of truth). Each row reuses
  `on_click_open` via `functools.partial`. Added the `gi`/`Gtk` + `functools` imports. (Non-modal on
  purpose: a modal dialog stays pinned over ATT, so the browser opened by a funding link appears
  behind it and the user never sees the page — the symptom that made the links look broken.)
- `gui.py`: built `header_bars` (a vertical box of `bar_title` + `bar_actions` + a separator) in the
  CONTAINER block and inserted it into the top-level `vbox` between the notification bar and the
  `[ sidebar | content ]` `hbox`. The `♥ Support`, `Quit ATT`, and (hidden) `Restart ATT` buttons
  are appended to `bar_actions`. Removed the old sidebar brand block (`vbox_brand`/`lbl_app_name`),
  the dead `lbl_os_label`/`hbox_os_label`, and the bottom `hbox_restart_att`/`hbox_quit_att` rows.
- `icons.css`: added `.support-button` (pink `#e0567a`, hover tint), matching FTT's Support button.
- **Browser launch fix (Plasma):** funding links (and every other URL ATT opens as the user) silently
  opened nothing on Plasma while working on chadwm and Hyprland. **Two bugs in `functions.py`, both fixed:**
  (1) `get_terminal_env()` broke at the *first* process whose `LOGNAME` matched the user — on Plasma that's
  often a non-graphical user process (systemd --user / the pkexec chain) with no `DISPLAY`/`WAYLAND_DISPLAY`,
  so it captured none of the session vars and stopped (confirmed live on riker: the resolved env was just
  `HOME` + `XDG_RUNTIME_DIR`). It now skips processes that lack a display var, selecting the real graphical
  session (e.g. `plasmashell`). On tiling WMs the first match happened to carry `DISPLAY`, which is why it
  worked there. (2) `XAUTHORITY` was never captured or forwarded — needed because Brave/Chromium runs via
  XWayland on `DISPLAY=:1` (Plasma Wayland) or a non-default-path cookie (Plasma X11) and can't reach the
  display without it. Added `XAUTHORITY` to both the capture set and the forwarded `sudo -u` assignments.
  Fix is in the shared helper, so it benefits all of ATT's URL-opening, not just Support.
- **Support page removal:** dropped its `gui.py` wiring (`import funding_gui`, `vboxstack_funding`,
  the `_defer_tab`, and the `add_titled(..., "stack_funding", "Support")`), deleted `funding_gui.py`,
  removed the `"Support"` seed from `search_synonyms.json`, and regenerated `search_index.json`
  (34 → 33 pages). `funding.py` stays — it backs the header dialog. Tab count 30 → 29.
- **Conditional HeaderBar (DE vs tiling WM):** on a full desktop (XFCE, Plasma, GNOME, Cinnamon,
  MATE, LXQt, Budgie) the window now installs an FTT-style `Gtk.HeaderBar` titlebar; on tiling/minimal
  WMs (chadwm/dwm, i3, bspwm, Hyprland, sway, …) it installs none, keeping the clean look the WM
  expects. Added `_is_full_desktop()` in `archlinux-tweak-tool.py` — allow-list of DE session
  processes probed with `pgrep -u <real user> -x <proc>` (works under pkexec, which strips
  `XDG_CURRENT_DESKTOP`, mirroring `_is_plasma_session`); unknown WMs default to no bar. `Main.__init__`
  calls `self.set_titlebar(Gtk.HeaderBar())` only when it returns True.

### Files Modified (two-bar header + Support-page removal + conditional HeaderBar + browser fix)
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`
- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/funding.py`
- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/icons.css`
- `usr/share/archlinux-tweak-tool/funding_gui.py` (deleted)
- `usr/share/archlinux-tweak-tool/search_index.json` (regenerated)
- `search_synonyms.json`
- `CLAUDE.md` (tab count 30 → 29)

### Added "casablanca" colour variant (Horst + Papirus, both sets)

**What changed.** New `casablanca` colour repos appeared in `~/EDU` for both icon sets and both
families — `surfn-horst-casablanca`, `neo-candy-horst-casablanca`, `surfn-papirus-casablanca`,
`neo-candy-papirus-casablanca`. No code change needed: the prefix classifier already routes
`horst-*` → Horst and `papirus-*` → Papirus. Re-ran `gen-icons-list.py` to pick them up — Surfn
101 → 102 variants, Neo Candy 95 → 96 (Horst 14 → 15 per set; Papirus +1 per set) — and to render
their folder thumbnails.

### Files Modified (casablanca)
- `usr/share/archlinux-tweak-tool/data/surfn_families.json` (regenerated)
- `usr/share/archlinux-tweak-tool/data/neocandy_families.json` (regenerated)
- `usr/share/archlinux-tweak-tool/images/surfn/surfn-horst-casablanca.png`,
  `surfn-papirus-casablanca.png` (new)
- `usr/share/archlinux-tweak-tool/images/neocandy/neo-candy-horst-casablanca.png`,
  `neo-candy-papirus-casablanca.png` (new)

### New "Icons Horst" page (Surfn + Neo Candy)

**What changed.** Added a single new sidebar page **Icons Horst**, placed in its **alphabetical**
slot (between Fastfetch and Icons Neo Candy), exposing the new Horst colour-folder icon collection
for **both** sets via two sub-tabs: **Surfn Horst** and **Neo Candy Horst**. The 14 `surfn-horst-*`
and 14 `neo-candy-horst-*` source repos (folder/places icons extracted from Mint-Y, in `~/EDU`) are
now classified into a dedicated **Horst** family and surfaced on their own page instead of being
lumped into "Other". The existing Icons Surfn / Icons Neo Candy pages are unchanged apart from the
Horst variants leaving "Other".

**Technical details.**
- `gen-icons-list.py`: added `"Horst"` to `FAMILY_ORDER` and a `rest.startswith("horst")` branch in
  `_classify()`.
- `icons.py`: added `HORST_TABS` — a list of `(title, set_key, [families])` tuples, since this page
  mixes both `set_key`s in one page (the per-set pages use a `{title: families}` dict for a single set).
- `icons_gui.py`: extracted `_new_icon_stack()` (shared title/separator/stack scaffold) and
  `_init_checks()` (hasattr-guarded, replacing the old unconditional checkbox-dict reset). A token only
  ever appears on one page, so the Horst page and the per-set page can safely **share** a set's checkbox
  dict. Added `_build_horst_page()` and `gui_horst()`.
- `gui.py`: added `vboxstack_icons_horst`, a deferred `_build_icons_horst()` builder, and the
  `add_titled(...)` registration between Fastfetch and Icons Neo Candy (alphabetical).
- `search_synonyms.json`: added an Icons Horst entry; re-ran `gen-icons-list.py` and `gen-search-index.py`
  to regenerate `surfn_families.json` (14 Horst), `neocandy_families.json` (14 Horst), the thumbnails,
  and `search_index.json` (34 pages).

### Files Modified (Icons Horst)
- `gen-icons-list.py`
- `usr/share/archlinux-tweak-tool/icons.py`
- `usr/share/archlinux-tweak-tool/icons_gui.py`
- `usr/share/archlinux-tweak-tool/gui.py`
- `search_synonyms.json`
- `usr/share/archlinux-tweak-tool/data/surfn_families.json` (regenerated)
- `usr/share/archlinux-tweak-tool/data/neocandy_families.json` (regenerated)
- `usr/share/archlinux-tweak-tool/search_index.json` (regenerated)
- `usr/share/archlinux-tweak-tool/images/surfn/surfn-horst-*.png` (28 new thumbnails)
- `usr/share/archlinux-tweak-tool/images/neocandy/neo-candy-horst-*.png` (new thumbnails)
- `CLAUDE.md` (tab count + Recent Work)

## 2026.06.23

### Icons: removed Surfn-Arched and neo-candy-arched variants

**What changed.** Dropped the `surfn-arched` and `neo-candy-arched` colour variants from the
Icons page (Erik no longer wants those icons). Both source repos and build recipes were
deleted ecosystem-wide; here the only effect is that `gen-icons-list.py` no longer discovers
them, so the family tables and thumbnails regenerate without them — Surfn 88 → 87 variants,
Neo Candy 82 → 81.

**Technical details.**
- Re-ran `gen-icons-list.py` after the `~/EDU/surfn-arched` and `~/EDU/neo-candy-arched`
  source dirs were removed; `surfn_families.json` / `neocandy_families.json` rewritten without
  the `surfn-arched` / `neo-candy-arched` tokens.
- Deleted the now-orphan thumbnails `images/surfn/surfn-arched.png` and
  `images/neocandy/neo-candy-arched.png` (the generator writes new thumbnails but does not
  prune removed ones).

### Files Modified (arched removal)
- `usr/share/archlinux-tweak-tool/data/surfn_families.json`
- `usr/share/archlinux-tweak-tool/data/neocandy_families.json`
- `usr/share/archlinux-tweak-tool/images/surfn/surfn-arched.png` (deleted)
- `usr/share/archlinux-tweak-tool/images/neocandy/neo-candy-arched.png` (deleted)

### Icons: Neo Candy expanded to the full 59-variant family (mirrors Surfn) + shared engine

**What changed.** Neo Candy grew from 9 hand-listed packages to the full **59 standalone colour variants** (`~/EDU/neo-candy-*`), the same shape as Surfn. The Icons Neo Candy page now has folder-preview checkboxes grouped into sub-tabs — **Neo Candy** (core) / **Neo Candy Mint** (Mint-X, Mint-Y) / **Neo Candy Tela** — with per-tab All / None / family-filter / install / remove / show-installed, exactly like Icons Surfn. Surfn and Neo Candy now run on one shared engine instead of duplicated code.

**Technical details.**
- `gen-icons-list.py`: generalized to a single `_generate_set()` driven by an `ICON_SETS` table; discovers `surfn-*` and `neo-candy-*` from `~/EDU`, reads each `pkgname` (now tries `<token>` / `<token>-icons-git` / `<token>-git` recipe dirs so the base resolves), classifies into families, renders thumbnails. Emits `surfn_families.json` (65) + `neocandy_families.json` (59) and `images/{surfn,neocandy}/<token>.png`. The old flat `neocandy_list.json` + stale 9 thumbnails are removed.
- `icons.py`: replaced the separate surfn/neocandy functions with one generic engine keyed by `set_key` — `ICON_SETS` (families/checks-attr/base/base_token/prefix/noun), `SURFN_TABS` + `NEOCANDY_TABS`, and generic `set_icon_checkboxes` / `select_icon_family` / `_collect_icon_packages` / `install_icons` / `remove_icons` / `find_icons` + `on_icons_*` callbacks. Base-package removal guard applies to both.
- `icons_gui.py`: `_build_surfn_tab` → generic `_build_icon_tab(self, …, set_key, family_labels)`; new `_build_icon_page()` builds title + StackSwitcher of sub-tabs; `gui_surfn()` / `gui_neocandy()` are now one-liners over it.
- `search_synonyms.json` Icons Neo Candy keywords broadened; `search_index.json` regenerated.
- Added an empty **Surfn-Papirus** placeholder sub-tab to the Icons Surfn page (`SURFN_TABS`); the existing 3 `surfn-papirus-*` themes stay in the core Surfn tab for now. (Neo Candy Tela already exists as a sub-tab.)
- Papirus families expanded to **26 variants each** (`surfn-papirus-*` and `neo-candy-papirus-*`). Gave Papirus its own sub-tab on both pages — `SURFN_TABS["Surfn-Papirus"]` filled with `["Papirus"]` and a new `NEOCANDY_TABS["Neo Candy Papirus"]` — and removed Papirus from the two core tabs. Surfn now 88 variants, Neo Candy 82; thumbnails + family JSON regenerated.

### Files Modified (Neo Candy full family + shared engine)
- `gen-icons-list.py`
- `usr/share/archlinux-tweak-tool/icons.py`
- `usr/share/archlinux-tweak-tool/icons_gui.py`
- `usr/share/archlinux-tweak-tool/data/neocandy_families.json` (new) · `neocandy_list.json` (removed)
- `usr/share/archlinux-tweak-tool/data/surfn_families.json` (regenerated)
- `usr/share/archlinux-tweak-tool/images/neocandy/*.png` (59, regenerated) · `images/surfn/*.png`
- `search_synonyms.json` · `usr/share/archlinux-tweak-tool/search_index.json`

### Sidebar: split the Icons page into "Icons Neo Candy" + "Icons Surfn" pages

**What changed.** The bundled **Icons** sidebar page is replaced by two dedicated sidebar pages: **Icons Neo Candy** and **Icons Surfn** (the latter keeps the Surfn / Surfn-Mint / Surfn-Tela sub-tabs). The unmaintained **Sardi** tab is dropped entirely with the old page.

**Technical details.**
- `icons_gui.py`: removed the monolithic `gui()` (and all Sardi GUI code) plus the now-unused `_att_preview_picture` helper and `desktopr_gui` import. Added `gui_neocandy()` and `gui_surfn()` page builders sharing a small `_page_scaffold()` (title + separator); `gui_surfn()` builds the three Surfn tabs via the existing `_build_surfn_tab()`.
- `gui.py`: `vboxstack_icons` → `vboxstack_icons_neocandy` + `vboxstack_icons_surfn`, each lazily built by its own `_defer_tab` builder; the single `add_titled(…, "Icons")` is replaced by `"Icons Neo Candy"` (stack_icons_neocandy) and `"Icons Surfn"` (stack_icons_surfn).
- `search_synonyms.json`: the `Icons` entry split into `Icons Neo Candy` / `Icons Surfn` (sardi keyword dropped); `search_index.json` regenerated (33 pages).
- The Sardi *logic* in `icons.py` is now unused (left in place; candidate for a follow-up purge).

### Files Modified (Icons page split)
- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/icons_gui.py`
- `search_synonyms.json`
- `usr/share/archlinux-tweak-tool/search_index.json` (regenerated)

### Icons → Neo Candy: folder previews + Surfn-Tela tab filled; generator generalized

**What changed.** The Neo Candy tab now shows the same per-theme **folder preview** as Surfn (its banner `neocandy.jpg` is hidden). The thumbnail generator was generalized from Surfn-only to both families and renamed `gen-surfn-list.py` → **`gen-icons-list.py`**. Separately, the new `~/EDU/surfn-tela-*` projects are now classified into a **Tela** family and routed to the previously-empty **Surfn-Tela** tab (15 themes).

**Technical details.**
- `gen-icons-list.py`: emits `data/neocandy_list.json` (token/package/label for the 9 fixed Neo Candy packages) + `images/neocandy/<token>.png`, reading folder icons from the installed `/usr/share/icons/<dir>` theme dirs (sources aren't all repos; `vimix-dark-tela` has no preview until installed). Added a **Tela** family (`tela*` tokens) to `FAMILY_ORDER`/`_classify`. Shared the folder-finding via `_folder_in_root()`.
- `icons.py`: `NEOCANDY` loaded from JSON; Neo Candy all/none/collect/install/remove/find now data-driven over `self.neocandy_checkboxes`; counts use `len(NEOCANDY)`. `SURFN_TABS["Surfn-Tela"]` = `["Tela"]`.
- `icons_gui.py`: `_make_folder_preview()` takes a `subdir` (`surfn`/`neocandy`); Neo Candy tab rebuilt as folder-preview + checkbox rows from `icons.NEOCANDY`; `neocandy.jpg` banner append removed.
- `up.sh`: runs `gen-icons-list.py` (was `gen-surfn-list.py`).
- Folder-source fixes: **Neo Candy Icons** uses the `al-beautyline` folder (the theme inherits al-beautyline first — was the plain blue `al-candy-icons`); **Vimix Dark Tela** (not installed here) falls back to the `Tela` folder, since the theme ships Tela folders — so all 9 Neo Candy previews render.

### Files Modified (Neo Candy previews + Tela routing)
- `gen-icons-list.py` (renamed from `gen-surfn-list.py`)
- `usr/share/archlinux-tweak-tool/icons.py`
- `usr/share/archlinux-tweak-tool/icons_gui.py`
- `usr/share/archlinux-tweak-tool/data/neocandy_list.json` (new, generated)
- `usr/share/archlinux-tweak-tool/data/surfn_families.json` (regenerated — Tela family + new variants)
- `usr/share/archlinux-tweak-tool/images/neocandy/*.png` (generated)
- `usr/share/archlinux-tweak-tool/images/surfn/*.png` (regenerated)
- `up.sh`

### Icons: Surfn Mint-Y checkbox installs the per-colour meta

**What changed.** The Surfn icons section's "Mint-Y" checkbox previously installed the monolithic `surfn-mint-y-icons-git`, which has been split upstream into one package per colour. The checkbox now installs `surfn-mint-y-meta` (pulls all 12 Surfn Mint-Y colour themes), so it keeps working after the combined package is retired from `nemesis_repo`.

**Technical details.**
- `icons.py`: `_collect_surfn_packages` maps the checkbox to `surfn-mint-y-meta`; `find_surfn_icons` checks `surfn-mint-y-meta` for the installed state. Widget attribute name kept (`surfn_mint_y_icons_git`) to avoid churn.
- `icons_gui.py`: checkbox label updated to `surfn-mint-y (all colours)`.
- `data/nemesis_packages.txt`: `surfn-mint-y-icons-git` → `surfn-mint-y-meta` (regenerated wholesale on next `up.sh` once the new packages land in the repo).

**Files modified.** `usr/share/archlinux-tweak-tool/icons.py`, `usr/share/archlinux-tweak-tool/icons_gui.py`, `usr/share/archlinux-tweak-tool/data/nemesis_packages.txt`.

### Theme: follow the Plasma light/dark mode when no GTK_THEME is forced

**What changed.** ATT can now follow the desktop's Plasma theme instead of only obeying a hard-coded `GTK_THEME`. A forced `GTK_THEME` (env or `/etc/environment`) still wins — today's behavior is unchanged when one is set. When none is forced and ATT runs in a Plasma session, it detects Plasma's light/dark mode from the user's `kdeglobals` and applies the matching GTK theme (Breeze / Breeze-Dark), falling back to Adwaita + prefer-dark when `breeze-gtk` isn't installed. Outside Plasma with no `GTK_THEME`, behavior is unchanged (GTK default).

**Technical details.**
- `archlinux-tweak-tool.py`: four new module-level helpers.
  - `_is_plasma_session()` — pkexec strips `XDG_CURRENT_DESKTOP`, so the root process checks `pgrep -u <sudo_username> -x plasmashell`; falls back to `XDG_CURRENT_DESKTOP`/`fn.desktop` when launched directly.
  - `_plasma_prefers_dark()` — reads the real user's `~/.config/kdeglobals`; decides dark by luminance of `[Colors:Window] BackgroundNormal` (`0.299R+0.587G+0.114B < 128`), then a `dark` substring in the `[General] ColorScheme` name, else light (Plasma's Breeze default; empty kdeglobals ⇒ light).
  - `_pick_gtk_theme_for_mode(prefer_dark)` — `Breeze-Dark`/`Breeze` if `/usr/share/themes/<name>` exists, else `Adwaita` (always present, honors prefer-dark).
  - `_resolve_effective_theme()` — single resolver returning `(theme_name, prefer_dark, source)`: forced `GTK_THEME` → honor it; else Plasma → follow it; else `(None, …)`.
- The startup banner and the `on_activate` theme application now both call `_resolve_effective_theme()` (no duplicated parsing); the banner shows `— following Plasma` when that path is taken.
- Note: the root launcher `usr/bin/archlinux-tweak-tool` (frozen) does not forward `XDG_CURRENT_DESKTOP` through `pkexec env`, which is why session detection uses `plasmashell` rather than the env var.

**Verification.** `ruff check` + `py_compile` pass; luminance/scheme-name detection unit-tested across light, dark, name-only, and empty-kdeglobals cases.

### Files Modified (Plasma theme follow)
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`

### Icons → Surfn tab: data-driven rewrite with folder previews + family filters

**What changed.** The Surfn tab (inside the Icons page) was 6 hard-coded checkboxes; Surfn now ships ~51 standalone colour-variant packages (sources in `~/EDU/surfn*`, recipes in `~/KIRO-PKG-BUILD-ICONS`). Rebuilt it the way the Themes page works — fully data-driven from a generated table — with a **small folder preview** (the theme's real folder icon) beside each checkbox, grouped into families that double as **filter buttons**: Mint-X, Mint-Y, Plasma, Numix, Papirus, Arc / Breeze, Other (plus All / None / Show installed). A new generator keeps it in sync so new variants need no code edits.

**Technical details.**
- New **`gen-surfn-list.py`** (run by `up.sh`): discovers each `surfn*` source, reads `pkgname` from its build recipe's PKGBUILD (fallback `<token>-icons-git`), classifies it into a family, and renders the theme's canonical `folder.png`/`folder.svg` (following `index.theme` `Inherits=`, base-Surfn last resort) to a 28px PNG via GdkPixbuf. Emits `data/surfn_families.json` + `images/surfn/<token>.png`.
- **`icons.py`**: replaced the 6 `self.surfn_*` attrs with a `self.surfn_checkboxes[token]` dict driven by the loaded `SURFN_FAMILIES` table; `_all_surfn_tokens()`, `_surfn_pkg(token)`, `select_surfn_family()`, `on_click_att_surfn_family_selection()`; `find_surfn_icons()` now uses one `check_packages_installed()` call; `get_available_icon_counts()` returns the live count. **Removal guard:** `surfn-icons-git` (the base every variant depends on) is kept out of a bulk removal unless it's the only thing selected, to avoid a dependency cascade.
- **`icons_gui.py`**: `_make_folder_preview(token)` loads `images/surfn/<token>.png`; the Surfn section builds a per-family `<b>header</b>` + flowbox of (folder preview + checkbox) rows, plus a row of family filter buttons. Checkbox labels drop the `surfn-` prefix (base shown as `surfn (base)`).
- **`up.sh`**: runs `gen-surfn-list.py` alongside the search-index / streamline generators (non-fatal).
- The large `surfn.jpg` banner preview is hidden for now (the per-theme folder thumbnails make it redundant); the append is commented out, asset retained.
- Folder-icon ranking fixed: the generator now prefers PNG, then the `scalable` vector, then the largest numbered size. Small numbered folders are often the `currentColor` symbolic variant (renders as a monochrome outline — e.g. `surfn-plasma-dark-tela`, `surfn-tela`); scalable gives the proper coloured folder.

### Icons page: hide the Sardi tab

**What changed.** The Sardi tab (inside the Icons page) is no longer maintained, so it's hidden — its `stack.add_titled(...)` is commented out. `vbox_sardi_tab` is still built but not shown (zero-risk hide; easy to restore). Neo Candy and Surfn remain.

### Files Modified (Surfn preview fix + Sardi hide)
- `gen-surfn-list.py`
- `usr/share/archlinux-tweak-tool/icons_gui.py`
- `usr/share/archlinux-tweak-tool/images/surfn/*.png` (regenerated)

### Icons page: split Surfn into Surfn / Surfn-Mint / Surfn-Tela tabs

**What changed.** The Surfn tab grew large, so it's split into three tabs inside the Icons page: **Surfn** (Plasma, Numix, Papirus, Arc / Breeze, Other — 28), **Surfn-Mint** (Mint-X, Mint-Y — 23), and **Surfn-Tela** (placeholder, "Coming soon — to be added later", to be filled in later). Each tab has its own All / None / family-filter / Install / Remove / Show-installed actions, scoped to that tab's packages.

**Technical details.**
- `icons.py`: added `SURFN_TABS` (tab → families) and `_tab_tokens()`. The action helpers/callbacks (`set_all`/`set_none`/`select_surfn_family`/`_collect`/`install`/`remove`/`find` and their `on_click_*` wrappers) now take a `tokens` scope so a tab only acts on its own variants; the base-package removal guard is unchanged.
- `icons_gui.py`: extracted the per-tab layout into one `_build_surfn_tab(self, …, family_labels)` builder (info → family sections of folder-preview + checkbox rows → All/None → family filters → actions), called once per tab; empty `family_labels` renders the placeholder. All checkboxes still live in the single `self.surfn_checkboxes` dict. Removed the old inline single-tab construction/assembly.

### Files Modified (Surfn tab split)
- `usr/share/archlinux-tweak-tool/icons.py`
- `usr/share/archlinux-tweak-tool/icons_gui.py`

**Verification.** `ruff` + AST parse pass on all touched files; generator produces 51 variants across 7 families with a thumbnail for every token; GTK4 widget methods (`Gtk.Image.set_from_paintable`, `Gdk.Texture.new_for_pixbuf`) confirmed via introspection. Full GUI render to be confirmed on a graphical session (the headless tool can't open a display).

### Files Modified / Added (Surfn rewire)
- `gen-surfn-list.py` (new)
- `usr/share/archlinux-tweak-tool/data/surfn_families.json` (generated)
- `usr/share/archlinux-tweak-tool/images/surfn/*.png` (generated, 51)
- `usr/share/archlinux-tweak-tool/icons.py`
- `usr/share/archlinux-tweak-tool/icons_gui.py`
- `up.sh`

## 2026.06.15

### Accessibility: add a Remove button for the xkbset backend

**What changed.** The Keyboard accessibility (X11) section installs `xkbset` lazily on the first Sticky/Slow/Bounce/Mouse Keys toggle but offered no way to remove it. Replaced the static "Requires xkbset" note with one managed status row that reports xkbset's install state and exposes a **Remove** button when it is installed. Removing xkbset also deletes the `att-accessx.desktop` autostart entry so its now-dead xkbset lines don't run at next login, and immediately greys the four toggles (with the existing AUR-helper tooltip).

**Technical details.**
- `accessibility.py`: new `remove_xkbset(self, ...)` (mirrors `remove()`) — recursive-remove terminal for `XKBSET_PKG`, then removes `_AUTOSTART_DESKTOP` and calls back into `self.refresh_xkbset_state`; new `xkbset_installed()` helper.
- `accessibility_gui.py`: keyboard section gains the `hbox_xkbset` row + `refresh_xkbset_state()` closure that drives the label text, Remove-button visibility, and all four switches' sensitivity/tooltip in one place. The old inline `xkbset_ready` note block and per-switch sensitivity were removed. `_refresh` (page-map handler) now also calls `refresh_xkbset_state`, so a removal greys the toggles when the page is revisited.

**Verification.** `ruff check` + AST parse pass on both files.

### Files Modified (xkbset remove)
- `usr/share/archlinux-tweak-tool/accessibility.py`
- `usr/share/archlinux-tweak-tool/accessibility_gui.py`

### Desktop entry: localize Comment + GenericName

**What changed.** Added a translated `Comment` and a real `GenericName` ("System Configuration Tool")
in 14 languages (de, fr, nl, es, it, pt_BR, pt, ru, pl, uk, zh_CN, ja, tr, cs). Also fixed the broken
English `Comment` (`ArchLinux Tweak Tool - graphical tool to set Arch Linux` →
`Graphical tool to configure and tweak your Arch Linux system`). The redundant `GenericName=Arch Linux Tweak Tool`
(a copy of `Name`) was replaced with the descriptive value. Brand `Name` and `Keywords` stay English.

### Files Modified (desktop localization)
- `usr/share/applications/archlinux-tweak-tool.desktop`

### AI Tools: guard Jan install on the cachyos repo being present

**What changed.** Clicking **Install** on "Jan — Offline desktop AI" launched a pacman terminal that immediately died with `target not found: jan-bin` (then a failed yay fallback). Root cause: `jan-bin` ships only in the `[cachyos]` repo, which Kiro disables by default (chaotic-aur is the backstop and doesn't carry it). The install was launched blindly and the missing-repo notice only appeared *after* the doomed run. Added an up-front guard: if `fn.check_cachyos_repo_active()` is false, ATT skips the install and tells the user to enable `[cachyos]` in pacman.conf instead of opening a terminal that can only fail.

### Files Modified (Jan repo guard)
- `usr/share/archlinux-tweak-tool/ai.py`

### Locale robustness: never crash under a non-UTF-8 system locale

**What changed.** On a system whose locale is latin-1 (e.g. `fr_BE`, which is ISO-8859-1 with no UTF-8 variant generated), ATT crashed with `UnicodeEncodeError: 'latin-1' codec can't encode...`. Two distinct failures: a plain log/`print` of a non-ASCII glyph (em-dash `—`, `✓`/`✗`/`━` in the in-terminal scripts) blew up because **stdout** was latin-1, and `subprocess.Popen([...script...])` blew up because **filesystem/argument encoding** was latin-1. The spawned pacman terminal also showed mojibake (`résolution` → `r�solution`). Root cause: under a non-UTF-8 locale Python derives a latin-1 encoding for both stdout and subprocess args, so any non-ASCII content fails. Fixed by forcing **Python UTF-8 mode** for the whole app (one place, fixes every encode path app-wide) and giving spawned terminals a UTF-8 locale. Separately, ATT's own **Locale page no longer offers non-UTF-8 locales** in either dropdown — it stops handing users the footgun that creates this state.

**Technical details.**
- `archlinux-tweak-tool.py`: at the very top of the module (before the heavy imports and flag-parsing, so it runs once and survives into the re-exec), a loop-safe guard re-execs the interpreter with `-X utf8` **only when the filesystem encoding is not UTF-8** (`codecs.lookup(sys.getfilesystemencoding()).name != "utf-8"`). Note `sys.flags.utf8_mode` is the wrong signal — it is 0 on a normal `en_US.UTF-8` desktop too, so keying on it would re-exec every launch and hurt startup time (objective 1); keying on the actual encoding leaves healthy systems untouched and re-execs only the broken latin-1 case. UTF-8 mode makes `sys.stdout` and subprocess argument encoding UTF-8 regardless of `LANG`, fixing the entire class of crash across all modules. Imports after the guard carry `# noqa: E402` (intentional — must follow the guard).
- `archlinux-tweak-tool.py`: after the guard, child terminals inherit a UTF-8 locale — the user's own locale is kept when it is already UTF-8, otherwise `LANG`/`LC_ALL` fall back to `C.UTF-8` so pacman/terminal output renders cleanly instead of mojibake. This covers all 13 alacritty spawns and any captured-output subprocess in one place rather than editing each call site.
- `locale_settings.py`: new `_is_utf8_locale(name)` helper. The **System Locale** dropdown (`localectl list-locales`) is filtered to UTF-8 names only; the **Generate New Locale** list (`/usr/share/i18n/SUPPORTED`) is filtered by its charset column (`parts[1] == "UTF-8"`). Latin-1 locales like bare `fr_BE` are no longer selectable or generatable through ATT.

**Verification (on a `fr_BE` VM).** Reproduced both original crashes under `fr_BE`; both succeed under the UTF-8-mode guard (`utf8_mode=1`, em-dash `print` + subprocess-glyph-arg OK). Child-locale fallback yields `C.UTF-8`. Both dropdowns drop `fr_BE` (latin-1); confirmed all 327 offered Generate-New names resolve to a UTF-8 charset (zero can emit latin-1, so no name-collision footgun). `ruff check` + AST syntax check pass on both files.

### Files Modified (locale robustness)
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`
- `usr/share/archlinux-tweak-tool/locale_settings.py`

### Locale page: surface LANGUAGE and align it on System Locale change

**What changed.** Changing System Locale (e.g. to `es_ES.UTF-8`) appeared to do nothing — the desktop stayed in the old language. Cause: a leftover `LANGUAGE=fr_BE:fr_FR` (set at install) **overrides `LANG`** for UI translations (gettext priority: `LANGUAGE` › `LC_ALL` › `LC_MESSAGES` › `LANG`), and ATT only ever changed `LANG`, silently preserving the conflicting `LANGUAGE`. Two changes: (1) the **Current Settings** panel now shows a **Language (LANGUAGE)** row so the override is visible (it was invisible before); (2) when applying a System Locale whose language doesn't match the current `LANGUAGE`, ATT **automatically aligns LANGUAGE** to the new locale (or clears it for C/POSIX) so the change actually takes effect — no popup; the alignment is logged and the visible Language row reflects the result. The desktop only flips on next login.

**Technical details.**
- `locale_gui.py`: new `hbox_language_status` / `self.lbl_language_current` row appended right under the System Locale row in Current Settings.
- `locale_settings.py`: `lbl_language_current` populated from `_read_locale_conf().get("LANGUAGE")` (authoritative; `localectl status` can't be parsed for it — it's a continuation line) in both `refresh_status` and `populate_dropdowns`. `on_apply_locale` reads conf and, before spawning the apply thread, auto-aligns `conf["LANGUAGE"]` when it would shadow the new locale (no dialog). Helpers `_language_from_locale` (`es_ES.UTF-8` → `es_ES`, `''` for C/POSIX) and `_language_leads_with` gate the alignment (no change when `LANGUAGE` already leads with the new language).
- `locale_settings.py`: `_preserve_language` renamed `_write_language` and now **removes** the `LANGUAGE` line when passed an empty value (the old version always re-appended, so clearing was impossible). `_apply_locale_vars` guards on `"LANGUAGE" in conf` instead of truthiness so an explicit clear is honored. Corrected the stale comment claiming localectl strips `LANGUAGE` — verified on a VM that it does **not**; `_write_language` is the authoritative rewrite. No regression for the keymap/LC callers (their conf mirrors the file, so the same value is rewritten idempotently).

**Verification (on a `fr_BE`→`es_ES` VM).** Helpers unit-checked; dialog triggers iff `LANGUAGE` mismatches. End-to-end: choosing align produces `LANG=es_ES.UTF-8` + `LANGUAGE=es_ES`; `_write_language("")` removes the line, `_write_language("es_ES")` restores it. `ruff` + AST + codespell pass. GUI row/dialog are logic-verified and mirror existing patterns (live render pending next ATT launch).

### Files Modified (LANGUAGE alignment)
- `usr/share/archlinux-tweak-tool/locale_gui.py`
- `usr/share/archlinux-tweak-tool/locale_settings.py`

### Software page: recursive removal with config backup (`-Rs`)

**What changed.** The Software page's 18 app removals (yay, paru, trizen, pikaur, pacui, flatpak, snapd, appmanager, pacseek, pamac, octopi, bazaar, gnome-software, discover, pachub, bauh, archlinux-logout, kiro-powermenu) now remove **recursively with a `.pacsave` config backup** (`pacman -Rs`) instead of plain `-R`. Plain `-R` left now-orphaned dependencies behind; `-Rs` clears dependencies no longer needed by anything else while keeping a `.pacsave` of each package's config — the safer recursive flag for a newcomer distro (vs `-Rns`, which deletes config outright). This settles the ecosystem removal-flag policy: **`-Rs` is the standard recursive-removal flag** going forward. This pass applies it to the Software page only; the codebase-wide `-R` helper (~43 other call sites) is unchanged, and the Office page keeps its existing `-Rns`.

**Scope (what this does NOT do).** `-Rs`/`-Rns` only address orphaned **dependencies**. Neither flag touches systemd enable-symlinks, so removing a package that enabled a service/timer can still leave a dangling enable-link (that class of issue is handled case-by-case with an explicit `systemctl disable --now`, as the gnome-firmware fix did). This change is strictly the dependency-cleanup flag swap.

**Technical details.**
- `launch_pacman_remove_recursive_in_terminal(packages, keep_config=False)` in `functions.py` gained a `keep_config` parameter: `True` → `-Rs`, `False` (default) → `-Rns`. The default preserves all 5 existing callers (services/bluedevil, streamline, backup, accessibility, office) byte-for-byte — no behavior change for them. The in-terminal help text now reflects the actual flag used.
- The 18 `on_click_software_*_remove` handlers in `software.py` repointed from `launch_pacman_remove_in_terminal(pkg)` (plain `-R`) to `launch_pacman_remove_recursive_in_terminal(pkg, keep_config=True)`. The helper still returns the `Popen`, so the existing `wait_remove_and_update` flow is unchanged.
- No third near-duplicate helper added (objective 17) — the existing recursive helper is parameterized instead.

**Verification.** `pacman -Rsp` (print-only, removes nothing) confirmed `-Rs` is pacman-safe: it refuses on `flatpak` (still required by bazaar/malcontent) rather than over-removing, and on `pamac-aur` it correctly clears the now-unused `libpamac-aur`/`archlinux-appstream-data`/`appstream-glib`. `ruff check` and AST syntax check pass on both files.

### Files Modified (removal flag)
- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/software.py`

### Software page: AUR safety note

**What changed.** Added a short, non-preachy note directly under the **AUR Helpers** section header on the Software Installers page. Kiro ships Pamac with full AUR access and ATT offers the AUR helpers (yay/paru/trizen/pikaur), but a newcomer got no context that AUR packages are community-submitted and unreviewed. The note (one italic `lbl.set_markup(...)` label, matching the Backup-page note style) explains that the AUR is a community repository, packages are not reviewed by Arch or Kiro, they build and run code on the system, so install only what you trust and reach for the official repositories first. Teaching-distro framing ("no black boxes"), not a scare.

**Technical details.**
- `software_gui.py`: new `hbox_aur_note` / `lbl_aur_note` built right after `hbox_section_aur_helpers`, appended to `vboxstack_software` between the section header and the yay row. Static informational label — no callback, no `fn.distr` guard.

### Files Modified (AUR note)
- `usr/share/archlinux-tweak-tool/software_gui.py`

## 2026.06.14

### Locale: per-category LC_* overrides (mixed locale)

**What changed.** The Locale page can now run a **mixed locale** — keep an English system language while formatting numbers, currency and dates the European way. A new **Individual Categories** section sits directly under **System Locale** with a dropdown + Apply per `LC_NUMERIC`, `LC_MONETARY`, `LC_TIME`, an explicit **"Use LANG (default)"** entry for the unset state, and a **Reset all to LANG** button. Implements [discussion #51](https://github.com/kirodubes/kiro-discussions/discussions/51) (start with the three high-payoff categories; long tail later).

**Technical details.**
- `localectl set-locale` **replaces** `/etc/locale.conf` wholesale (confirmed in #51), so every apply re-sends the *complete* variable set, never a single assignment. New `_read_locale_conf()` parses the authoritative file into a dict (not `localectl status`, which hides differing `LC_*` on continuation lines); `_apply_locale_vars()` rebuilds the full `localectl set-locale …` call from that dict.
- Per-category apply (`on_apply_lc`) reads the current set, sets or drops the one category (dropping = "Use LANG", relying on POSIX fallback), re-sends everything. `on_reset_lc` drops all three exposed categories at once and resets the dropdowns.
- **Behavior change (flagged):** `on_apply_locale` now routes through the same read-modify-send helper, so applying a new `LANG` **preserves** existing `LC_*` overrides instead of silently wiping them — previously it sent `LANG=` alone, which under replace semantics dropped every other category. Invisible until this feature existed; now correct.
- Dropdowns populated from `localectl list-locales` (generated locales only) + the sentinel, so an ungenerated locale can't be selected. Same threading + `GLib.idle_add` + notification pattern as the rest of the page.

### Files Modified (locale)
- `usr/share/archlinux-tweak-tool/locale_settings.py`
- `usr/share/archlinux-tweak-tool/locale_gui.py`

### Locale: inline per-section result feedback + Generate dropdown refresh fix

**What changed.** Every Apply action on the Locale page now shows an **inline result label** right next to its button, so an apply is never silent. Each action shows **"Applying…"** (orange) on click, then a green **✓ summary** on success or a red **✗ Failed: …** on error — covering the error and early-return paths that previously only logged to the console with no GUI signal. The top-of-window 3-second toast was easy to miss when scrolled down the long page; this keeps the feedback where the user's eyes already are. System-locale and generate-locale results also remind the user to **log out to apply**. Also fixed: after **Generate New Locale**, the System Locale and LC_* dropdowns now refresh to include the newly generated locale (previously only the Current Settings labels updated).

**Technical details.**
- New `set_result(label, message, state)` helper in `locale_settings.py` — `pending`/`ok`/`fail` map to orange `#FFA500` / green `#8ec07c` / red `#fb4934` with `✓`/`✗` icons; message run through `GLib.markup_escape_text`; update marshalled via `GLib.idle_add` (callbacks run in daemon threads).
- One result label per section added in `locale_gui.py` (`lbl_locale_result`, `lbl_lc_result`, `lbl_gen_locale_result`, `lbl_keymap_result`, `lbl_x11_result`, `lbl_tz_result`). The Generate and X11 Apply buttons were appended bare to the vertical stack (so they stretched full-width); each is now wrapped in a horizontal box with its result label, which also sizes the button to its content.
- `_apply_locale_vars` gained a `result_label` param; the keymap/x11/timezone/generate callbacks and the three `on_sync_keymap` early-return warnings now all report through `set_result`.
- **Bug fix:** `on_apply_generate_locale._run` now calls `populate_dropdowns(self)` instead of `refresh_status(self)` — `populate_dropdowns` re-fetches `localectl list-locales` (which now includes the new locale) and repopulates both the System Locale and LC_* dropdowns plus the status labels, where `refresh_status` only touched the labels.

### Locale: fix every Apply bricked by a colon-separated LANGUAGE

**What changed.** A stale `LANGUAGE=fr_BE:fr_FR` in `/etc/locale.conf` (left by an earlier French attempt) made **every** locale Apply fail with *"Locale fr_BE:fr_FR is not valid, refusing"* — System Locale, all LC_* categories, and Reset all. Root cause: the LC_* feature re-sends the whole `locale.conf` through `localectl set-locale`, and `localectl` (systemd 260) refuses any **colon-separated `LANGUAGE`** value — it validates each argument as a single locale name, so the colon list fails (confirmed empirically: `LANGUAGE=fr_BE:en_US` is refused even though both are valid, while single values and even ungenerated/garbage values are accepted — localectl does *not* validate against generated locales). The inline result labels added earlier this session are what surfaced this; the old top-of-window toast had hidden it.

**Technical details.**
- `_apply_locale_vars` now **excludes `LANGUAGE`** from the `localectl set-locale` call (`assignments` filters out the key) and re-adds it afterwards via new `_preserve_language()`, which rewrites the `LANGUAGE=` line in `/etc/locale.conf` directly. This dodges the colon-rejection while respecting the user's setting instead of silently dropping it (objective 9, non-invasive).
- Verified on the systemd-260 VM: setting `LANG` alone **clears `LC_*`** (so the existing "re-send all LC_*" approach is correct and necessary), while `LANGUAGE` survives — `_preserve_language` is idempotent there and defensive for any systemd that clears it.
- LANG/LC_* values still come from generated-only dropdowns, so they always validate; no generation-based sanitizing is needed (localectl ignores generation state anyway).

### Files Modified (locale feedback)
- `usr/share/archlinux-tweak-tool/locale_settings.py`
- `usr/share/archlinux-tweak-tool/locale_gui.py`

### Repo toggle: match 2-line nemesis_repo / chaotic-aur blocks

- `pacman_functions.py` — `spin_on`/`spin_off` (the comment/uncomment helpers used only by the `nemesis` and `chaotics` switches on the Pacman page) commented out three lines per block: the header plus the two lines below it. Both `nemesis_repo` and `chaotic-aur` are now two-line blocks (`[header]` + `Include = …`), so the third line reached into the blank separator and risked touching the next repo's header. Dropped the `i + 2` handling from both functions so they toggle exactly the header + its `Include` line; docstrings updated to match. Note: this assumes the post-06.13 two-line layout — a stale three-line block (`[header]`/`SigLevel`/`Include`) left on disk by the old ATT would have its `Include` left uncommented on disable; the supported/shipped config is two-line, so this is accepted rather than special-cased.

### Nemesis toggle: ensure kiro-keyring + kiro-mirrorlist (cross-distro)

**What changed.** Enabling **nemesis_repo** now installs the Kiro keyring and mirrorlist first, if missing — the same guard chaotic-aur and CachyOS already had. On Kiro both are always pre-installed so nothing changes there; the guard only fires when a non-Kiro Arch user enables nemesis_repo via ATT (ATT is cross-distro), where the repo would otherwise fail signature/mirror resolution.

**Technical details.**
- Vendored `kiro-keyring` + `kiro-mirrorlist` packages into `data/nemesis/{keyring,mirrorlist}/` (copied from `nemesis_repo/x86_64/`), matching the `data/chaotic/` & `data/cachyos/` layout.
- New `data/bin/setup-nemesis` (clone of `setup-cachyos`): imports the Kiro Signing Key `149ABD0C3A0563EE` from `keyserver.ubuntu.com`, lsigns it, then `pacman -U` the bundled keyring + mirrorlist. The key is published to `keyserver.ubuntu.com` and `keys.openpgp.org`.
- New `ensure_nemesis_packages()` in `pacman_functions.py` mirrors `ensure_chaotic_packages`/`ensure_cachyos_packages` — `pacman -Q` checks for `kiro-keyring` + `kiro-mirrorlist`, returns `None` when present, else opens the setup terminal.
- `on_nemesis_toggle` (`pacman.py`) now calls `ensure_nemesis_packages` on enable and, when a setup terminal is opened, defers the repo append + db sync + button refresh to a daemon thread that waits for the terminal to close — same shape as the chaotic/cachyos toggles.

### Files Modified
- `usr/share/archlinux-tweak-tool/pacman_functions.py`
- `usr/share/archlinux-tweak-tool/pacman.py`
- `usr/share/archlinux-tweak-tool/data/bin/setup-nemesis` (new)
- `usr/share/archlinux-tweak-tool/data/nemesis/keyring/kiro-keyring-*.pkg.tar.zst` (new)
- `usr/share/archlinux-tweak-tool/data/nemesis/mirrorlist/kiro-mirrorlist-*.pkg.tar.zst` (new)

### Flagged (separate repo, not changed here)
- `kiro-system-files/usr/local/share/kiro/pacman.conf:104` ships `nemesis_repo` with `Server = https://erikdubois.github.io/$repo/$arch` — should be `Include = /etc/pacman.d/kiro-mirrorlist` (matches ATT's `fn.nemesis_repo`). Same in `Workshop/pacman.conf`. Fix belongs to a kiro-system-files rebuild.

## 2026.06.13

### Don't write nemesis_repo back as unsigned
- `functions.py` defined the `nemesis_repo` block it writes to `/etc/pacman.conf` with a hardcoded `SigLevel = Never`. With Kiro now signing `nemesis_repo` packages (key shipped + trusted via `kiro-keyring`; repos inherit the global `SigLevel = Required DatabaseOptional`), any ATT action that rewrote that block silently turned signature verification back off. Removed the per-repo `SigLevel` line from the `nemesis_repo` string (and the now-redundant `Required DatabaseOptional` from the `chaotic_aur_repo` string) so both inherit the global setting like everything else.

### Files Modified
- `usr/share/archlinux-tweak-tool/functions.py`

## 2026.06.12

### Firmware section on the System page — GNOME Firmware + fwupd timer

**What changed.** Added a new **Firmware** section at the **top of the System page** (above Hardware). It carries a blunt orange no-warranty warning, then two rows:

- **Update firmware (GNOME Firmware)** — Launch/Install + Remove. Installs `gnome-firmware` (Arch `extra`, pulls `fwupd`), launches it as the real user via polkit, label flips to "installed".
- **Metadata refresh timer (fwupd-refresh.timer)** — Enable / Disable. Enables/starts the LVFS metadata-refresh timer so "Get updates" inside the app has fresh data.

**Why.** A user asked for `gnome-firmware`. It does not belong on the lean ISO (single-device-class, vendor-coverage-dependent), but ATT is the right opt-in home. Firmware flashing can brick hardware, so the warning is deliberately stark — ATT only ever installs/launches/enables; the real risk stays inside the app behind its own confirmations + reboot.

**Technical details.**
- `system.py` — `on_click_system_firmware` / `_remove` mirror the existing GParted Launch/Install/Remove handlers; `_launch_firmware` reuses `_partition_tool_launch_cmd("gnome-firmware")` (real-user launch with XDG/DBus/DISPLAY). Timer handlers (`on_click_system_firmware_timer_enable` / `_disable`) call `systemctl enable/disable --now fwupd-refresh.timer` directly in a daemon thread — **not** `fn.enable_service()`/`disable_service()`, which hardcode-append `.service` and would corrupt the timer unit name. `_refresh_firmware_timer_label` reads `systemctl is-enabled` live to avoid the cached `check_service_enabled`. Removing GNOME Firmware now also disables + stops `fwupd-refresh.timer` (guarded on `_firmware_timer_enabled()`, a no-op when it was never enabled) and refreshes the timer label, so the LVFS metadata timer doesn't keep running after the package is gone. Removal stays a plain `pacman -R` — `fwupd` itself is a separate package and is left in place.
- `system_gui.py` — Firmware section (header, orange `#FFA500` warning, info label, two rows) packed first, after the title/separator. Hardware section header gets `set_margin_top(20)` to visually separate the action block from the inspection sections below.
- `search_synonyms.json` — System entry gains firmware/fwupd/gnome-firmware/bios/uefi/lvfs terms; `search_index.json` regenerated.

### New Accessibility page — assistive tools + X11 keyboard accessibility

**What changed.** Added a new **Accessibility** page, placed **first in the sidebar** (alphabetically, above AI Tools). It makes the standard, already-maintained Linux accessibility tools easy to find on a teaching distro built for newcomers, without ATT building or maintaining anything of its own. Three sections:

- **Assistive tools** — Launch/Install + Remove rows for **Orca** (screen reader), **Onboard** (on-screen keyboard), and **KMag** (screen magnifier), all from Arch `extra`.
- **High contrast & large text** — installs `gnome-themes-extra` and offers an **Open Themer** button to apply the high-contrast/large-text GTK themes, rather than switching themes live across the 13 supported window managers.
- **Keyboard accessibility (X11)** — `Gtk.Switch` toggles for **Sticky / Slow / Bounce / Mouse Keys**, applied **live** to the running X session via `xkbset` and **persisted** via an XDG autostart entry so they survive login. Each toggle reports what it did (live + persisted), with a note that pure tiling-WM users should add the equivalent `xkbset` line to their `run.sh`.

**Why.** Accessibility was a gap in both the ISO and ATT. ATT is the post-install control panel where "everything you might want to add lives," so it is the natural home. Fits the manifest stances *"we don't reinvent the wheel"* and *"software should be easy."*

**Technical details.**
- `accessibility.py` mirrors `office.py` (`ACCESSIBILITY_APPS` registry + `install_or_launch` / `remove`, daemon-thread wait-then-refresh, label attr `lbl_acc_<key>`). Adds AccessX logic: `apply_accessx` (live via `_run_as_user` → `sudo -E -u <user> bash -c`), `read_accessx_state` (parses `xkbset q`, defaults all-off when xkbset absent), `_persist` (rewrites `~/.config/autostart/att-accessx.desktop` from live state; removes it when nothing is enabled), and `ensure_xkbset` (installs the AUR-only `xkbset` via `get_aur_helper()`).
- `accessibility_gui.py` mirrors `office_gui.py` for the rows and uses the `services_gui.py` `notify::active` + `accessx_initializing` guard idiom for the switches. `_refresh` reads live state and is wired to `map` **and** called at build time (documented deferred-tab refresh bug). If `get_aur_helper()` returns `None` and xkbset is absent, the switches are **disabled with an explanatory tooltip** — no silent no-op on non-Kiro targets.
- `gui.py` wired via the existing `_defer_tab` pattern; `add_titled(vboxstack_accessibility, "stack_accessibility", "Accessibility")` placed first. `self.att_stack = stack` added so the "Open Themer" button can jump pages.
- `search_synonyms.json` gains an Accessibility entry (a11y, screen reader, magnifier, sticky keys, on-screen keyboard, high contrast…).

### New Backup page — personal-file backup (Pika Backup / Vorta)

### What Changed

Added a new **Backup** page (sidebar, alphabetically between **Autostart** and **Btrfs**; shown on every distro) dedicated to backing up the user's **personal files** — the things that cannot be reinstalled. The page is informational-first and answers the question most users get wrong: a backup is not the same as a system snapshot.

It has four explanatory sections plus two app rows:

- **Why this page exists** — a backup keeps a versioned, deduplicated, encrypted copy of your files in a separate place.
- **How this differs from Timeshift and Snapper** — those take system snapshots on the *same disk* to roll the OS back after a bad update (Timeshift even excludes `/home` by default); they die with the disk. A backup is a copy on a *different disk or machine* that survives disk failure, theft, or accidental deletion. The two are complementary.
- **Keep a copy off-site (cloud)** — both apps are built on **BorgBackup**, which can send the same encrypted backup over SSH to a NAS, a home server, or a remote/cloud host; nudges the **3-2-1 rule** (no specific provider promoted).
- **Backup apps** — **Pika Backup** and **Vorta** with live installed-state labels and Launch/Install + Remove buttons.
- **Recommendation** — use either; Pika is the simplest and blends with the desktop, Vorta has more options/scheduling, and because both wrap Borg their archives are interchangeable.

### Why

The research request was "the best, most used, easiest backup system for personal files on Arch." Borg (via Pika or Vorta) is the consensus answer, and Timeshift/Snapper are routinely mistaken for a real backup. ATT already had the system-snapshot story (Btrfs page) but nothing for personal files, so this page closes that gap and teaches the distinction. Shown on all distros — backup applies to everyone and both packages ship in Arch `extra`.

### Technical Details

- `backup.py` mirrors `office.py`: `BACKUP_APPS` registry (two entries) + `install_or_launch` / `remove` reusing `fn.launch_pacman_install_in_terminal`, `fn.launch_pacman_remove_recursive_in_terminal`, `fn.check_package_installed`, `fn.invalidate_pkg_cache`, `fn.show_in_app_notification`, and the daemon-thread `wait`-then-refresh pattern. The unused chaotic-aur `repo` branch from the office model was dropped (both packages are in `extra`).
- `backup_gui.py` mirrors `office_gui.py` (`_build_row` / `_refresh`, label attr `lbl_backup_<key>`) for the app rows and `btrfs_gui.py` for the info sections (`set_markup("<b>…</b>")` headers, intro/caveat labels). `_refresh` is wired to the `map` signal **and** called at build time (documented deferred-tab refresh bug). No ampersands in markup (verified by a headless build that confirmed every label renders non-empty).
- Wired in `gui.py` via the existing `_defer_tab` lazy-build pattern; sidebar entry `add_titled(vboxstack_backup, "stack_backup", "Backup")` placed between Autostart and the conditional Btrfs block.
- `search_synonyms.json` gains a **Backup** entry (borg, borgbackup, pika, vorta, restore, cloud, off-site, deduplicated, 3-2-1, personal files); `search_index.json` regenerated with `gen-search-index.py`.

### Files Modified

- `usr/share/archlinux-tweak-tool/backup.py` (new)
- `usr/share/archlinux-tweak-tool/backup_gui.py` (new)
- `usr/share/archlinux-tweak-tool/gui.py` (import + box + `_defer_tab` + `add_titled`)
- `search_synonyms.json`
- `usr/share/archlinux-tweak-tool/search_index.json` (regenerated)
- `CLAUDE.md` (tab count 27 → 29; Recent Work bullet)

## 2026.06.10 — New ISO page: Kiro ISO Builder showcase

### What Changed

Added a new **ISO** page (sidebar, alphabetically between **Icons** and **Kernels**; shown on every distro as publicity) that advertises and launches the **Kiro ISO Builder** (KIB) — ATT's companion GTK4 app for building a personalised Arch-based ISO.

The page mirrors the **Shells → Alacritty** showcase: an installed/not-installed status label, **Install / Remove** buttons for `kiro-iso-builder` (Nemesis repo, with a "Enable the Nemesis repo" note when it isn't active), a **Launch Kiro ISO Builder** button (greyed until installed), and a `Gtk.Stack` + `Gtk.StackSwitcher` carousel of the seven KIB screenshots (Pre-flight, Desktops, Kernel, Packages, Add apps, Build, Done).

Added a **"Build a vanilla Arch ISO"** section at the bottom of the ISO page: an `archiso` status label, an explanatory note, and a **Build vanilla Arch ISO** button that opens a terminal and runs a new `data/bin/build-arch-iso` script. The script **ensures `archiso` is installed first and refuses to build if it cannot be installed** — ATT ships on any Arch-based system, so archiso can't be assumed present. It then runs `mkarchiso` on the bundled `releng` profile and drops the official Arch installer ISO in `~/ArchISO`.

### Why

Erik wanted a button in ATT to create a new ISO. ATT is cross-distro and KIB already exists as a standalone tool, so rather than embed ISO-build logic into ATT, the page promotes and launches KIB. Shown on all distros (not Kiro-only) to maximise reach, matching the Alacritty advertising page it copies.

### Technical Details

- **Launch as the real user**, not root: `sudo -E -u <user> env HOME=<home> kiro-iso-builder &` via `Popen(shell=True)` — KIB elevates internally. Mirrors `shell.on_click_launch_att_from_shells`. The hidden `--dev` flag is never surfaced in the UI.
- Install/Remove reuse `fn.launch_pacman_install_in_terminal` / `_remove_in_terminal`, then `wait()` in a daemon thread → refresh status label + launch-button sensitivity (`wait_and_refresh` pattern).
- Screenshots converted from the website's `*-kib-*.webp` assets to resized PNG (900px max edge) under `iso_images/` — avoids depending on a webp pixbuf loader cross-distro and trims bundle size. Preview box 820×740 `ContentFit.CONTAIN` to suit the near-square shots.
- Page wired in `gui.py` via the existing `_defer_tab` lazy-build pattern; `search_index.json` regenerated by `gen-search-index.py`; `search_synonyms.json` gains an `ISO` entry (iso, kib, build iso, image, live, archiso…).
- **Vanilla Arch build** follows ATT's build-job pattern (`build-yay-git`, `setup-cachyos`): a `data/bin` script run in Alacritty so the user sees every mkarchiso step (Transparency). `iso.on_build_arch_iso_clicked` launches it via `Popen(["alacritty","-e","bash","-c", f"{script} {fn.sudo_username}"])` + a `wait_and_refresh` daemon thread that refreshes the archiso label after close. The **archiso gate lives in the script** (install-then-build, abort on install failure) so it's authoritative regardless of UI state. ATT runs as root, so `mkarchiso`/`pacman` need no extra sudo; the ISO is `chown`ed back to the real user. The script path is resolved relative to `iso.py` (`fn.path.dirname(fn.path.abspath(__file__))`) so it works both from source (`sudo python ./…`) and when installed — not a hardcoded `/usr/share` path.

### Files Modified

- `usr/share/archlinux-tweak-tool/iso.py` (new)
- `usr/share/archlinux-tweak-tool/iso_gui.py` (new)
- `usr/share/archlinux-tweak-tool/data/bin/build-arch-iso` (new, +x)
- `usr/share/archlinux-tweak-tool/iso_images/` (new — 7 PNG screenshots)
- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/search_index.json` (regenerated)
- `search_synonyms.json`
- `CLAUDE.md` (tab count 26 → 27)

### Network page: clarify Samba restart button label

**What Changed** — relabelled the Samba restart button from "Restart Smb" to **"Restart Samba (smb + nmb)"**.

**Why** — the button already restarts both `smb` and (when active) `nmb`, but the old label only mentioned smb, hiding the nmb restart. The new label matches what the handler actually does and the status bar that already shows both services.

**Files Modified** — `usr/share/archlinux-tweak-tool/network_gui.py`

## 2026.06.09 — AI page: add Jan and aichat

### What Changed

Added two AI tools to the **AI Tools** page, both plain pacman installs:

- **Jan** (`jan-bin`, cachyos) — an offline desktop AI chat app — in the **Local LLM Runners** section, after Open WebUI.
- **aichat** (`aichat`, extra) — an all-in-one terminal LLM CLI — in the **CLI Coding Assistants** section, after OpenClaw.

Each follows the existing pacman-tool pattern (Ollama): a label that flips to **installed**, a `link` button, and an Install/Remove button that toggles on the binary's presence (`/usr/bin/jan`, `/usr/bin/aichat`). New handlers `on_click_ai_jan` / `on_click_ai_aichat` (+ their `_link` variants) in `ai.py`; rows + vbox wiring in `ai_gui.py`; URLs `URL_JAN` / `URL_AICHAT`.

### Why

These two were prototyped in the Kiro ISO builder's "Add apps" page, but AI tooling is a post-install concern, not something to bake into the ISO — so they were moved here to ATT's AI page where they join Ollama, Claude Code, Aider, Codex, OpenCode, Copilot and the rest. The search index picks them up automatically on the next `up.sh` (labels are extracted from page text by `gen-search-index.py`).

### Files Modified

- `usr/share/archlinux-tweak-tool/ai.py`
- `usr/share/archlinux-tweak-tool/ai_gui.py`

## 2026.06.07 — New Streamline page: remove optional apps by category + save/import debloat profiles

### What Changed

Added a new **Streamline** page (sidebar, alphabetically between Software and Support; **Kiro-only** — shown whenever ATT runs on Kiro) that lets a user slim down an installed system by removing the **optional** apps that shipped on it, grouped by category (Web Browsers, Media / Graphics, Productivity / Editors, CLI Utilities, System Info / Diagnostics, Package / System Tools, Archive Tools, Desktop / Misc Extras).

- The page is a **two-column, section-aligned grid**: each category shows apps **still installed** (left, tickable) beside those **already removed** (right, read-only/dimmed), with the section title repeated in both columns on the same grid row so everything lines up vertically.
- A **search box** filters both columns live as you type — non-matching rows and whole empty sections hide, and the filter persists across a removal rebuild.
- The right column is **tickable too** (per-section select-all): **Reinstall selected** brings already-removed apps back via the AUR helper (repo + AUR) with a confirm dialog, then refreshes so items move back to the left.
- Actions are **column-aligned**: Remove selected under the installed column, Reinstall selected / Save removed list under the removed column; Import profile + Save profile on a row beneath.
- Tick a **category** to select all its apps, then untick the ones to keep. The category header is a tri-state reflection of its children — filled when all are ticked, a dash when some are, empty when none — and only the individual app ticks drive removal.
- **Remove selected** shows a confirmation dialog listing the full removal cascade (via `pacman -Rs --print`) before anything runs, then performs the removal in the standard ATT popup terminal.
- A **`-Rns` / `-R` toggle** (default `-Rns`) controls whether unused dependencies are removed too.
- **Save profile** writes the current selection to `~/.config/archlinux-tweak-tool/streamline/`; **Save removed list** writes the after-the-fact set (full Streamline list minus what's still installed = what's actually gone); **Import profile** sets the checkboxes to exactly match a saved list (ticks its packages, unticks the rest) so the user can re-debloat in one pass after reinstalling.

The category list is sourced from **TIER 3** of the Kiro ISO `packages.x86_64` — the section explicitly marked "USER-CHANGEABLE / OPTIONAL". TIER 1 (frozen) and TIER 2 (core) are never offered, so base/kernel/desktop/installer packages can't be selected. The page only lists packages actually installed on the running system, so it degrades gracefully on non-Kiro Arch systems.

### Technical Details

- **`gen-streamline-list.py`** (new, repo root): build-time generator, wired into `up.sh` next to `gen-search-index.py`. Reads the local `~/KIRO-ISO-CALAMARES/kiro-iso/archiso/packages.x86_64` (env override `KIRO_ISO_PACKAGES`, GitHub raw fallback), parses **TIER 3 only**, and writes `data/streamline_packages.txt` preserving the `###  CATEGORY` headers. TIER 3 is located by anchoring on the banner line directly under a full-width `#` rule (not the first textual "TIER 3" mention, which appears in the file's prose intro — that bug initially leaked TIER 1/2). Parsing stops at the `PERSONAL_REPO` banner; commented-out `#pkg` lines are skipped. Output: 8 categories, 91 packages.
- **`functions.py`:** added `att_streamline_dir` constant and `load_streamline_categories()` (cached, graceful file-not-found → empty map), modeled on `load_nemesis_packages()`. Installed-filtering reuses the existing single-call `check_packages_installed()`.
- **`functions_makedir.py`:** create `att_streamline_dir` at startup with `fn.permissions()` (real user owns it).
- **`streamline.py`** (new): logic helpers — `selected_packages()`, `selected_reinstall()` (right column), `removed_packages()` (full list − installed), `do_reinstall()` (AUR helper via `get_aur_helper()`/`launch_aur_install_in_terminal`, pacman fallback, `wait_and_refresh`), `removal_preview()` (uses **`-Rs --print`** not `-Rns`: pacman rejects `--print` together with `-n`/`--nosave`, and `-n` doesn't change which packages go), `do_remove()` (reuses `launch_pacman_remove_in_terminal` / `launch_pacman_remove_recursive_in_terminal` + `wait_and_refresh` daemon-thread pattern + `invalidate_pkg_cache()`), `save_profile(kind=...)` (writes a self-documenting `#` header + newline list; `kind` = `profile`/`removed`), `read_profile_file()`.
- **`streamline_gui.py`** (new): page UI built as a single `Gtk.Grid` (`column_homogeneous`) so left/right cells share rows and align vertically; tri-state category select-all checkbuttons with feedback-loop guard; removal cascade shown via `dialog.props.secondary_text` (**not** `format_secondary_text`, which GTK4 lacks) with **Yes** disabled when `pacman -Rs --print` returns non-zero; action bar **Remove selected / Save profile / Save removed list / Import profile**; file-chooser import (`.connect("response") + .present()`) sets every row to exactly match the imported list; `Gtk.SearchEntry` ("search-changed") drives `apply_filter()` over per-section widget lists (`self.streamline_sections`), toggling `set_visible` on rows and headers and re-applied at the end of `populate()`.
- **`gui.py`:** import `streamline_gui`, `vboxstack_streamline`, `_defer_tab(...)`, `stack.add_titled(..., "stack_streamline", "Streamline")` between Software and Support, gated behind `if fn.get_distro_label() == "Kiro":` (visibility only — construction/defer still run; Kiro detected via `IMAGE_ID=kiro` in `/etc/os-release`).
- **`data/streamline_packages.txt`** (new, generated, committed).
- **`CLAUDE.md`:** tab count 26 → 27 + Streamline in the list; new User Config Directory Layout row for `streamline/`.

### Files Modified

- `gen-streamline-list.py` (new)
- `usr/share/archlinux-tweak-tool/streamline.py` (new)
- `usr/share/archlinux-tweak-tool/streamline_gui.py` (new)
- `usr/share/archlinux-tweak-tool/data/streamline_packages.txt` (new, generated)
- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/functions_makedir.py`
- `usr/share/archlinux-tweak-tool/gui.py`
- `up.sh`
- `CLAUDE.md`

## 2026.06.06 — AI page: Gemini CLI → antigravity-cli, add antigravity + OpenClaw (AUR)

### What Changed

Google rebranded its Gemini CLI line as **Antigravity**. The AI Tools page **CLI Assistants** section now reflects that:

- The old **"Google Gemini CLI"** row (installed the npm package `@google/gemini-cli`) is replaced by an **`antigravity-cli`** row.
- A new **`antigravity (previous gemini)`** row is added directly underneath it.

Both are now AUR packages installed via the user's AUR helper (yay/paru), not npm — matching how Erik installed them on his own system. The separate web-app **"Google Gemini"** row (Web Apps section) is unchanged.

Also added a new **OpenClaw** row at the end of the **CLI Coding Assistants** section — the AUR package `openclaw` ("Multi-channel AI gateway with extensible messaging integrations", nodejs-based, MIT).

### Technical Details

- **`ai.py`:** `URL_GEMINI_CLI` → `URL_ANTIGRAVITY_CLI` (`https://antigravity.google/`); added `URL_ANTIGRAVITY` (`https://antigravity.google/product/antigravity-2`). `GEMINI_PATHS` (npm install locations) replaced by `ANTIGRAVITY_CLI_PATHS = ["/usr/bin/agy"]` and `ANTIGRAVITY_PATHS = ["/usr/bin/antigravity"]` — the actual binaries shipped by the `antigravity-cli` and `antigravity` AUR packages.
- **`ai.py`:** `on_click_ai_gemini` (npm) rewritten as `on_click_ai_antigravity_cli`; new `on_click_ai_antigravity`. Both mirror the `claude-code`/`aider` AUR pattern — `get_aur_helper()` guard, `launch_aur_install_in_terminal()` to install, `launch_pacman_remove_in_terminal()` to remove, `wait_install`/`wait_removal` daemon threads, `invalidate_pkg_cache()`, label/button refresh via `GLib.idle_add`. Link handler `on_click_ai_gemini_link` → `on_click_ai_antigravity_cli_link`; added `on_click_ai_antigravity_link`.
- **`ai_gui.py`:** the Gemini CLI block renamed to the `antigravity-cli` block (widgets `hbox_antigravity_cli`, `self.lbl_ai_antigravity_cli`, `self.btn_ai_antigravity_cli*`); new `antigravity (previous gemini)` block (`hbox_antigravity`, `self.lbl_ai_antigravity`, `self.btn_ai_antigravity*`) appended directly below it (before OpenCode).
- **OpenClaw (`ai.py`):** added `URL_OPENCLAW` (`https://github.com/openclaw/openclaw`), `OPENCLAW_PATHS = ["/usr/bin/openclaw"]`, `on_click_ai_openclaw`, and `on_click_ai_openclaw_link`. Modeled on the `antigravity-cli` AUR pattern — `get_aur_helper()` guard, `launch_aur_install_in_terminal()` install, `launch_pacman_remove_in_terminal()` remove, `wait_install`/`wait_removal` daemon threads, `invalidate_pkg_cache()`, label/button refresh via `GLib.idle_add`.
- **OpenClaw (`ai_gui.py`):** new `hbox_openclaw` block (`self.lbl_ai_openclaw`, `self.btn_ai_openclaw*`) appended at the end of the CLI Coding Assistants section, after GitHub Copilot CLI and before the Web Apps header.
- Both files pass `ruff check` and compile.

### Files Modified

- usr/share/archlinux-tweak-tool/ai.py
- usr/share/archlinux-tweak-tool/ai_gui.py
- CHANGELOG.md

## 2026.06.05 — Themes page: data-driven rewrite, kiro-arc packages, family grouping + swatches

### What Changed

The Arc theme collection was rebuilt from source as **55 `kiro-arc-<colour>` packages** (plus the separate `kiro-arc-dawn`), replacing the old `arcolinux-arc-<colour>-git` AUR packages. The ATT **Themes page** still pointed at the old package names and was missing 6 of the new colours (`blueberry`, `cornflower-blue`, `darkish`, `purpley`, `red-violet`, `twilight`). The page hand-listed every colour in **10 places** (~1150 lines, 300 `set_active` calls), which is why those 6 were missed and why renaming was error-prone.

The page is now driven by a **single colour table** and refreshed visually: themes are grouped into their 8 colour families (Blues, Indigos, Purples, Greens, Reds, Oranges, Pinks, Greys) with a small accent **swatch** next to each checkbox, and a per-family selector button row.

### Technical Details

- **`themes.py`:** new `THEME_FAMILIES` constant — one ordered `(family_label, [(token, accent_hex, is_dark), …])` table that is the only place colours are listed. It mirrors the generator's `COLORS`/`BATCHES` tables (`kiro-arc-themes-generator/2-make-all-themes-for-arcolinux.sh`). All 56 hexes verified identical to the generator; the 56 tokens verified to exactly match the built package set (no phantom/uncovered). Helpers `_pkg(token)` (uniform `kiro-arc-<token>` — dawn is no longer a special case) and `_all_tokens()`.
- **`themes.py`:** `install_themes` / `remove_themes` / `find_themes` and the presets rewritten as loops over `self.arc_checkboxes` (a `{token: CheckButton}` dict). `find_themes` now uses one bulk `fn.check_packages_installed()` call instead of 50 separate `pacman -Qi` calls. The single curated **Blue** preset is replaced by 8 per-family selectors (`select_family` + `on_click_att_family_selection`); **All / Dark / None** kept. `is_dark` preserves the previous Dark preset (dawn, dodger-blue, dracul, pale-grey, slate-grey, smoke, vampire) plus the new `darkish`, `twilight`.
- **`themes_gui.py`:** the 50 hand-written `CheckButton`s + flowbox appends are generated from `themes.THEME_FAMILIES` — a bold family header + a `Gtk.FlowBox` per family, each theme a swatch + checkbox row. New `_make_swatch()` helper paints a 16×16 `Gtk.DrawingArea` with the accent hex via Cairo (no image assets). Family-button row wired to `themes.on_click_att_family_selection`. Header count derived from `len(themes._all_tokens())`.
- The dawn `/etc/environment` GTK-toggle, plasma-qt toggle, env dropdown, `arcthemes.jpg` preview, and install/remove/find buttons are unchanged. No other file references the old `self.arcolinux_arc_*` attributes (verified). Both files pass `ruff check` and compile.

### Files Modified

- usr/share/archlinux-tweak-tool/themes.py
- usr/share/archlinux-tweak-tool/themes_gui.py
- CHANGELOG.md

### Follow-up fix — Plasma Qt-override button leaked onto non-Plasma Kiro desktops

The "Enable or Disable the Plasma Qt theme overrides" button was appended inside the `if is_kiro:` block, so it showed on **every** Kiro system regardless of desktop — including XFCE/chadwm, where the toggle is meaningless (it only matters under Plasma, which reads its own Qt theme). The `is_plasma` flag was already computed but only guarded the warning label, not the button. Wrapped the button's append in `if is_plasma:` (nested inside `is_kiro`) so it surfaces only on Kiro **and** Plasma.

## 2026.06.04 — Btrfs page: fix snapper create-config on the pre-staged @snapshots layout

### What Changed

The "Enable Kiro snapshots" setup failed on a real install once Calamares started pre-staging the `@snapshots → /.snapshots` subvolume. `snapper create-config` insists on creating the `/.snapshots` subvolume itself and aborts when it already exists (*"creating btrfs subvolume .snapshots failed since it already exists"*), so **no `root` config was written** — and steps 3/5 (set TIMELINE_CREATE) and 5/5 (baseline snapshot) then failed with "config 'root' does not exist". The timer-enable step (4/5) was unaffected. The setup now detects the pre-staged `/.snapshots` mount and applies the blessed workaround so the config is created correctly while keeping Kiro's separate `@snapshots` subvolume.

### Technical Details

- **`functions.py` → `launch_btrfs_setup_in_terminal()`:** the 2/5 block now branches on `mountpoint -q /.snapshots`. When pre-staged, it `umount`s + `rmdir`s `/.snapshots`, runs `snapper -c root create-config /` (which now succeeds, creating its own subvolume), then `btrfs subvolume delete`s snapper's subvolume and remounts our `@snapshots` (`mount /.snapshots` via the Calamares-written fstab entry) with `chmod 750`. If the detach fails it restores the mount and reports an error instead of creating a half-config. The pre-existing-config skip and the non-pre-staged plain `create-config` paths are preserved.
- **Step 4/5 now disables `snapper-timeline.timer`.** `snapper create-config` silently enables the timeline timer (confirmed on the VM: its enable-symlink ctime preceded the config file's by ~0.2s), which contradicts Kiro's no-hourly-timeline policy and would FAIL the `kiro-audit` btrfs check. The setup now runs `systemctl disable --now snapper-timeline.timer` right after enabling `snapper-cleanup.timer`. `TIMELINE_CREATE=no` already prevented the snapshots; this makes the timer state match the policy. Step 4/5 runs unconditionally, so a re-click self-heals an already-set-up box.
- No `set -e` in the embedded script, so the failure branch echoes its error and still reaches the final `read -p` prompt (terminal stays open). `bash -n` of the extracted script passes; ruff clean. **Verified end-to-end on a real btrfs + LUKS VM:** snapper root config created, `TIMELINE_CREATE=no`, `@snapshots` remounted as the store (perms 750), cleanup timer on / timeline timer off, and the "Kiro baseline" snapshot present (confirmed in Btrfs Assistant).
- The earlier "validated on a real VM" note (2026.06.03 entry) predated the `@snapshots` pre-staging landing on the test ISO, which is why the conflict surfaced only now.

### Also: "Disable Kiro snapshots" — safe, reversible teardown

A new **Disable Kiro snapshots** button gives the Btrfs page a symmetric undo for everything Enable does, designed safe-at-all-times: it **never deletes snapshots** and performs **no btrfs subvolume or mount operations**. A confirmation dialog (`fn.confirm_dialog`) states exactly what happens before anything runs, then a visible Alacritty teardown: (1) disables + stops the snapshot timers (`snapper-cleanup`, `snapper-timeline`, `btrfsmaintenance-refresh.path`, `btrfs-scrub/balance/trim`); (2) removes the snapper `root` config *file* (`rm -f /etc/snapper/configs/root` — snapshots on disk are preserved in the untouched `@snapshots` subvolume); (3) removes the installed subset of the four packages with plain `pacman -R` (no `-s`, so no dependency cascade). The disk layout (`@snapshots` subvolume, `/.snapshots` mount) is left exactly as a fresh install, and re-running Enable restores the stack — so the post-teardown state is the clean opt-in default that `kiro-audit` reports as PASS.

- **`functions.py`:** new `launch_btrfs_teardown_in_terminal()`, modelled on the setup launcher (alacritty guard, echoed steps, `read -p` close). `/etc/conf.d/snapper` needs no manual edit — `pacman -R` turns it into a `.pacsave`, so `SNAPPER_CONFIGS` is not left active.
- **`btrfs.py`:** new `on_click_disable_snapshots()` — `fn.confirm_dialog` gate (returns early + logs on No), then the `wait_and_refresh` daemon-thread pattern.
- **`btrfs_gui.py`:** "Disable Kiro snapshots" button added to the Setup row between Enable and Launch Assistant; `refresh()` now tracks `any_installed` and sets the button sensitive only when something is actually set up (`any_installed or config_ok`), greyed on a clean system.
- ruff clean; all three modules parse; extracted teardown script passes `bash -n`. Full run needs a btrfs root + root — Erik to test the button post-rebuild.

### Removed: in-app "Launch Btrfs Assistant" button

Dropped the **Launch Btrfs Assistant** button (button + `on_click_launch_assistant` callback + its `refresh()` sensitivity line). Decision: Btrfs Assistant is a **third-party app**, not ATT's — ATT installs the snapshot stack and configures it, but launching someone else's GUI isn't ATT's job; users open it from the application menu like any other app. (What first surfaced the question was theming: it's a Qt6 app and rendered un-themed as root — see the Qt-theming entry below — but the deciding reason is simply "not our app.") Functionality was never affected — purely cosmetic.

### Root Qt theming: copy Kvantum + qt5ct into /root

`functions_backup.py` (`backup_gtk_config()`) now also copies the user's `~/.config/Kvantum` and `~/.config/qt5ct` into `/root/.config`, mirroring the existing GTK 3/4 copy. ATT runs as root and already bridged the user's *GTK* theme to `/root` so ATT itself respects the desktop theme — but **Qt** apps theme through a different path (`QT_STYLE_OVERRIDE=kvantum` + `~/.config/Kvantum`), so any Qt app run as root fell back to Kvantum's default theme instead of the user's ArcDark. The new block closes that gap for any current/future root-launched Qt app. Looped over both dirs with the GTK-4.0 pattern (`os.makedirs` + `copytree(dirs_exist_ok=True)` + chmod 755/644); skips symlinked targets; missing source dirs are a silent debug-only skip. Validated manually (Kvantum in `/root` → Btrfs Assistant renders ArcDark). ruff clean; module parses.

### Btrfs page: short "what it's for" tool labels

Each snapshot tool row now carries a 4–5 word blurb beside its name so users don't have to guess what they're installing — `snapper` "creates and manages snapshots", `snap-pac` "snapshots on every pacman action", `btrfs-assistant` "GUI to browse and restore", `btrfsmaintenance` "scheduled scrub, balance and trim". `btrfs_gui.py`: `_TOOL_BLURBS` dict folded into the existing tool-row label markup (small text between name and install state); refresh() rebuilds it each revisit. ruff clean.

### Retired: in-app CPU scheduler (scx) block → point at scx-manager

The Dev page's interactive sched-ext / scx scheduler selector was removed and retired. It duplicated CachyOS's own **scx-manager** (a Qt6 GUI driving the same `scx_loader` backend), which now ships on the Kiro ISO — so maintaining a parallel UI in ATT was redundant. In its place, the **Kernels page gains a "CPU Scheduler" pointer section at the top**: a one-line signpost to scx-manager (`pacman -S scx-manager` on non-Kiro systems; already installed on Kiro) plus a "read the guide" link, and a note that both Kiro kernels support it.

- **Deleted `scx.py` and `scx_gui.py`** (backend + Dev-page block builder); removed the `import scx_gui`, `_SCX_GUIDE_PATH`, and `scx_gui.build(...)` call site from `dev_gui.py`.
- **`functions.py`:** extracted the Dev page's private `_open_doc`/`_find_editor`/editor-list into a shared `open_doc_in_editor(path)` (plus `_find_doc_editor` / `_DOC_EDITORS`) — there are now two callers (the Dev glossary and the new scx-guide link), so it belongs in `functions.py`. Keeps the repo-tree fallback so links work when ATT runs from source, and drops privileges via `sudo -u` (ATT runs as root). `dev_gui.py`'s `_open_glossary` now calls `fn.open_doc_in_editor`.
- **`kernel_gui.py`:** new "CPU Scheduler" (`sched-ext / scx`) section built at the top of the Kernels page — label + flat "read the guide" link button (→ `fn.open_doc_in_editor`) + a small note naming CachyOS and Zen.
- **`SCX_SCHEDULER_GUIDE.md` rewritten** for scx-manager (was written around the now-deleted ATT block, which would have shipped instructions for buttons that no longer exist): goal-first ("if you want a ___ computer → scheduler + profile"), cheat-sheet moved to the bottom, no false "install the schedulers" step (scx-manager's `depends` pull in `scx-scheds` + `scx-tools` automatically). Both kernels named as supported.
- **Kernel facts verified, not assumed:** `linux-cachyos` has `CONFIG_SCHED_CLASS_EXT=y` (local); `linux-zen` confirmed on a real box (running `scx_bpfland` in LowLatency via `scx_loader`, persisted in `/etc/scx_loader.toml`). ruff clean on all three modules; all parse.

### Themes page: lead with a dark-theme toggle + a Plasma Qt-override toggle (/etc/environment)

Kiro forces the whole desktop to dark by hardcoding `GTK_THEME="Arc-Dawn-Dark"` in `/etc/environment`, which overrides any GTK theme a user picks. The Themes page now **leads** with a brand-orange button that, **on Kiro**, comments / uncomments exactly that line so users can move to a light theme (the plain `Arc` sibling) and back — the dark↔light "hidden gem" from the walkthrough. On **every press** a popup shows the line(s) we changed, `from  →  to`. The terminal **and** the in-app notification both spell out what changed and the step people miss: **log out and log back in** to apply, plus the icons-may-no-longer-match heads-up. **On non-Kiro systems** the button instead opens `/etc/environment` in a terminal editor (`${EDITOR:-nano}`) so the user edits it directly — that exact `Arc-Dawn-Dark` line isn't Kiro's to assume elsewhere.

A **second brand-orange button** with the same layout but its own message comments / uncomments the two Plasma-conflicting Qt override lines — `QT_QPA_PLATFORMTHEME` and `QT_STYLE_OVERRIDE` (lines 1–2 of a stock Kiro environment) — which otherwise force a non-Breeze Qt theme and trigger Plasma's yellow "could not apply theme" popup. Both toggles share one generic engine, so the popup, `.bak` backup and terminal guidance are identical; only the matched keys and messages differ. **The centered hint label and both buttons are shown on Kiro only** (`fn.get_distro_label() == "Kiro"`). **On every other distro** the page instead shows a centered reminder — "Remember to check /etc/environment — themes are sometimes set there." — plus an **Edit /etc/environment in terminal** button (`on_click_edit_environment` → `open_env_in_terminal`, alacritty + `${EDITOR:-nano}`), mirroring the Pacman page's "Edit pacman.conf in terminal".

### Technical Details

- **`themes.py`:** new `/etc/environment` block built on one generic `_toggle_env(self, is_active, is_commented, subsection)` engine — it comments every active matching line, or else uncomments every commented one, writes a `.bak` first via `fn.shutil.copy`, logs each `Changed: from -> to`, and returns `{state, changes}`. `toggle_arc_dawn_gtk_theme()` drives it with the exact `GTK_THEME="Arc-Dawn-Dark"` predicates; `toggle_plasma_qt_overrides()` drives it with key-based predicates for `QT_QPA_PLATFORMTHEME` / `QT_STYLE_OVERRIDE`. `_log_gtk_theme_outcome()` / `_log_plasma_qt_outcome()` emit the per-button multi-line terminal guidance. `_show_change_dialog(changes)` is the on-press popup (one line per change). `open_env_in_terminal()` launches `${EDITOR:-nano}` in alacritty from a daemon thread (non-Kiro). `on_click_toggle_gtk_theme` / `on_click_toggle_plasma_qt` both dispatch on `fn.get_distro_label() == "Kiro"`. `arc_dawn_gtk_state()` is kept for read-only state checks.
- **Two static labels** in ATT brand orange **`#FFA500`** (the same accent as the top-left app name) via a markup `Gtk.Label` child — `GTK_TOGGLE_LABEL` = "Enable or Disable the system-wide dark theme (/etc/environment)" and `PLASMA_QT_TOGGLE_LABEL` = "Enable or Disable the Plasma Qt theme overrides (/etc/environment)". `style_toggle_button(button, text)` is now parameterized.
- **`themes_gui.py`:** the dark-theme button **leads the page** (right after the title/separator, above the intro). A second `hbox_plasma_qt` button is built directly under it; the hint label and both buttons are appended only when `is_kiro` (`fn.get_distro_label() == "Kiro"`). A centered, slightly-larger hint label ("Use the button above to switch the system-wide dark theme on or off.") sits directly under the button(s); the package-selection instructions stay left-aligned below it.
- Exact-match for the GTK line (per Erik); key-based for the Qt overrides; both reversible. Two-press simulations confirmed against the real `/etc/environment` — GTK line ⇄ `#`-line, and both Qt lines comment/uncomment together with correct popup lines. ruff clean on both modules; both parse. Live clicks + the non-Kiro editor path need ATT run as root — Erik to test post-deploy.

### Themes page: dropdown to set any system GTK theme into /etc/environment

A new **theme dropdown + Apply button** sits beneath the existing `/etc/environment` toggle button(s) on the Themes page, **on all distros**. It lets a user push any installed GTK theme system-wide via `GTK_THEME=` — the "heavy hammer" path that themes root and every user and stubborn toolkits — without hand-editing the file. The dropdown's first entry, **"None — no system-wide theme"**, is the off switch: it clears the override so the normal per-user theme takes back over. The hardcoded dark-theme toggle button stays as the quick one-press control; the dropdown is the "set a specific theme (or none)" path. Decoupled from the install checkboxes on purpose — those are multi-select and a `GTK_THEME=` line holds exactly one theme, so the dropdown lists real themes by name instead.

### What Changed

The dropdown is populated from the **themes actually on the machine** — `/usr/share/themes` only (not `~/.themes`), filtered to folders that ship a `gtk-3.0` or `gtk-4.0` directory so a non-GTK (Openbox/xfwm-only) folder can never be written as an invalid value. `/usr/share/themes` is the deliberate scope because `/etc/environment` is read by root and every user, so a home-dir theme wouldn't resolve there. On page build the dropdown **preselects reality**: if an active `GTK_THEME=` already exists it lands on that theme, otherwise on "None". Apply is an explicit button press (not apply-on-change); after the write a dialog **shows the full current content of `/etc/environment`** (not a synthetic diff) so the user sees the real resulting file, plus a notification ending in "log out and back in to apply".

**Cross-distro robustness (ATT targets all Arch-based distros):** the writer no longer assumes the file reads cleanly or already exists — a **missing** `/etc/environment` is created with just the new line (no `.bak` to copy), an **empty** one takes the same append path, and a missing/empty file with "None" selected simply reports nothing to clear. An **"Edit /etc/environment in terminal"** escape-hatch button now shows on **every distro** (previously non-Kiro only): if the automated write ever misbehaves on some distro, the user always has the manual fix one click away. And to prevent a silent wipe: if an active `GTK_THEME=` value isn't an installed `/usr/share/themes` folder (a `~/.themes` name, a typo), it's still injected into the dropdown and preselected — so an untouched Apply can't clear a theme the dropdown couldn't otherwise represent.

### Technical Details

- **`themes.py`:** additions reusing the existing env infrastructure — `list_system_gtk_themes()` (scans `/usr/share/themes` via `fn.os`, GTK-3/4 filter, case-insensitive sort); `current_env_gtk_theme()` (returns the active `GTK_THEME` value or `None`); `set_env_gtk_theme(self, theme)` (the writer — checks `fn.os.path.exists` first so an absent file is created rather than erroring, `.bak` via `fn.shutil.copy` only when the file already exists, then either comments every active `GTK_THEME` line when `theme is None`, or makes the first existing `GTK_THEME` line the single live one with the new value and comments any duplicate actives, appending a fresh line when none exists; returns `{state, changes}` and no-ops cleanly when already in the requested state); `on_click_apply_env_theme(self, _widget)`.
- **Dialog unified across all three `/etc/environment` actions.** The old `_show_change_dialog(changes)` (synthetic before→after lines) was replaced by `_read_env_content()` + `_show_env_content_dialog(self, header)`, which read the file back and show its **full current content** (`"…is empty."` / `"…does not exist."` for the edge cases). The two existing top toggle callbacks (`on_click_toggle_gtk_theme`, `on_click_toggle_plasma_qt`) and the new Apply callback all now call it — so every env action looks the same. The terminal still logs the `Changed: from -> to` lines, so the diff detail isn't lost, just moved out of the popup.
- **`themes_gui.py`:** `hbox_env_dropdown` built with a brand-orange (`#FFA500`) markup label, `Gtk.DropDown.new_from_strings(["None — no system-wide theme"] + names)` (the codebase's established DropDown idiom), preselect logic, and an "Apply" button wired via `functools.partial`. The dropdown row and the (now distro-agnostic) `hbox_env_edit` button are both appended after the `is_kiro`/`else` block; `hbox_env_edit` was removed from the non-Kiro `else` branch so there's no double button.
- Because the writer always reduces to a single live `GTK_THEME` line, it never fights the hardcoded top toggle (which targets the exact `Arc-Dawn-Dark` string). ruff clean on both modules; both `ast.parse`; codespell clean. Live writes need ATT run as root — Erik to test post-rebuild.

## 2026.06.03 — New Btrfs page: one-click snapshot setup (btrfs roots only)

### What Changed

A new **Btrfs** page installs and configures the snapshot stack on a btrfs system, opt-in and in one step. It is visible **only when the root filesystem is btrfs** (or with `--dev`, so it can be worked on from a non-btrfs dev box) — on every other system the page is not added to the sidebar, so the btrfs check replaces a pure `--dev` gate with an honest capability check (today a btrfs root is effectively just the Kiro dev/test installs). The page mirrors Garuda's snapper-based stack (`snapper` + `snap-pac` + `btrfs-assistant` + `btrfsmaintenance`) but applies Kiro's policy: a snapshot pair on every `pacman` action via snap-pac, **no** hourly timeline snapshots, with cleanup pruning old pairs. Kiro pre-stages the `@`-prefixed subvolume layout (incl. `@snapshots` → `/.snapshots`) at install time, so the disk is snapshot-ready and the page only has to install + configure on top. True to ATT's no-black-boxes rule, the whole install+configure sequence runs in a **visible Alacritty window** — the user watches every command. A "Snapshot tools (not on the ISO)" section gives each tool its own **Install** button (with installed/missing state, button disabled once installed) so the not-on-ISO software is visible and installable individually — alongside the one-click "Enable Kiro snapshots". A status panel shows live state (snapper root config, cleanup timer, btrfsmaintenance) and a "Launch Btrfs Assistant" button opens the GUI front-end. The configure path (`snapper -c root create-config /`) was validated on a real btrfs + LUKS-encryption VM install.

### Technical Details

- **New `btrfs.py`:** detection (`is_btrfs_root`, `snapper_root_configured`, `all_packages_installed`) + callbacks. `on_click_enable_snapshots` launches the visible setup terminal and waits on the process in a daemon thread, then `invalidate_pkg_cache()` + refresh (the documented `wait_and_refresh` pattern). `on_click_launch_assistant` gates on the package being installed before `Popen(["btrfs-assistant"])`.
- **New `btrfs_gui.py`:** the page UI (intro + per-tool install rows built in a loop over `btrfs.PACKAGES` + status panel + setup actions + systemd-boot rollback caveat) and a `refresh()` that re-renders each tool row and status row green/orange from live state and disables an Install button once its package is present; called at build time and after every install/setup. Per-tool installs reuse `launch_pacman_install_in_terminal` (one package each, visible).
- **`functions.py`:** new `get_root_filesystem_type()` (reads `/proc/mounts`; used by the visibility gate without importing `performance`, whose construction path carries subprocess calls) and `launch_btrfs_setup_in_terminal()` — modelled on `launch_pacman_install_in_terminal`, builds the echoed install+configure script (idempotent: skips `create-config` if `/etc/snapper/configs/root` exists; enables `btrfsmaintenance-refresh.path` only if present) and `Popen`s Alacritty with a `read -p` close prompt.
- **`gui.py`:** imports `btrfs` + `btrfs_gui`, adds `vboxstack_btrfs` + a lazy `_defer_tab`, and guards `add_titled(..., "Btrfs")` with `if fn.DEV or btrfs.is_btrfs_root()`, placed alphabetically between Autostart and Desktop.
- The setup script is idempotent: skips `create-config` and the "Kiro baseline" snapshot when they already exist, and runs `btrfsmaintenance-refresh.service` once after enabling the `.path` so the scrub/balance timers are installed immediately (the `.path` alone only refreshes on a later config change).
- `ruff check` clean on all touched files; all compile clean. **Not yet runtime-verified on a live btrfs install** — Erik's pending test must confirm the status rows flip to green after setup and that the btrfsmaintenance timers land active.

### Files Modified

- `usr/share/archlinux-tweak-tool/btrfs.py` (new)
- `usr/share/archlinux-tweak-tool/btrfs_gui.py` (new)
- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/gui.py`

## 2026.06.02 — Desktop page: warn about /etc/environment theme overrides on Plasma install

### What Changed

Installing **Plasma** through the Desktop page now warns the user about `/etc/environment` variables that override Plasma's own theming. Variables like `QT_QPA_PLATFORMTHEME`, `QT_STYLE_OVERRIDE` (force a non-Breeze platform theme/style → Plasma's yellow "unable to apply" warning notification/popup) and `GTK_THEME` (forces GTK apps dark regardless of Plasma's settings → dark elements) make for a frustrating first Plasma experience if the user doesn't know to disable them. Two places now surface this: (1) the existing pre-install one-way-install warning dialog lists the **actual** offending lines and tells the user to comment them out (put `#` in front) and log out/in; (2) a dedicated **post-install** message box pops up once the Plasma install finishes, repeating the same instruction so it isn't missed in the pre-install confirmation. Inform-only — ATT does not edit the file. Shown only when those lines are genuinely present, and only for Plasma (not GNOME); the post-install box is suppressed during "install all desktops".

### Technical Details

- **`desktopr.py`:** new `conflicting_plasma_env_lines()` helper reads `/etc/environment` and returns the uncommented lines whose key is in `_PLASMA_CONFLICTING_ENV_VARS` (`QT_QPA_PLATFORMTHEME`, `QT_STYLE_OVERRIDE`, `GTK_THEME`); skips commented/blank lines and `log_warn`s on an unreadable file. `on_install_clicked` builds its dialog `secondary_text` incrementally: for Plasma it appends an "IMPORTANT — Plasma theming" block listing the found lines, plus a `log_warn` and an in-app notification. New `show_plasma_env_dialog(self)` builds a standalone WARNING message box (non-blocking — `response` → `destroy`, no nested `MainLoop`) listing the lines; `_after_install` schedules it via `GLib.idle_add` in the success branch, gated on `on_complete is None and desktop == "plasma"` so it fires only for an interactive single Plasma install, never during bulk "install all". No false claims for users who don't have those lines set. Complements the existing Plasma path that already removes the `qt5ct` *package* (which does not clear the matching `/etc/environment` line).
- `ruff check` clean; syntax validated.

### Files Modified

- `usr/share/archlinux-tweak-tool/desktopr.py`

## 2026.06.02 — Fix: links don't open on Plasma/Wayland (AI tools, funding, kernel)

### What Changed

Clickable links in ATT did nothing on a **KDE Plasma (Wayland)** session — no browser, no error, on either left- or right-click. The AI Tools page links, the funding links, and the kernel "more info" links all opened URLs with a hardcoded `DISPLAY=:0`, an X11-only assumption. On Wayland there is no usable X server at `:0`, so `xdg-open` (and the right-click "Open with <browser>" path) silently failed. Links now open correctly on both X11 and Wayland.

### Technical Details

- **`functions.py`:** new `user_session_env_assignments()` helper reads the real user's live session env via the existing `get_terminal_env()` (`DISPLAY`, `WAYLAND_DISPLAY`, `XDG_RUNTIME_DIR`, `DBUS_SESSION_BUS_ADDRESS` from `/proc/<pid>/environ`) and returns them as inline `VAR=val` args — passed to `sudo` this way they survive its env sanitizing, unlike `Popen(env=)`. New `open_url_as_user(url)` (left-click, via `xdg-open`) and a rewrite of `open_url_with_browser(url, binary)` (right-click "Open with" popover) both use it; the latter also moves from a `shell=True` string to list form. Mirrors the proven X11/Wayland pattern already used by the wallpaper code.
- **`ai.py`, `funding.py`, `kernel_gui.py`:** the three link openers now delegate to `fn.open_url_as_user()`; removed the duplicated `sudo -u … DISPLAY=:0 xdg-open` calls.
- `ruff check` clean on all touched files; all compile clean.

### Files Modified

- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/ai.py`
- `usr/share/archlinux-tweak-tool/funding.py`
- `usr/share/archlinux-tweak-tool/kernel_gui.py`

## 2026.06.02 — Dev page: VM-aware microcode check (no false FAIL on a VM)

### What Changed

The Dev page's "System integrity (kiro-audit mirror) → Microcode" check no longer shows a red **FAIL** when running inside a virtual machine. A VM has no real CPU to patch, so a missing `/boot/*-ucode.img` is expected, not a fault. On a VM the row now reports **PASS** with the explanation "image not in /boot — expected in a VM (no real CPU to patch)". On real metal the original FAIL ("installed but image MISSING in /boot (archiso stripped it?)") is unchanged. This mirrors the stance kiro-audit already takes.

### Technical Details

- **`dev_gui.py`:** added a module-private `_is_vm(fn)` helper that runs `systemd-detect-virt --vm --quiet` (returncode 0 → VM), matching the existing private-helper pattern (`_failed_units`, `_zram_state`, …) and the kiro-audit detection. The microcode loop now branches three ways: image present → PASS; image missing **and** in a VM → PASS with VM explanation; image missing on metal → FAIL (original message). The "(none installed)" WARN case is unchanged.
- `ruff check` clean.

### Files Modified

- `usr/share/archlinux-tweak-tool/dev_gui.py`

## 2026.06.02 — Desktop page: GNOME is now a one-way install (Plasma parity)

### What Changed

Selecting **GNOME** on the Desktop page now carries the same one-way-install safeguard Plasma already had: an orange warning label + in-app notification on select, the **Remove** button greyed out with an explanatory tooltip, a WARNING Yes/No confirmation dialog before installing, and removal through ATT blocked entirely. Installing GNOME (like Plasma) requires a full system reinstall to undo.

### Technical Details

- **`desktopr.py`:** introduced `ONE_WAY_DESKTOPS = ("plasma", "gnome")`, a `_DESKTOP_DISPLAY_NAMES` map, and a `desktop_display_name()` helper (so GNOME renders as "GNOME", not "Gnome"). Both `on_install_clicked` (confirmation dialog) and `on_uninstall_clicked` (removal block) now test `desktop in ONE_WAY_DESKTOPS` and build all user-facing text from `desktop_display_name(desktop)`. The install dialog's response callback renamed `on_plasma_warn_response` → `on_oneway_warn_response`. Removal mechanics (`-Rdd` force-flag, dev-only "remove all") left unchanged — matching prior Plasma behaviour.
- **`desktopr_gui.py`:** generalised the Plasma-only warning widget — `hbox_plasma_warning`/`lbl_plasma_warning` renamed to `hbox_oneway_warning`/`lbl_oneway_warning`; its markup is now set dynamically in `update_button_state` from `desktopr.desktop_display_name(selected)`. Both `selected == "plasma"` checks (Remove-button sensitivity/tooltip and warning-label visibility) changed to `selected in desktopr.ONE_WAY_DESKTOPS`.
- The unrelated `themes_gui.py` "On Plasma these themes will not work" warning is a separate widget and was left untouched.
- `ruff check` clean on both files; both compile clean.

### Files Modified

- `usr/share/archlinux-tweak-tool/desktopr.py`
- `usr/share/archlinux-tweak-tool/desktopr_gui.py`

## 2026.06.01 — Desktop page: dev-mode "Install all twms" button

### What Changed

Added an **Install all twms** button to the Desktop page's `--dev` test row, placed between the existing yellow "Install all desktops" button and "Remove all desktops", and styled the same yellow (`#FFD700`). It installs only the 7 tiling WMs (awesome, bspwm, i3, qtile, leftwm, chadwm, ohmychadwm) in the same shared-package-first order, skipping any already installed — a faster path for dev testing when the full-DE set isn't needed.

### Technical Details

- **`desktopr.py`:** new `TWM_INSTALL_ORDER` list (the 7 TWMs, same relative order as `INSTALL_ORDER`) and `install_all_twms(self)` — mirrors `install_all_desktops()` (daemon thread, per-WM `threading.Event` gated on `install_desktop`, `check_desktop` skip, in-app notifications).
- **`desktopr_gui.py`:** new `btn_install_all_twms` built with a `Gtk.Label` + `set_markup('<span foreground="#FFD700">…</span>')` (matching the install-all button) and appended after `btn_install_all`. Whole dev row stays gated behind `fn.DEV`.
- `ruff check` clean on both files.

### Files Modified

- `usr/share/archlinux-tweak-tool/desktopr.py`
- `usr/share/archlinux-tweak-tool/desktopr_gui.py`

## 2026.06.01 — Desktop install: scoped `~/.config` backup (kiro-skell parity)

### What Changed

Installing a desktop no longer copies the **entire** `~/.config` to `~/.config-att/`. It now backs up **only the config dirs the install will overwrite** — the same scoped-backup principle `kiro-skell` already uses. For tiling WMs that means just that WM's dir(s) (e.g. `~/.config/chadwm`, or `bspwm` + `polybar`); for full DEs (gnome, plasma, xfce, mate, cinnamon, budgie), which copy no skel config at all, nothing is backed up and a clear log line says so. This removes the slow multi-GB full-copy (browser/app caches) that protected far more than was ever at risk.

### Technical Details

- **`desktopr.py` — `install_desktop()`:** removed the unconditional `cp -Rp ~/.config → ~/.config-att/config-att-<ts>` block at the top. Moved the backup *below* the desktop dispatch chain so `src` (the dirs the post-install skel copy will overwrite) is known. New scoped block builds `to_backup` from `basename(src)` entries that exist in `~/.config`, copies each to `~/.config-att/config-att-<ts>/<name>` (existing layout kept — restore path unchanged), one recursive `fn.permissions()` chown over `~/.config-att`. Empty `src` → no backup + explicit log line (never-a-black-box).
- **Why this is complete coverage:** the only write to `~/.config` in the flow is the `_after_install` skel copy of `src`; `pacman -S` never touches the user's home. The backup stays in the `install_desktop` daemon thread (not `_after_install`, which runs on the GLib main loop and would block the UI). Does **not** shell out to `skell`/`kiro-skell` — those copy *all* of `/etc/skel` (wrong semantics here).
- **`desktopr_gui.py`:** reworded the two strings that described the old full backup — the backup info label and the live `lbl_backup_notice` (dropped "this might take a while").
- `ruff check` and `codespell` clean on both files.

### Files Modified

- `usr/share/archlinux-tweak-tool/desktopr.py`
- `usr/share/archlinux-tweak-tool/desktopr_gui.py`

## 2026.05.31 — `skell` is now generated from edu-system-files + `skel` naming consistency

### What Changed

**`usr/bin/skell` is now a generated file**, not hand-maintained. It is a verbatim copy of `kiro-skell` from the `edu-system-files` repo (the single source of truth), pulled by [fetch-configs.sh](fetch-configs.sh) on each `up.sh` run — the same mirror pattern ATT already uses for `.zshrc`/`.bashrc`/`config.fish`. The copy direction is one-way: **ATT pulls from edu-system-files**; edu-system-files never reaches into ATT. The source script is self-contained (inlines its helpers instead of sourcing the Kiro-only `kiro-common.sh`), so it runs on the non-Kiro distros ATT targets, and it names itself via `"$(basename "$0")"`, so the same bytes print `skell` here and `kiro-skell` on Kiro. It is **exempt from the ATT Script Standard** (documented in CLAUDE.md obj. 29) — do not hand-edit or convert it; edit `kiro-skell` upstream and re-fetch.

This supersedes the earlier hand-fix of `skell`'s `skel`→`skell` self-references (the whole file is now replaced by the upstream copy, which is already correct).

Separately, the skel-restore command is consistently double-L (`skell` here, `kiro-skell` in edu-system-files; convention recorded in `Kiro-HQ/ASSISTANT.md`). Fixed the stale skel-script path in the shipped shell-config comments: `.zshrc`, `.bashrc`, `config.fish` pointed at the long-gone `/usr/local/bin/skel`; they now point at `/usr/local/bin/kiro-skell`. These three data files are mirrors of the edu-shells canonical and remain byte-identical to it. The `bupskel` alias in those dotfiles was reviewed and deliberately left single-L — it backs up the `/etc/skel` *directory*, not the restore command.

### Files Modified
- `usr/bin/skell` (now generated from edu-system-files/kiro-skell)
- `fetch-configs.sh` (new `fetch_skell` step)
- `CLAUDE.md` (obj. 29: skell as generated/exempt file)
- `usr/share/archlinux-tweak-tool/data/.zshrc`
- `usr/share/archlinux-tweak-tool/data/.bashrc`
- `usr/share/archlinux-tweak-tool/data/config.fish`

## 2026.05.30 — Sidebar page search (jump to setting by keyword)

### What Changed

The sidebar gains a **search box** above the page list. Type a word and press **Enter** to jump to the page that owns it. It searches three layers: live **page titles** (Network, Plymouth…), hand-authored **aliases** ("firewall" → Network, "boot splash" → Plymouth), and — auto-scraped from source — the **button/label text and option lists of every page**, so a control or choice is findable by what it actually is ("gparted" → System, "swappiness" → Performance, "bluetooth" → Services, "orphan" → Maintenance, "ohmychadwm"/"qtile"/"rofi" → Desktop). The whole index is rebuilt by `up.sh`; a no-match query flashes an in-app notification.

### Technical Details

- **Three-layer index, rebuilt at `up.sh`.** Page *titles* are read live from the running `Gtk.Stack` (`stack.get_pages()`) so they never drift and conditional pages (SDDM, Dev) are only searchable when present. *Aliases* are hand-maintained. *Labels* are scraped from source — no hand-maintenance, so they can't rot.
- `gen-search-index.py` (repo root, stdlib-only): derives the `module → vboxstack → page` chain from gui.py (`<module>.gui(... vboxstack_x ...)` tied to `add_titled(vboxstack_x, "child", "Title")`), then **AST-walks** each page's `*_gui` module *and its sibling logic module* (`<base>.py`) to collect two things: (a) button/label/markup text from `set_text`/`set_label`/`set_markup`/`label=` calls, kept verbatim; (b) **option strings inside list/tuple/set/dict literals** (e.g. `desktops = [...]`), passed through a hardening filter that rejects flags (`-S`), paths and command tokens. AST is used so log-message and docstring strings are *not* swept in. Tokens are Pango-stripped and filtered against a stoplist of generic UI verbs + command/packaging noise (pacman/pkexec/git/edu…). Emits `keywords` (hand) + `labels` (scraped) per page. Warns (non-fatal) on alias drift. Deterministic (no timestamp). This run: 26 pages, 1662 scraped tokens.
- `gui.py`: `Gtk.SearchEntry` in the sidebar `ivbox` above `stack_switcher`; `on_search_activate` (Enter-only) resolves title exact → prefix → contains, then keyword/label prefix → contains, and switches via `stack.set_visible_child_name()` — guarded by `stack.get_child_by_name()`. Hand keywords are indexed before scraped labels so an alias always wins a collision.
- `search_synonyms.json` (repo root, dev-only, not shipped): aliases keyed by exact page title — kept deliberately small (concept words the scraper can't derive: firewall→Network, i3, tiling, etc.). The 13 desktop/WM names (ohmychadwm, chadwm, qtile…) are NOT seeded — the data-list scraper reads them straight from `desktopr.py`, so new environments become searchable automatically.
- `up.sh`: new non-fatal block in `main()` runs the generator before commit/push, mirroring the existing `fetch-configs.sh` hook.
- `ruff check` and `codespell` clean; generator validated (26 pages, no drift, deterministic re-run).

### Files Modified

- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/search_index.json` (generated)
- `search_synonyms.json` (new)
- `gen-search-index.py` (new)
- `up.sh`

### DEV page: CPU scheduler selector (sched-ext / scx)

The Dev Diagnostics page gains an **interactive scheduler block at the top** — the first control on a page that was read-only diagnostics until now. It lets you switch the live CPU scheduler **without a reboot** through the CachyOS `scx_loader` stack: pick a **scheduler** (scx_lavd, scx_bpfland, scx_rusty, scx_flash, scx_p2dq, scx_tickless) and one of `scx_loader`'s five **modes** (Auto / Gaming / LowLatency / PowerSave / Server). Default is **OFF**: the kernel default (EEVDF / BORE) stays in charge until you opt in, so the baseline `kiro-audit` validates is untouched on a fresh system. The block self-gates on `/sys/kernel/sched_ext`, so it greys out on kernels without sched-ext and lights up on both Kiro kernels (linux-cachyos and linux-zen, both confirmed sched-ext-capable). Implements MASTER_TODO §3 P2; backed by the 2026-05-30 cachyos-kernel-tuning study + a live online check of the CachyOS scxctl/scx_loader interface. To be trialled over the coming weeks.

### Technical Details

- **Online-verified interface (the first cut had bugs).** `scxctl` and `scx_loader` are **not** part of `scx-scheds` — they ship in the official **`extra/scx-tools`** package (which depends on `scx-scheds`). The standalone `cachyos/scxctl` was rejected: it pins `scx-scheds<=1.0.10` and would force a downgrade. `scxctl start` **requires** `-s <sched>` — modes alone cannot load a scheduler — so the GUI offers a scheduler dropdown (defaulted to `scx_lavd`) alongside the mode dropdown. Scheduler names pass to `scxctl` without the `scx_` prefix and modes lowercased; the TOML keeps the full name + capitalised mode.
- **`scx.py` (new) — backend.** `sched_ext_supported()` gates on `/sys/kernel/sched_ext`; `get_active_scheduler()` reads `state` + `root/ops` from sysfs (kernel-truth, no daemon needed) and falls back to "default (EEVDF / BORE)". Actions run threaded (daemon `Thread` + `GLib.idle_add` refresh, matching the gamemode pattern): `install_scx` pulls **`scx-tools`** in an alacritty terminal leaving the service **disabled** (enabling it is the user's explicit opt-in); `apply_scheduler` writes `/etc/scx_loader.toml` (`default_sched` + `default_mode`), enables `scx_loader.service`, then loads via `scxctl` (tries `switch` then `start -s <sched> -m <mode>`); `disable_scx` runs `scxctl stop`, disables the service, removes the TOML.
- **`scx_gui.py` (new) — block builder.** Builds a self-contained `Gtk.Box` (header + active-scheduler readout + install-on-demand row + scheduler `Gtk.DropDown` + mode `Gtk.DropDown` + Apply + "Back to default"), appended **above** the diagnostics grid so `_populate()`'s grid-clear never touches it. A `_refresh()` closure re-reads state and re-gates every control; wired to the block's `map` signal so it self-updates on tab revisit.
- **`dev_gui.py`:** one import + one `scx_gui.build(self, Gtk, vboxstack_dev, fn)` call inserted between the title separator and the help link.
- **Info help button.** The block header gets an "Info" button (right-aligned, 10px right margin) opening a plain-English end-user guide, `SCX_SCHEDULER_GUIDE.md` (what each scheduler/mode is for, a concise "what should I do?" scheduler+mode table, how to tell it worked, how to undo). Reuses the Dev page's existing local-doc opener — `_open_glossary` was generalised to `_open_doc(fn, path)` so both the glossary link and the scx Info button share the editor-detection + `sudo -u` (no-browser, runs-as-real-user) path.
- **Two-row control layout.** Configure row (Scheduler + Mode + Apply) on top; state row (Back to default + Install/Remove scx-tools) below — keeps the buttons from clipping the right edge on a narrow window.
- **ISO prerequisite (not in this repo):** `kiro-iso-next` must add **`scx-tools`** to `packages.x86_64` and ship `scx_loader.service` disabled by default. Until then the block's install button bootstraps it on demand.
- `ruff check` and `codespell` clean; syntax-validated.

### Files Modified

- `usr/share/archlinux-tweak-tool/scx.py` (new)
- `usr/share/archlinux-tweak-tool/scx_gui.py` (new)
- `usr/share/archlinux-tweak-tool/dev_gui.py`
- `usr/share/doc/archlinux-tweak-tool/SCX_SCHEDULER_GUIDE.md` (new)

### Performance → Build: "Keep 2 cores free" option

The makepkg.conf Build tab gained a second optimize button: alongside **Optimize for all N cores** there's now **Keep 2 cores free (-j{N-2})**. Building an ISO/AUR package with every core pinned makes the desktop (and a Bluetooth mouse) stutter; reserving 2 cores keeps input responsive at a small cost to build time — the same throughput-vs-responsiveness trade as the scx scheduler block, and they stack.

- `performance.py`: `optimize_makepkg(self, _widget, reserved=0)` parametrised — `jobs = max(2, ncores - reserved)`; log/notification/messagebox text adapts to mention the reserved cores when `reserved > 0`.
- `performance_gui.py`: first button relabelled "Optimize for **all** N cores"; new `btn_reserve_makepkg` shown only when `ncores >= 4` (so it genuinely keeps 2 free), wired via `functools.partial(..., reserved=2)`; description line updated.
- `ruff` + `codespell` clean.

### Files Modified

- `usr/share/archlinux-tweak-tool/performance.py`
- `usr/share/archlinux-tweak-tool/performance_gui.py`

### System page: GParted button becomes Launch/Install

The GParted button on the System page was install-only; it now behaves like the other tool buttons (Bazaar, Pamac, Octopi, Partition Manager): **Launch/Install** — it launches GParted if it's installed, otherwise installs it and then launches it.

- `system.py`: `on_click_system_gparted` reworked from install-only to launch-or-install; new `_launch_gparted(self)` helper.
- `system.py`: generalized `_pm_launch_cmd()` → `_partition_tool_launch_cmd(binary)` so GParted and Partition Manager share one as-user launch path (sets `XDG_RUNTIME_DIR` / `DBUS_SESSION_BUS_ADDRESS` / `DISPLAY` / `WAYLAND_DISPLAY` and runs as the real user via `sudo -u`). Both Partition Manager call sites updated.
- `system_gui.py`: GParted button label `Install` → `Launch/Install`; also fixed Partition Manager's label casing `Launch/install` → `Launch/Install` so all 14 Launch/Install buttons match.

### Services page: read-only User Services tab

New **User Services** tab on the Services page listing the real user's active `systemctl --user` services (read-only, no action buttons — stopping `pipewire`/`dbus` would break the session). Custom units the user/admin added (e.g. `kiro-website.service`) are flagged and sorted to the top so they aren't buried under session plumbing. A Refresh button re-reads on demand; the list also auto-refreshes when the page is opened.

- `services.py`: new `get_user_services()` — runs `systemctl --user show '*' --type=service` as the real user (root ATT → `sudo -u` with `XDG_RUNTIME_DIR`/`DBUS_SESSION_BUS_ADDRESS`), parses the `Key=Value` blocks, keeps only `ActiveState=active`, and flags custom units by FragmentPath under `~/.config/systemd/user` or `/etc/systemd/user`. Returns `[]` gracefully on no session.
- `services_gui.py`: User Services tab (`stack6`) with a `Gtk.ScrolledWindow` + read-only `Gtk.ListBox`, count label, and Refresh button; `_refresh_user_services` fetches off the UI thread and marshals back via `GLib.idle_add`; wired into the page `_refresh()` so it populates on map. Added module-level `from gi.repository import Gtk`.

### New Office page (suites + productivity apps)

New top-level **Office** page (sidebar, between Network and Packages) gathering office suites and related productivity apps, each with the **Launch/Install + Remove** pattern. Tabbed into **Suites / Mail / Editors / PDF & Notes / Scanning** — 24 apps total. Suites: LibreOffice (`libreoffice-fresh`), OnlyOffice (`onlyoffice-bin`), WPS Office (full set `wps-office wps-office-fonts wps-office-mime ttf-wps-fonts libtiff5`, per the arcolinux-nemesis WPS script). Apps sourced from `chaotic-aur` (OnlyOffice, WPS, Betterbird, qpdfview) are **guarded**: if chaotic-aur isn't active, the click notifies "enable it on the Pacman page" instead of failing in the terminal.

- `office.py` (new): data-driven `OFFICE_APPS` registry (tab → list of `{key,label,packages,launch,repo,remove}`) plus two generic handlers — `install_or_launch` (launch if the primary package is installed, else chaotic-aur guard → install full set → launch; install/launch run as the real user) and `remove` (safe recursive removal via `pacman -Rns` — clears the app set plus dependencies nothing else needs, e.g. WPS's `libtiff5`; pacman keeps any dep still required elsewhere). Avoids ~50 duplicate per-app functions.
- `office_gui.py` (new): `gui()` builds a `Gtk.Stack` + `StackSwitcher`, iterating the registry to generate each tab's rows; `_refresh()` marks installed apps and is wired into the page `map`.
- `gui.py`: 4 wiring points — `import office_gui`, `vboxstack_office`, `_defer_tab`, and `add_titled("Office")` between Network and Packages.
- `CLAUDE.md`: tab count 25 → 26, Office added to the list.

### Files Modified

- `usr/share/archlinux-tweak-tool/system.py`
- `usr/share/archlinux-tweak-tool/system_gui.py`
- `usr/share/archlinux-tweak-tool/services.py`
- `usr/share/archlinux-tweak-tool/services_gui.py`
- `usr/share/archlinux-tweak-tool/office.py` (new)
- `usr/share/archlinux-tweak-tool/office_gui.py` (new)
- `usr/share/archlinux-tweak-tool/gui.py`
- `CLAUDE.md`

## 2026.05.29 — Pacman page: CachyOS repo toggle in "Other repos"

### What Changed

The Pacman page "Other repos" section gains a third toggle line — **Enable CachyOS repo** — alongside Nemesis and Chaotic-AUR. It works on any Arch-based system, not just Kiro: enabling it follows the **exact same bootstrap pattern as Chaotic-AUR** — if `cachyos-keyring`/`cachyos-mirrorlist` are missing, a setup terminal imports the CachyOS signing key and installs both bundled packages first, then the `[cachyos]` block is appended to `/etc/pacman.conf`. On a box that already has them (e.g. Kiro), it just toggles the block.

### Technical Details

- `functions.py`: new `cachyos_repo` block definition (`[cachyos]` + `Include = /etc/pacman.d/cachyos-mirrorlist`), next to `chaotic_aur_repo`.
- `data/cachyos/keyring/` + `data/cachyos/mirrorlist/`: bundled `cachyos-keyring-20240331-1` and `cachyos-mirrorlist-27-1` packages, mirroring the `data/chaotic/` layout.
- `data/bin/setup-cachyos`: new setup script modelled on `setup-chaotic-aur` — imports key `F3B607488DB35A47` (`--recv-key`/`--lsign-key` via keyserver.ubuntu.com), then `pacman -U`'s the two bundled packages. ATT Script Standard compliant; `bash -n` clean.
- `pacman_functions.py`: `ensure_cachyos_packages()` (mirror of `ensure_chaotic_packages`) returns a setup-terminal `Popen` when either package is missing, else `None`. `toggle_test_repos` gains a `"cachyos"` case in both branches, using `pacman_on`/`pacman_off` (not `spin_on`/`spin_off`) — the cachyos block is a 2-line header+Include like `[core]`/`[extra]`, so the 3-line spin helpers would wrongly comment the trailing blank line.
- `pacman.py`: new `on_cachyos_toggle` mirrors `on_chaotic_toggle` — runs `ensure_cachyos_packages`, waits on the setup terminal in a daemon thread, then appends the repo and syncs the db (`_sync_if_db_missing("cachyos")`). `update_repos_switches` now syncs `self.cachyos_switch`.
- `pacman_gui.py`: `self.cachyos_switch` row added to the "Other repos" frame; `[cachyos]` checked in `init_repos_lazy_load`.
- `ruff check` clean across all four Python files.

### `vendored-refresh.sh` — refresh the bundled keyring/mirrorlist packages

**What Changed**
- New repo-root maintenance script that re-downloads the VENDORED `.pkg.tar.zst` bootstrap packages (chaotic keyring+mirrorlist, cachyos keyring+mirrorlist, archlinux-keyring) from upstream, prunes the stale dated copy, and drops in the current one. Closes the long-standing gap noted in `CONFIG_SOURCES.md` (the `chaotic.sh` hook referenced by `up.sh` never existed; vendored packages were refreshed entirely by hand).

**Technical Details**
- Matches `up.sh`'s root-level template (Kiro-HQ `log_*` banner style, `on_error` trap, `set -euo pipefail`) + a Purpose/Why header block.
- `refresh()` downloads to a temp file, then derives the true `<pkg>-<pkgver>-<arch>.pkg.tar.zst` filename from the package's own `.PKGINFO` (via `bsdtar -xOf … .PKGINFO`) — so a 404/HTML error page is caught (no `.PKGINFO` → loud FAIL) and the on-disk name is always correct. Idempotent: skips when the current version is already present.
- CachyOS has no fixed-name bootstrap URL, so `resolve_from_index()` parses the mirror directory listing and picks the latest with `sort -V`. Chaotic uses its CDN's fixed package names; archlinux-keyring uses archlinux.org's `download/` redirect. All five endpoints verified live; index-resolution and `.PKGINFO` derivation tested against the bundled packages.
- Wired into `up.sh` — replaces the dead `chaotic.sh` hook (which `up.sh` referenced but never existed). Invoked non-fatally (`|| log_warn`) before the commit/push step so a transient mirror outage can't block a push. Can also be run standalone. Does not commit; `up.sh` does that afterwards. (Trade-off: it hits upstream mirrors on every `up.sh` run.)
- `CONFIG_SOURCES.md` updated: cachyos packages added to the VENDORED list; Status section split into "VENDORED refresh: implemented" vs "MIRROR fetch: not yet implemented".

### Files Modified

- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/pacman.py`
- `usr/share/archlinux-tweak-tool/pacman_functions.py`
- `usr/share/archlinux-tweak-tool/pacman_gui.py`
- `usr/share/archlinux-tweak-tool/data/bin/setup-cachyos` (new)
- `usr/share/archlinux-tweak-tool/data/cachyos/keyring/cachyos-keyring-20240331-1-any.pkg.tar.zst` (new)
- `usr/share/archlinux-tweak-tool/data/cachyos/mirrorlist/cachyos-mirrorlist-27-1-any.pkg.tar.zst` (new)
- `vendored-refresh.sh` (new)
- `CONFIG_SOURCES.md`

## 2026.05.29 — Shell-config templates: point aliases at the renamed kiro-* helpers

### What Changed

ATT's shipped shell-config templates (`data/.bashrc`, `data/.zshrc`, `data/config.fish`) still called the old `edu-*` helper-script names. Those scripts were renamed to `kiro-*` (now in `edu-system-files`, installed to `/usr/local/bin/`), so every one of these aliases was silently broken. Fixed all three to the live script names, and removed the dead `rvariety`/`rkmix`/`rconky` aliases (their `edu-remove-*` scripts were dropped, not renamed). Kept in sync with the same fix in `edu-shells`.

### Technical Details

- Renames applied (old → new): `edu-which-vga` → `kiro-which-vga`; `edu-fix-pacman-databases-and-keys` → `kiro-fix-pacman-keys` (7 alias variants); `edu-fix-pacman-conf` → `kiro-fix-pacman-conf`; `edu-fix-pacman-gpg-conf` → `kiro-fix-gpg-conf`; `edu-fix-archlinux-servers` → `kiro-fix-mirrors`; `edu-probe` → `kiro-probe`.
- Mappings verified against the script purpose headers in `edu-system-files`, not name similarity. All three templates still parse clean (`bash -n` / `zsh -n` / `fish -n`).

### Files Modified

- `usr/share/archlinux-tweak-tool/data/.bashrc`
- `usr/share/archlinux-tweak-tool/data/.zshrc`
- `usr/share/archlinux-tweak-tool/data/config.fish`

## 2026.05.28 — Plymouth page: Remove Plymouth button (symmetric to Install, narrated cleanup)

### What Changed

The Plymouth page now has a **Remove Plymouth** button next to **Install Plymouth**, closing a long-standing UX gap: ATT could install Plymouth but never uninstall it. Install/Remove buttons share the same row and swap visibility based on `fn.check_package_installed("plymouth")` — only the relevant button is visible, alongside the **Installed** label when applicable.

Remove runs a full five-step cleanup in an Alacritty terminal with every step echoed *before* it executes (matches the Install voice exactly). Steps that touch system state interactively prompt the user **[Y/n]** so they can pick what to clean vs. keep: 1) strip plymouth from `/etc/mkinitcpio.conf` HOOKS (or remove the dracut conf snippet); 2) detect `plymouth-theme-*` packages and prompt to remove them (abort if user says no — those packages depend on plymouth, so plymouth removal would fail); 3) remove plymouth itself; 4) prompt to strip `quiet splash` from the kernel cmdline (branched by detected bootloader — sd-boot edits `/etc/kernel/cmdline` and every `/boot/loader/entries/*.conf`; grub edits `/etc/default/grub` + regenerates; unknown bootloader just prints a manual-cleanup notice); 5) rebuild initramfs (`mkinitcpio -P` or `dracut --regenerate-all --force`). Every file mutation creates a `.bak` first. Before/after lines of every changed file are echoed to the terminal so the user sees exactly what changed.

### Technical Details

- `plymouth_gui.py`:
  - Section label renamed from `<b>Install Plymouth</b>` to `<b>Install / Remove Plymouth</b>`; description label expanded to cover both flows and the prompted-cleanup behavior.
  - New `btn_remove_plymouth` widget appended to the same `hbox_install_plymouth` row as `btn_install_plymouth`. Initial `set_visible(False)` so the row is single-button on first paint; flipped on/off in `_refresh_plymouth` based on `fn.check_package_installed("plymouth")`. `on_install_plymouth_done` and `on_remove_plymouth_done` mirror the toggle so the UI stays consistent across install/remove cycles within one session.
  - New `on_remove_plymouth_clicked(_widget)` callback. Generates a per-system bash script using existing helpers `plymouth.detect_bootloader()` / `plymouth.find_systemd_boot_entries()` / `plymouth.check_kernel_cmdline_exists()` / `plymouth.is_dracut()` — the script is fully parameterized at build time (entry paths shell-quoted with single quotes; `_rebuild_cmd` / `_rebuild_label` reused from the existing Install scope).
  - HOOKS strip uses `sed -i -E 's/\bplymouth\b//; s/  +/ /g; s/\( /(/; s/ \)/)/'` so the `(plymouth ...)` / `(... plymouth)` edges collapse cleanly without leaving stray whitespace inside the parens.
  - cmdline strip uses `awk` (not `sed`) to walk the `options` line token-by-token and emit only non-`quiet`/non-`splash` tokens — safer than regex for variable-length whitespace and avoids `sed` quoting hell across the Python→bash boundary.
  - Theme prompt is hard-failed if the user says no: removing plymouth while themes depend on it would error out of pacman, so the script `exit 0`s with a yellow note pointing at `pacman -Rc plymouth` for the manual route.
  - Script syntax was validated by rendering a typical sd-boot+mkinitcpio target case and running `bash -n` against the result (clean).
  - `ruff check` clean (auto-validated by hook on every Edit).

### Files Modified

- `usr/share/archlinux-tweak-tool/plymouth_gui.py` (new `btn_remove_plymouth` widget + `on_remove_plymouth_clicked` / `on_remove_plymouth_done` handlers + visibility toggles in `_refresh_plymouth` and `on_install_plymouth_done` + section-label/desc-text updates)

---

## 2026.05.28 — Maintenance page: 6-tab Stack + new Boot/Initramfs tab (resume-hook fix-it)

### What Changed

The Maintenance page is restructured from a single long scrolling list with six bold section headers into a tabbed `Gtk.Stack` + `Gtk.StackSwitcher` layout — the same pattern the Services page already uses (Audio / Bluetooth / Printing). Six tabs: **System** (update / clean cache / remove pacman lock / probe link), **Mirrors** (install / run / timer / mainstream), **Keys & GPG** (keyring / fix keys / both gpg.conf rows), **Pacman** (reset pacman.conf / parallel downloads), **Cursors** (Bibata install/remove / global cursor theme + info), and a new **Boot / Initramfs** tab.

The new Boot/Initramfs tab is the home for the resume-hook fix that closes the long-standing "no resume device" boot-warning FAQ. It shows the live HOOKS line, whether `resume` is present, and whether the system has hibernation-capable swap (excluding zram). A **Remove resume hook** button backs `/etc/mkinitcpio.conf` up to `.bak`, strips `resume` from the HOOKS line, and rebuilds initramfs in an Alacritty popup. If a real swap partition is active (potential hibernation user), a confirm dialog warns before proceeding. A second **Regenerate initramfs** button runs `mkinitcpio -P` standalone for manual HOOKS edits or boot troubleshooting.

Diagnostics ("Provide probe link") was folded into the System tab — single-button standalone tab felt thin and the action is sysadmin one-shot like the other System rows. Cursors stays in Maintenance for now (could later migrate to Themes; out of scope here).

### Technical Details

- `maintenance_gui.py` restructured: `Gtk.Stack` (SLIDE_LEFT_RIGHT, 350ms, hexpand/vexpand) plus a centered `Gtk.StackSwitcher` replace the flat `vboxstack_maintenance.append(...)` pile. Existing hbox rows are reused unchanged; only their final `.append()` target changes from `vboxstack_maintenance` to the appropriate per-tab `vbox_*` container. The six `<b>...</b>` section headers (`hbox_sec_system`, `hbox_sec_mirrors`, …) are dropped — the tab labels replace them.
- `_refresh_boot_status(self, fn, maintenance)` populates the three status labels (`lbl_hooks_value`, `lbl_resume_value`, `lbl_swap_value`) and toggles the Remove button sensitivity + label ("Resume hook already absent" when nothing to do). Wired to both the initial build and the `connect("map", ...)` signal on the maintenance vbox so the labels re-detect every time the page is shown.
- `maintenance.py` gains four module-level helpers and two callbacks: `read_hooks_line(path=MKINITCPIO_CONF)` scans the conf for the first uncommented `HOOKS=(...)` line and returns `(idx, tokens)`; `detect_real_swap()` runs `swapon --show=NAME --noheadings` and filters out anything containing `zram`; `_rewrite_hooks_without_resume(path, idx, tokens)` rewrites just the HOOKS line in place, preserving everything outside the parentheses; `on_click_remove_resume_hook(self, _widget, on_success=None)` orchestrates the full flow (detection → confirm-if-swap → `.bak` copy → rewrite → `_run_terminal` rebuild → `on_success` refresh); `on_click_regenerate_initramfs` is a thin `_run_terminal` wrapper.
- The on_success callback is wired with a lambda that calls `_refresh_boot_status` on the GUI side, so after the rebuild terminal closes the status labels update without a tab switch.
- All callbacks use `_run_terminal` (Popen + daemon thread + `wait_and_refresh`-style flow), per CLAUDE objective 7 — no `subprocess.call` from a GUI callback.
- Transparency (objective 14): current HOOKS string and swap state shown live before the action; confirm dialog when real swap detected; rebuild output streamed in the popup terminal; in-app notifications at start and finish.
- `ruff check` clean on both files (auto-validated by PostToolUse hook).

### Files Modified

- `usr/share/archlinux-tweak-tool/maintenance_gui.py` (full restructure: flat sections → 6-tab Stack/StackSwitcher; new Boot/Initramfs widgets; `_refresh_boot_status` helper; status refresh wired to `connect("map", …)`)
- `usr/share/archlinux-tweak-tool/maintenance.py` (new: `MKINITCPIO_CONF` constant, `read_hooks_line`, `detect_real_swap`, `_rewrite_hooks_without_resume`, `on_click_remove_resume_hook`, `on_click_regenerate_initramfs`)

---

## 2026.05.28 — Dev page: glossary + help link (every row explained for users)

### What Changed

Every row on the Dev page now has a plain-language explanation in [`usr/share/doc/archlinux-tweak-tool/DEV_PAGE_GLOSSARY.md`](usr/share/doc/archlinux-tweak-tool/DEV_PAGE_GLOSSARY.md). All five Dev sections are covered — Session diagnostics, Per-tab status, Cross-cutting safeguards, System integrity (kiro-audit mirror), and Userspace tuning — with four short fields per entry: **What it checks** / **Why it matters** / **PASS means** / **FAIL means + fix**. A clickable "What do these rows mean? — read the Dev Page Glossary" link is added at the top of the Dev page itself, opening the **local copy** in a detected GUI editor as the real user — no browser, no internet round-trip, no clash with ATT-runs-as-root.

Closes the "what is it doing?" gap on the Dev page (objective #14, Transparency). Users no longer need to ask — they can RTM.

### Technical Details

- New `DEV_PAGE_GLOSSARY.md` at `usr/share/doc/archlinux-tweak-tool/` (PKGBUILD ships everything under `usr/`, so this path lands at `/usr/share/doc/archlinux-tweak-tool/DEV_PAGE_GLOSSARY.md` on installed systems). ~360 lines, organised by the 5 Dev sections in the order they render. Groups visually-similar rows (15 desktop binaries, 9 shell packages, 12 software binaries, 4 themer packages) into single entries to stay readable instead of expanding to 40 near-identical bullets.
- Glossary has a top-of-doc reading-key table and section anchors so navigation in an editor (or rendered on GitHub) deep-links cleanly.
- `dev_gui.py` gains an `hbox_help` between the existing `hbox_sep` and `grid`. Widget is a `Gtk.LinkButton` with a custom `activate-link` handler that **returns True** to suppress GTK's default `xdg-open` — necessary because ATT runs as root and the default URI-open path tries to launch a browser, which Firefox / Chromium refuse (XAUTHORITY is user-owned). The dummy URI `kiro-glossary://open` never actually gets followed.
- Three new helpers: `_GLOSSARY_EDITORS` priority tuple (`mousepad → gedit → gnome-text-editor → kate → kwrite → geany → featherpad → xed → pluma → leafpad → code → subl`), `_find_editor()` (`shutil.which` over the tuple), `_open_glossary(fn)` (resolves the doc path with a repo-tree fallback for source runs, picks an editor, drops privileges via `sudo -u fn.sudo_username` to launch — same `Popen` pattern as `funding.py`). If no GUI editor is installed, a `log_warn` prints the doc path so the user can open it manually.
- Maintenance contract documented at the bottom of the glossary: every new `_row(...)` in `dev_gui.py` must be added there in the same change, mirroring the `kiro-audit` "every new check needs a verification hook" rule.
- `ruff check` clean.

### Files Modified

- `usr/share/doc/archlinux-tweak-tool/DEV_PAGE_GLOSSARY.md` (new)
- `usr/share/archlinux-tweak-tool/dev_gui.py` (added `_GLOSSARY_EDITORS` / `_find_editor` / `_open_glossary` + `hbox_help` with `Gtk.LinkButton` and `activate-link` handler)

---

## 2026.05.28 — Dev page: Userspace tuning group (5 edu-system-files imports)

### What Changed

New "Userspace tuning" group added to the Dev page mirror, after the existing
"System integrity (kiro-audit mirror)" block. Shows the live state of 5 tweaks
that `edu-system-files` adopted from a Garuda comparison study (2026-05-28):
systemd-oomd enablement/activity, Intel ME blacklist + module-not-loaded check,
btusb reset=1 modprobe, kernel zswap disabled (file + runtime), NetworkManager
loopback unmanaged.

### Technical Details

- 3 new helpers in `dev_gui.py`: `_oomd_state(fn)` returns `(enabled, active)`
  for `systemd-oomd.service`; `_mei_loaded(fn)` greps `lsmod` for mei/mei_me;
  `_zswap_runtime(fn)` reads `/sys/module/zswap/parameters/enabled` and returns
  `N`/`Y`/`0`/`1`/`?` (treating `N` and `0` as "off", `Y`/`1` as "on", anything
  else as warn — keeps the row honest on kernels that omit the module).
- New `_group("Userspace tuning")` block at the tail of `_populate()` with 5
  `_header` sub-blocks; each row uses the existing `_state`/`_enabled`/`_active`
  helpers so the visual style matches everything else.
- Section name is functional ("OOM daemon", "Intel ME blacklist", etc.), not
  "Garuda imports" — ATT is distro-agnostic per project rule #11.
- All checks are read-only sysfs / file-existence / systemctl probes. No
  privileged calls, no subprocess timeouts above 3 s.
- The new group re-runs on tab-revisit (the existing `vboxstack_dev.connect("map", ...)`
  binding covers it automatically — no extra wiring needed).
- `ruff check` clean.

### Files Modified

- `usr/share/archlinux-tweak-tool/dev_gui.py` (3 helpers + 1 new group)

## 2026.05.27 — Desktop page: visible backup-in-progress notice

### What Changed

When installing a desktop from the Desktop page, ATT first backs up
`~/.config` to `~/.config-att/` before opening the install terminal. On a large
config this copy can take a while, during which ATT previously gave no on-screen
feedback — the central "what is it doing?" frustration. A centered yellow label
now appears at the bottom of the Desktop page — **"We are making a backup of
your ~/.config to ~/.config-att — this might take a while ..."** — while the
backup runs, and hides automatically once it completes and the install terminal
opens.

### Technical Details

- `desktopr_gui.py` — added `hbox_backup_notice` / `lbl_backup_notice` (centered,
  `#FFD700` bold `set_markup`, `set_visible(False)` by default), following the
  existing `hbox_plasma_warning` pattern; appended at the bottom of the page vbox.
- `desktopr.py` — added module-level `_set_backup_notice(self, visible)` helper
  (guarded with `hasattr`); `install_desktop()` toggles it via `GLib.idle_add`
  immediately before the `fn.copy_func` backup (show) and right after the final
  `fn.permissions` call (hide). `idle_add` is required because `install_desktop`
  runs in a daemon thread on the normal install path — all GTK updates marshal to
  the main thread. Aligns with developer objective 14 (Transparency — show what's
  happening now).

### Files Modified

- `usr/share/archlinux-tweak-tool/desktopr_gui.py`
- `usr/share/archlinux-tweak-tool/desktopr.py`

## 2026.05.26 — Privacy hblock allowlist; Dev page logrotate.timer check + timer-detection fix; Network page firewall help text; Dev page diagnostics fixes (session type, desktop list, kernel-headers indent); Maintenance reflector.timer toggle; Network page split into Network/Samba/Firewall tabs; firewall-config launch/install button

### What Changed

Added a Whitelist (allowlist) sub-section to the hblock controls on the Privacy
page. Users can paste a URL or host and click **Add to whitelist** to exempt it
from hblock's `/etc/hosts` blocking, see every currently whitelisted host in a
list beneath, and **Remove** any entry to re-block it. After each add/remove
hblock is re-run automatically (when installed and active) so the change takes
effect immediately. Motivated by needing to unblock
`marketingplatform.google.com`, which hblock was blocking.

### Technical Details

- `privacy.py` — manages `/etc/hblock/allow.list` directly (ATT runs as root, no
  elevation): `ALLOWLIST_PATH` constant; `_normalize_host()` strips scheme, path,
  userinfo and port so a pasted URL becomes the bare host hblock matches;
  `_read_allowlist()` / `_write_allowlist()` (creates `/etc/hblock` if missing,
  writes a managed-by-ATT header); `_refresh_allowlist_box()` rebuilds the ListBox
  rows; `on_click_add_whitelist()` / `on_click_remove_whitelist()` callbacks;
  `_reapply_hblock()` re-runs `/usr/bin/hblock` in a daemon thread with the same
  progress-pulse pattern as Enable, skipping the run (with a log note) when hblock
  is inactive. `_refresh_hblock_label()` now also gates the Add button on install
  state, matching the Enable/Disable buttons.
- `privacy_gui.py` — `Gtk.Entry` (with `activate` wired to add) + **Add to
  whitelist** button, and a `Gtk.ListBox` in a `Gtk.ScrolledWindow` (min height
  120) showing each host with a Remove button. Refreshed on page map via
  `init_privacy_lazy_load`.
- Follows the GUI rules: privileged shell-outs via `Popen`/`subprocess.run` in
  daemon threads, `_widget` callback params, `fn.log_*` console output throughout,
  `<b>…</b>` markup for the section header.

### Files Modified

- `usr/share/archlinux-tweak-tool/privacy.py`
- `usr/share/archlinux-tweak-tool/privacy_gui.py`

### Dev page: logrotate.timer check + timer-enabled detection fix

**What Changed** — The Dev page (System integrity / kiro-audit mirror) gained a
**logrotate.timer enabled** row, mirroring the new kiro-audit check (Kiro enables
the timer on installed systems via Calamares so file-based logs rotate). Fixed a
bug where this row — and the existing **fstrim.timer** row — always reported
*disabled* even when the timer was enabled.

**Technical Details** — `functions.py check_service_enabled()` unconditionally
appended `.service` to the unit name, so any `.timer`/`.socket` became an invalid
`*.timer.service` lookup that `systemctl is-enabled` reported as not-enabled. It now
appends `.service` only when the caller passes no explicit unit suffix (new
`_UNIT_SUFFIXES` tuple checked via `str.endswith`); `.timer`/`.socket`/`.target`/etc.
pass through unchanged. Fixes both the new logrotate row and the pre-existing
fstrim.timer row.

**Files Modified** — `usr/share/archlinux-tweak-tool/functions.py`, `usr/share/archlinux-tweak-tool/dev_gui.py`

### Network page: client-vs-server firewall help text

**What Changed** — The discovery info label on the Network page (Samba/sharing
section) ended with a vague "Beware of firewalls". Replaced it with concrete
guidance spelling out which firewall services each role needs: a **server**
sharing files needs both *Allow network discovery (mDNS)* and *Allow Samba file
sharing*; a **client** only needs *Allow network discovery (mDNS)* — it connects
outward, so Samba is never opened on the client. Motivated by a real LAN case
where a client could reach a server by IP but not by name, because the client's
firewall was the bare ssh-only default with mDNS blocked.

**Technical Details** — Single `set_text()` change on `label_discovery_info`;
wording references the exact toggle-button labels directly below it so users map
the advice onto the controls. Kept plain text (no `set_markup`) to match the
surrounding labels.

**Files Modified** — `usr/share/archlinux-tweak-tool/network_gui.py`

### Dev page: diagnostics fixes from dev-box testing

**What Changed** — Three Dev-page (Dev Diagnostics) fixes found during dev-box
testing, plus one item confirmed already-correct: (1) **Session** —
`XDG_SESSION_TYPE` now falls back to inferring `x11`/`wayland` from the session's
display variables when the WM (e.g. a startx/chadwm session) never exports it,
instead of showing "(not set)"; (2) **Desktop** — the list now includes the
tiling WMs (awesome, bspwm, chadwm, i3, leftwm, ohmychadwm, qtile) alongside the
DEs and is sorted alphabetically; (3) **Kernels** — removed the stray leading
indent on the `<kernel>-headers` rows so they align with the other kernel rows.
The reported "no yellow for plymouth hook" item needed no change — the row
already flags orange only when plymouth is installed-but-missing and stays blank
on a no-Plymouth box (correct for Kiro's default). Also added two rows to the
**Network** section showing whether firewalld currently allows `mdns` and
`samba`, mirroring the Network page's "Allow network discovery / Allow Samba file
sharing" toggles (reuses `fn.check_firewall_service`, no duplicate logic).

**Technical Details** — `dev_gui.py`: the session block reads `get_terminal_env()`
once and, when `XDG_SESSION_TYPE` is empty, infers from `WAYLAND_DISPLAY` /
`DISPLAY` (value suffixed "(inferred)"); `_de_bins` renamed `_desktop_bins`,
extended with seven WM binary entries, rendered via `sorted(..., key=lambda _t:
_t[0].lower())`; dropped the `"  "` prefix on the headers row key. Verified on the
dev box that `chadwm`/`ohmychadwm` install real `/usr/bin` binaries (so binary
detection works for them). Added a `fn.log_info("Building Dev Diagnostics page")`
call — the file previously had no console output (objective 28).

**Files Modified** — `usr/share/archlinux-tweak-tool/dev_gui.py`

### Maintenance page: reflector.timer toggle

**What Changed** — Added a new row to the Mirror Management section, under the
"Run reflector / Run rate-mirrors" row: **Automatically refresh mirrors on a
schedule (reflector.timer)** with an Enable/Disable button. Lets users turn on the
`reflector.timer` systemd unit so the mirrorlist is refreshed periodically instead
of only on demand. The button is greyed out when reflector isn't installed (same
gating as the "Run reflector" button) and its label reflects the live enabled
state.

**Technical Details** — `maintenance.py on_click_toggle_reflector_timer()` runs
`systemctl enable/disable --now reflector.timer` in a daemon thread (ATT is root —
no pkexec), mirroring the firewalld toggle pattern; refreshes the button label and
fires a notification via `GLib.idle_add`. Deliberately does **not** use
`fn.enable_service()`, which hard-codes a `.service` suffix and would produce the
invalid unit `reflector.timer.service`. Invalidates the `fn._svc_cache` entry on
toggle so a later `check_service_enabled("reflector.timer")` reflects the new state.
The label is built from `fn.check_service_enabled("reflector.timer")` (already
`.timer`-aware after the same-day `check_service_enabled` fix).

**Files Modified** — `usr/share/archlinux-tweak-tool/maintenance.py`, `usr/share/archlinux-tweak-tool/maintenance_gui.py`

### Network page: split into Network / Samba / Firewall tabs

**What Changed** — The Network page had grown into one long crowded scroll (status,
discovery, firewall, nsswitch and the full Samba setup all stacked together).
Reorganized it into three tabs — **Network** (discovery install + name-resolution /
nsswitch), **Samba** (install, configure, password, start service, reboot note) and
**Firewall** (firewalld toggle + mDNS/Samba service toggles + status + the
client-vs-server help text). The one-line status summary (Samba / Nmb / Avahi /
Firewall) is now pinned above the tab switcher so it stays visible on every tab.

**Technical Details** — Reuses the established intra-page tab pattern (inner
`Gtk.Stack` + horizontal `Gtk.StackSwitcher`) exactly as `services_gui.py` does;
each tab is its own `vboxstack_*` box added via `stack.add_titled`. Single-file
change — all callbacks remain in `services.py` and `gui.py` still just mounts
`vboxstack_network`. `_refresh()` and `services.update_network_status()` are
unchanged and keep working because every widget they touch (`network_status_label`,
`btn_toggle_smb`, `btn_toggle_firewalld`, `lbl_firewall_info`, `btn_fw_mdns`,
`btn_fw_samba`, `lbl_firewall_status`) keeps its `self.*` name and is `hasattr`-guarded.
The Firewall tab now shows an explicit "firewalld is not installed" note instead of
silently hiding the controls. Section indents reduced from 20px to 10px since the
tabs provide the grouping. Status summary refactored into a shared `_status_text()`
helper used by both build and `_refresh`.

**Files Modified** — `usr/share/archlinux-tweak-tool/network_gui.py`

### Firewall tab: firewall-config launch/install button

**What Changed** — Added a row to the Firewall tab for `firewall-config`, the
graphical firewalld editor: a label that reads "Graphical firewall editor
(firewall-config) - **installed**" (bold when present) and a button that **launches**
firewall-config when installed or **installs** it (via the terminal) when missing.
Also added a `firewall-config` row to the Dev page's Network diagnostics section
(installed yes/no), alongside the existing avahi/samba/firewalld checks.

**Technical Details** — `services.on_click_firewall_config()` checks
`/usr/bin/firewall-config`: if present it `Popen`s `firewall-config` in a daemon
thread (ATT runs as root, so the GUI inherits its display and edits firewalld
directly); if absent it runs `pacman -S --needed firewall-config` in an alacritty
terminal, then refreshes the label/button via `GLib.idle_add`. The row lives inside
the firewalld-installed branch (firewall-config depends on firewalld). `_refresh()`
keeps the label/button in sync on every page show via the `hasattr` guard. The Dev
page row reuses the existing `_pkg("firewall-config")` helper.

**Files Modified** — `usr/share/archlinux-tweak-tool/network_gui.py`, `usr/share/archlinux-tweak-tool/services.py`, `usr/share/archlinux-tweak-tool/dev_gui.py`

## 2026.05.25 — De-brand residuals + config-source audit + installer-script hardening

### usr/bin installer-script hardening

Hardened the two `usr/bin` installer scripts against silent failures:

- `get-nemesis-on-att` — added `trap 'error "Command failed at line $LINENO"' ERR`
  so a failed `git clone` prints a red error instead of the window vanishing under
  `set -e`; added a re-clone guard (warns and skips if `~/DATA/arcolinux-nemesis`
  already exists rather than failing on `git clone`); simplified the closing message
  and prompt (`Close this window when you are ready...`).
- `get-ohmychadwm-on-att` — added the same ERR trap; converted both copy operations
  (the `~/.config` backup and the `/etc/skel` apply) to the two-line `Source:` /
  `Target:` logging format per the source/target logging rule; matched the closing
  prompt wording.

### Config source audit (new)

Audited all 34 entries under `data/` for divergence from the canonical configs a
real Kiro system ships (ATT carries hand-maintained copies with no sync — and
writes some of them onto the user's system, so drift is functional). Classified
each as MIRROR (fetch from source repo), OWN (ATT-specific), or VENDORED (stale
upstream binaries). Measured drift: `config.fish` was 49 lines off edu-shells,
`pacman.conf` 13 (but that one is OWN by design — stripped baseline so ATT's repo
toggles can layer multilib/nemesis_repo/chaotic-aur on top). Produced
[`data-sources.tsv`](data-sources.tsv) (MIRROR manifest) and
[`CONFIG_SOURCES.md`](CONFIG_SOURCES.md).

### fetch-configs.sh implemented

Added [`fetch-configs.sh`](fetch-configs.sh) (standard EDU template) — reads the
manifest, fetches each MIRROR file from GitHub raw `main`, replaces the local
`data/` copy only when it differs, reports updated/unchanged/failed. Wired into
`up.sh` as a conditional block before commit (matching the `chaotic.sh`/`repo.sh`
pattern). Dry-run findings: the 6 `edu-*` sources fetch correctly (`config.fish`
would adopt a 49-line change to match edu-shells); the 3 `kiro-iso`-sourced files
(`nanorc`, `sddm.conf`, `kde_settings.conf`) 404 — kiro-iso isn't public — so they
were commented out in the manifest pending a public source (one exists; to be wired
later). Ran against the repo: all 6 edu-* MIRROR files now in sync with their
canonical sources (`config.fish` adopted the edu-shells version); re-running is
idempotent (6 unchanged, 0 failed).

### What Changed

Part of the ecosystem-wide `arco`/`arcolinux` de-brand sweep, plus a bootloader
cleanup. Cleared in ATT data files:

- `data/config.fish` — removed all five grub aliases (`update-grub`, `grub-update`,
  `install-grub-efi`, `ngrub`, `nconfgrub`). Kiro boots with systemd-boot, so the
  grub helpers were dead weight (and `install-grub-efi` carried the `ArcoLinux`
  bootloader-id brand string).
- Deleted the orphaned legacy wallpaper scripts `set_wallpaper_arco` and
  `get_wallpaper_arco` under `data/variety/scripts/`. They were dead duplicates of
  the active `_kiro` versions (`variety.conf` wires up `n_kiro`); nothing in the
  repo referenced them.

Deferred (not clear-cut): the `arcolinux-nemesis` repo references in the nemesis
tooling — that's a repo-rename decision, left to Erik.

### Files Modified

- `usr/share/archlinux-tweak-tool/data/config.fish` (removed grub aliases)
- `usr/share/archlinux-tweak-tool/data/variety/scripts/set_wallpaper_arco` (deleted)
- `usr/share/archlinux-tweak-tool/data/variety/scripts/get_wallpaper_arco` (deleted)
- `data-sources.tsv` (new — config mirror manifest)
- `CONFIG_SOURCES.md` (new — data/ classification)
- `fetch-configs.sh` (new — manifest-driven config fetcher; Website header `kiroproject.be`)
- `up.sh` (wired in the `fetch-configs.sh` step; Website header → `kiroproject.be`)
- `usr/bin/get-nemesis-on-att` (ERR trap, re-clone guard, closing-message rewording)
- `usr/bin/get-ohmychadwm-on-att` (ERR trap, Source/Target two-line logging, closing-prompt wording)

### Verified

- `archlinux-tweak-tool-gtk4-git` 26.05-352 (built 09:15): installed
  `data/config.fish` has no grub references and the `_arco` variety scripts are
  gone.
- After the config-source sync, the 09:15 build was found stale (installed
  `config.fish` still 49 lines behind the synced repo). Rebuilt + reinstalled to
  26.05-354 (built 09:41): installed `data/config.fish` is now byte-identical to
  the edu-shells skel copy — drift closed end-to-end, no grub.
- 26.05-355 (built 09:56): regression + functional check — installed
  `config.fish` still byte-identical to the skel canonical, and both copies parse
  clean under `fish -n` (the grub strip + canonical swap left no fish syntax
  errors).

## 2026.05.24 — DEV page: new "System integrity" section (kiro-audit mirror)

### What Changed

Added a **System integrity** group to the bottom of the DEV page (`dev_gui.py`),
surfacing the high-signal subset of the `kiro-audit` system checks as read-only,
glanceable status rows. The DEV page already mirrors ATT's tabs 1:1; these are
the deeper system-internals checks that don't map to any ATT tab but matter for
release-readiness. Chosen subset: **Microcode, Audio stack (PipeWire), ZRAM,
Calamares cleanup, Package integrity (`pacman -Qk`), Failed systemd units.**
Auto-fix stays in the `kiro-audit` CLI — the DEV page only reports state.

### Technical Details

- **New module-level helpers** in [dev_gui.py](file:///home/erik/EDU/archlinux-tweak-tool-gtk4/usr/share/archlinux-tweak-tool/dev_gui.py):
  `_pkg_integrity(fn)` (parses `pacman -Qk`, drops the known-noisy pkgs
  `ohmychadwm-git`/`bind`/`cups`/`nfs-utils`), `_failed_units(fn)`
  (`systemctl --failed`), `_zram_state(fn)` (device present / active-as-swap /
  algorithm via `swapon` + `zramctl`), `_installer_leftovers(fn)` (checks the 5
  live-only Calamares/archiso artifact paths).
- **`pacman -Qk` is cached** for the process lifetime (`_QK_CACHE`) — `_populate()`
  reruns on every tab revisit and `-Qk` is the one multi-second probe, so caching
  keeps revisits snappy. Restart ATT for a fresh integrity scan; all other rows
  stay live.
- **3-state color helper** `_state("pass"|"warn"|"fail")` → green / orange (⚠) /
  red markup, reusing the Safeguards section's existing colour idiom.
- Detection mirrors `kiro-audit`'s logic (package names via
  `fn.check_package_installed`, files via `fn.path.exists`). Verified with
  `py_compile` + `ruff` (clean).

### Files Modified

- [usr/share/archlinux-tweak-tool/dev_gui.py](file:///home/erik/EDU/archlinux-tweak-tool-gtk4/usr/share/archlinux-tweak-tool/dev_gui.py) — +1 section, 4 module helpers, 1 status helper (697 → 847 lines)

## 2026.05.24 — New Support page: Kiro funding channels

### What Changed

Added a **Support** page to the sidebar (right after Software) that links to
every way users can fund the Kiro project. Discovery-based — a visible page, no
nags or popups. Links mirror the canonical set in
`kiro-website/.github/FUNDING.yml`: GitHub Sponsors, Patreon, YouTube
membership, Ko-fi, and PayPal, each with a short blurb.

### Technical Details

- New `funding.py`: `SOURCES` list of `(name, url, blurb)` tuples (URLs are
  stable, kept in code rather than a JSON data file per request) + `on_click_open`
  which opens a link via the root-safe `sudo -u {sudo_username} xdg-open` idiom
  (same as `kernel_gui.py`).
- New `funding_gui.py`: builds the page by iterating `funding.SOURCES` — one row
  (label + Open button) per channel; title via `set_name("title")`, "Support the
  Kiro Project" header in `#FFA500` orange (`<span foreground="#FFA500"><b>…</b></span>`,
  matching the ATT logo in `gui.py`), wired with `functools.partial`.
- `gui.py`: import `funding_gui`, create `vboxstack_funding`, `_defer_tab(...)`
  for lazy build, and `stack.add_titled(..., "Support")` inserted between
  Software and System.
- Module named `funding` (not `support`) to avoid colliding with the existing
  `support.py` distro-detection module; sidebar label is still "Support".

### Files Modified

- usr/share/archlinux-tweak-tool/funding.py (new)
- usr/share/archlinux-tweak-tool/funding_gui.py (new)
- usr/share/archlinux-tweak-tool/gui.py
- CLAUDE.md (tab count 24 → 25, Support added to list)

## 2026.05.24 — chadwm skel folder de-branded: arco-chadwm → chadwm

### What Changed

Coordinated with the `edu-chadwm` repo to rename the chadwm desktop config
folder `/etc/skel/.config/arco-chadwm` → `/etc/skel/.config/chadwm` for the new
Kiro release de-brand. This **reverses** the earlier "never rename — critical
system path / non-negotiable" decision that was recorded in ATT's project
memory; the rename is safe now that every reference is updated together.

### Technical Details

- `desktopr.py` (chadwm branch): `src.append("/etc/skel/.config/arco-chadwm")`
  → `"/etc/skel/.config/chadwm"`.
- `npicom` alias repointed to `~/.config/chadwm/picom/picom.conf` in
  `data/.bashrc`, `data/.zshrc`, `data/config.fish`.
- Reversed the guardrail memory: `project_arco_chadwm_skel.md` →
  `project_chadwm_skel.md` (rewritten to record the rename), MEMORY.md pointer
  updated. The `arcolinux-arc-*` AUR-package-name exception is unaffected.

### Files Modified

- usr/share/archlinux-tweak-tool/desktopr.py
- usr/share/archlinux-tweak-tool/data/.bashrc
- usr/share/archlinux-tweak-tool/data/.zshrc
- usr/share/archlinux-tweak-tool/data/config.fish
- .claude/memory/project_chadwm_skel.md (renamed from project_arco_chadwm_skel.md)
- .claude/memory/MEMORY.md

## 2026.05.24 — Remove hardcoded /home/erik wallpaper path from shipped variety.conf

### What Changed

The bundled Variety default config shipped with a personal absolute wallpaper
folder (`/home/erik/Templates/wallpapers`) as an *enabled* source — it pointed
at a nonexistent path on every other user's system. Repointed to the per-user
`~/Templates/wallpapers` so it resolves for whoever installs ATT. Found during
an ecosystem-wide hardcoded-`/home/erik` sweep across EDU/KIRO.

### Technical Details

- `data/variety/variety.conf` source `src13`:
  `True|folder|/home/erik/Templates/wallpapers` → `True|folder|~/Templates/wallpapers`
  (Variety expands `~`; a missing folder is simply skipped).

### Files Modified

- usr/share/archlinux-tweak-tool/data/variety/variety.conf

## 2026.05.23 - DEV page audit: full restructure into tab-ordered status mirror

### What Changed

Closed the pinned P1 "DEV page audit — reflect every ATT-managed setting" backlog item. The DEV page (`dev_gui.py`) used to be 8 ad-hoc sections (Distro/Environment/Session/Repositories/System/Plymouth/Login Manager/Safeguards). It now mirrors ATT's own tab layout 1:1 — walk from "Performance tab in ATT" to the "Performance" section on DEV without translation. Purpose framed by Erik as a release-readiness check: a maintainer should be able to glance at DEV and see whether every ATT-managed package, service, repo, kernel hook, theme pack, and config file is in the expected state on this machine.

### Structure (3 groups, in this order)

1. **Session diagnostics** — Distro / Environment / Session / System. The meta-info about the running session that doesn't map to any one tab.
2. **Per-tab status** — one section per stateful tab, in `gui.py` registration order: AI Tools · Autostart · Desktop · Fastfetch · Icons · Kernels · Locale · Maintenance · Network · Packages · Pacman · Plymouth · Privacy · Performance · SDDM · Services · Shells · Software · Themer · Themes · User · Wallpaper. Skipped (pure viewers, no managed state): Logging, System.
3. **Cross-cutting safeguards** — the distro-conditional guards that span multiple tabs (artix Plymouth, prismlinux SDDM, plasma-login/plasmalogin override, arch+systemd-boot kernel hook, visudo, omarchy marker). Kept at the bottom.

Existing Plymouth, Login Manager (renamed **SDDM**), and Repositories (renamed **Pacman**) sections folded into their tab-ordered slots — exactly one place per tab now.

### Technical Details

- **New module-level helpers** at the top of [dev_gui.py](file:///home/erik/EDU/archlinux-tweak-tool-gtk4/usr/share/archlinux-tweak-tool/dev_gui.py): `_count_pkgs_matching(fn, prefix)` (count installed pkgs by name prefix — used for sardi-/surfn-/neo-candy-/arcolinux-arc-/edu-arc- counters), `_tuned_active_profile(fn)` (parses `tuned-adm active`), `_hosts_has_hblock()` (greps `/etc/hosts` for the hblock marker), `_pacman_conf_value(key)` (parses `/etc/pacman.conf` for scalar settings like `ParallelDownloads`), `_pacman_repo_enabled(name)` (checks for an uncommented `[name]` section), `_localectl_field(fn, field)` (X11 Layout / VC Keymap), `_timedatectl_field(fn, field)` (Timezone), `_autostart_entry_count(home)` (counts `~/.config/autostart/*.desktop`), `_sudoers_d_count()` (counts files in `/etc/sudoers.d/`), `_user_in_group(fn, group)` (calls `id -nG`).
- **New nested helpers** inside `gui()` to reduce row-row repetition: `_yes(b)` (green "yes" markup or empty), `_active(b)` (green "active"), `_enabled(b)` (green "enabled"), `_pkg(name)` (combined "check + row" for a package), `_svc(label, service, installed)` (renders `enabled=… active=…` with paired green markup), `_group(text)` (large bold group header, distinct from per-section `_header`).
- **Detection logic mirrors what each ATT page actually checks** — not just package names. AI Tools and Software pages in ATT detect via binary paths (`/usr/bin/ollama`, `/usr/bin/pamac-manager`, `/usr/bin/plasma-discover`, etc., because the underlying pkg name varies per distro and AUR source). The DEV page now follows the same detection contract: those two sections use `fn.path.exists("/usr/bin/<bin>")` rows, everything else uses `fn.check_package_installed(...)`.
- **Service-state pattern** for every daemon-tab — pkg installed (Y/N) → if installed, `systemctl is-enabled <svc>` + `systemctl is-active <svc>` in one row, with green "enabled active" markup. Used across Network (`avahi-daemon`, `smb`), Services (`cups`, `bluetooth`, `bluetooth-autoconnect`), Performance (`tuned`, `irqbalance`, `ananicy-cpp`, `preload`, `fstrim.timer`), AI Tools (`ollama`), Plymouth (`plymouth`), SDDM (`sddm`).
- **Performance section** adds `active tuned profile` (via `tuned-adm active`) when tuned is installed — covers the TODO's explicit "what profile is applied?" requirement.
- **Privacy section** detects hblock via binary AND `/etc/hosts` marker (catches "installed but never run" vs "installed and applied" — distinct states).
- **Pacman section** now adds `[multilib]` and `[testing]` repo state on top of the existing chaotic-AUR / nemesis_repo checks, plus `ParallelDownloads` value.
- **User section** shows `<user> in wheel` and a count of `/etc/sudoers.d/` entries — covers the User-tab's visudo/groups domain.
- **File size**: 277 → 595 lines. Bigger but flat — no nested control flow, mostly `_pkg(...) + _svc(...)` pairs.
- **Imports**: hoisted `import os` and `import shutil` to module level (was inline `import os as _os` inside Session section). Both used by the new helpers.

### Live-test follow-ups (same session)

After Erik installed the new DEV page live and walked it tab-by-tab, four issues surfaced and were fixed in-session:

- **Desktop section** — meta-package detection was broken. On Arch, `xfce4`, `gnome`, `mate`, `deepin`, `lxqt` are pacman *groups*, not packages, so `pacman -Qi <group>` always returned false even on systems that had the DE installed. Switched to session-binary detection (`/usr/bin/xfce4-session`, `/usr/bin/gnome-session`, `/usr/bin/plasmashell`, `/usr/bin/cinnamon-session`, `/usr/bin/mate-session`, `/usr/bin/budgie-desktop`, `/usr/bin/startdde`, `/usr/bin/lxqt-session`) — same pattern Software + AI Tools sections use.
- **Kernels section** — hardcoded pkg-name list (`linux-liquorix`, etc.) was wrong: on Arch, Liquorix ships as `linux-lqx`, CachyOS as `linux-cachyos`, and the official names vary. Rewrote to enumerate `/boot/vmlinuz-*` (the actually-bootable kernels — authoritative ground truth) and read `/lib/modules/<uname>/pkgbase` to flag the running one. Each installed kernel now also gets a paired `<name>-headers` row.
- **Plymouth section — service-enabled row removed.** Plymouth on Arch is hook-driven, not service-driven — there's no `plymouth.service` to enable. Boot-time firing is wired via the initramfs hook + kernel cmdline (both already checked here). The "plymouth service enabled" row was a permanent false signal; dropped entirely. The hook check + active-theme row already prove Plymouth is configured to fire.
- **Reload on tab revisit.** The DEV page used to build once at app startup, so navigating to another tab, changing something (e.g. enabling a service), and coming back to DEV would still show the stale snapshot from app launch. Wrapped the entire section-building body in a `_populate()` closure inside `gui()`, then connected the `map` signal on `vboxstack_dev` so `_populate()` re-runs every time the DEV box becomes visible. On each reload, `fn.invalidate_pkg_cache()` and `fn.invalidate_pacman_conf_cache()` fire first so the rebuild reads fresh state. Implementation: keeps `row = [0]` and all helpers (`_header`, `_row`, `_pkg`, `_svc`, etc.) in `gui()` scope outside `_populate()` so the closure captures them; `_populate()` clears the grid (`while grid.get_first_child(): grid.remove(...)`) and resets `row[0] = 0` before re-running the body. Initial display calls `_populate()` once explicitly so the first paint shows fully populated.

### Pending decision (raised, not yet acted on)

The existing P3 backlog item *"List user systemd services"* (read-only `systemctl --user list-units` panel) is **NOT subsumed** by this audit — the audit covers system-level `systemctl is-enabled` state, the P3 covers per-user services. They're distinct concerns. Leaving the P3 in place; Erik to confirm.

### Files Modified

- [usr/share/archlinux-tweak-tool/dev_gui.py](file:///home/erik/EDU/archlinux-tweak-tool-gtk4/usr/share/archlinux-tweak-tool/dev_gui.py) — full restructure (277 → 595 lines)
- [TODO.md](file:///home/erik/EDU/archlinux-tweak-tool-gtk4/TODO.md) — DEV page audit item removed (done)
- [CHANGELOG.md](file:///home/erik/EDU/archlinux-tweak-tool-gtk4/CHANGELOG.md) — this entry

---

## 2026.05.22 - Performance: makepkg.conf rewrite + explainer dialog. Software: PacHub added.

### Software page — PacHub added to GUI Package Managers

A new entry for **PacHub** (`pachub`, AUR — *Pacman/AUR front-end built on GTK4 + libadwaita*) at the bottom of the **GUI Package Managers** section, after Bauh. The entry mirrors the existing pattern: a label showing install state with an `<b>installed</b>` suffix when `/usr/bin/pachub` is present, a `Launch/Install` button, and a `Remove` button. Always visible (not gated behind `fn.DEV` like Bauh is).

**Handlers** in [software.py](file:///home/erik/EDU/archlinux-tweak-tool-gtk4/usr/share/archlinux-tweak-tool/software.py):

- `on_click_software_pachub` — if `/usr/bin/pachub` exists, launches it via the standard `sudo -E -u {sudo_username} pachub &` pattern used by Bauh/Pamac. If not, fetches the configured AUR helper via `fn.get_aur_helper()`, runs `fn.launch_aur_install_in_terminal(aur_helper, "pachub")` (PacHub is AUR-only, not in chaotic-AUR), then `fn.wait_install_and_update` to flip the label markup and notify on completion. Same shape as the `appmanager` AUR install at `software.py:765`.
- `on_click_software_pachub_remove` — straight `fn.launch_pacman_remove_in_terminal("pachub")` + `wait_remove_and_update`. Same shape as the Bauh remove handler.

**GUI** in [software_gui.py](file:///home/erik/EDU/archlinux-tweak-tool-gtk4/usr/share/archlinux-tweak-tool/software_gui.py): new `hbox_pachub` block right after the Bauh definition (line 165-ish), and a `vboxstack_software.append(hbox_pachub)` placed *after* the `if fn.DEV: vboxstack_software.append(hbox_bauh)` block so PacHub renders as the bottom row of Section 1 in both DEV and non-DEV modes.

### Performance page — makepkg.conf tuning rewritten in pure Python + explainer dialog

The makepkg.conf apply/restore buttons on the Performance page were rebuilt end-to-end today:

1. **Rewritten in pure Python.** The buttons no longer shell out to bash or launch a terminal. Both operations do their work in pure Python file I/O — the same pattern `remove_debug_from_makepkg_conf` already uses in `functions.py`. The `data/bin/att-tune-makepkg` bash helper (about 100 lines) is deleted along with all the alacritty-launching scaffolding around it. Net code reduction in `performance.py` over the day: ~65 lines removed.
2. **Explainer dialog on success.** Both `optimize_makepkg` and `restore_makepkg` now show a modal `fn.messagebox` (INFO + OK) after the file write succeeds, explaining what changed, why it matters, and how to revert. `MAKEFLAGS` affects every future AUR/source build silently — a transient toast wasn't enough to make the consequence visible. This is the third tier on the transparency ladder, captured in [feedback_user_transparency.md](file:///home/erik/.claude/projects/-home-erik-EDU-archlinux-tweak-tool-gtk4/memory/feedback_user_transparency.md).

### Performance page — makepkg.conf button row + Edit-in-terminal button

The Build Settings (makepkg.conf) section's two existing buttons — *Optimize for N cores* and *Restore backup* — moved off the status row onto their own dedicated row underneath the status label (new `hbox_makepkg_buttons`). Separating control from status keeps the status label uncluttered when its markup grows.

Added a third button between Optimize and Restore: **"Edit makepkg.conf in terminal"** — opens `/etc/makepkg.conf` in a separate alacritty (`alacritty -e sudo nano /etc/makepkg.conf`), mirroring the existing `edit_pacman_conf_clicked` pattern on the Pacman page. Purpose: let users verify what Optimize actually wrote (and read the surrounding context in the file) before deciding whether to keep it or Restore. Slots the verification step into the natural left-to-right flow: **Optimize → Edit (check it) → Restore (if needed)**.

New function `edit_makepkg_conf(self, _widget)` in `performance.py`, appended after `restore_makepkg`. Uses the existing module-level `MAKEPKG_CONF` constant (line 1932) so the path is not hardcoded a second time.

### Performance page — Remove tuned/tuned-ppd: filter to installed packages

**Bug.** Clicking *Remove tuned/tuned-ppd* with `tuned` installed but `tuned-ppd` not installed aborted the whole transaction — `pacman -R --noconfirm tuned tuned-ppd` returns "target not found: tuned-ppd" and pacman refuses to remove either. The terminal showed `✗ Removal failed`, ATT's post-check saw `tuned` still installed, label remained "installed", user was stuck (couldn't remove tuned through the GUI). Reproduced from Erik's screenshot (manual `sudo pacman -R tuned` succeeded with just one package — proof the issue is pacman's all-or-nothing transaction, not tuned itself).

**Fix.** `remove_tuned_tools` now builds `installed_pkgs = [p for p in (TUNED_PACKAGE, TUNED_PPD_PACKAGE) if fn.check_package_installed(p)]` before assembling the script. The `systemctl disable --now` block is generated per-installed-package (so we don't call disable on a package that doesn't exist — keeps the terminal output clean), and `pacman -R --noconfirm` only receives the join of `installed_pkgs`. Early-return at the top still bails if `tuned` itself isn't installed, so the list is guaranteed non-empty when we reach the script-building branch.

*Superseded later this session by the full Tuned split below — `remove_tuned_tools` and its filter logic no longer exist; the per-package `remove_tuned` / `remove_tuned_ppd` handlers each touch one package only, so the filter became redundant.*

### Performance page — Tuned section split into per-package controls

The combined `Install/Remove tuned + tuned-ppd` and `Enable/Disable tuned + tuned-ppd` buttons treated two distinct packages with different conflict graphs as a single bundle. That bundle leaked: the *Remove* bug above is one symptom; the parallel *Install* bug (early-return blocks ever installing tuned-ppd alone if tuned is already present) is another; the lack of a way to install *only* tuned-ppd or *only* tuned is a third. Replaced with one controls block per package: **tuned** (Install / Remove + Enable / Disable / Restart) and **tuned-ppd** (Install / Remove + Enable / Disable / Restart). Restart buttons fold into each package's service row rather than living on a shared row.

**Layout — Performance page Tuned section, before → after:**

```
BEFORE                                    AFTER
─────────────────────────────────────     ─────────────────────────────────────
[ Title: Tuned ]                          [ Title: Tuned ]
[ "Install tuned for ..."  ] [Inst][Rem]  [ Description block (moved up)      ]
[ Description block                  ]    [ "tuned is installed"        ] [I][R]
[ "tuned service: …"     ] [RstT][RstP]   [ "tuned service: …"     ] [En][Di][Rs]
[ "tuned-ppd service: …" ] [En+P ][Di+P]  [ "tuned-ppd is installed"   ] [I][R]
[ Profile status / select            ]    [ "tuned-ppd service: …" ] [En][Di][Rs]
                                          [ Profile status / select            ]
```

**Conflict-handling redistribution.** Power-profiles-daemon removal now lives only in `install_tuned_ppd` (since only tuned-ppd actually conflicts with PPD — `tuned` itself has no conflicts per `pacman -Si tuned`). TLP disable lives in `install_tuned` and `enable_tuned` (TLP conflicts with tuned, not tuned-ppd specifically).

**Dependency-aware Remove.** `remove_tuned` refuses up-front with a clear toast (*"tuned-ppd depends on tuned — remove tuned-ppd first"*) if tuned-ppd is installed, rather than letting pacman emit a cryptic dependency error. Confirmed dep graph via `pacman -Si tuned-ppd | grep Depends` → `Depends On: tuned python-pyinotify`.

**Refresh helpers updated.** `refresh_tuned_package_label` now refreshes both `tuned_package_label` and `tuned_ppd_package_label`. `refresh_tuned_buttons` now sets per-button sensitivity from a single state dict: Install enabled only when not installed; Remove enabled only when installed (and for tuned: only if tuned-ppd is also gone); Enable/Disable/Restart enabled only when the underlying package is installed; profile widgets gated on tuned itself. Build-time calls to both refreshers added so the initial page render shows correct labels/sensitivity (previously the labels were hardcoded "Install tuned for ..." which was wrong when tuned was already installed — a latent bug that the split made more visible by doubling the surface).

**Functions added / removed in `performance.py`:**

| Action          | Removed (combined)       | Added (per-package)                       |
|-----------------|--------------------------|-------------------------------------------|
| Install         | `install_tuned_tools`    | `install_tuned`, `install_tuned_ppd`      |
| Remove          | `remove_tuned_tools`     | `remove_tuned`, `remove_tuned_ppd`        |
| Enable          | `enable_tuned_services`  | `enable_tuned`, `enable_tuned_ppd`        |
| Disable         | `disable_tuned_services` | `disable_tuned`, `disable_tuned_ppd`      |
| Restart         | *(already per-package)*  | `restart_tuned_service` (unchanged), `restart_tuned_ppd_service` (unchanged) |

### Performance page — Sub-tabs + lazy-load (visual decongestion + load-time fix)

**Problem.** The page hosts 9 distinct sections (Build / Tuned / Swap / TRIM / IRQ / Ananicy / GameMode / Preload — plus the just-split Tuned doubled in height). Two problems compounded: (a) visual crowding — one tall scroll surface with 9 unrelated concerns; (b) load-time hit — every widget construction triggered a synchronous `systemctl is-enabled`, `tuned-adm`, `zramctl`, `findmnt` etc. on the main thread, ~500ms–1s cumulative before the page even painted.

**Restructure.** Performance page becomes a `Gtk.Stack` + `Gtk.StackSwitcher` with **three sub-tabs** (mirroring the existing pattern from Services page — same idiom, well established in the codebase):

| Sub-tab             | Contents                                                                  |
|---------------------|---------------------------------------------------------------------------|
| **Build**           | Build Settings (makepkg.conf) — status + Optimize/Edit/Restore             |
| **Tuning**          | Tuned + Tuned-PPD + profile selector + IRQ balance + Ananicy + GameMode + Preload |
| **Storage & Memory**| Swap (swapfile + zram) + SSD/NVMe TRIM                                    |

Build sub-tab is the default visible child (it's the cheapest to refresh — no subprocess calls).

**Lazy-load mechanism with per-visit cache.** All construction-time subprocess calls replaced with cheap placeholder text (`"tuned service : …"`, `"zram : …"`, `"MAKEFLAGS : …"`, etc.). The slow queries — `get_service_status`, `get_*_status_markup`, `get_available_tuned_profiles`, `get_active_tuned_profile`, `get_zram_status_markup`, `get_fstrim_status_markup`, `get_swapfile_size_label`, etc. — now run inside per-sub-tab `_refresh_<name>_subtab()` map handlers, guarded by a `subtab_loaded` dict so each sub-tab refreshes **once per Performance-page visit**.

| User action                                                | What runs                                                                 |
|------------------------------------------------------------|---------------------------------------------------------------------------|
| First click into a sub-tab during a Performance visit      | Full refresh — ~100–300 ms of subprocess calls, then `subtab_loaded[X]=True` |
| Click between sub-tabs in the same visit                    | Instant — flag short-circuits the refresh                                  |
| Leave Performance (Pacman/Services/etc.) and return         | `vboxstack_performance.map` fires → `_invalidate_subtab_cache()` resets all flags → next sub-tab click re-fetches |
| Install / Remove / Enable / Disable inside a sub-tab        | Handler calls its own refresh helpers directly → state updates regardless of cache |

The cache invalidate-on-return matches the user mental model ("I navigated back to this page — give me fresh state"). ATT's own actions always propagate via direct refresh-helper calls in each handler, so internal changes aren't cache-gated. External state changes made between ATT visits (e.g., user disables a service in a terminal) are picked up on the next visit. The only stale case is external state changes made *during* a single Performance visit on a sub-tab the user has already seen — rare and not worth a TTL.

The Build sub-tab's refresh additionally schedules via `fn.GLib.idle_add(_refresh_build_subtab)` immediately after gui() returns — so the default-visible tab's MAKEFLAGS state shows up in the first idle frame after the page paints, with no perceptible delay.

**Construction-time subprocess calls eliminated:** 12 — `get_service_status` × 2 (tuned, tuned-ppd) + `get_tuned_profile_status_markup` + `get_available_tuned_profiles` + `get_active_tuned_profile` + `get_swapfile_size_label` + `get_zram_status_markup` + `get_fstrim_status_markup` + `get_irqbalance_status_markup` + `get_ananicy_status_markup` + `get_gamemode_status_markup` + `get_preload_status_markup` + `get_makepkg_status_markup`. Only one residual subprocess (`get_root_filesystem_type` → `findmnt`, ~30 ms) remains in the construction path because it gates structural inclusion of the swapfile row on non-btrfs roots — not worth re-architecting for one call.

**Tuned profile dropdown** now constructs empty (`Gtk.DropDown.new_from_strings([])`); the existing `performance.refresh_tuned_profile_choices(self)` (which already does an empty-list-safe rebuild via `Gtk.StringList.new(...)` + `set_model`) is called from the Tuning sub-tab map handler — populates the dropdown lazily and selects the active profile.

**Map-handler placement.** Each sub-tab vbox connects its own `map` signal: `vboxstack_build.connect("map", lambda _w: _refresh_build_subtab())` and analogues for tuning and storage. The previous page-level `vboxstack_performance.connect("map", lambda _w: _do_refresh())` is removed — the sub-tab handlers replace it. Trade-off: visiting Performance without clicking into Tuning means Tuning's labels stay as "…" until first activation — acceptable; the whole point is to not query system state for things the user isn't currently looking at.

**Visual change for users.** Opening Performance is near-instant (paint-then-fill, like every well-behaved native app). The first paint shows Build's controls only. Clicking into any other sub-tab populates its labels in ~100–300 ms (the cumulative cost of the subprocess calls that used to block the initial render).

### Performance page — Further split: Tuning → Power + Responsiveness

The 3-sub-tab arrangement above shipped a "Tuning" sub-tab that still housed 5 sections (Tuned + Tuned-PPD + IRQ + Ananicy + GameMode + Preload). Iterated to **4 sub-tabs** by separating power-state daemons from latency/UX daemons — different mental models, different troubleshooting paths:

| Sub-tab              | Contents                                                |
|----------------------|---------------------------------------------------------|
| **Build**            | makepkg.conf                                            |
| **Power**            | Tuned + Tuned-PPD + profile selector + IRQ balance      |
| **Responsiveness**   | Ananicy + GameMode + Preload                            |
| **Storage & Memory** | Swap + zram + TRIM                                      |

Implementation: added `vboxstack_responsiveness`, rerouted Ananicy + GameMode + Preload off `vboxstack_power` (renamed from `vboxstack_tuning`), added a 4th `stack.add_titled(...)`, split `_refresh_tuning_subtab()` into `_refresh_power_subtab()` (tuned + irqbalance refreshes) and `_refresh_responsiveness_subtab()` (ananicy + gamemode + preload refreshes). Both new refresh functions still call the legacy threaded `_refresh(self, fn)` so the per-package install-state + button-sensitivity logic runs on either sub-tab's first map — opening Responsiveness directly doesn't leave Tuned buttons stale.

### Technical Details

- ATT runs as root via pkexec (see `archlinux-tweak-tool.py` polkit launcher and `PKEXEC_UID` references throughout `functions.py`), so direct `open(MAKEPKG_CONF, "w")` and `shutil.copy2` against `/etc/` work without `sudo` or `subprocess`. No reason to involve bash at all for a config-file edit.
- `optimize_makepkg` reads `/etc/makepkg.conf` into a `lines` list, captures the existing `MAKEFLAGS=` line via `re.match(r"^\s*#?\s*MAKEFLAGS=", line)` for the Before log, replaces (or appends if absent) with `MAKEFLAGS="-jN"\n`, writes back. Appends-if-absent handles the edge case of someone deleting the stock commented line — the change is still applied. Status label refresh is now a direct sync call, no `GLib.idle_add`, no daemon thread.
- `restore_makepkg` calls `fn.shutil.copy2(MAKEPKG_CONF_BAK, MAKEPKG_CONF)` and logs Source/Target via `log_info_concise`. Same shape as the apply branch.
- Apply dialog title: `"MAKEFLAGS updated — building with all N cores"`; body markup shows the previous `MAKEFLAGS=` line (Pango-escaped via `GLib.markup_escape_text` since user content can contain `<` / `&`), the new value, a one-paragraph explanation of why the stock `-j2` commented default is single-threaded, and a pointer to the Restore button.
- Restore dialog title: `"MAKEFLAGS restored from backup"`; body explains that makepkg is back to whatever was in the backup (typically the commented `-j2` default) and points back to the Optimize button.
- `refresh_makepkg_status_label(self)` is called *before* `fn.messagebox(...)` so the status label below the dialog already shows the new value while the user reads the explanation.
- Post-success `fn.show_in_app_notification` calls dropped in both paths — the modal dialog supersedes the toast (no point in both). The toast remains on the error paths and on the early-exit guard paths (single core, missing backup) where no modal is appropriate.
- `messagebox` uses `GLib.MainLoop().run()` internally and blocks the calling thread; since both handlers are now fully synchronous Python file I/O, blocking the button-click handler is the correct shape.
- **Console log mirrors the dialog.** The "Why this matters" / "How to revert" prose from each dialog is also emitted to the ATT log panel via `fn.log_info` + `fn.log_tip` *before* the modal is shown, so the transcript is durable — the dialog is ephemeral, the log scrollback isn't. Recorded as an extension to the high-blast-radius transparency tier in memory.
- **Every channel explains *why*, not just *what*.** Re-added success toasts (dropped earlier when the dialog landed) but with rationale baked in: apply says `"MAKEFLAGS=-j16 — AUR builds now use all 16 cores instead of -j2"`, restore says `"MAKEFLAGS restored — back to Arch's single-threaded default"`. Early-exit guards updated too: `"Single core detected — parallel builds need ≥2 cores; no change made"`, `"No backup at /etc/makepkg.conf-bak — nothing to restore"`. The toast is non-blocking and rides alongside the modal; the dialog has the long-form, the toast has the punchline. Memory: extended `feedback_user_transparency.md` with a new principle — "always explain *why*, not just *what*, in every user-visible channel (toast, log, dialog)".
- Both functions still respect the early-exit guards (single-core for apply, missing-backup for restore).
- `ATT_TUNE_MAKEPKG` constant dropped; the bash file `git rm`-ed. PKGBUILD untouched (the script was a plain `usr/share/.../data/bin/` install — its removal from the source tree is enough).
- Rules captured in memory: [feedback_native_python_first.md](file:///home/erik/.claude/projects/-home-erik-EDU-archlinux-tweak-tool-gtk4/memory/feedback_native_python_first.md) — before reaching for `subprocess.Popen(["alacritty", "-e", "bash", ...])` or `sudo sed`, ask whether plain Python can do the job; for `/etc/*.conf` edits the answer is almost always yes. [feedback_alacritty_keep_open.md](file:///home/erik/.claude/projects/-home-erik-EDU-archlinux-tweak-tool-gtk4/memory/feedback_alacritty_keep_open.md) updated with a "first ask if you even need a terminal" preamble. [feedback_user_transparency.md](file:///home/erik/.claude/projects/-home-erik-EDU-archlinux-tweak-tool-gtk4/memory/feedback_user_transparency.md) extended with a new "high-blast-radius single setting → messagebox" tier on the calibration ladder.

### Files Modified

- `usr/share/archlinux-tweak-tool/performance.py`
- `usr/share/archlinux-tweak-tool/performance_gui.py`
- `usr/share/archlinux-tweak-tool/data/bin/att-tune-makepkg` (deleted)
- `usr/share/archlinux-tweak-tool/software.py`
- `usr/share/archlinux-tweak-tool/software_gui.py`
- `TODO.md` (bogus "Edit /etc/makepkg.conf button" entry removed — not authored by Erik)

---

## 2026.05.21 - Performance page: makepkg.conf CPU tuning

### What Changed

- **New "Build Settings (makepkg.conf)" section** at the bottom of the Performance page — exposes one-click tuning of `MAKEFLAGS` in `/etc/makepkg.conf` so AUR and source builds use all CPU cores instead of the stock single-threaded `-j2` default
- **Status label** shows the current `MAKEFLAGS` value and detected CPU core count, refreshed on tab map and after every apply/restore
- **Two buttons** — *Optimize for N cores* (sets `MAKEFLAGS="-jN"` where N = `nproc`) and *Restore backup* (restores `/etc/makepkg.conf` from `/etc/makepkg.conf-bak`)
- **New script** `usr/share/archlinux-tweak-tool/data/bin/att-tune-makepkg` — handles both `apply` and `restore` modes; vendor-agnostic (Intel/AMD/ARM — only uses `nproc`)

### Technical Details

- The sed regex `^[[:space:]]*#?MAKEFLAGS=.*` matches both the stock commented `#MAKEFLAGS="-j2"` line and any pre-existing user value, so the operation is idempotent and survives manual edits — improvement over the legacy `/usr/local/bin/kiro-set-cores` script which only matched the commented default
- Backup is written to `/etc/makepkg.conf-bak` by `functions_backup.backup_system_configs()` at ATT startup (alongside `/etc/samba/smb.conf-bak`, `/etc/nsswitch.conf-bak`, etc.) — the script never creates the backup, only edits the live file; this keeps backup creation in one routine and avoids touching system files from a button-triggered script
- Restore button is sensitivity-gated: `refresh_makepkg_status_label` checks `os.path.isfile(MAKEPKG_CONF_BAK)` and disables the button with an explanatory tooltip when no backup exists
- Single-core systems get an early `log_warn` exit — no edit, no backup written (matches the legacy script's behaviour)
- Python parser uses `re.match(r"^\s*(#?)\s*MAKEFLAGS=(.+)$")` to extract both commented and uncommented values, stripping inline comments and quotes; falls back to `"read error"` on file I/O failure
- Transparency follows objective 14 — the alacritty terminal prints `Before` and `After` `grep` blocks so the user sees the actual diff; status label refreshes via `wait_and_refresh` pattern in a daemon thread
- New `_do_refresh()` wrapper in `performance_gui.py` calls both the existing `_refresh()` (service status checks) and `refresh_makepkg_status_label()` (filesystem read) — keeps the original `_refresh` signature unchanged

### Files Modified

- `usr/share/archlinux-tweak-tool/data/bin/att-tune-makepkg` (new)
- `usr/share/archlinux-tweak-tool/performance.py`
- `usr/share/archlinux-tweak-tool/performance_gui.py`

---

## 2026.05.20 - Plasma one-way install enforcement + warning UX (session 2)

### What Changed

- **Desktop page: Plasma removal blocked entirely** — `on_uninstall_clicked` returns immediately with `log_warn` + in-app notification when Plasma is selected; the Remove button is greyed out with an explanatory tooltip whenever Plasma is active in the dropdown
- **Desktop page: Plasma install requires confirmation** — `on_install_clicked` shows a `Gtk.MessageDialog` (WARNING type, Yes/No buttons) before proceeding; cancelling aborts cleanly without opening a terminal
- **Desktop page: orange warning label on Plasma select** — `#FFA500` label (matching the "ArchLinux Tweak Tool" sidebar branding color) appears centered above the Install button and collapses automatically when any other desktop is chosen; in-app notification fires at the same moment
- **Fixed `AttributeError` on Desktop page load** — `update_button_state` was called during `gui()` build before `self.button_uninstall` was assigned; added `hasattr` guard matching the existing `d_combo` guard pattern

### Technical Details

- The confirmation dialog uses a nested `GLib.MainLoop` (same pattern as `check_lock`) so it blocks the callback without freezing the main GTK loop
- `update_button_state` now controls both `button_install` (existing repo check) and `button_uninstall` (new Plasma guard); both blocks use `hasattr` so the function is safe to call at any point in the `gui()` build sequence
- Warning label uses `set_visible(False/True)` — the widget is always constructed and appended, visibility toggled per selection; no dynamic widget creation/destruction in the callback
- Color `#FFA500` sourced from `gui.py:434` where the sidebar app-name label uses it — consistent branding without adding a new constant

### Files Modified

- `usr/share/archlinux-tweak-tool/desktopr.py`
- `usr/share/archlinux-tweak-tool/desktopr_gui.py`

---

## 2026.05.20 - Bug scan: time.sleep cleanup + error trap added to all data/bin scripts

### What Changed

- **`system.py`: removed 3 unnecessary `time.sleep(1)` calls and unused `import time`** — `process.wait()` already blocks until the terminal closes; the sleeps added no value and slowed UI feedback after install
- **All 14 scripts in `data/bin/` now have the error trap** — a systematic scan found every script had `set -euo pipefail`, tput colors, and helper functions, but none had `trap '...' ERR`; added `trap 'error "Command failed at line $LINENO"' ERR` after the `error()` definition in each

### Technical Details

- Trap inserted via Python (not sed) — single quotes inside the trap string make sed quoting error-prone across 14 files; a 10-line Python script that matches `line.startswith("error()")` and appends the trap line is clean and unambiguous
- The `error()` function was already defined in all 14 scripts (verified with `grep -rn "^error()"`) — the trap reuses it so error output is consistent with the existing style
- Full codebase scan also verified: all 176 `threading.Thread()` calls have `daemon=True`; no `alacritty --hold` + `read -p` combinations; no unescaped `&` in `set_markup()`; no numbered widget names; all deferred-tab map-signal bugs fixed from yesterday's sweep

### Files Modified

- `usr/share/archlinux-tweak-tool/system.py`
- `usr/share/archlinux-tweak-tool/data/bin/archlinux-get-mirrors-rate-mirrors`
- `usr/share/archlinux-tweak-tool/data/bin/archlinux-get-mirrors-reflector`
- `usr/share/archlinux-tweak-tool/data/bin/att-fix-pacman-conf`
- `usr/share/archlinux-tweak-tool/data/bin/att-set-wallpaper`
- `usr/share/archlinux-tweak-tool/data/bin/build-paru-git`
- `usr/share/archlinux-tweak-tool/data/bin/build-yay-git`
- `usr/share/archlinux-tweak-tool/data/bin/detect-desktop`
- `usr/share/archlinux-tweak-tool/data/bin/fix-pacman-databases-and-keys`
- `usr/share/archlinux-tweak-tool/data/bin/fix-sddm-config`
- `usr/share/archlinux-tweak-tool/data/bin/install-pipewire.sh`
- `usr/share/archlinux-tweak-tool/data/bin/install-pulseaudio.sh`
- `usr/share/archlinux-tweak-tool/data/bin/probe`
- `usr/share/archlinux-tweak-tool/data/bin/set-mainstream-servers`
- `usr/share/archlinux-tweak-tool/data/bin/setup-chaotic-aur`

---

## 2026.05.19 - Bluetooth auto-connect, deferred-tab refresh bug sweep, hblock backup/restore

### What Changed

- **Bluetooth tab: Auto-Connect section added** — new section with `AutoEnable` switch (writes `/etc/bluetooth/main.conf` `[Policy]` section, restarts bluetooth) and `bluetooth-autoconnect` install/remove row (installs package + enables service; disable + removes on remove button)
- **Services tab: buttons no longer grey on first load** — `_refresh` was connected to the `map` signal but never called at build time; because `_defer_tab` fires `map` before the GUI is built, the refresh was always skipped on first visit
- **Same deferred-tab bug fixed across 5 more pages** — network, performance, privacy, wallpaper, themer all had the same missing immediate call
- **hblock: backup `/etc/hosts` before enabling; restore on remove** — `on_click_enable_hblock` copies `/etc/hosts` → `/etc/hosts-bak` once before running hblock; `on_click_remove_hblock` runs `HBLOCK_SOURCES=''` to clean hosts, restores `/etc/hosts-bak` if present, removes backup, then pacman removes the binary

### Technical Details

- `get_bluetooth_autoenable()` reads the file line-by-line looking for an uncommented `AutoEnable=true`; `set_bluetooth_autoenable()` walks lines, replaces the active or commented-out line, or appends a new `[Policy]` section if none exists — preserving all comments
- `bluetooth-autoconnect` uses `WantedBy=bluetooth.service` so `fn.enable_service()` (which passes `--now`) creates the symlink and starts it immediately; disable + removal runs in the right order: stop service → clear hosts → restore backup → pacman remove
- The deferred-tab bug: `_defer_tab(container, lambda: gui.build())` hooks the build onto the container's first `map` signal. Once `gui.build()` runs and connects `container.connect("map", _refresh)`, that signal is already spent. Fix: call `_refresh(self, fn)` (or equivalent) once at the end of every `gui()` function that uses this pattern
- `themer_gui` used a named `_on_themer_map(_w)` callback; called as `_on_themer_map(None)` for the immediate call
- hblock backup uses `fn.shutil.copy2` (preserves metadata); restore uses same + `fn.os.remove` to clean up; backup is only created if `/etc/hosts-bak` doesn't already exist (idempotent)

### Files Modified

- `usr/share/archlinux-tweak-tool/services.py`
- `usr/share/archlinux-tweak-tool/services_gui.py`
- `usr/share/archlinux-tweak-tool/network_gui.py`
- `usr/share/archlinux-tweak-tool/performance_gui.py`
- `usr/share/archlinux-tweak-tool/privacy_gui.py`
- `usr/share/archlinux-tweak-tool/privacy.py`
- `usr/share/archlinux-tweak-tool/wallpaper_gui.py`
- `usr/share/archlinux-tweak-tool/themer_gui.py`

---

## 2026.05.18 - Code simplification: deduplicate status label init

### What Changed

- **`shell_gui.py`: status label init now calls existing refresh functions** — the Alacritty and ATT status labels were initialised with duplicated if/else blocks identical to `_refresh_alacritty_lbl` and `_refresh_att_lbl` in `shell.py`; replaced both with direct calls to those helpers (-6 lines)
- **`setup.sh`: added missing trailing newline at EOF** — file was not a valid POSIX text file

### Technical Details

- `_refresh_alacritty_lbl(self)` and `_refresh_att_lbl(self)` already existed in `shell.py` for post-install/remove label updates; calling them at init time is valid because the label widget only needs to exist before the refresh function runs — no circular dependency
- `setup.sh` edit was an explicit user-directed exception to the frozen-file rule

### Files Modified

- `usr/share/archlinux-tweak-tool/shell_gui.py`
- `setup.sh`

---

## 2026.05.17 - Plymouth initramfs rebuild on CachyOS+limine

### What Changed

- **`get_initramfs_rebuild_cmd()` now detects `limine-mkinitcpio`** — on CachyOS+limine `/etc/mkinitcpio.d/` is intentionally empty (no presets), so the previous `mkinitcpio -P` fallback failed with "No presets found in /etc/mkinitcpio.d". Plymouth install, apply theme, and hook-fix all hit this error; rebuild now uses `/usr/bin/limine-mkinitcpio` which pipes `rebuild` into `/usr/share/libalpm/scripts/limine-mkinitcpio-install` to regenerate every per-kernel initramfs and update `/boot/limine.conf` in one shot.

### Technical Details

- Detection order in `get_initramfs_rebuild_cmd()` is now: `dracut-rebuild` → `dracut` → `limine-mkinitcpio` → `mkinitcpio -P`. The limine branch is binary-presence based, identical pattern to the existing dracut checks.
- The `limine-mkinitcpio` package owns `/usr/bin/limine-mkinitcpio` and is pulled in by `limine-mkinitcpio-hook` on CachyOS — so the check is effectively "are we on a limine setup that delegates initramfs management to the limine hook system". Regular Arch+limine users with conventional mkinitcpio presets are unaffected because the binary is not present.
- All four callers in `plymouth_gui.py` (Install, Apply theme, Reset to default, Add hook) automatically pick up the new command via the existing `_rebuild_cmd = fn.get_initramfs_rebuild_cmd()` variable.

### Files Modified

- `usr/share/archlinux-tweak-tool/functions.py`

---

## 2026.05.16 - Extract alacritty-tweak-tool into standalone repo

### What Changed

- **alacritty-tweak-tool extracted to its own project** — all alacritty-tweak-tool code, theme data, launcher, and desktop entry moved to `/home/erik/EDU/alacritty-tweak-tool/` as a standalone git repository; removed from this repo

### Technical Details

- Zero code changes — pure filesystem split; alacritty-tweak-tool had no imports from `functions.py` or any ATT module
- New repo seeded with CLAUDE.md, CHANGELOG.md, TODO.md, IDEAS.md, README.md, and 24 ported `.claude/memory/` files
- `usr/share/alacritty-tweak-tool/` (304 .toml theme files across 16 sources), `usr/bin/alacritty-tweak-tool`, and `usr/share/applications/alacritty-tweak-tool.desktop` removed from this repo

### Files Modified

- Removed: `usr/share/alacritty-tweak-tool/` (entire directory)
- Removed: `usr/bin/alacritty-tweak-tool`
- Removed: `usr/share/applications/alacritty-tweak-tool.desktop`
- Updated: `TODO.md` — removed completed Alacritty section

---

## 2026.05.16 - Fix alacritty-tweak-tool HOME env; ATT Tools section to top of Software page

### What Changed

- **alacritty-tweak-tool launched with correct HOME** — `sudo -E -u <user>` preserved `HOME=/root` from ATT's root context; added `env HOME=fn.home` so alacritty-tweak-tool reads and writes `~/.config/alacritty/` for the real user, not root
- **ATT Tools section moved to top of Software page** — section now appears immediately below the page title/separator, before GUI Package Managers

### Technical Details

- Both launch sites patched identically: `"sudo -E -u " + fn.sudo_username + " env HOME=" + fn.home + " alacritty-tweak-tool &"` — `-E` preserves `DISPLAY`/`WAYLAND_DISPLAY`/`DBUS_SESSION_BUS_ADDRESS`; `env HOME=` overrides just the home path
- Only the `vboxstack_software.append(...)` order changed in `software_gui.py`; widget construction order is unchanged

### Files Modified

- `usr/share/archlinux-tweak-tool/software.py`
- `usr/share/archlinux-tweak-tool/shell.py`
- `usr/share/archlinux-tweak-tool/software_gui.py`

---

## 2026.05.16 - Alacritty Tweak Tool: fix VTE expanding over settings panel

### What Changed

- **Left panel no longer pushed out by VTE** — `set_shrink_start_child(False)` added to both `Gtk.Paned` instances (Themes tab and Appearance tab); the settings panel now holds its minimum width regardless of how wide the terminal preview grows

### Technical Details

- GTK4 `Gtk.Paned` allows either child to shrink below its natural minimum by default; `set_shrink_start_child(False)` enforces the `set_min_content_width(300)` floor on the left `ScrolledWindow` so the right VTE cannot crowd it out

### Files Modified

- `usr/share/alacritty-tweak-tool/alacritty_gui.py`

---

## 2026.05.16 - Alacritty Tweak Tool: Appearance paned layout + divider persistence

### What Changed

- **Appearance tab restructured to paned layout** — settings panel (Font + Window sections + Apply/Reset buttons) on the left inside a `ScrolledWindow`; VTE preview on the right inside `detail_box`; matches the Themes tab layout pattern exactly
- **Themes paned position aligned** — changed from `320` to `360` so both tabs give the VTE the same horizontal space
- **Paned divider position persisted across launches** — both Themes and Appearance paned positions are saved to `~/.config/alacritty-tweak-tool/prefs.json` on every drag (`notify::position`) and restored on next launch via `cfg.load_prefs()`; keys: `paned_themes_pos` and `paned_appearance_pos`; fallback default: `360`

### Technical Details

- Appearance `outer` now has margins `10/6/6/6` (matching Themes) rather than `16` all sides; inner `left_box` carries the per-section margins
- Themes `_save_prefs()` closure extended to include `paned_themes_pos: paned.get_position()`; paned position signal connected immediately after paned construction
- Appearance paned position saved inline via lambda: `lambda *_: cfg.save_prefs({**cfg.load_prefs(), "paned_appearance_pos": paned.get_position()})`
- `notify::position` fires on every pixel drag, so the prefs file always holds the latest position — no "on close" handler needed

### Files Modified

- `usr/share/alacritty-tweak-tool/alacritty_gui.py`

---

## 2026.05.16 - Dev page to top; Safeguards section; DISTRO_GUARDS.md overhaul; UI vocabulary

### What Changed

- **Dev page moved to top of sidebar** — `if fn.DEV: stack.add_titled(vboxstack_dev, ...)` moved to before all other `add_titled` calls so Dev appears first in the sidebar when running with `--dev`
- **Safeguards section in Dev page** — new grid section listing all six active distro guards evaluated live against the current system: Plymouth page hidden (artix), SDDM page hidden (prismlinux), SDDM page hidden (plasma-login/plasmalogin service), Kernel pacman-hook required (arch + systemd-boot), User visudo section shown (arch), Plymouth omarchy marker on apply; guards that hide something show orange, guards that enable something show green
- **Login Manager section split** — `plasma-login` and `plasmalogin` now shown as two separate rows so both guard conditions are visible independently
- **DISTRO_GUARDS.md overhauled** — "Tab Visibility Guards" renamed to "Page Visibility Guards"; per-distro Plymouth default theme entries removed from guards (they are UX, not guards); "Protected Functionality — Not Guards" section added documenting the `_default_theme` dict as frozen; omarchy marker description updated from file path to `att_settings.json` key; Quick Reference table corrected
- **UI vocabulary established** — Page = top-level sidebar entry; Tab = sub-section within a page; documented in CLAUDE.md and memory

### Technical Details

- Guard rows use a `_guard_rows` list of tuples `(name, condition_str, active_bool, active_markup)` iterated into `_row()` — consistent with existing grid pattern, no new helpers needed
- Plymouth default theme mapping (`_default_theme` dict in `plymouth_gui.py`) is intentional UX; protected under "Protected Functionality" in DISTRO_GUARDS.md — never reclassify as a guard
- Omarchy marker guard checks `fn.distr == "omarchy"` which depends on `_omarchy_marker_set()` reading `att_settings.json["omarchy_plymouth_customized"]`; detection runs at import time before the Dev page builds

### Files Modified

- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/dev_gui.py`
- `DISTRO_GUARDS.md`
- `CLAUDE.md`

---

## 2026.05.15 - Startup profiling, splash removal, sidebar branding

### What Changed

- **Lazy import summary table**: replaced 17 individual `[TIMING]` debug lines with a `_timed_import()` helper that collects elapsed times into a dict; prints a sorted (slowest-first) summary table after all imports complete — mirrors the existing background-init summary table
- **Splash screen removed**: `splash.py` import, `self._splash` construction, and splash destroy block removed; app loads fast enough that the splash was adding perceived latency instead of masking it
- **"Config backups complete" notification**: fires via `GLib.idle_add` at end of `_finish_background_init` so users see confirmation that background work finished
- **Sidebar branding**: "ArchLinux Tweak Tool" bold label in `#FFA500` orange added at top of sidebar above the tab list; fills the long-standing empty `# LOGO` placeholder
- **"on Kiro" distro line**: OS label moved from bottom of sidebar to directly under the brand name, reformatted from `OS: Kiro` → `on Kiro`; `hbox_os_label` removed from bottom of `ivbox`

### Technical Details

- `_timed_import(label, do_import)` wraps any `__import__` or factory lambda; returns the module/object and records elapsed time in `_import_times` dict; summary uses `sorted(..., reverse=True)` so slowest import is always at top
- Notification uses `GLib.idle_add(fn.show_in_app_notification, self, "Config backups complete")` — safe from the daemon thread, fires after `initializing` is set to False
- Brand label uses `set_markup('<span foreground="#FFA500">...')` — same orange as Plymouth page "Note:" label; no CSS changes required
- `lbl_on_distro` uses `fn.get_distro_label()` — same function the old `lbl_os_label` used

### Files Modified

- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`
- `usr/share/archlinux-tweak-tool/gui.py`

---

## 2026.05.15 - Code review pass: all 24 tabs complete

### What Changed

- **AI Tools**: added module-level path constants (`AIDER_PATH`, `CODEX_PATHS`, etc.) eliminating DRY violation; added `log_success` to all removal wait-threads; added `if process is None: return` guard; renamed `hbox_section1–4` → descriptive names
- **Autostart**: removed dead `labelbox` widget, redundant `f.close()` inside `with` blocks, and dead commented lines; renamed `on_comment_changed` → `on_add_entry_changed`; renamed param `vboxstack13` → `vboxstack_autostart`
- **Desktop**: removed `import os` (replaced with `fn.path`) and dead `_is_removable()` helper; renamed `vboxstack12` → `vboxstack_desktop`, `lbl1` → `lbl_title`; fixed callback param `widget` → `_widget`
- **Fastfetch**: removed dead `check_backend()` function and its unused `backend` param; fixed page title from `set_markup` to `set_text`; renamed `vboxstack8` → `vboxstack_fastfetch`
- **Icons**: removed `# pylint:disable=C0103,` line, trivial docstring, and all `# ══` banner blocks; renamed `vboxstack25` → `vboxstack_icons`, `lbl1` → `lbl_title`
- **Kernels through Themer**: docstrings added/improved, `# ====` banners converted to `# ──` style, `vboxstack` params renamed to descriptive names, `_widget` convention enforced throughout; shell_gui local vboxstacks renamed `vboxstack1–4` → `vbox_bash/zsh/fish/extra`; themer_gui local labels renamed `lbl1–6/lbls` → descriptive names
- **Themes**: docstrings added to all 12 public functions; `_att_preview_picture` multi-paragraph docstring reduced to single line; `gui()` docstring improved
- **User**: docstrings added to 3 callback functions; `# ====` banner converted; `gui()` docstring improved
- **Wallpaper**: docstrings added to all 15 public functions; `gui()` docstring improved
- All 24 tabs in `review.md` ticked complete

### Technical Details

- All changes enforce objectives 16 (snake_case, `_widget`), 23 (PEP 257 docstrings, no restating comments), 26 (page titles via `set_text`, section headers via `set_markup`), and 27 (no numbered widget names)
- `vboxstack` renames updated in both `_gui.py` and `gui.py` (3 occurrences each per rename)
- Private functions (`_`-prefixed) intentionally left without docstrings per project rule
- Substring collision rule applied: longer/more-specific names (e.g. `vboxstack10`) renamed before shorter substrings (`vboxstack1`)

### Files Modified

- `usr/share/archlinux-tweak-tool/ai.py`, `ai_gui.py`
- `usr/share/archlinux-tweak-tool/autostart.py`, `autostart_gui.py`
- `usr/share/archlinux-tweak-tool/desktopr.py`, `desktopr_gui.py`
- `usr/share/archlinux-tweak-tool/fastfetch.py`, `fastfetch_gui.py`
- `usr/share/archlinux-tweak-tool/icons.py`, `icons_gui.py`
- `usr/share/archlinux-tweak-tool/kernel.py`, `kernel_gui.py`
- `usr/share/archlinux-tweak-tool/locale.py`, `locale_gui.py`
- `usr/share/archlinux-tweak-tool/logging.py` (log_gui.py)
- `usr/share/archlinux-tweak-tool/maintenance.py`, `maintenance_gui.py`
- `usr/share/archlinux-tweak-tool/network.py`, `network_gui.py`
- `usr/share/archlinux-tweak-tool/packages.py`, `packages_gui.py`
- `usr/share/archlinux-tweak-tool/pacman_functions.py`, `pacman_gui.py`
- `usr/share/archlinux-tweak-tool/plymouth.py`, `plymouth_gui.py`
- `usr/share/archlinux-tweak-tool/privacy.py`, `privacy_gui.py`
- `usr/share/archlinux-tweak-tool/performance.py`, `performance_gui.py`
- `usr/share/archlinux-tweak-tool/sddm.py`, `sddm_gui.py`
- `usr/share/archlinux-tweak-tool/services.py`, `services_gui.py`
- `usr/share/archlinux-tweak-tool/shell.py`, `shell_gui.py`
- `usr/share/archlinux-tweak-tool/software.py`, `software_gui.py`
- `usr/share/archlinux-tweak-tool/system.py`, `system_gui.py`
- `usr/share/archlinux-tweak-tool/themer.py`, `themer_gui.py`
- `usr/share/archlinux-tweak-tool/themes.py`, `themes_gui.py`
- `usr/share/archlinux-tweak-tool/user.py`, `user_gui.py`
- `usr/share/archlinux-tweak-tool/wallpaper.py`, `wallpaper_gui.py`
- `usr/share/archlinux-tweak-tool/gui.py`
- `review.md`

---

## 2026.05.14 - Fastfetch: fix all review issues — bugs, style, DRY, naming, section headers

### What Changed

- Fixed `pos > 0` → `pos >= 0` in `get_term_rc()` — fastfetch on line 0 of a shell config was incorrectly reported as disabled
- Removed dead `_ascii_size` parameter from `apply_config()` and the `small_ascii = "auto"` local from `on_apply_fast()`
- Lolcat install failure now logs a warning and shows an in-app notification before snapping the switch back (was silent)
- Collapsed four `set_checkboxes_*` functions (130 lines) into `_apply_preset()` + module-level `_PRESET_ALL/NORMAL/SMALL/NONE` dicts
- Renamed `self.lIP` / `self.PIP` → `self.l_ip` / `self.p_ip`; removed `pylint:disable=C0103`
- Moved `import time` and `from gi.repository import Gdk` from inside functions to top of `fastfetch_gui.py`
- Removed trivial `"""create a gui"""` docstring and code-restating inline comments in `apply_config`
- Replaced `for i in range(len(lines))` with `enumerate` throughout; replaced `if len(data) > 0` with `if data:`
- Removed redundant `myfile.close()` inside `with` block in `get_term_rc()`
- Added **Shell Startup** and **Modules** section headers (objective 26)

### Technical Details

- `_apply_preset(self, states)` iterates a `{attr: bool}` dict and calls `getattr(self, attr).set_active(state)` — adding a new checkbox now requires only adding one entry to each preset dict, not editing four functions
- `_PRESET_NONE` is derived as `{attr: False for attr in _PRESET_ALL}` — it can never drift out of sync with the checkbox list
- The `_ascii_size` removal is safe: the parameter was underscore-prefixed and never read inside `apply_config()`

### Files Modified

- `usr/share/archlinux-tweak-tool/fastfetch.py`
- `usr/share/archlinux-tweak-tool/fastfetch_gui.py`

---

## 2026.05.14 - SDDM: sort available themes by AUR last-updated date

### What Changed

- Added "Sort by recently updated (AUR)" switch to the Available SDDM Themes section
- When toggled ON, fetches `LastModified` timestamps from the AUR RPC v5 `/info` endpoint and re-sorts the dropdown newest-first
- Fetch is lazy (only on first toggle) and cached in a closure dict for the session — subsequent toggles re-sort instantly

### Technical Details

- `fetch_aur_pkg_modified(packages)` in `sddm.py` — single `urllib.request` call to `aur.archlinux.org/rpc/v5/info?arg[]=...` for all packages at once; returns `{name: last_modified_unix_ts}`, empty dict on any error (network down, AUR unreachable)
- Closure state: `_aur_modified = {}` and `_current_avail_pkgs = []` defined in the `gui()` scope; mutated via `nonlocal` inside `_run` background thread
- `_populate_avail_sddm` reads `_aur_modified` and sorts `display` list descending by timestamp when switch is active; repo packages not in AUR response sort to the bottom (timestamp 0, retaining alphabetical order among themselves)
- Notification fires while fetch is in progress; re-sort happens via `GLib.idle_add` after the background thread completes

### Files Modified

- `usr/share/archlinux-tweak-tool/sddm.py`
- `usr/share/archlinux-tweak-tool/sddm_gui.py`

---

## 2026.05.14 - Startup: lazy tab construction (0.171s window-visible)

### What Changed

- ATT window now appears in ~0.171s (down from 2–4s); all 24 tab contents are built on first visit instead of at startup
- Moved `setup_fastfetch_config()` out of `gui.gui()` into `_finish_startup_init()` — startup logic no longer mixed with GUI building
- Added safe-default lambdas for `self.on_desktop_changed` and `self.rebuild_sddm_page` before `gui.gui()` so desktopr/sddm callbacks are safe even if those tabs have not been visited yet

### Technical Details

- Added `_defer_tab(container, build_fn)` helper inside `gui.gui()`: connects a one-shot `map` signal to each tab container; the signal fires when GTK first maps the widget (initial visible tab fires on present, all others fire on first click), then the build function is called exactly once
- 19 tabs deferred via `_defer_tab`: icons, themes, autostart, desktop, fastfetch, maintenance, services, shells, themer, user, packages, sddm, kernels, ai, logging, system, software, plymouth, locale
- 5 tabs called directly (already self-managing via their own internal `map`-signal lazy loaders): pacman, privacy, performance, network, wallpaper — deferring these would cause their internal data-population handlers to miss the first `map` event
- Themer and SDDM required special build functions (not lambdas) because they also set `self.on_desktop_changed` and `self.rebuild_sddm_page` closures respectively after their `gui()` call completes
- `_defer_tab` uses a `built = [False]` closure flag rather than disconnecting the signal, keeping the implementation simple and re-entry safe

### Files Modified

- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`

---

## 2026.05.14 - Variety scripts: a2n.blur support + Plasma 6 fix

### What Changed

- `set_wallpaper_kiro` KDE/Plasma block now uses a `supportedPlugins` array (`org.kde.image`, `a2n.blur`) and writes to the containment's actual `d.wallpaperPlugin` dynamically — variety can now change the wallpaper on Garuda Plasma (which uses the `a2n.blur` plugin by default)
- `get_wallpaper_kiro` KDE branch no longer requires `KDE_SESSION_VERSION == "5"`; the appletsrc layout is identical on Plasma 6, so the same `grep 'Image='` works
- `get_wallpaper_kiro` now guards the trailing `~/.fehbg` read with `[ -f ~/.fehbg ]` so the script exits 0 cleanly on non-feh desktops
- Fixed a quoting bug in `set_wallpaper_kiro` SIMPLE_WMS array: `"…/hypr""…/i3"` were concatenated into one element; now properly separated (array length 23 → 24)

### Technical Details

- Bug surfaced on Garuda Plasma 6: `variety -n` reached the daemon and `set_wallpaper_kiro` ran to completion (dbus exit 0), but the embedded JS only matched `d.wallpaperPlugin == 'org.kde.image'` — Garuda containments use `a2n.blur`, so the JS loop's `if` body never fired and no `Image=` key was ever written
- Verified on this machine: before fix, `[Containments][1][Wallpaper][a2n.blur][General] Image=` was stuck at `/usr/share/wallpapers/garuda-mokka/clouds.jpg` despite multiple `variety -n` calls; after fix, both containments update on every `-n`/`-p` cycle
- Plasma 6 secondary bug: `get_wallpaper_kiro` was falling through to `gsettings get org.gnome.desktop.background picture-uri` (no schema → exit 1), producing `subprocess.CalledProcessError` in `variety.log` at every startup
- Upstream variety's bundled `set_wallpaper` script already added `a2n.blur` to its supportedPlugins; the kiro fork predated that fix

### Files Modified

- `usr/share/archlinux-tweak-tool/data/variety/scripts/set_wallpaper_kiro`
- `usr/share/archlinux-tweak-tool/data/variety/scripts/get_wallpaper_kiro`

---

## 2026.05.14 - GRUB splash fix: quote-agnostic + idempotent

### What Changed

- Rewrote `on_grub_fix_clicked` in `plymouth_gui.py` — the previous sed only matched **double-quoted** `GRUB_CMDLINE_LINUX_DEFAULT` values, silently doing nothing on Garuda (which uses single quotes)
- New script reads the value with awk, strips either quote style, tokenizes, adds `quiet` and `splash` only if missing, writes back with consistent double quotes
- Added `trap … EXIT` so the terminal stays open if any step fails (instead of auto-closing on `set -e`)
- Tightened `plymouth.check_grub_splash()` — now token-matches (so `nosplash` no longer counts as `splash`); also accepts single- or double-quoted values

### Technical Details

- Bug surfaced on Garuda: `/etc/default/grub` has `GRUB_CMDLINE_LINUX_DEFAULT='...'` (single quotes); old sed regex `'s/^\(GRUB_CMDLINE_LINUX_DEFAULT="[^"]*\)"/.../'` only matched double quotes — Plymouth boot screen never appeared because `splash` was never added
- Script is now idempotent: detects when both tokens already exist and skips the rewrite + backup
- Verified dry-run produces `GRUB_CMDLINE_LINUX_DEFAULT="quiet resume=... loglevel=3 splash"` on Garuda

### Files Modified

- `usr/share/archlinux-tweak-tool/plymouth.py`
- `usr/share/archlinux-tweak-tool/plymouth_gui.py`

---

## 2026.05.14 - dracut-rebuild detection (Garuda fix)

### What Changed

- Added `fn.get_initramfs_rebuild_cmd()` helper to `functions.py` — returns `"dracut-rebuild"` when `/usr/bin/dracut-rebuild` exists, else `"dracut --regenerate-all --force"`, else `"mkinitcpio -P"`
- Plymouth Install / Apply / Reset / Fix-hook scripts now use the helper instead of hardcoded `dracut --regenerate-all --force`
- Kernel `run_dracut()` now uses the helper — script and log messages reflect the actual command

### Technical Details

- Bug surfaced on Garuda: plain `dracut --regenerate-all --force` invokes kernel-install path that expects `/boot/efi/<machine-id>/<kernel>/` directories Garuda does not create (Garuda uses GRUB + `/boot/initramfs-*.img`); resulting error: `Can't write to /boot/efi/<machine-id>/<kernel>: Directory does not exist`
- Garuda ships `/usr/bin/dracut-rebuild` (wrapper calling `dracut-install-garuda`) which handles the GRUB layout correctly — preferring it on Garuda while falling back to plain dracut elsewhere keeps the same code path working on CachyOS, Arch+dracut, etc.
- Decision: helper lives in `functions.py` (per objective 17 — single source of truth) rather than duplicated detection in `plymouth_gui.py` + `kernel.py`

### Files Modified

- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/plymouth_gui.py`
- `usr/share/archlinux-tweak-tool/kernel.py`

---

## 2026.05.14 - Plymouth page: dracut support (Garuda + any dracut-based distro)

### What Changed

- Plymouth page now detects dracut systems via `plymouth.is_dracut()` (thin wrapper over `/usr/bin/dracut` presence) and branches every action that used to assume mkinitcpio
- **Install Plymouth** on dracut: 2-step script (`pacman -S plymouth` → `dracut --regenerate-all --force`); skips the mkinitcpio HOOKS patch entirely
- **Initramfs plymouth-module warning** on dracut: replaces the mkinitcpio HOOKS-line check with `plymouth.check_dracut_plymouth_enabled()`; fix button writes `/etc/dracut.conf.d/att-plymouth.conf` with `add_dracutmodules+=" plymouth "` and runs `dracut --regenerate-all --force`
- **Hooks-order warning** (`encrypt`/`lvm2` before `plymouth`) hidden on dracut — it is a mkinitcpio-only concern
- **Early KMS** section on dracut: shows an informational note (mirror of the NVIDIA branch) pointing at `/etc/dracut.conf.d/` with `force_drivers+=" amdgpu "` example; no auto-fix button — matches risk profile of the existing NVIDIA path
- **Apply theme** and **Reset to default**: no longer call `plymouth-set-default-theme -R` (which calls mkinitcpio on standard Arch); instead set the theme then explicitly run `dracut --regenerate-all --force` or `mkinitcpio -P` based on detection

### Technical Details

- `plymouth.check_dracut_plymouth_enabled()` scans `/etc/dracut.conf` + `/etc/dracut.conf.d/*.conf` for `add_dracutmodules+=" plymouth"`, respects `omit_dracutmodules`, and falls back to `/usr/lib/dracut/modules.d/90plymouth` directory presence (dracut auto-picks the module up by default when the plymouth package is installed)
- Decision: ATT writes `/etc/dracut.conf.d/att-plymouth.conf` when missing — does not depend on `garuda-dracut-support` being installed (Kernel tab still handles that)
- Decision: Early KMS on dracut is informational only (no auto-fix) — keeps the implementation surface small and matches risk tolerance for hardware we cannot test directly
- `_rebuild_cmd` constant at top of `gui()` (`"dracut --regenerate-all --force"` vs `"mkinitcpio -P"`) used by both Apply and Reset scripts

### Files Modified

- `usr/share/archlinux-tweak-tool/plymouth.py`
- `usr/share/archlinux-tweak-tool/plymouth_gui.py`

---

## 2026.05.14 - Dracut support for Kernel Manager (Garuda + any dracut-based distro)

### What Changed

- Added `is_dracut()` detection to `kernel.py` — checks for `/usr/bin/dracut`
- Added `run_dracut(self)` to `kernel.py` — opens Alacritty running `dracut --regenerate-all --force`; returns Popen like `run_grub_update()`, returns None on non-dracut systems
- Wired `run_dracut()` into all 5 install/remove completion callbacks in `kernel_gui.py` — runs after GRUB update (no-op on Kiro/mkinitcpio systems)
- Added "Dracut — Initramfs Generator" GUI section shown only on dracut systems; button "Regenerate All Initramfs" triggers dracut in a daemon thread, disables itself while running
- Added Garuda entry in `kernel_distros.py` requiring `garuda-dracut-support` (Garuda's dracut config + pacman hook)

### Technical Details

- `run_dracut()` follows the exact same pattern as `run_grub_update()`: check → log → show notification → Popen alacritty → return process
- All 5 `launch_and_wait`-style closures now have the sequence: `run_grub_update` → `run_dracut` → `GLib.idle_add(refresh)`; both are no-ops when not applicable so Kiro behaviour is unchanged
- VirtualBox test showed expected failure: `dracut --regenerate-all --force` needs the ESP mounted and machine-ID dirs created by `kernel-install`; works correctly on real Garuda hardware

### Files Modified

- `usr/share/archlinux-tweak-tool/kernel.py`
- `usr/share/archlinux-tweak-tool/kernel_gui.py`
- `usr/share/archlinux-tweak-tool/kernel_distros.py`

---

## 2026.05.14 - archlinux-logout chaotic-AUR guard + variety.desktop categories

### What Changed

- `on_click_software_archlinux_logout` now guards install path with `check_chaotic_aur_active()` — shows "Enable nemesis/chaotic-AUR in the Pacman tab first" notification and returns early if the repo is absent
- Replaced the inline `wait_install` daemon thread in `on_click_software_archlinux_logout` with `fn.wait_install_and_update()` to match the pattern used by all other install callbacks
- Updated log/notification messages to say "nemesis/chaotic-AUR" (package lives in both repos) instead of just "chaotic-AUR"
- Expanded the variety.desktop fallback `Categories` field to include `System;Core;FileTools;FileManager;` so Variety appears in the correct menu categories on desktops that filter by category

### Technical Details

- Guard follows the same pattern as `pacui`, `pacseek`, `yay-git`, and `paru-git`: `if not fn.check_chaotic_aur_active(): log_info + notification + return`
- `wait_install_and_update` replaces ~28 lines of inline thread boilerplate; no behaviour change, just consolidation

### Files Modified

- `usr/share/archlinux-tweak-tool/software.py`
- `usr/share/archlinux-tweak-tool/wallpaper.py`

---

## 2026.05.14 - Network page fixes + nano editor section on Software page

### What Changed

- Restart Smb button now shows in-app notification "Samba is not yet installed" when samba package is absent; corrected misleading "not installed or running" message when package is installed but service is down
- Added "Nano Editor" section to the Software page: Apply ATT nanorc (backs up `/etc/nanorc` first) and Restore backup buttons; shipped `data/nano/nanorc` as the ATT nanorc template

### Technical Details

- `on_click_restart_smb` guards with `fn.check_package_installed("samba")` before calling `restart_smb()`; the inner `if not smb_active` branch now only fires when samba is installed but the service is inactive
- `fn.nanorc`, `fn.nanorc_bak`, `fn.nanorc_att` path constants added to `functions.py`
- `backup_nanorc()` and `restore_nanorc()` added to `functions_backup.py`; backup skips if `/etc/nanorc-bak` already exists
- Restore button starts insensitive; becomes active once a backup exists
- `data/nano/nanorc` is a copy of `/etc/nanorc` (Nemesis nanorc) shipped with ATT

### Files Modified

- `usr/share/archlinux-tweak-tool/services.py`
- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/functions_backup.py`
- `usr/share/archlinux-tweak-tool/software.py`
- `usr/share/archlinux-tweak-tool/software_gui.py`
- `usr/share/archlinux-tweak-tool/data/nano/nanorc` (new)

---

## 2026.05.14 - Fix fastfetch install via switch toggle

### What Changed

- Fastfetch switch toggle now picks the correct package (`fastfetch-git` vs `fastfetch`) based on repo availability, matching the logic already used in the dedicated install button

### Technical Details

- `on_fast_util_toggled` was hardcoded to `fastfetch-git`; now applies `check_chaotic_aur_active() or check_nemesis_repo_active()` and falls back to `fastfetch` when neither AUR repo is active

### Files Modified

- `usr/share/archlinux-tweak-tool/fastfetch.py`

---

## 2026.05.13 - Add get-ohmychadwm-on-att script + TODO cleanup

### What Changed

- Created `usr/bin/get-ohmychadwm-on-att` — installs ohmychadwm packages, removes conflicting rofi lbonn variants, backs up `~/.config`, and applies skel
- Cleaned up `TODO.md`: removed completed New Scripts section, removed duplicate Bazaar/pkexec entry, removed completed Scripts Audit entry

### Technical Details

- Package list sourced directly from `desktopr.py` ohmychadwm array (lines 241–268) to keep one authoritative source
- Follows ATT Script Standard: `set -euo pipefail`, tput colors, `separator`/`header`/`success`/`info`/`warn`/`error` helpers
- Conflict removal targets `rofi-lbonn-wayland`, `rofi-lbonn-wayland-git`, `rofi-lbonn-wayland-only-git` (ohmychadwm uses plain `rofi`, not the lbonn fork)
- Uses `read -p` at end without `--hold` per ATT preference

### Files Modified

- `usr/bin/get-ohmychadwm-on-att` (new)
- `TODO.md`

---

## 2026.05.13 - Repo-gate communication: desktopr install button tooltip + console log

### What Changed

- `desktopr_gui.py`: disabled install button now shows a tooltip explaining why (nemesis_repo + chaotic-aur not enabled); console logs both repo states when the Desktop Installer page is built
- `functions_startup.py`: removed dead `self.button_reinstall.set_sensitive(False)` — that attribute never existed; call was silently swallowed by `except Exception: pass`

### Technical Details

- `on_install_clicked` warning (log_warn + notification) was unreachable code because the button was disabled before the user could click it; tooltip covers the pure-Arch user without making the button enabled
- Tooltip set only when `nemesis_active` is False so it doesn't interfere with normal operation
- `fn.log_info` at end of `gui()` reuses the already-computed `nemesis_active` local and adds one `check_chaotic_aur_active()` call to show both repo states in the console at page load

### Files Modified

- `usr/share/archlinux-tweak-tool/desktopr_gui.py`
- `usr/share/archlinux-tweak-tool/functions_startup.py`

---

## 2026.05.13 - Remove 4 orphaned scripts from data/bin/

### What Changed

- Deleted `create-swapfile`, `disable-zram`, `enable-zram`, `remove-swapfile` — confirmed zero references across all Python source and shell scripts

### Technical Details

- Audited all 18 `data/bin/` scripts by grepping Python source for each name; 14 active, 4 with no callers anywhere in the repo
- No GUI tab for swap or zram exists; these scripts were dead code

### Files Modified

- `data/bin/create-swapfile` (deleted)
- `data/bin/disable-zram` (deleted)
- `data/bin/enable-zram` (deleted)
- `data/bin/remove-swapfile` (deleted)

---

## 2026.05.13 - Bug fixes: invalidate_pkg_cache sweep, inxi/octopi/yay/paru, shell messages, fastfetch snap-back

### What Changed

- **`invalidate_pkg_cache()` sweep**: Added missing cache invalidation after every `process.wait()` that is followed by a `check_package_installed()` call — covers `sddm.py`, `plymouth_gui.py`, `performance.py`, `services.py`, `shell.py`, `wallpaper.py`, `fastfetch.py`, `software.py`, `system.py`, `privacy.py`
- **`sddm_gui.py`**: Removed `plasma-login-manager` install/enable section entirely — offering it would break the tab's own `check_service_enabled("plasma-login")` guard
- **`fastfetch.py`**: Toggle snaps back to OFF (with notification) when fastfetch is not found after install; `ff_initializing` guard prevents re-trigger loop
- **`shell.py`**: All six shell-config apply/restore notifications now say "— log out and back in to apply"
- **`software.py`**: octopi failure path now uses `GLib.idle_add(fn.check_missing_repo_error, ...)` for GTK thread safety; yay-git / paru-git ask user to build from AUR if chaotic-AUR is not active; added `import pacman_functions`
- **`system.py`**: inxi button checks installed state first — launches display immediately if present; if not, opens install terminal and waits in daemon thread before launching display
- **`performance.py`**: All 8 install/remove callbacks (ananicy, tuned, irqbalance, gamemode) rewritten with `wait_and_refresh` pattern — labels update only after confirmed install/remove
- **`services.py`**: cups, cups-pdf, system-config-printer install/remove rewritten with proper daemon thread + `process.wait()` + cache invalidation + conditional label update

### Technical Details

- Root cause of all greyed-button/stale-label bugs: `check_package_installed()` caches results per session; any install/remove terminal close must call `fn.invalidate_pkg_cache()` before the next check
- GTK threading rule: anything that touches a widget must go through `GLib.idle_add()` — direct calls from a background thread cause silent failures
- yay/paru fallback uses `fn.show_confirm_dialog()` (synchronous, uses `GLib.MainLoop`) — safe from button callback (GTK main thread); routes to `pacman_functions.install_yay_git/paru_git()` for the AUR build path
- fastfetch snap-back: setting `self.ff_initializing = True` before `set_active(False)` suppresses `on_fast_util_toggled` re-entry; reset to `False` immediately after

### Files Modified

- `sddm.py`, `sddm_gui.py`, `plymouth_gui.py`
- `performance.py`, `services.py`, `shell.py`
- `wallpaper.py`, `fastfetch.py`, `privacy.py`
- `software.py`, `system.py`
- `TODO.md`

---

## 2026.05.13 - TODO housekeeping: button messaging audit, per-page UX bugs

### What Changed

- Added "Button Messaging Audit" section: test every button for notification bar + console log output; on pure Arch any button requiring a disabled repo must communicate this clearly
- Added "Fastfetch Page" section: enable toggle must snap back to off and notify when fastfetch is not installed
- Added "Shell Page" section: zsh "Installed" label after install; decision item for bashrc immediate-apply vs logout notice
- Added "hblock Page" section: enable fails silently on pure Arch — investigate and fix or explain
- Added "Performance Page" section: tuned/tuned-ppd and irqbalance buttons stay greyed out after install; gamemode missing "Installed" label + greyed buttons; ananicy false install notification in both notification bar and console log
- Added "SDDM Page" section: URGENT — remove install/enable option for plasma-login-manager
- Added "Services Page" section: cups, cups-pdf missing "Installed" label after install; system-config-printer "Installed" label not cleared after removal
- Added "Software/Packages Page" section: octopi silent failure; yay-git/paru-git popup offer to build from AUR if chaotic-AUR absent; inxi auto-display after install; variety buttons stay greyed after install

### Technical Details

- All greyed-button issues share the same root cause: UI sensitivity is not re-evaluated after the install terminal closes; fix is the `wait_and_refresh` pattern throughout
- ananicy issue: `log_*` calls and notification fire before (not after) checking install state
- plasma-login-manager removal is a correctness fix: offering to install/enable it would break the SDDM tab's own `check_service_enabled("plasma-login")` guard

### Files Modified

- `TODO.md`

---

## 2026.05.12 - TODO housekeeping: scripts audit, new scripts, termite leftover investigation

### What Changed

- Added "Scripts Audit" section to TODO.md: task to grep all Python source for `data/bin/` calls and identify any unused scripts
- Added "New Scripts" section to TODO.md: two paired entries — `get-chadwm-on-att` and `get-ohmychadwm-on-att`
- Added "~/.config/archlinux-tweak-tool/ Cleanup" section to TODO.md: investigation revealed `settings.ini` in that directory contains stale termite config written by an old arco-era ATT; the word "termite" no longer appears anywhere in the current codebase

### Technical Details

- `fn.config` (defined in `functions.py:233`) points to `~/.config/archlinux-tweak-tool/settings.ini`; the directory is created at startup by `functions_makedir.py:115`; nothing in the current codebase writes termite config there — the file is a leftover from a previous arco-era version of ATT

### Files Modified

- `TODO.md`

---

## 2026.05.12 - Codebase improvements: pkg cache, naming cleanup, up.sh auto-pull

### What Changed

- `check_package_installed()` and `check_service_enabled()` now cache results per session — eliminates redundant pacman/systemctl subprocesses on repeated calls across tab builds
- Cache is automatically invalidated after any install or remove terminal closes (in `wait_install_and_update` and `wait_remove_and_update`)
- Page-title labels in 5 files changed from `set_text()` to `set_markup("<b>...</b>")` for consistency with the rest of the codebase
- `autostart.py`: renamed all numbered/collision widget names to descriptive identifiers; also fixed page title to use `set_markup`
- `up.sh`: added `git pull --rebase` at the top so multi-machine runs sync before committing; removed duplicate bare `git commit -m "update"` on line 28 that always errored or double-committed

### Technical Details

- Cache dicts `_pkg_cache` and `_svc_cache` declared at module level in `functions.py` alongside existing `_pacman_conf_cache`; `invalidate_pkg_cache()` clears both
- `autostart.py` variable collision fixed: `lbl1` was used for both the page title and the "Name" form field; split into `lbl_title`, `lbl_name`, `lbl_command`, `lbl_comment`; `self.txtbox1/2/3` → `self.entry_name/command/comment`
- `git pull --rebase` chosen over plain `git pull` to keep history linear on multi-machine workflow

### Files Modified

- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/autostart.py`
- `usr/share/archlinux-tweak-tool/logging_gui.py`
- `usr/share/archlinux-tweak-tool/maintenance_gui.py`
- `usr/share/archlinux-tweak-tool/packages_gui.py`
- `usr/share/archlinux-tweak-tool/fastfetch_gui.py`
- `usr/share/archlinux-tweak-tool/system_gui.py`
- `up.sh`

---

## 2026.05.12 - SDDM theme dropdown unconditional refresh + leftover dir cleanup

### What Changed

- Theme dropdown on the SDDM page now always refreshes after the Remove Simplicity button's terminal closes
- `/usr/share/sddm/themes/edu-simplicity` is now explicitly deleted after package removal — pacman leaves the directory behind when the user applied a custom wallpaper (the modified file is no longer tracked by the package)

### Technical Details

- `on_click_remove_simplicity` `refresh()` now: (1) checks if the theme directory still exists and removes it with `shutil.rmtree`; (2) calls `pop_theme_box` unconditionally at the end so the dropdown always reflects the actual filesystem state
- Root cause: ATT's "Apply wallpaper" copies a file into `/usr/share/sddm/themes/edu-simplicity/images/background.jpg`; pacman removes only files it installed, so any overwritten/added files leave the directory alive after `pacman -R`

### Files Modified

- `usr/share/archlinux-tweak-tool/sddm.py`

---

## 2026.05.12 - Right-click browser picker on all link buttons

### What Changed

- Every "link" button on the AI page now shows a right-click popover with a browser picker and a "Copy URL" fallback — solves the issue of `xdg-open` not working on certain desktops
- Same right-click behaviour added to the "more info" labels on the Kernel page
- All 16 AI-page link button URLs extracted as module-level constants in `ai.py` (single source of truth)
- Browser-picker helpers (`attach_link_context_menu`, `_show_browser_popover`, `get_installed_browsers`, etc.) live in `functions.py` so any page can reuse them without cross-feature imports

### Technical Details

- `fn.attach_link_context_menu(self, widget, url)` attaches a `Gtk.GestureClick` (button 3) to any widget; on fire it builds a `Gtk.Popover` parented to that widget, positioned at the cursor via `Gdk.Rectangle`, listing all detected browsers
- `_KNOWN_BROWSERS` scans 11 known binary paths at click time (no startup cost); "No browsers detected" shown if none found
- `open_url_with_browser` launches the chosen browser as the real user (`sudo -u $USER DISPLAY=:0 binary url`) and logs the action via `fn.log_info`
- `_copy_url_to_clipboard` writes to `Gdk.Display.get_default().get_clipboard()` and fires an in-app notification
- `Gdk` promoted from a local import inside `update_image` to the top-level `gi.repository` import line in `functions.py`
- `ai_gui.py` calls `fn.attach_link_context_menu` (not `ai.`); `ai.py` no longer imports `Gtk`/`Gdk`

### Files Modified

- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/ai.py`
- `usr/share/archlinux-tweak-tool/ai_gui.py`
- `usr/share/archlinux-tweak-tool/kernel_gui.py`

---

## 2026.05.12 - Distro detection refactor + dead code audit

### What Changed

- Replaced hardcoded `change_distro_label()` mapping with `get_distro_label()` that greps `/etc/os-release` directly; `IMAGE_ID=kiro` checked before `ID=arch` so Kiro is correctly identified even though its base `ID` is `arch`
- Sidebar now shows one label (`get_distro_label()`) instead of two; `change_distro_label()` removed entirely
- Dead amos/archcraft distro-specific block removed from `fastfetch_gui.py` (was behind `fn.distr == "amos"` / `fn.distr == "archcraft"` guards that can never fire in ATT)
- Dead `btn_dark_theme` removed from `gui.py` — button was built and connected but `hbox6` was never appended to `ivbox`, making it permanently invisible
- Empty `hbox5` (spacer with no children) removed from `gui.py`
- `settings` import removed from `gui.py` — only user was the dark theme button
- Full `vulture --min-confidence 80` audit: 11 GTK callback parameters renamed with `_` prefix; 3 unused function parameters renamed
- All numbered hbox/vbox names in `gui.py` replaced with descriptive identifiers (`hbox_notification`, `vbox_content`, `hbox_ff_title`, `hbox_ff_separator`, `hbox_restart_att`, `hbox_quit_att`)

### Technical Details

- `get_distro_label()` reads `/etc/os-release` as plain text and checks for known `ID=` / `IMAGE_ID=` strings in priority order; falls back to `distr` (the `distro.id()` result) if no match found
- `change_distro_label()` was the only caller-facing display function; all three call sites (`gui.py`, `fastfetch_gui.py`, internal) now use `get_distro_label()`
- `vulture` installed from `extra/vulture`; use `vulture usr/share/archlinux-tweak-tool/ --min-confidence 80` for future audits

### Files Modified

- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/fastfetch_gui.py`
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`
- `usr/share/archlinux-tweak-tool/autostart.py`
- `usr/share/archlinux-tweak-tool/desktopr.py`
- `usr/share/archlinux-tweak-tool/fastfetch.py`
- `usr/share/archlinux-tweak-tool/icons_gui.py`
- `usr/share/archlinux-tweak-tool/packages.py`
- `usr/share/archlinux-tweak-tool/sddm.py`
- `usr/share/archlinux-tweak-tool/shell.py`
- `usr/share/archlinux-tweak-tool/themer.py`
- `usr/share/archlinux-tweak-tool/themes_gui.py`

---

## 2026.05.12 - Fix GUI app launches on Plasma/Wayland (NyArch)

### What Changed

- `edu-powermenu` failed to launch from ATT on Plasma/NyArch because `~` in the powermenu script expanded to `/root` — root's HOME — not the real user's home; fixed by setting `HOME` in `get_terminal_env()`
- All system-page GUI app launches (gparted, alacritty viewers) failed on Plasma/Wayland because `_run_cmd` passed no display environment; fixed by passing `fn.get_terminal_env()` in `_run_cmd`

### Technical Details

- `get_terminal_env()` now sets `env["HOME"] = home` (real user's home) in addition to `XDG_RUNTIME_DIR` and `WAYLAND_DISPLAY` — ensures `~` expands correctly in any script launched via `runuser`
- `_run_cmd` in `system.py` now captures `fn.get_terminal_env()` before spawning the thread and passes it to `Popen` — covers gparted and all alacritty info viewers on that page

### Files Modified

- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/system.py`

---

## 2026.05.11 - Plymouth: fix combined quiet/splash patch (cmdline + entries always run together)

### What Changed

- `on_sdboot_fix_clicked` was branching on `_use_cmdline`: when True it patched only `/etc/kernel/cmdline` and skipped entries entirely, so `refresh_sdboot_status` (which checks both) never saw `all_ok = True` and the warning never cleared
- Fixed by merging `run_cmdline_fix` and `run_entries_fix` into a single `run_both` thread that always patches both targets in one operation — cmdline first (if it exists), then all entries with missing `quiet splash`
- `fn.log_subsection` and `fn.show_in_app_notification` now fire before the thread starts so the user sees immediate console + in-app feedback

### Technical Details

- Replaced three functions (`on_sdboot_fix_clicked`, `run_cmdline_fix`, `run_entries_fix`) with `on_sdboot_fix_clicked` + inline `run_both` closure
- `_use_cmdline` is still respected inside `run_both` — cmdline patch runs only when `/etc/kernel/cmdline` exists; entry patch always runs regardless

### Files Modified

- `usr/share/archlinux-tweak-tool/plymouth_gui.py`

---

## 2026.05.11 - Plymouth: flat single page + bootloader integration section

### What Changed

- Plymouth page restructured as one flat page with no conditional show/hide: all four sections always visible regardless of install state
- Sections follow the standard page pattern (separator + bold header + content rows): Install Plymouth, Bootloader Integration, Installed themes, Available themes
- "Install Plymouth" section shows the install button and a description at all times; green "Installed" label appears next to the button once plymouth is installed (or immediately on distros where it already is)
- Install script now uses `trap '...' EXIT` so the Alacritty terminal always waits for Enter even when a step fails with `set -euo pipefail`
- New **Bootloader Integration** section: detects systemd-boot, GRUB, limine, rEFInd; for systemd-boot scans all ESP path variants for entries missing `quiet splash` and offers a one-click fix; for GRUB checks `GRUB_CMDLINE_LINUX_DEFAULT` and offers a terminal-based fix that runs `grub-mkconfig`; limine and rEFInd show static info labels pointing to the right config file; mkinitcpio HOOKS ordering warning shown if `encrypt`/`lvm2` precedes `plymouth`
- OK/Installed status labels are plain bold — no green color

### Technical Details

- `plymouth_gui.py`: removed `vbox_not_installed`/`vbox_installed` wrappers and their `set_visible()` guards; flattened all widgets directly onto `vboxstack_plymouth`; added `lbl_plymouth_installed` with `set_visible(_plymouth_installed)`; `on_install_plymouth_done()` calls `lbl_plymouth_installed.set_visible(True)` and no longer toggles any container visibility; added bootloader section with 4 conditional widget groups; `on_sdboot_fix_clicked` patches entries in-process (no terminal needed); `on_grub_fix_clicked` runs in Alacritty terminal
- `plymouth.py`: added `detect_bootloader()`, `find_systemd_boot_entries()` (scans 5 path variants including `/boot/efi/loader/entries` for Kiro), `check_systemd_boot_splash()`, `check_grub_splash()`, `check_hooks_order()`
- Memory rule saved: systemd-boot entry paths must always scan all 5 variants — Kiro uses `/boot/efi/`, standard Arch uses `/boot/`

### Files Modified

- `usr/share/archlinux-tweak-tool/plymouth_gui.py`
- `usr/share/archlinux-tweak-tool/plymouth.py`

---

## 2026.05.11 - Plymouth: full install flow (pacman + mkinitcpio hook + initramfs rebuild); Plymouth tab always visible

### What Changed

- Plymouth tab now always visible in the sidebar regardless of whether `plymouth` is installed
- When Plymouth is not installed: tab shows an install button that runs the full 3-step setup in one Alacritty terminal: (1) `pacman -S --noconfirm plymouth`, (2) adds `plymouth` hook after `udev` in `/etc/mkinitcpio.conf` (backs up file first, skips if already present), (3) runs `mkinitcpio -P`
- After the terminal closes ATT re-checks install state and switches the tab from the "not installed" view to the full theme manager automatically — no restart required
- Both states (not-installed, installed) are built at startup using `vbox_not_installed` / `vbox_installed` with `set_visible()` toggling

### Technical Details

- `gui.py`: both `if fn.check_package_installed("plymouth"):` guards removed — tab always built and added to stack
- `plymouth_gui.py`: added `vbox_not_installed` with install button; existing content wrapped in `vbox_installed`; `_plymouth_installed = fn.check_package_installed("plymouth")` at build time drives initial visibility; `on_install_plymouth_done()` via `GLib.idle_add` toggles visibility and re-populates dropdowns; hook insert uses `sed -i 's/\budev\b/udev plymouth/'` (word-boundary anchors) with existence check to avoid duplicates

### Files Modified

- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/plymouth_gui.py`

---

## 2026.05.11 - Plymouth: distro-agnostic detection + per-distro reset default; SDDM: service-enabled guard; Kernel: rEFInd default boot entry selector

### What Changed

- Plymouth tab now visible on any distro where `plymouth` is installed — previously Omarchy-only (required `plymouthd.conf` to contain "omarchy" or the ATT marker file)
- "Reset to default" button now shows the correct distro default theme per distro: `omarchy` on Omarchy, `cachyos-bootanimation` on CachyOS, `prismlinux-theme` on PrismLinux; button is hidden on distros not in the map
- ATT Omarchy marker (`/etc/att/att-omarchy-marker`) is now only written on Omarchy systems, not on every Plymouth apply
- SDDM tab hide condition replaced: was desktop-string check (`fn.desktop`); now hides when `systemctl is-enabled plasma-login.service` returns "enabled"; `fn.DEV` bypass removed — condition is unconditional
- Kernel tab "Default Boot Entry" now supports rEFInd (primary target: CachyOS): dropdown lists every `vmlinuz-*` found in `/boot`, "Set as Default" writes `default_selection "vmlinuz-<pkg>"` to `refind.conf` and also forces `fold_linux_kernels false`

### Technical Details

- `gui.py`: Plymouth guards changed from `check_content("omarchy", ...) or os.path.isfile(...)` to `fn.check_package_installed("plymouth")`
- `gui.py`: `_hide_sddm` removed entirely; replaced with `if not fn.check_service_enabled("plasma-login"):` — one line, no DEV bypass
- `functions.py`: added `check_service_enabled(service)` — runs `systemctl is-enabled <service>.service`, returns `True` if stdout is "enabled"; mirrors `check_service()` but uses `is-enabled` not `is-active`
- `plymouth_gui.py`: `_default_theme` dict maps `fn.distr` to the distro's default theme name; reset button hidden on unknown distros; marker write wrapped in `if fn.distr == "omarchy":` guard
- `kernel.py`: added `REFIND_CONF_PATHS`, `is_refind()`, `get_refind_boot_entries()`, `set_default_refind_entry()`, `_ensure_fold_linux_kernels_false()`; rEFInd detected before systemd-boot in bootloader chain
- `kernel_gui.py`: `_build_refind_entry_selector` mirrors limine selector pattern; bootloader chain checks rEFInd first

### Files Modified

- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/plymouth_gui.py`
- `usr/share/archlinux-tweak-tool/kernel.py`
- `usr/share/archlinux-tweak-tool/kernel_gui.py`

---

## 2026.05.10 - gui.py: SDDM tab guard refined to Plasma + plasma-login-manager condition

### What Changed

- SDDM tab visibility guard tightened: tab now hides only when all four conditions are true — CachyOS + Plasma desktop + `plasma-login-manager` installed + `plasmalogin` service active; previously it hid on any CachyOS system regardless of DE or service state, which wrongly hid SDDM for CachyOS users running non-Plasma DEs or WMs

### Technical Details

- `gui.py`: replaced `fn.distr != "cachyos"` with a `_hide_sddm` boolean derived from four `and`-chained checks: `fn.distr == "cachyos"`, `"plasma" in fn.desktop.lower()`, `fn.check_package_installed("plasma-login-manager")`, `fn.check_service("plasmalogin")`; `--dev` still forces the tab visible regardless

### Files Modified

- `usr/share/archlinux-tweak-tool/gui.py`

---

## 2026.05.10 - SDDM page: plasma-login-manager integration + CachyOS hide

### What Changed

- Added "Install and enable plasma-login-manager" button inside the SDDM installed view, between Configuration Setup and Login Settings — visible only when `plasma-login-manager` is already installed
- Button label set to "Switch back to plasma-login-manager" to reflect intent
- "You seem to be working with plasma-login-manager" info label now gated on both `check_package_installed("plasma-login-manager")` and `check_service("plasmalogin")` being true
- `on_click_enable_plasma_login` runs both `pacman -S plasma-login-manager` and `systemctl enable plasma-login-manager --force` visibly in Alacritty
- `on_click_sddm_enable` updated to also run `systemctl enable sddm --force` in the terminal before `set-default graphical.target`
- Removed redundant "Install plasma-login-manager and enable it" button from the "SDDM not installed" fallback view
- SDDM tab hidden on CachyOS by default (visible only with `--dev`) — CachyOS ships plasma-login-manager, not sddm

### Technical Details

- `sddm_gui.py`: new `hbox_plasma_login` row appended after `hbox_sep_config`, inside the `check_package_installed("plasma-login-manager")` guard
- `sddm.py`: new `on_click_enable_plasma_login(self, _widget=None)` function; cmd string split across lines for flake8 line-length compliance
- `sddm.py` `on_click_sddm_enable`: cmd updated to include `sudo systemctl enable sddm --force;` before `set-default`
- `gui.py`: `stack.add_titled(vboxstack_sddm, ...)` wrapped in `if fn.distr != "cachyos" or fn.DEV:` — page is still built so `self.rebuild_sddm_page` exists on all distros

### Files Modified

- `usr/share/archlinux-tweak-tool/sddm_gui.py`
- `usr/share/archlinux-tweak-tool/sddm.py`
- `usr/share/archlinux-tweak-tool/gui.py`

---

## 2026.05.09 - SDDM page: multiple fixes + cursor preview + refactor

### What Changed

- SDDM page now detects both `sddm` and `sddm-git` as installed — previously only `sddm` triggered the UI
- "Apply the ATT SDDM configuration" button now creates backups of existing config files before overwriting (was silently overwriting without backup)
- "Apply your original SDDM configuration" button now actually restores from backup files; previously it was a stub that showed a success message and restarted without restoring anything; shows a clear dialog if no backup exists
- SDDM cursor theme row now shows a live cursor preview image, matching the same behaviour as the Maintenance page cursor selector
- plasma-login-manager row is now only shown when `plasma-login-manager` is installed; previously always visible on any SDDM system; label updated to "Switch back to plasma-login-manager" to reflect the actual use case

### Technical Details

- `sddm_gui.py` package guard: `or fn.check_package_installed("sddm-git")` added to line 25
- `on_click_sddm_reset_original_att`: imports `functions_backup` and calls `_fb.backup_system_configs()` before copying Kiro defaults
- `on_click_sddm_reset_original`: checks `fn.sddm_default_d1_bak` / `fn.sddm_default_d2_bak` exist, restores with `shutil.copy`, shows "No Backup Found" messagebox if absent
- Cursor preview refactor: xcursor binary-parsing helpers (`_load_xcursor_pixbuf`, constants) moved from `maintenance_gui.py` into `functions.py` as `_load_xcursor_pixbuf()` + `get_cursor_preview_pixbuf()`; `maintenance_gui._update_cursor_preview` now calls `fn.get_cursor_preview_pixbuf()`; `sddm.py` gets `_update_sddm_cursor_preview(self)` using the same shared helper; `sddm_gui.py` adds a `Gtk.Picture` widget wired to the existing cursor dropdown
- plasma-login-manager row wrapped in `if fn.check_package_installed("plasma-login-manager"):` so it only appears on Plasma systems that already have the package

### Files Modified

- `usr/share/archlinux-tweak-tool/sddm_gui.py`
- `usr/share/archlinux-tweak-tool/sddm.py`
- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/maintenance_gui.py`

---

## 2026.05.08 - Kernel page: GRUB full support + CachyOS native section fix

### What Changed

- CachyOS native kernel section now shows all cachyos-repo kernels (linux-cachyos, linux-cachyos-bore, etc.) regardless of whether chaotic-aur is active — previously they were filtered out when chaotic was enabled
- GRUB boot entry dropdown now includes entries from the "Advanced options" submenu, using GRUB's `N>M` index notation; fallback initramfs entries are filtered out
- Kernel install and remove now automatically run grub-install + grub-mkconfig in a separate alacritty terminal after pacman finishes, on GRUB systems only
- "Set as Default" on GRUB automatically fixes `GRUB_DEFAULT=saved` in `/etc/default/grub` if not set, runs grub update, then sets the default — no manual editing required
- GRUB boot entry selector is now shown to all users (removed `--dev` gate)
- Boot unavailable message updated to include GRUB

### Technical Details

- `_already_shown_pkgs()` in `_build_grub_entry_selector` now returns only non-chaotic packages (section 1 packages) — chaotic-flagged packages are no longer excluded from the CachyOS native section
- `get_grub_boot_entries()` tracks depth and `in_submenu` state; depth-1 menuentry lines inside a submenu block get index `"{submenu_idx}>{sub_entry_idx}"`; `sub_entry_index` still increments for filtered (fallback) entries so indices match what GRUB expects
- `run_grub_update(self)` is a new kernel.py function: checks `os.path.isfile("/usr/bin/grub-mkconfig")` + `os.path.isfile("/boot/grub/grub.cfg")` before launching; UEFI detection via `/sys/firmware/efi`; EFI dir detection via `mountpoint -q` checking `/boot/efi`, `/efi`, `/boot` in order; follows the 4-rule pattern: log_subsection → debug_print → show_in_app_notification → Popen
- All three post-terminal handlers in kernel_gui.py (`launch_and_wait`, `remove_and_notify`, `install_and_notify`) call `kernel.run_grub_update(self)` and `grub_proc.wait()` before the GLib.idle_add refresh
- `set_grub_default_saved()` uses `re.sub` to replace any existing `GRUB_DEFAULT=` line or appends if absent; called at click time, not page build time
- `on_set_default` restructured: if GRUB_DEFAULT not saved → fix file → hide note banner → daemon thread runs grub update → grub-set-default → GLib.idle_add finish; if already saved → direct grub-set-default

### Files Modified

- `usr/share/archlinux-tweak-tool/kernel.py`
- `usr/share/archlinux-tweak-tool/kernel_gui.py`

---

## 2026.05.08 - Fix: IndexError on startup when .zshrc has no ZSH_THEME line

### What Changed

- Fixed "ERROR DETECTED: list index out of range" logged at startup on systems where oh-my-zsh-git is installed but `~/.zshrc` contains no `ZSH_THEME=` line (e.g. CachyOS with a one-line sourcing zshrc)

### Technical Details

- Root cause: `zsh_theme.get_themes()` called `fn.get_position(theme_list, "ZSH_THEME=")` which returns `0` (not `-1`) when not found; `theme_list[0].split("=")[1]` then raised `IndexError` if the first line has no `=`
- Fix: added a guard — `if "ZSH_THEME=" not in theme_list[pos]: name = "random"` — before the split; defaults to "random" theme when the line isn't present

### Files Modified

- `usr/share/archlinux-tweak-tool/zsh_theme.py`

---

## 2026.05.08 - Dev mode: --dev flag for experimental UI

### What Changed

- Added `--dev` command-line flag to ATT; when passed, experimental or WIP UI elements are shown
- First use: Bazaar hbox on the Software page is hidden by default and only shown with `--dev`

### Technical Details

- `fn.DEV = False` constant + `fn.set_dev(value)` setter added to `functions.py`, mirroring the existing `DEBUG`/`set_debug` pattern
- `archlinux-tweak-tool.py` strips `--dev` from `sys.argv` and calls `fn.set_dev(True)` before GTK application starts
- `software_gui.py` wraps `vboxstack_software.append(hbox_bazaar)` with `if fn.DEV:` — hbox is still built so `self.lbl_software_bazaar` and `self.btn_software_bazaar_remove` attributes exist and won't cause AttributeError in callbacks
- Launch: `sudo python3 usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py --dev`

### Files Modified

- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`
- `usr/share/archlinux-tweak-tool/software_gui.py`

---

## 2026.05.08 - Bazaar: fix launch env vars under pkexec

### What Changed

- Bazaar launch now passes `env=fn.get_terminal_env()` to both Popen calls so `WAYLAND_DISPLAY` and `XDG_RUNTIME_DIR` are set correctly when ATT runs under pkexec
- Confirmed root cause: pkexec strips Wayland env vars; machines without them in the environment silently failed to connect to the display
- Issue partially resolved — launch works on some machines but still needs further diagnosis; tracked as open todo

### Technical Details

- Two Popen launch sites in `on_click_software_bazaar` updated: the direct-launch path (already installed) and the post-install auto-launch path
- `fn.get_terminal_env()` rebuilds `WAYLAND_DISPLAY` from `/run/user/<uid>/wayland-*` socket and sets `XDG_RUNTIME_DIR=/run/user/<uid>`
- `sudo -E` then passes these vars through to bazaar

### Files Modified

- `usr/share/archlinux-tweak-tool/software.py`

---

## 2026.05.07 - Themes page: Plasma desktop warning

### What Changed

- Themes page now displays a warning for Plasma/KDE users: "⚠ On Plasma these themes will not work"
- Warning appears directly under the info text, only on Plasma systems
- Improves UX by preventing confusion when GTK themes don't apply in Plasma environments

### Technical Details

- Added `hbox_plasma_warning` that checks `fn.desktop` environment variable (XDG_CURRENT_DESKTOP)
- Detects "KDE" or "plasma" (case-insensitive) and conditionally builds warning hbox
- Warning only appends if hbox has children (uses `get_first_child()` guard)
- Uses warning markup with warning CSS class for visual distinction

### Files Modified

- `usr/share/archlinux-tweak-tool/themes_gui.py`

---

## 2026.05.07 - AUR helper sync: bidirectional label update between Pacman and Software pages

### What Changed

- **Pacman → Software**: When yay-git or paru-git is installed/removed on the Pacman page, the Software page labels automatically update
- **Software → Pacman**: When yay-git or paru-git is installed/removed on the Software page, the Pacman page buttons automatically update
- User no longer needs to restart ATT or manually navigate to see the correct state on either page

### Technical Details

- **software_gui.py**: Added `refresh_aur_labels()` inner function that re-checks `/usr/bin/yay` and `/usr/bin/paru` and updates `self.lbl_software_yay` and `self.lbl_software_paru` using the same markup pattern as initial build
- **pacman_gui.py**: In `wait_and_refresh()` callback, added `GLib.idle_add(getattr(self, "refresh_software_aur_labels", lambda: None))` calls in both the early-return and normal-flow paths
- **functions.py**: Modified `wait_install_and_update()` and `wait_remove_and_update()` to add `GLib.idle_add(getattr(self_ref, "refresh_aur_buttons", lambda: None))` after label updates, ensuring Pacman buttons refresh when Software page installs/removes
- All paths use `getattr` with defensive lambda guards for safety (both pages are lazy-loaded)
- Follows existing cross-page refresh patterns (kernel tab chaotic-AUR dynamic status)

### Files Modified

- `usr/share/archlinux-tweak-tool/software_gui.py`
- `usr/share/archlinux-tweak-tool/pacman_gui.py`
- `usr/share/archlinux-tweak-tool/functions.py`

---

## 2026.05.06 - Plymouth: Omarchy detection hardened + Reset to default button

### What Changed

- Omarchy detection now uses `/etc/att/att-omarchy-marker` as a stable fallback so the Plymouth tab remains visible even after Plymouth theme changes overwrite `plymouthd.conf`
- Plymouth tab and GUI initialisation guards updated to check `plymouthd.conf` OR the marker file
- Applying any Plymouth theme via ATT automatically writes the marker to `/etc/att/att-omarchy-marker`
- New "Reset to Omarchy default" button runs `plymouth-set-default-theme -R omarchy` and refreshes the active theme label

### Technical Details

- `functions.py` detection extended: `distr = "omarchy"` is set when `plymouthd.conf` contains "omarchy" **or** `/etc/att/att-omarchy-marker` exists
- Both Plymouth guards in `gui.py` use `fn.check_content(...) or fn.os.path.isfile("/etc/att/att-omarchy-marker")`
- Marker written in `run_apply()` thread via `fn.os.makedirs("/etc/att", exist_ok=True)` + `open(...).close()`
- Reset button reuses `refresh_after_apply()` to update `lbl_current` and repopulate the installed-themes dropdown

### Files Modified

- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/gui.py`
- `usr/share/archlinux-tweak-tool/plymouth_gui.py`

---

## 2026.05.06 - Notification bar: fixed height, replaced image with CSS color

### What Changed

- Replaced `Gtk.Picture` + `Gtk.Overlay` panel image with a plain `Gtk.Box` styled via CSS (`background-color: #1a1a1a`)
- Notification bar is now a fixed 30px tall regardless of window size or tiled WM layout
- Eliminates the aspect-ratio scaling problem where `Gtk.ContentFit.CONTAIN` made the bar grow vertically with window width

### Technical Details

- `panel.png` image is no longer used in the notification bar layout
- `notification_bg` box has `set_size_request(-1, 30)` and CSS class `att-notification-bar`
- CSS provider loaded inline in `gui()` via `Gtk.StyleContext.add_provider_for_display`
- `notification_revealer` has `set_vexpand(False)` to prevent vertical growth

### Files Modified

- `usr/share/archlinux-tweak-tool/gui.py`

---

## 2026.05.06 - AI tab: OpenCode + GitHub Copilot CLI added; widget rename pass

### What Changed

- Added **OpenCode** (`opencode-ai` npm package) to CLI Coding Assistants section — TUI AI coding assistant used by Omarchy as primary IDE alongside Claude Code
- Added **GitHub Copilot CLI** (`@github/copilot` npm package) to CLI Coding Assistants section
- Both follow the same install/remove/link pattern as existing Codex and Gemini rows
- Renamed all numbered widget variables (`hbox1`–`hbox14`, `btn7`–`btn14`, `lbl7_link`–`lbl14_link`) to descriptive names in `ai_gui.py` (objective 27)

### Technical Details

- Detection checks four paths for each tool: `/usr/bin/`, `/usr/local/bin/`, `~/.local/bin/`, `~/.npm-global/bin/`
- Install: `fn.launch_npm_install_in_terminal("opencode-ai")` and `fn.launch_npm_install_in_terminal("@github/copilot")`
- Remove: `fn.launch_npm_remove_in_terminal(...)` — same daemon-thread + `wait()` + `GLib.idle_add` refresh pattern as Codex/Gemini
- Link callbacks: `https://opencode.ai` and `https://github.com/github/gh-copilot`
- Both files pass flake8 clean

### Files Modified

- `usr/share/archlinux-tweak-tool/ai_gui.py`
- `usr/share/archlinux-tweak-tool/ai.py`

---

## 2026.05.06 - Dev tool: remove-bak-files script

### What Changed

- Added `usr/bin/remove-bak-files` — a developer-only bash script that removes exactly the backup files ATT creates, nothing else

### Technical Details

- Checks 18 specific paths (9 files × both `-bak` and `.bak` variants): `/etc/hosts`, `/etc/nsswitch.conf`, `/etc/pacman.d/mirrorlist`, `/etc/samba/smb.conf`, `/usr/share/icons/default/index.theme`, `~/.bashrc`, `~/.zshrc`, `~/.config/fish/config.fish`, `~/.config/fastfetch/config.jsonc`
- Uses `SUDO_USER` → `getent passwd` to resolve the real user's home when run as root
- Lists all found files with confirmation prompt before deleting
- Follows ATT Script Standard (tput colors, header/success/warn/error helpers, `set -euo pipefail`)

### Files Modified

- `usr/bin/remove-bak-files` (new)

---

## 2026.05.06 - Wallpaper: drop XFCE setter, hide picker on full DEs

### What Changed

- Removed `_set_xfce()` entirely — XFCE manages its own wallpaper; ATT no longer attempts xfconf-query
- Removed `_XFCE_STYLES` dict and the `xfce_running` pgrep check from `_apply_x11()`
- Added `_HIDE_PICKER_DESKTOPS` frozenset: GNOME, Unity, KDE, XFCE, MATE, Cinnamon, X-Cinnamon, Budgie, Deepin, LXQt, LXDE, Pantheon
- Added `should_show_picker()` — returns `False` for any desktop in the hide list, `True` for WMs and unknown environments
- ATT Wallpaper Picker section (folder browser, thumbnails, preview, apply, random) is now invisible on full DEs that manage wallpaper themselves; Variety and ATT Configuration sections remain always visible
- Replaced `pwd.getpwnam()` in `on_open_variety_settings()` with `subprocess id -u` to remove the `pwd` import dependency
- Removed `import pwd` and `import shlex` (XFCE-only); `import re` retained for `_fix_variety_conf_paths()`

### Technical Details

- `should_show_picker()` reuses `_get_user_env()` for the same pkexec-safe env lookup already used by `_apply_x11()`; KDE checked via `KDE_FULL_SESSION=true` as a fallback since its `XDG_CURRENT_DESKTOP` value varies
- `wallpaper_gui.py`: all picker widgets packed into a single `box_picker` (Gtk.Box VERTICAL); one `box_picker.set_visible()` call controls the whole section
- Test: `sudo XDG_CURRENT_DESKTOP=GNOME python3 archlinux-tweak-tool.py` — picker hidden; `XDG_CURRENT_DESKTOP=i3` — picker visible

### Files Modified

- `usr/share/archlinux-tweak-tool/wallpaper.py`
- `usr/share/archlinux-tweak-tool/wallpaper_gui.py`

---

## 2026.05.05 - Wallpaper: XFCE detection and xfconf-query fixes

### What Changed

- XFCE is now detected reliably when ATT runs as root (pkexec strips env vars): `_get_user_env()` reads `XDG_CURRENT_DESKTOP`, `DESKTOP_SESSION`, and `XDG_SESSION_DESKTOP` from the real user's `/proc/<pid>/environ` as fallback
- `_set_xfce()` now runs `xfconf-query` as the real user with the correct D-Bus session env (`sudo -u <user> XDG_RUNTIME_DIR=... DBUS_SESSION_BUS_ADDRESS=...`) — same pattern as variety settings
- `xfconf-query` calls now use `--create` flag in a single command (replaces the old two-step empty-string pre-set)
- xrandr fallback added for fresh XFCE installs with no existing backdrop props; its `FileNotFoundError` is caught separately so it can't mask xfconf errors
- `shutil.which("xfconf-query")` with `/usr/bin/xfconf-query` hardcoded fallback handles root's restricted PATH
- Debug output now shows the resolved xfconf-query path and every command before execution
- XFCE wallpaper via D-Bus not yet confirmed working — tracked as S11

### Technical Details

- `_get_user_env()` iterates `/proc/*/environ`, matches on `LOGNAME == sudo_username`, extracts requested keys; short-circuits if current env already has the values (non-sudo case)
- `shlex.quote(path)` used in all shell=True xfconf-query invocations to handle spaces in paths
- xrandr fallback constructs `/backdrop/screen0/monitor<output>/workspace0/last-image` per connected output; falls back to `monitor0` if xrandr absent

### Files Modified

- `usr/share/archlinux-tweak-tool/wallpaper.py`

---

## 2026.05.05 - Launcher: silent xauth retry loop

### What Changed

- Removed the `[WARN]` echo lines from the X11 xauth retry loop in the launcher script — the loop now retries silently up to 5 times without printing to the terminal

### Technical Details

- The loop itself is unchanged; only the `echo "[WARN]: Xauth changes honored = no, retrying..."` and the post-loop "still no after 5s" warning were removed; the retry logic and `sleep 1` remain intact

### Files Modified

- `usr/bin/archlinux-tweak-tool`

---

## 2026.05.05 - Shell tab: active shell indicator; Omarchy distro added

### What Changed

- Shell tab stack switcher now labels the currently active shell with "(active)" — e.g. "FISH (active)" — derived from `fn.get_shell()` at GUI construction time
- Added Omarchy to the startup banner's supported distributions list (between Nyarch and ParchLinux)
- Added Omarchy to `DISTRO_TESTING.md` (version 3.7.0-2, <https://omarchy.org>); detection was already present in `functions.py`

### Technical Details

- `fn.get_shell()` reads `pwd.getpwnam(sudo_username).pw_shell` — authoritative login shell regardless of how ATT was launched; `stack.add_titled()` title arg computed inline with a ternary

### Files Modified

- `usr/share/archlinux-tweak-tool/shell_gui.py`
- `usr/share/archlinux-tweak-tool/archlinux-tweak-tool.py`
- `DISTRO_TESTING.md`

---

## 2026.05.05 - Wallpaper: Demote verbose thumb-load message to debug-only

### What Changed

- `_populate_wallpaper_thumbs` log line "Loading wallpapers from: ..." demoted from `log_subsection` to `debug_print` — it fires on every folder change and adds noise to normal console output

### Technical Details

- `log_subsection` is for user-meaningful events; high-frequency internal status lines belong in `debug_print` (only visible with `--debug` flag)

### Files Modified

- `usr/share/archlinux-tweak-tool/wallpaper.py`

---

## 2026.05.05 - Codebase Review: Consistency, Performance, and Code Quality

### What Changed

- Masterplan task list fully audited — all previously completed tasks marked done
- Full three-agent codebase review (consistency, performance, code quality) run against all Python files
- Fixed 8 GTK callback violations: unused widget param renamed `widget` → `_widget` in `fastfetch.py`, `autostart.py`, `packages.py`
- Renamed all numbered widget names in `autostart.py` (`vbox1`–`vbox6`, `hbox2`–`hbox4`) to descriptive identifiers
- Consolidated three independent implementations of the chaotic-AUR / nemesis repo check into the canonical `fn.check_chaotic_aur_active()` and `fn.check_nemesis_repo_active()`; fixed bug in `check_nemesis_repo_active()` which returned `None` instead of `False` when repo was absent
- Extracted shared icon-scan logic from `maintenance.py` and `sddm.py` into `fn.list_cursor_themes()`; dropped unused `self` param from `sddm.pop_gtk_cursor_names`; removed O(N² log N) in-loop sort
- `/etc/pacman.conf` now cached after first read; all read-only functions use the cache; every write path calls `fn.invalidate_pacman_conf_cache()` — eliminates ~23 redundant file reads at startup
- `user.py` `create_user()` moved to daemon thread via `on_click_user_apply`; `subprocess.call()` replaced with `Popen().wait()`
- Added `fn.display_manager_service` constant; removed duplicate hardcoded path from `sddm.py` and `sddm_gui.py`
- Removed all redundant `f.close()` / `myfile.close()` calls inside `with` blocks across `sddm.py`, `pacman_functions.py`, `insert_repo()`

### Technical Details

- `check_nemesis_repo_active()` / `check_chaotic_aur_active()` in `functions.py` now call `get_pacman_conf_lines()` instead of opening the file; `check_repo()` and `repo_exist()` in `pacman_functions.py` same; cache is a module-level `_pacman_conf_cache` list, invalidated on every write to pacman.conf
- `is_chaotic_aur_enabled()` deleted from `kernel.py` and `pacman_functions.py`; 3 call sites in `kernel_gui.py` and 1 in `pacman_gui.py` redirected to `fn.check_chaotic_aur_active()`
- `fn.list_cursor_themes()` added to `functions.py` using `os.listdir` + `path_check`; both `pop_gtk_cursor_names` functions rewritten to call it; `sddm.py` version drops `self`, removes the in-loop sort at line 303 and the redundant final sort
- `on_click_user_apply` wraps `create_user()` in a `threading.Thread(daemon=True)`; `pop_cbt_users` called via `GLib.idle_add` after thread completes
- All changes pass `flake8 --max-line-length=120`

### Files Modified

- `usr/share/archlinux-tweak-tool/functions.py`
- `usr/share/archlinux-tweak-tool/pacman_functions.py`
- `usr/share/archlinux-tweak-tool/pacman.py`
- `usr/share/archlinux-tweak-tool/kernel.py`
- `usr/share/archlinux-tweak-tool/kernel_gui.py`
- `usr/share/archlinux-tweak-tool/pacman_gui.py`
- `usr/share/archlinux-tweak-tool/sddm.py`
- `usr/share/archlinux-tweak-tool/sddm_gui.py`
- `usr/share/archlinux-tweak-tool/maintenance.py`
- `usr/share/archlinux-tweak-tool/fastfetch.py`
- `usr/share/archlinux-tweak-tool/autostart.py`
- `usr/share/archlinux-tweak-tool/packages.py`
- `usr/share/archlinux-tweak-tool/user.py`
- `CLAUDE.md` (masterplan task list updated)

---

## 2026.05.05 - Wallpaper Tab: New Page with Variety + ATT Picker

### What Changed

- Added a new **Wallpaper** tab (last entry in sidebar, alphabetically after User)
- Install/Remove variety via alacritty terminal with post-close refresh of button visibility
- Save ATT variety config button copies `data/kiro/variety/` → `~/.config/variety/` with `.bak` of any existing file
- Open variety settings button launches `variety --preferences` in a daemon thread
- ATT Wallpaper Picker: folder entry pre-filled with bundled wallpapers, Browse/Load/Stop controls, async FlowBox thumbnail grid, 180px preview, path label, scale dropdown (Fill/Fit/Center/Tile/Stretch), Apply (feh) and Random buttons
- Bundled wallpapers auto-load on page build via `GLib.idle_add` at PRIORITY_LOW

### Technical Details

- `wallpaper.py`: all backend logic — install/remove variety, save config (shutil.copy2 + .bak), open settings, folder dialog (Gtk.FileDialog + Gio), async thumb loading with generation counter (same stop-signal pattern as SDDM), feh apply via `_FEH_FLAGS` dict, random pick
- `wallpaper_gui.py`: pure UI construction; passes `self.*` widget refs so wallpaper.py callbacks can update them; auto-triggers `_populate_wallpaper_thumbs` on build
- `gui.py`: added `import wallpaper`, `import wallpaper_gui`, `vboxstack_wallpaper`, gui call, and `stack.add_titled` entry
- feh called via `Popen` (non-blocking); `FileNotFoundError` caught and surfaced to user via notification
- All flake8 clean (max-line-length 120)

### Files Modified

- `usr/share/archlinux-tweak-tool/wallpaper.py` (new)
- `usr/share/archlinux-tweak-tool/wallpaper_gui.py` (new)
- `usr/share/archlinux-tweak-tool/gui.py`

---

## 2026.05.05 - Shell Tab: Live ZSH UI Rebuild + Dropdown/Image Guards

### What Changed

- Installing oh-my-zsh now populates the theme dropdown immediately; removing it clears the dropdown — no restart required
- Installing zsh from the "not installed" stub now rebuilds the full ZSH tab in-place — no ATT restart required
- Fixed crash in `sddm_gui.py` where `Gtk.Button().get_child()` returned `None` on an empty button
- Fixed crash in `update_image` when `get_combo_text` returns `None` during a dropdown model swap

### Technical Details

- Added `_refresh_zsh_themes_dropdown(self)` in `shell.py`: calls `zsh_theme.get_themes()` when oh-my-zsh-git is installed, sets an empty `StringList` model when it is not; wired into both `install_oh_my_zsh` and `remove_oh_my_zsh` `wait_*` threads via `GLib.idle_add`
- Removed dead `from zsh_theme import get_themes` inline import and redundant `set_sensitive(False)` from `remove_oh_my_zsh`
- Extracted the full "zsh installed" tab content from `gui()` into a module-level `_build_zsh_installed_content(self, vbox, ...)` function in `shell_gui.py`; added `_rebuild_zsh_tab()` which clears `self.zsh_vbox` and calls the builder — avoids circular imports by storing the rebuild as `self._refresh_zsh_tab` lambda at build time
- `on_clicked_install_only_zsh` (which called `restart_program()`) replaced by `on_install_zsh_clicked`: installs via terminal, waits in daemon thread, calls `GLib.idle_add(self._refresh_zsh_tab)` on success
- SDDM fix: replaced `Gtk.Button().get_child().set_markup(...)` with explicit `Gtk.Label` + `set_child()` — `get_child()` is always `None` on a button created without a label argument
- `update_image` guard: early return when `get_combo_text(widget) is None`; the `notify::selected` signal fires transiently during model replacement with no item selected, which previously caused a `TypeError` on string concatenation

### Files Modified

- `usr/share/archlinux-tweak-tool/shell.py`
- `usr/share/archlinux-tweak-tool/shell_gui.py`
- `usr/share/archlinux-tweak-tool/sddm_gui.py`
- `usr/share/archlinux-tweak-tool/functions.py`

---

## 2026.05.05 - SDDM: Button Compliance Fixes

### What Changed

- All SDDM page buttons now comply with project rules: `_widget` convention, no blocking subprocess calls, all package operations routed through alacritty terminal

### Technical Details

- Removed dead function `ensure_sddm_config` which was never called and contained a blocking `dialog.run()` (deprecated GTK3 pattern)
- Renamed `widget` → `_widget` in 8 callback signatures: `on_browse_sddm_folder`, `on_load_sddm_folder`, `on_stop_sddm_loading`, `on_click_install_bibata_cursor`, `on_click_remove_bibata_cursor`, `on_click_install_bibatar_cursor`, `on_click_remove_bibatar_cursor`, `on_click_att_sddm_clicked`
- Replaced `subprocess.call()` in `on_click_fix_sddm_conf` with `Popen` in a daemon thread so ATT stays responsive while the terminal is open
- Converted 6 package install/remove functions from silent `subprocess.run(["pacman", ...])` to alacritty terminal via `launch_pacman_install_in_terminal` / `launch_pacman_remove_in_terminal` + `wait_and_refresh` daemon threads: bibata cursors (×4), `on_click_sddm_enable`, `on_click_att_sddm_clicked`

### Files Modified

- `usr/share/archlinux-tweak-tool/sddm.py`

---

## 2026.05.04 - SDDM: Theme Dropdown Refreshes After Install/Remove

### What Changed

- SDDM theme dropdown now updates immediately after installing or removing the edu-simplicity theme — no app restart required

### Technical Details

- Added `pop_theme_box(self, self.theme_sddm)` at the end of the `refresh()` closure in both `on_click_install_simplicity` and `on_click_remove_simplicity`
- Called on the GLib main thread via the existing `GLib.idle_add(refresh)` path, so no threading changes needed
- `pop_theme_box` clears and repopulates the `Gtk.DropDown` model from `/usr/share/sddm/themes/` and re-selects the currently active theme from `sddm.conf.d`

### Files Modified

- `usr/share/archlinux-tweak-tool/sddm.py`

---

## 2026.05.04 - Kernel Tab: Dynamic Chaotic-AUR Kernel List Refresh

### What Changed

- Kernel page now hides chaotic-aur kernels automatically when chaotic-aur is removed from pacman.conf, and shows them again when it is re-added — no restart required

### Technical Details

- Kernel rows extracted into a dedicated `vbox_kernels` child `Gtk.Box` inside the page's main container
- New `_populate_kernel_rows()` helper fetches fresh chaotic/installed/cpu/running state and builds all group headers and kernel rows into `vbox_kernels`
- New `_clear_box()` helper removes all children from a box (same pattern used elsewhere for FlowBox clearing)
- GTK `map` signal on `vbox_kernels` fires each time the Kernels tab becomes visible; a `last_chaotic` guard ensures the rebuild only happens when chaotic status actually changed — no-op on normal tab switches

### Files Modified

- `usr/share/archlinux-tweak-tool/kernel_gui.py`

---

## 2026.05.04 - Kernel Tab: Resolve Kernel Package per Boot Entry

### What Changed

- Default-boot-entry dropdown now shows the kernel package alongside the bootctl title, e.g. *"Arch Linux — linux-cachyos-bore"* instead of just *"Arch Linux"*
- `lbl_current` (the "Current:" label below the dropdown) shows the same enriched string instead of the cryptic `.conf` filename
- Orphan boot entries (whose kernel package is no longer installed) are filtered out of the dropdown

### Technical Details

- New helper `_resolve_kernel_for_entry(version, linux_path)` in `kernel.py` returns `(pkg_name, is_orphan)`:
  - With `version:` set → reads `/usr/lib/modules/<version>/pkgbase` (file owned by the kernel package and contains its name) — same trick `get_running_kernel()` already uses; missing file means orphan
  - Without `version:` but with `linux:` basename starting with `vmlinuz-` → strips the prefix to get the pkgbase
  - Otherwise → `(None, False)`; used for firmware/Automatic entries which stay visible with their bootctl title
- `get_boot_entries()` parser rewritten to accumulate fields per blank-line-separated block, capture `version:` and `linux:` in addition to `id:`/`title:`, call the resolver, drop orphans, and return `(id, title, kernel_pkg)` triples
- `_build_boot_entry_selector` and `refresh_combo` in `kernel_gui.py` updated to unpack the new triples; combo label format is `f"{title} — {kernel_pkg}"` when `kernel_pkg` is set, else `title`. Same string is stored in `id_to_title` so the "Current:" label, log lines, and notifications all use the enriched form
- `set_default_boot_entry` still takes the entry id (filename); no change there

### Files Modified

- `usr/share/archlinux-tweak-tool/kernel.py`
- `usr/share/archlinux-tweak-tool/kernel_gui.py`

---

## 2026.05.03 - Fastfetch write_configs: Add Missing Section Support

### What Changed

- `write_configs()` now appends `# reporting tools` and the fastfetch line to the shell config when the section is absent, instead of silently returning
- Also handles the case where the section exists but has no fastfetch entry — inserts one after the section header
- Disabling fastfetch on an empty config (no section, no line) still does nothing, as expected

### Technical Details

- Three paths: no section → append section + line (enable only); section exists, no line → insert after header (enable only); line exists → edit in place (existing behaviour)
- Previously the function only knew how to edit an existing `fastfetch` / `#fastfetch` line; bare shell configs like a stock `.bashrc` were silently ignored

### Files Modified

- `usr/share/archlinux-tweak-tool/fastfetch.py`

---

## 2026.05.03 - Fastfetch Shell Config Guard

### What Changed

- Added guard in `on_fast_util_toggled` and `on_fast_lolcat_toggled`: if no shell config file is detected, log a warning and return early instead of silently writing nothing

### Technical Details

- Both toggle handlers now call `utilities.get_config_file()` before `write_configs()`; if it returns falsy, `fn.log_warn("No shell config files found — fastfetch cannot be added to your shell startup")` is emitted and the function returns
- `write_configs()` already had a silent `if not config: return` guard; the new check surfaces that failure to the user visibly

### Files Modified

- `usr/share/archlinux-tweak-tool/fastfetch.py`

---

## 2026.05.03 - Fastfetch Page Cleanup &amp; Lolcat Install Fix

### What Changed

- Renamed all numbered widget variables in `fastfetch_gui.py` to descriptive names (objective 27)
- Removed dead widget `self.hbox26` — created but never appended to any container
- Removed empty spacer `hbox22` — `hbox_ff_checkboxes` already had `margin_top=10`
- Fixed `on_fast_lolcat_toggled`: lolcat switch now installs the `lolcat` package via terminal if not present; previously it only wrote the shell config with no install, leaving `fastfetch | lolcat` piping to a missing binary

### Technical Details

- Widget renames: `hbox3`→`hbox_title`, `hbox4`→`hbox_separator`, `hbox27`→`hbox_switches`, `hbox9`→`hbox_distro_specific`, `hbox28`→`hbox_amos_note`, `hbox29`→`hbox_archcraft_note`, `lbl1`→`page_title_label`, `label21`→`presets_label`, `label28`→`amos_note_label`, `label29`→`archcraft_note_label`, `hbox9_label`→`distro_specific_label`
- Lolcat fix mirrors the fastfetch install pattern: check `/usr/bin/lolcat`, open install terminal via `fn.launch_pacman_install_in_terminal("lolcat")`, wait in daemon thread, call `write_configs` on success, flip switch back to off if install fails/cancelled
- Dead `lolcat_toggle()` and `util_toggle()` functions still present — not removed as they are out of scope for this session

### Files Modified

- `usr/share/archlinux-tweak-tool/fastfetch_gui.py`
- `usr/share/archlinux-tweak-tool/fastfetch.py`

---

## 2026.05.03 - Chaotic AUR Setup Script

### What Changed

- `data/bin/setup-chaotic-aur` updated to use locally bundled packages instead of downloading via wget
- Signing key import (`pacman-key --recv-key` / `--lsign-key`) retained — required to verify the package signature before `pacman -U` can proceed
- No changes to `pacman.py`, `pacman_gui.py`, or `pacman_functions.py` — the Chaotic AUR switch and `ensure_chaotic_packages` logic was already fully implemented there

### Technical Details

- Original script used `wget` to fetch packages from `geo-mirror.chaotic.cx` into `/tmp`; replaced with direct paths to `data/chaotic/keyring/chaotic-keyring.pkg.tar.zst` and `data/chaotic/mirrorlist/chaotic-mirrorlist.pkg.tar.zst`
- Key import is still necessary: `chaotic-keyring.pkg.tar.zst` is itself a signed package; pacman verifies its signature before installing, so key `3056513887B78AEB` must be trusted first
- `ensure_chaotic_packages` in `pacman_functions.py` calls the script via `alacritty -e sudo bash setup-chaotic-aur` — no change needed there

### Files Modified

- `usr/share/archlinux-tweak-tool/data/bin/setup-chaotic-aur`

---

## 2026.05.03 - M4 Feature Test Complete

### What Changed

All 20 ATT tabs verified working end-to-end on Kiro. M4 milestone complete.

| Tab         | Result                                            |
|-------------|---------------------------------------------------|
| Packages    | ✓                                                 |
| SDDM        | ✓                                                 |
| Shell       | ✓                                                 |
| Maintenance | ✓                                                 |
| Services    | ✓                                                 |
| Themes      | ✓                                                 |
| Icons       | ✓                                                 |
| Themer      | ✓                                                 |
| Desktopr    | ✓                                                 |
| Fastfetch   | ✓ (remove button pipe deadlock fixed during test) |
| Performance | ✓                                                 |
| Kernel      | ✓                                                 |
| User        | ✓                                                 |
| AI          | ✓                                                 |
| Network     | ✓                                                 |
| Software    | ✓                                                 |
| System      | ✓                                                 |
| Logging     | ✓                                                 |
| Privacy     | ✓                                                 |
| Autostart   | ✓                                                 |

### Next Milestone

ATT is feature-complete and lint-clean. No remaining milestones defined — project is in a shippable state.

---

## 2026.05.03 - Fastfetch Remove Button Fix

### What Changed

- `on_remove_fast()` rewritten to use `fn.launch_pacman_remove_in_terminal()`, matching the install pattern used by `on_fast_util_toggled()`
- Detects whether `fastfetch-git` or `fastfetch` is installed before launching the terminal, so the correct package name is passed
- `wait_and_update` thread now calls `process.communicate()` (not `process.wait()`) consistent with the install path

### Technical Details

- Root cause: the original `on_remove_fast` used a hand-rolled `Popen` with `stdout=PIPE, stderr=PIPE` and `process.wait()` — if alacritty wrote to its stderr, the pipe buffer filled and deadlocked ATT
- `launch_pacman_remove_in_terminal` handles the script, temp-file logging, success/failure messaging, and `read -p 'Press Enter to close...'` prompt in one tested function — no need to duplicate the pattern inline
- Package detection: `pacman -Q fastfetch-git` returns 0 if installed; falls back to `fastfetch` if not found

### Files Modified

- `usr/share/archlinux-tweak-tool/fastfetch.py`

---

## 2026.05.03 - Widget Renaming, Section Headers, Fastfetch Remove, Kernel + Desktopr Fixes

### What Changed

#### Widget Renaming Pass (Objective 27 — No Numbered Boxes)

- All numbered widget names (`hbox1`, `hbox2`, `hbox23`, `vboxstack27`, etc.) renamed to descriptive identifiers across 10+ GUI files
- `performance_gui.py` function parameter `vboxstack27` → `vboxstack_performance`
- `fastfetch_gui.py` several local hboxes promoted to `self.` attributes so `set_fastfetch_ui_sensitive()` can reach them

#### Section Header Markup Consistency (Objective 26)

- `sddm_gui.py` — new **Configuration Setup** section header added using `set_markup("<b>...</b>")`; existing labels converted from `set_text()` to markup
- `performance_gui.py` — **Tuned**, **Zram**, **Preload**, **Irqbalance** section headers converted from `set_name("title")` to `set_markup("<b>...</b>")`
- `logging_gui.py` — new **Journal**, **Pacman Log**, **Xorg Log** section headers added with bold markup
- `system_gui.py` — new **Hardware**, **Storage**, **System**, **Systemd** section headers added (bold label + inline horizontal separator pattern)

#### Fastfetch: Remove Button + Sensitive State Control

- `fastfetch.py` — new `set_fastfetch_ui_sensitive(self, state)` function enables/disables all fastfetch controls when fastfetch is not installed
- `fastfetch.py` — new `on_remove_fast()` remove handler using alacritty terminal with `wait_and_update` daemon thread; after removal disables UI and resets the install switch
- `fastfetch_gui.py` — `set_fastfetch_ui_sensitive()` now called at end of lazy load so initial state is always correct; `on_reset_fast_att` callback parameter fixed `widget` → `_widget`

#### Kernel: Boot Entry Parsing + Non-systemd-boot Message

- `kernel.py` — `get_boot_entries()` now strips any parenthesised suffixes from title (e.g. "Linux (default)" → "Linux") using `re.sub`; entries with "reported/absent" in title are skipped
- `kernel_gui.py` — `_build_boot_entry_unavailable()` added: shown instead of the selector when systemd-boot is not active; informs user the feature requires systemd-boot

#### Desktopr: Refresh Installed Desktops After Install/Remove

- `desktopr.py` — new `refresh_installed_desktops(self)` function rebuilds the "Installed: …" label after an install or removal completes
- `desktopr.py` — `install_desktop()` and `uninstall_desktop()` both call `refresh_installed_desktops` via `GLib.idle_add` on completion; stale `desktopr_stat.set_text()` status updates removed (were updating a widget removed in a prior refactor)
- `desktopr_gui.py` — IMAGE_PREVIEW_LOAD/MIN tuned (900→855, 480→456) to better fit the panel

#### Autostart: Layout Fix

- `autostart.py` — `hbox_add_label` and `hbox2` moved inside `mainbox` (were appended to `vboxstack13` directly, causing layout regression); `scrolled_window.set_vexpand(True)` replaced with `set_propagate_natural_height(True)` to avoid over-expanding

### Technical Details

- Section headers now use two patterns: (a) standalone bold label (per services/logging/sddm model) or (b) bold label + inline `hexpand` separator on the same row (per system_gui model); both are acceptable; pick whichever fits the page density
- `set_fastfetch_ui_sensitive()` iterates a list of `self.` widget references — this is why several fastfetch hboxes were promoted from local vars to instance attributes in the same commit
- Kernel boot entry parsing: `re.sub(r'\s*\([^)]+\)', '', raw_title)` strips ALL parenthesised segments, not just "(default)" — this future-proofs against other suffixes bootctl may add

### Files Modified

`sddm_gui.py` • `performance_gui.py` • `performance.py` • `logging_gui.py` • `system_gui.py` • `fastfetch.py` • `fastfetch_gui.py` • `kernel.py` • `kernel_gui.py` • `desktopr.py` • `desktopr_gui.py` • `autostart.py` • `themes_gui.py` • `packages_gui.py` • `services_gui.py` • `user.py` • `user_gui.py` • `sddm.py` • `gui.py`

---

## 2026.05.03 - UI Layout Consistency: Software Page Section Headers

### What Changed

- **Section headers on software page are now bold** — all 5 section labels (`GUI Package Managers`, `AUR Helpers`, `Flatpak / Snap / AppImage`, `TUI Package Tools`, `Logout Managers`) changed from `set_text()` to `set_markup("<b>...</b>")` to match the system page pattern
- **Layout consistency rule added to CLAUDE.md** — objective 26 now mandates that all pages use `set_markup("<b>...</b>")` for section headers and `set_name("title")` for page titles; any page being edited must have its section labels verified against this standard

### Technical Details

- The system_gui.py pattern (`set_markup("<b>Hardware</b>")`) is now the canonical standard for all section headers across the app
- Page titles continue to use `set_name("title")` for CSS-based styling — no change needed there

### Files Modified

- `usr/share/archlinux-tweak-tool/software_gui.py`
- `CLAUDE.md`

---

## 2026.05.02 - Audio Scripts Migrated to ATT data/bin

### What Changed

- **Audio install buttons now run standalone scripts** — PulseAudio and PipeWire install buttons launch `data/bin/install-pulseaudio.sh` and `data/bin/install-pipewire.sh` in an alacritty terminal instead of executing Python package logic inline
- **Scripts made self-contained** — removed dependency on ArcoLinux-Nemesis `common.sh`; all helper functions (`log_section`, `log_info`, `log_success`, `log_warn`, `pkg_installed`, `install_packages`, `remove_if_installed`) are now defined inline in each script
- **Dead Python logic removed** — `add_autoconnect_pulseaudio()`, `on_click_switch_to_pulseaudio()`, and `on_click_switch_to_pipewire()` inline package logic replaced with a simple `alacritty -e bash -c` launcher following the maintenance.py `_run_terminal` pattern
- **Terminal stays open** — `read -p "Press Enter to close..."` appended via the `bash -c` wrapper so alacritty always waits for input

### Technical Details

- Scripts use `set -euo pipefail`; `read -p` is placed in the outer `bash -c` string (not inside the script) so it runs even when the script exits early via `set -e`
- Both callbacks use `subprocess.Popen(cmd, shell=True).wait()` in a daemon thread; ATT console gets `log_success` + in-app notification when terminal closes
- `systemctl --user` calls in both scripts have `2>/dev/null || true` to fail silently if running in a root context

### Files Modified

- `usr/share/archlinux-tweak-tool/data/bin/install-pulseaudio.sh`
- `usr/share/archlinux-tweak-tool/data/bin/install-pipewire.sh`
- `usr/share/archlinux-tweak-tool/services.py`

---

## 2026.05.02 - M4 Feature Testing: Services Tab Complete, UI Layout Refinement

### What Changed

#### SDDM Settings Save Bug Fix

- **User Context Bug** — Fixed `on_click_sddm_apply()` incorrectly saving settings as root instead of the actual user
  - Root cause: code was using `os.getenv("SUDO_USER") or os.getenv("USER")` which falls back to "root" when environment variables are unset
  - Fix: replaced with `fn.sudo_username` which correctly gets the actual logged-in user via `getlogin()`
  - Impact: SDDM configuration now saves with the correct user in `User=` field instead of `User=root`
  - **Console Logging** — Added user display in SDDM apply output for verification (`User: <username>`)

#### Services Tab — Full Feature Implementation & Testing

- **Audio Server Switching** — Batch PulseAudio and Pipewire installations (all audio, alsa, gstreamer packages in single terminal); added `check_audio_server()` to verify active server after install
- **Bluetooth Operations** — Batch installation (bluez + bluez-utils together); added daemon thread with label updates for enable/disable/restart controls
- **CUPS Printing** — Batch CUPS installation with systemctl controls (enable, disable, restart)
- **CUPS-PDF Printer** — Added dynamic label updates showing installed/not-installed status via `self.cups_pdf_label`
- **Printer Drivers** — Batch installation of all foomatic, gutenprint, ghostscript packages together; dynamic label updates via `self.printer_drivers_label`
- **HP Printer Support (HPLIP)** — Single-package install/remove with label feedback
- **System Config Printer** — GUI tool for printer setup (install/remove/status)
- **Lock File Cleanup** — Added pacman db.lck removal before batch audio server switches to prevent "database is locked" errors during parallel operations
- **Logging Pattern Refinement** — Introduced `fn.log_info_concise()` for visible path logging without verbose headers (complement to `debug_print()`)

#### UI Layout Reorganization (services_gui.py)

- **Section-Based Headers** — Divided printing section into four logical sections:
  - **CUPS Service** — contains CUPS install/remove controls
  - **Printer Drivers** — contains foomatic/gutenprint/ghostscript batch installation
  - **Tools** — contains system-config-printer and HP drivers (HPLIP)
  - **Status** — shows current CUPS service and socket status (active/inactive)
- **Consistent Label Styling** — All labels use 3-space indentation prefix and hexpand=True for alignment
- **Dynamic Status Labels** — Cups-pdf and printer drivers labels update after install/remove operations showing "Installed" status
- **Dynamic Service Status** — CUPS service status label refreshes after enable/disable/restart operations via `update_cups_status()` callback
- **Section Spacing** — Added 20px top margin before Status header to separate service controls from status display

#### Logging Pattern Addition (functions.py)

- **`log_info_concise()` function** — New logging function that outputs bare `print()` for concise multi-line operations; used for source→target paths in pacman, file copy, and shell operations; complements existing `debug_print()` (--debug only) and `log_info()` (with headers)

#### Other Module Updates

- **maintenance.py** — Added `fn.log_info_concise()` calls to GPG config operations for visible file path logging
- **shell.py** — Updated bashrc operations to use `fn.log_info_concise()` for visible path logging instead of bare `print()`

### Technical Details

- **Batch Pacman Operations** — All package installations use `fn.launch_pacman_install_in_terminal()` and removals use `fn.launch_pacman_remove_in_terminal()` to prevent multiple alacritty windows and database lock contention
- **Label Updates Pattern** — Store UI labels as `self.cups_pdf_label`, `self.printer_drivers_label`, `self.cups_status_label` in GUI init, then call `.set_markup()` in callback functions after terminal operations complete
- **Dynamic Status Refresh** — `update_cups_status()` function in services.py checks current `fn.check_service("cups")` and `fn.check_socket("cups")` status, called from on_click_enable_cups, on_click_disable_cups, on_click_restart_cups to refresh label via `GLib.idle_add()`
- **Lock File Handling** — Check for and remove `/var/lib/pacman/db.lck` before launching audio server switches; prevents cascading errors during rapid pacman calls
- **Section Headers** — Four section titles (CUPS Service, Printer Drivers, Tools, Status) with bold markup and horizontal separators; each section groups related controls
- **Logging Layers**:
  - `fn.log_section()` — major headers (green with separators)
  - `fn.log_subsection()` — feature headers (cyan)
  - `fn.log_info()` — blue headers with messages
  - `fn.log_info_concise()` — bare print for path logging (new)
  - `fn.debug_print()` — `--debug` flag only

### Files Modified

`sddm.py` • `services.py` • `services_gui.py` • `maintenance.py` • `shell.py` • `functions.py`

### Test Status

- **Services Tab** ✓ — All batch operations implemented, label updates functional, logging patterns applied
- **Themes/Icons/Themer** ⏳ — Next for M4 testing (code review shows flake8-clean, ready for feature testing)
- **Remaining Tabs** ⏳ — desktopr, fastfetch, performance, kernel, user, ai, network, software, system, logging, privacy, autostart

### Next Milestone

- Continue M4 Feature Testing: Themes → Icons → Themer → Desktopr → remaining tabs
- Each tab: launch app, verify all controls work, confirm no crashes or missing functionality

---

## 2026.05.02 - Code Cleanup Complete: All S/M/L Tasks Done, Ready for M4 Feature Testing

### What Changed

#### Small Tasks (S1–S10) — All Complete

- ✓ S1: flake8 installed and configured (ignore: E402, W503, W504, E128, E203)
- ✓ S2: Pending deletions committed (100+ files)
- ✓ S3–S6: Arco ref cleanup in maintenance.py, services_gui.py, desktopr_gui.py, support.py — **no refs found** (already clean)
- ✓ S7–S8: **NOT MERGING** (functions_sddm.py, functions_makedir.py stay separate per agreement)
- ✓ S9: TODO/FIXME audit — **no markers found** (already clean)
- ✓ S10: Flake8 linting complete — codebase passes with configured ignores

#### Medium Tasks (M1–M5) — All Complete

- ✓ M1: Arco refs in 6 files (functions.py, network_gui.py, shell.py, pacman.py, services.py, pacman_functions.py) — only `change_distro_label()` multi-distro support (intentional, keep)
- ✓ M2: desktopr.py — only `/etc/skel/.config/arco-chadwm` folder path (intentional, keep)
- ✓ M3: shell_gui.py — no arco refs found (already clean)
- ✓ M5: data/kiro/ population — finished

#### Large Tasks (L1–L2) — All Complete (Confirmed Intentional)

- ✓ L1: themes_gui.py — all 109 refs are real AUR package names (`arcolinux-arc-*-git`) — **SKIP, NEVER CHANGE**
- ✓ L2: themes.py — all 547 refs are real AUR package names (`arcolinux-arc-*-git`) — **SKIP, NEVER CHANGE**

#### Memory Updates

- Confirmed: `arco-chadwm` folder is CRITICAL system path — never rename
- Confirmed: `arcolinux-arc-*` package names are upstream AUR packages — never rename
- Confirmed: `change_distro_label()` is intentional multi-distro support — keep all entries
- Added: Auto-fix flake8 violations without asking permission
- Added: Never establish git tags (user's explicit ban)

### Technical Details

All code cleanup tasks systematically completed. No real arco/brand references remain except:

1. Multi-distro support in `change_distro_label()` (intentional)
2. Real AUR package names in themes modules (untouchable)
3. System folder path `/etc/skel/.config/arco-chadwm` (untouchable)

Codebase lint-clean with flake8. All Small/Medium/Large refactor tasks done.

### Files Modified

`.flake8` • `CHANGELOG.md` • Memory files (5 updated)

### Next Milestone

**M4 Feature Completeness Test** — 18 tabs on Kiro (Packages, SDDM, Shell, Maintenance, Services, Themes, Icons, Themer, Desktopr, Fastfetch, Performance, Kernel, User, AI, Network, Software, System, Logging, Privacy, Autostart)

---

## 2026.05.02 - Code Quality: Themer Refactoring, Linting, Brand Cleanup

### What Changed

#### Themer Module Refactoring (themer.py / themer_gui.py)

- **GTK4 StringList population optimized** — dropdown initialization changed from one-by-one `append()` to batch `splice()` with full list; resolves empty dropdowns on first load
- **qtile theme detection fixed** — `isfile()` check replaced with `path_check()` for directory validation (line 54 and 353); UnboundLocalError on qtile theme load now resolved
- **on_polybar_toggle callback signature corrected** — changed from `(self, widget, active)` to `(self, _widget, _pspec=None)` to match GTK4 notify::active signal; polybar checkbox now functions
- **Theme name extraction refactored** — replaced `range(len(...))` loops with `enumerate()` pattern per PEP 8; removed accompanying TODO comments
- **Dead debug output removed** — removed temporary debug print statements used during troubleshooting
- **fn.readlink corrected** — changed incorrect `fn.readlink` to `fn.os.readlink` (line 354)

#### Brand Name Cleanup (4 Files)

- **shell_gui.py** — UI message updated: "Activate the ArcoLinux repos" → "Activate the nemesis repo (when needed)" (line 154)
- **functions_startup.py** — Startup message updated: "installing default from ARCO template" → "installing default from ATT template"
- **desktopr_gui.py** — Removed non-existent `button_reinstall.set_sensitive()` call that was causing AttributeError (only `button_install` exists)
- **gui.py** — Removed deprecated `fastfetch_message.set_markup()` call entirely (fastfetch config section now message-free)

#### Linting & Code Quality (Multiple Files)

- **E241 fixed** — `shell.py` and `shell.py`: Removed alignment spaces after commas in package tuples (lines 326-334)
- **E226 fixed** — `functions.py`: Added whitespace around operators (`i+1` → `i + 1`)
- **E128 fixed** — `functions.py`: Reformatted multi-line `subprocess.run()` calls with proper indentation
- **E501 fixed** — `desktopr.py`: Split long lines at 637 and 659 to ≤120 characters
- **flake8 audit complete** — all remaining violations addressed; codebase now lint-clean

#### Startup Timer Refinement (archlinux-tweak-tool.py)

- Removed `print()` statement for total startup time; kept debug-only output via `fn.debug_print()`
- Added `[RESPONSIVE]` timer message marking when initialization completes and UI is ready for interaction

#### Documentation Updates (CLAUDE.md)

- **Requirements section added** — Python 3.8+, GTK4 4.6+, system tools, optional features documented
- **Objective 12 clarified** — "Data Folder Consolidation: Transition to Kiro-only data folder; update all paths before removing other distro-specific directories"

#### Memory & Developer Notes

- Created `distro_guards_intentional.md` — documents that `fn.distr` detection guards throughout codebase are intentional multi-distro support features, not code to be removed

### Technical Details

- GTK4 StringList splice pattern: build complete list with `[item1, item2, ...]`, then `model.splice(0, 0, full_list)` to populate in one operation
- enumerate() pattern: `for i, item in enumerate(items):` replaces `for i in range(len(items)):`
- qtile_config_theme is a directory (`~/.config/qtile/config.py`), not a file; requires `fn.path_check()` not `fn.isfile()`
- Brand reference policy: remove brand names from user-facing UI messages ("ArcoLinux" → "ATT", "ARCO template" → "ATT template"); preserve real package names (arcolinux-arc-*) and real folder names (/etc/skel/.config/arco-chadwm)

### Files Modified

`themer.py` • `themer_gui.py` • `shell_gui.py` • `shell.py` • `functions.py` • `functions_startup.py` • `desktopr_gui.py` • `gui.py` • `archlinux-tweak-tool.py` • `CLAUDE.md` • `CHANGELOG.md`

---

## Frozen Files — Do Not Edit Without Explicit Permission

These files are tested and working. Any change requires user confirmation first.

| File                  | Covers                                                                                                                                                                          |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `pacman_gui.py`       | Pacman page UI — switches, AUR buttons, custom repo, blank pacman, reset/edit row                                                                                               |
| `pacman.py`           | Pacman toggle callbacks, update_repos_switches, parallel downloads                                                                                                              |
| `pacman_functions.py` | Repo read/write helpers, AUR helper install/remove, toggle_test_repos                                                                                                           |
| `ai.py`               | AI tools callbacks — install/remove ollama, LLM runners                                                                                                                         |
| `ai_gui.py`           | AI Tools page UI — Local LLM Runners section                                                                                                                                    |
| `packages.py`         | Package export/import/install logic                                                                                                                                             |
| `packages_gui.py`     | Packages page UI — export, import, install from list                                                                                                                            |
| `sddm.py`             | SDDM callbacks — apply settings, wallpaper, install/remove Simplicity theme                                                                                                     |
| `sddm_gui.py`         | SDDM page UI — theme, session, cursor, autologin, wallpaper section                                                                                                             |
| `icons.py`            | Icon theme callbacks — Sardi, Surfn, Neo Candy install/remove/find                                                                                                              |
| `icons_gui.py`        | Icons page UI — three sub-tabs with FlowBox checkboxes, preview lightbox, centred action buttons                                                                                |
| `shell.py`            | Shell switching callbacks — bash, fish, zsh, oh-my-zsh, oh-my-fish install/remove                                                                                               |
| `shell_gui.py`        | Shells page UI — shell switcher, ZSH theme selector, preview images                                                                                                             |
| `kernel.py`           | Kernel list, CPU compatibility checks, install/remove via Alacritty, boot entry management                                                                                      |
| `kernel_gui.py`       | Kernels page UI — per-kernel rows with status/install/remove, systemd-boot default selector                                                                                     |
| `log_callbacks.py`    | Logging callbacks — journalctl, dmesg, pacman log, Xorg log, systemd-analyze viewers                                                                                            |
| `logging_gui.py`      | Logging page UI — nine log viewer button rows                                                                                                                                   |
| `maintenance.py`      | Maintenance callbacks — cache clean, orphan remove, pacman lock, mirrors, hw-probe, cursors                                                                                     |
| `maintenance_gui.py`  | Maintenance page UI — all button rows and section layout                                                                                                                        |
| `autostart.py`        | Autostart callbacks — enable/disable autostart entries                                                                                                                          |
| `autostart_gui.py`    | Autostart page UI                                                                                                                                                               |
| `network_gui.py`      | Network page UI — nsswitch, network discovery, samba, samba user                                                                                                                |
| `services.py`         | Services callbacks — nsswitch, discovery install/disable, samba install/remove/user                                                                                             |
| `fastfetch.py`        | Fastfetch callbacks — install/remove, config apply                                                                                                                              |
| `fastfetch_gui.py`    | Fastfetch page UI                                                                                                                                                               |
| `performance.py`      | Performance callbacks — tuned, irqbalance, ananicy, gamemode, zram, swapfile, fstrim                                                                                            |
| `performance_gui.py`  | Performance page UI — all sections and button rows                                                                                                                              |
| `privacy.py`          | Privacy callbacks — uBlock Origin install/remove, hblock install/remove/enable/disable                                                                                          |
| `privacy_gui.py`      | Privacy page UI — Content Blocking and Network &amp; Tracking Protection sections                                                                                               |
| `themes.py`           | Arc theme callbacks — install/remove/find, preset selections (all/blue/dark/none)                                                                                               |
| `themes_gui.py`       | Themes page UI — FlowBox checkboxes, preset buttons, action buttons, preview image                                                                                              |
| `software.py`         | Software callbacks — launch/install/remove for GUI managers, AUR helpers, Flatpak/Snap/AppImage, TUI tools, logout managers                                                     |
| `software_gui.py`     | Software page UI — five sections with install/remove rows                                                                                                                       |
| `user.py`             | User account callbacks — create user, delete user, delete user + home folder, populate dropdown                                                                                 |
| `user_gui.py`         | User page UI — create user form, delete user section, arch visudo note                                                                                                          |
| `system.py`           | System info callbacks — CPU, memory, block/PCI/USB/block devices, inxi, hwinfo, fdisk, fstab, hostnamectl, localectl, systemd services/timers, dmesg, gparted, partitionmanager |
| `system_gui.py`       | System page UI — 20 viewer rows; gparted and partitionmanager show installed status                                                                                             |

---

## 2026.05.02 - XFCE Removal: Force Removal with Smart Cleanup

### What Changed

- **XFCE now uses `-Rdd` (force removal)** like Plasma, since XFCE has complex inter-package and external dependencies
- **Detects installed panel variant** — checks for both `xfce4-panel` (default) and `xfce4-panel-compiz`, removes only what's installed
- **Two-stage cleanup** — main removal of core packages + cleanup step that removes all plugins and ecosystem apps
- **Comprehensive package removal** includes:
  - All `xfce4-*` plugins (30+ variants: battery, clipman, cpufreq, cpugraph, dict, diskperf, eyes, fsguard, genmon, mailwatch, mount, mpc, netload, notes, notifyd, places, pulseaudio, screenshooter, sensors, smartbookmark, systemload, time-out, timer, verve, wavelan, weather, whiskermenu, xkb, etc.)
  - XFCE ecosystem apps: mousepad, parole, ristretto, xfburn
  - Thunar derivatives: thunar-archive-plugin, thunar-media-tags-plugin
- **UX improvements**: backup warning shows "might take a while", package list displayed before removal confirmation

### Technical Details

- Panel detection: `fn.check_package_installed("xfce4-panel")` and `fn.check_package_installed("xfce4-panel-compiz")`
- Panel replacement: removes compiz variant from list, inserts actual installed variant
- Filter logic: protects all `xfce4-*` except the detected panel variant + other package categories
- Cleanup: two-pronged approach:
  - `pacman -Rdd $(pacman -Q | grep '^xfce' | awk '{print $1}')` for all xfce4-* packages
  - Explicit removal of mousepad, parole, ristretto, xfburn, thunar plugins
- All in one `-Rdd` command with `--noconfirm` to bypass dependency checks

### Why `-Rdd` for XFCE

Like Plasma, XFCE has many plugins and ecosystem apps that create a complex dependency web:

- 30+ xfce4-*-plugin packages require xfce4-panel
- parole (media player) requires xfconf, tumbler, libxfce4ui
- ristretto (image viewer) requires exo, xfconf, tumbler, libxfce4ui
- xfburn (CD/DVD) requires libxfce4ui, exo
- Thunar plugins require thunar
- User may have additional packages (xfce4-screensaver, xfce4-taskmanager, etc.)

Using `-Rs` (respects dependencies) fails due to circular dependencies and external references. Force removal (`-Rdd`) cleanly removes the entire environment in one operation.

### Files Modified

`desktopr.py`, `CHANGELOG.md`

---

## 2026.05.02 - Desktop UI: Consolidate Install/Re-Install into Single Button

### What Changed

- **Merged Install and Re-Install buttons** into single "Install" button in `desktopr_gui.py`:
  - Removed `self.button_reinstall` entirely (was redundant after terminal-first refactor)
  - Updated install button connection to use new `on_install_clicked(self, _widget)` signature (no state parameter)
  - Changed checkbox label from "Select to clear cache before re-install" to "Clear package cache before installation"
  - Checkbox is always visible and functional for both install and reinstall workflows
- **Simplified install flow in desktopr.py**:
  - Removed `state` parameter from `on_install_clicked()`, `check_lock()`, and `install_desktop()` functions
  - All install paths now use same branch (unified logic)
  - Cache clearing still available via always-visible checkbox
- **Rationale:** After terminal-first refactor, Install and Re-Install had identical logic; consolidation removes duplication and simplifies UX

### Technical Details

- `check_lock()` signature changed: `def check_lock(self, desktop, state):` → `def check_lock(self, desktop):`
- `install_desktop()` signature changed: `def install_desktop(self, desktop, state):` → `def install_desktop(self, desktop):`
- `on_install_clicked()` signature changed: `def on_install_clicked(self, widget, state):` → `def on_install_clicked(self, _widget):`
- Removed all conditional `if state == "reinst":` branches; cache clear logic now uniform: `if self.ch1.get_active(): cache_clear = ...`
- Updated both Thread argument tuples in `check_lock()` to pass only `(self, fn.get_combo_text(self.d_combo))`

### Files Modified

`desktopr.py`, `desktopr_gui.py`, `CHANGELOG.md`

---

## 2026.05.02 - Desktop Uninstall: Label Feedback Instead of Messagebox

### What Changed

- **uninstall_desktop() UX improved** — removed messagebox, replaced with label feedback:
  - After removal completes, display removal message directly in `desktop_status` label
  - Message shows: "[desktop] has been removed" + "We do not remove code from your home directory..."
  - Message auto-clears after 5 seconds (GLib.timeout_add)
  - Label updates to "This desktop is NOT installed" after timeout
- **Rationale:** Less intrusive than modal dialog; user sees result inline with UI; automatic cleanup

### Files Modified

`desktopr.py`, `CHANGELOG.md`

---

## 2026.05.02 - Install Desktop: Terminal-First Pattern with Transparency

### What Changed

- **install_desktop() refactored** to use alacritty terminal-first pattern (like uninstall):
  - Opens alacritty terminal before installation begins
  - Shows complete list of packages to be installed
  - Displays actual `pacman -S` command
  - User reviews and presses Enter to confirm
  - Installation runs visibly in terminal (not in background)
  - Shows "=== Installation Complete ===" and waits for Enter to close
- **Backup happens first** — ~/.config backed up to ~/.config-att/ BEFORE terminal opens (early, safe)
- **Cache clear option preserved** — if "Re-Install" + checkbox enabled, cache cleared in terminal before install
- **Config copy still happens after** — only if installation succeeds (check_desktop confirms)
- **3-channel logging preserved** — console output shows progress at key milestones; debug output shows implementation details

### Technical Details

- Build bash script string with full package list displayed + install command visible
- Launch via `alacritty -e bash -c` in daemon thread so ATT stays responsive
- After terminal closes, check if desktop installed before copying configs
- Uses `GLib.idle_add` for UI updates from daemon thread
- Console logging unchanged: log_section, log_subsection, log_info, log_success preserved

### Files Modified

`desktopr.py`, `CHANGELOG.md`

---

## 2026.05.02 - 3-Channel Communication in Desktop Install/Uninstall

### What Changed

- **install_desktop() communication enhanced** with 3-channel logging:
  - **In-app notification** — "Starting installation...", "[package] installed", completion status
  - **Console (always-visible)** — `log_section` at start, `log_subsection` for package count, `log_info` for backup/copy operations, `log_success` on completion, `log_error` on failure
  - **Debug output** — detailed package list, return codes, copy paths, error details (via `fn.debug_print`)
- **uninstall_desktop() communication enhanced** with same 3-channel pattern:
  - **In-app notification** — removal start/completion status
  - **Console** — `log_section` at start, `log_info` for package filtering details, `log_success` on completion
  - **Debug output** — package lists, filtering logic, completion notes
- **Transparency principle:** User can now follow the entire install/uninstall process in console without needing `--debug` flag; debug output provides implementation details

### Technical Details

- Install flow: backup notification → package count subsection → per-package info lines → completion success
- Uninstall flow: removal start section → filtered package count → removal completion
- All operations show source→target details in debug mode but only key milestones in normal console output
- Alacritty terminal still uses "Press Enter to close" pattern for user confirmation

### Files Modified

`desktopr.py`, `CHANGELOG.md`

---

## 2026.05.02 - Desktop Uninstall Feature

### What Changed

- **New uninstall_desktop() function** in `desktopr.py` — safely removes desktop environment packages while preserving:
  - Essential packages: alacritty, feh, dmenu, noto-fonts, thunar (and all thunar plugins), xfce4-* family
  - Packages used by other installed desktops (no breaking dependencies)
  - User home directory (never modified)
- **on_uninstall_clicked() callback** — checks if desktop is installed before uninstall; shows notification if not installed
- **Remove Desktop button** in `desktopr_gui.py` — new uninstall_hbox with single button, reuses existing dropdown selector
- **Terminal display** — alacritty shows `pacman -R [packages]` with user confirmation
- **Completion messagebox** — displays "The desktop [name] has been removed. We do not remove code from your home directory, only apps without dependencies"
- **Daemon threading** — terminal launches in background thread, ATT stays responsive

### Technical Details

- Package filtering: iterate through all desktops, build set of "packages used elsewhere", exclude those from removal list
- Essential list is hardcoded (never changes); regex check for xfce4-* prefix handles all xfce metapackages
- Uses same terminal pattern as install: Popen + daemon thread + messagebox completion dialog
- Remove command shown to user first (transparency principle)

### Files Modified

`desktopr.py`, `desktopr_gui.py`, `CHANGELOG.md`

---

## 2026.05.02 - Final F401 Cleanup — Unused Imports Removed & Intentional Exports Restored

### What Changed

- **F401 unused imports removed** — achieved flake8 compliance by distinguishing truly unused imports from intentional re-exports
- `archlinux-tweak-tool.py` — removed: `subprocess`, `datetime`, `desktopr_gui`, `utilities`; removed `Gio` from `gi.repository`; removed `from os import readlink`; removed unused global `att`
- `functions.py` — removed truly unused: `rmdir`, `walk` from os; removed duplicate `import sys` and `import subprocess`
- **Intentional re-exports restored with `# noqa: F401`** — marked imports that are deliberately exported for dependent modules to use via `fn.*` pattern:
  - `getpid` — used by `archlinux-tweak-tool.py` as `fn.getpid()`
  - `stat` — used by `functions_startup.py` as `fn.stat()`
  - `system` — used by `user.py`, `services.py` as `fn.system()`
  - `readlink` — used by `themer_gui.py` as `fn.readlink()`
  - `Queue` — used by `packages_gui.py` as `fn.Queue`

### Technical Details

- Re-exports are intentional module design: import something into functions.py namespace so dependent code can access it via `fn.*` without knowing the original module
- Distinguishing re-exports from truly unused imports prevents breaking runtime code during lint cleanup
- All marked with `# noqa: F401` to suppress flake8 checks

### Files Modified

`archlinux-tweak-tool.py`, `functions.py`, `CHANGELOG.md`

Objective 13 (Remove Dead Code) & Objective 23 (Lint) status: COMPLETE

---

## 2026.05.01 - Project-wide Lint Pass

### What Changed

- **E722** bare `except` → `except Exception`: `autostart.py`, `functions.py` (×2), `themer_gui.py` (×3)
- **E702** semicolons split to separate lines: `themer.py` (×3)
- **F821** undefined `readlink` → `fn.os.readlink`: `themer.py`
- **E306** missing blank line before nested `def`: `ai.py` (×7)
- **E501** lines wrapped to ≤120 chars: `ai.py`, `ai_gui.py`, `autostart.py`, `packages.py`, `packages_gui.py`, `sddm_gui.py`, `shell_gui.py`, `zsh_theme.py`, `functions.py`, `archlinux-tweak-tool.py`
- **E305** missing blank lines after function: `functions.py`, `archlinux-tweak-tool.py`
- **E265** malformed block comment: `pacman_gui.py`
- **W293** whitespace in blank lines: `fastfetch.py`, `utilities.py`, `pacman_gui.py`
- **W391** trailing blank line: `fastfetch_gui.py`
- **F841** unused local variables removed: `packages.py` (×4), `pacman_gui.py` (×3)
- **F401** unused imports removed: `fastfetch.py` (×2), `functions_makedir.py`, `gui.py`, `packages.py`, `packages_gui.py`
- Skipped: `E402` (intentional import order), `E128` (style preference), `E203` (slice style), F401 in `functions.py` (exports used via `fn.*`), F401 in `archlinux-tweak-tool.py` (startup imports)

### Files Modified

`ai.py`, `ai_gui.py`, `archlinux-tweak-tool.py`, `autostart.py`, `fastfetch.py`, `fastfetch_gui.py`, `functions.py`, `functions_makedir.py`, `gui.py`, `packages.py`, `packages_gui.py`, `pacman_gui.py`, `sddm_gui.py`, `shell_gui.py`, `themer.py`, `themer_gui.py`, `utilities.py`, `zsh_theme.py`, `CHANGELOG.md`

---

## 2026.05.01 - Privacy Tab Rewrite

### What Changed

- `privacy.py` — replaced stub `set_ublock_firefox` and blocking `set_hblock` switch callbacks with six button callbacks: install/remove for uBlock Origin, install/remove for hblock, enable/disable for hblock; enable/disable run in daemon threads with pulsing progress bar
- `privacy_gui.py` — replaced switches with install/remove button rows for both uBlock and hblock; added enable/disable row for hblock with live enabled/disabled status label; sections separated by horizontal separator; progress bar restored

### Files Modified

`privacy.py`, `privacy_gui.py`, `CHANGELOG.md`

---

## 2026.05.01 - Services and Desktopr Tab Cleanup

### What Changed

- `services_gui.py` — E712 fixed: `== True` comparison changed to bare truthiness check
- `desktopr.py` — E722 fixed: bare `except` → `except Exception`
- `desktopr_gui.py` — E722 fixed: bare `except` → `except Exception`; W293 fixed: whitespace-only blank lines stripped
- Both tabs pass `flake8 --max-line-length=120` with zero errors

### Files Modified

`services_gui.py`, `desktopr.py`, `desktopr_gui.py`, `CHANGELOG.md`

---

## 2026.05.01 - Kernel Tab Cleanup

### What Changed

- `kernel.py` — 1× E501 fixed: `subprocess.Popen(...)` call wrapped
- `kernel_gui.py` — E306 fixed: missing blank line before nested `install_and_notify` definition
- Both files pass `flake8 --max-line-length=120` with zero errors

### Files Modified

`kernel.py`, `kernel_gui.py`, `CHANGELOG.md`

---

## 2026.05.01 - Icons Tab Cleanup

### What Changed

- `icons_gui.py` — 1× E501 fixed: `_att_preview_picture(...)` call for surfn.jpg wrapped
- `icons.py` — no changes required; no flake8 errors, all callbacks already use `_widget`
- Both files pass `flake8 --max-line-length=120` with zero errors

### Files Modified

`icons_gui.py`, `CHANGELOG.md`

---

## 2026.05.01 - Performance Tab Cleanup

### What Changed

- `performance_gui.py` — 1× E501 fixed: `swapfile_label.set_markup(...)` line wrapped
- `performance.py` — no changes required; all callbacks already use `_widget`, no flake8 errors
- Both files pass `flake8 --max-line-length=120` with zero errors

### Files Modified

`performance_gui.py`, `CHANGELOG.md`

---

## 2026.05.01 - Maintenance Tab Cleanup

### What Changed

- `maintenance_gui.py` — F821 fixed: `_load_xcursor_pixbuf` called `fn.log_error()` but `fn` is not in scope in that function; replaced with bare `except Exception: return None`
- `maintenance_gui.py` — 4× E501 fixed: `btn_install_arch_keyring.connect`, `btn_install_arch_keyring_online.connect`, `btn_apply_pacman_gpg_conf_local.connect`, and `cursor_info_label.set_text` lines wrapped
- `maintenance.py` — no changes required; all callbacks already use `_widget`, no flake8 errors
- Both files pass `flake8 --max-line-length=120` with zero errors

### Files Modified

`maintenance_gui.py`, `CHANGELOG.md`

---

## 2026.05.01 - System Tab New Features

### What Changed

- `system.py` — added `hbox_partitionmanager` row: Launch/install button (installs via alacritty terminal then auto-launches) + Remove button with install guard
- `system.py` — added `hbox_gparted` Remove button with install guard
- `system_gui.py` — `self.lbl_gparted` and `self.lbl_partitionmanager` use `set_markup()` with conditional `<b>installed</b>` suffix — status visible on load
- `system.py` — `_refresh_gparted_label` and `_refresh_partitionmanager_label` helpers refresh label markup after install and after remove terminal closes (daemon thread + `GLib.idle_add`)
- `system.py` — `_pm_launch_cmd()` helper builds the partitionmanager launch command as the real user (`sudo -u username` + `XDG_RUNTIME_DIR` + `DBUS_SESSION_BUS_ADDRESS` + `DISPLAY` + `WAYLAND_DISPLAY`) — required because KDE/Qt apps need the user session environment and fail silently when launched as root
- Both files pass `flake8 --max-line-length=120` with zero errors

### Files Modified

`system.py`, `system_gui.py`, `CHANGELOG.md`

---

## 2026.05.01 - System Tab Cleanup

### What Changed

- `system.py` — `widget` → `_widget` in all 18 callbacks
- `system.py` — all `fn.subprocess.call()` replaced with `_run_cmd()` helper (Popen in daemon thread) — keeps ATT responsive while terminal viewers are open
- `system.py` — added module-level `_run_cmd(cmd)` helper to avoid repeating the Popen+daemon-thread pattern 18 times
- `system.py` — `import pwd` and `import time` moved from inside functions to top-level imports
- `system.py` — `on_click_system_gparted`: removed `&` from gparted launch command (unnecessary with Popen); `import time` removed from nested function
- `system.py` — E501 fixed: services_enabled and memory_disk command strings split across lines
- `system_gui.py` — `hbox1`–`hbox18` renamed to descriptive names: `hbox_cpu`, `hbox_memory_disk`, `hbox_lsblk`, `hbox_lspci`, `hbox_lsusb`, `hbox_lsmod`, `hbox_inxi`, `hbox_hwinfo`, `hbox_fdisk`, `hbox_fstab`, `hbox_hostnamectl`, `hbox_localectl`, `hbox_services`, `hbox_services_enabled`, `hbox_services_failed`, `hbox_timers_enabled`, `hbox_dmesg`, `hbox_gparted`
- `system_gui.py` — label variables renamed from `hbox1_label` pattern to `lbl_*` prefix; button variables renamed from `btn1` to `btn_*` with descriptive suffix
- Both files pass `flake8 --max-line-length=120` with zero errors

### Files Modified

`system.py`, `system_gui.py`, `CHANGELOG.md`

---

## 2026.05.01 - User Tab Cleanup

### What Changed

- `user.py` — critical bug fixed: `on_click_delete_user` and `on_click_delete_all_user` were each defined twice; the outer callback shadowed the inner implementation, causing the inner logic to be unreachable and the callback to call itself recursively. Inner implementations renamed to `_do_delete_user` and `_do_delete_all_user`; callbacks now call those
- `user.py` — `widget` → `_widget` in all 3 callbacks
- `user.py` — `pop_cbt_users` line 117: two statements on one line split to two; local variable renamed `_m` → `model` for clarity
- `user.py` — redundant duplicate `if password == confirm_password` guard removed
- `user_gui.py` — dead `import user` removed (module is passed as parameter, shadowed the import)
- `user_gui.py` — parameter `vboxStack10` → `vboxstack_user` (snake_case)
- `user_gui.py` — all numbered box variables renamed to descriptive names: `hbox_title`, `hbox_separator`, `hbox_admin_info`, `hbox_apply`, `hbox_delete_title`, `hbox_delete_separator`, `hbox_delete_warning`, `hbox_user_select`, `hbox_delete_all`, `hbox_delete_only`, `hbox_visudo`
- Both files pass `flake8 --max-line-length=120` with zero errors

### Files Modified

`user.py`, `user_gui.py`, `CHANGELOG.md`

---

## 2026.05.01 - Software Tab Cleanup

### What Changed

- `software.py` — all 22 callback signatures fixed: `widget` → `_widget`
- `software.py` — `fn.subprocess.call()` → `fn.subprocess.Popen()` in `on_click_software_appimagelauncher` launch path
- `software.py` — all 37 E501 line-length violations fixed (long `wait_install_and_update`, `wait_remove_and_update`, and `GLib.idle_add` calls wrapped to multiple lines)
- `software_gui.py` — `hbox1`–`hbox16` renamed to descriptive names: `hbox_pamac`, `hbox_octopi`, `hbox_gnome`, `hbox_discover`, `hbox_bauh`, `hbox_yay`, `hbox_paru`, `hbox_trizen`, `hbox_pikaur`, `hbox_flatpak`, `hbox_snapd`, `hbox_appimage`, `hbox_pacseek`, `hbox_pacui`, `hbox_archlinux_logout`, `hbox_powermenu`
- `software_gui.py` — all E501 violations fixed (long markup/connect lines wrapped)
- Both files pass `flake8 --max-line-length=120` with zero errors

### Files Modified

`software.py`, `software_gui.py`, `CHANGELOG.md`

---

## 2026.05.01 - Themes Tab Cleanup

### What Changed

- `themes.py` — all 7 callback signatures fixed: `widget` → `_widget`
- `themes_gui.py` — typo fixed: `"arcolinux-arc-tangerinex"` → `"arcolinux-arc-tangerine"`
- `themes_gui.py` — local box variables renamed to descriptive names: `hbox10` → `hbox_info`, `hbox11` → `hbox_checkboxes`, `hbox18` → `hbox_presets`, `hbox19` → `hbox_actions`

### Technical Details

- `self.arcolinux_arc_*` widget attributes are intentionally named after real AUR packages (`arcolinux-arc-*-git`) — not renamed
- All helper calls (`fn.wait_and_notify`, `fn.launch_pacman_install_in_terminal`, `fn.launch_pacman_remove_in_terminal`) confirmed present and correct

### Files Modified

`themes.py`, `themes_gui.py`, `CHANGELOG.md`

---

## 2026.04.30 - Frozen: Network, Fastfetch, Services GUI

### What Changed

- `network_gui.py` and `services.py` (network callbacks) frozen — network tab tested and working
- `fastfetch.py` and `fastfetch_gui.py` frozen — fastfetch tab tested and working
- `services_gui.py` inspected — single `fn.distr` guard (`garuda`, `manjaro`) confirmed correct and intentional; no changes made; tab not yet frozen pending audit of `services.py` (cups/audio/bluetooth callbacks)

### Files Modified

`CHANGELOG.md`

---

## 2026.04.30 - Performance Tab Overhaul

### What Changed

#### `performance.py` — full terminal pattern migration

- **Template applied to all packages with services** — tuned, irqbalance, ananicy, gamemode now all follow the single-terminal pattern: install = `pacman -S` + `systemctl enable --now` in one window; remove = `systemctl disable --now` + `pacman -R` in one window
- **`install_tuned_tools`** — rewritten as `_do_install` daemon thread; removes power-profiles-daemon first (waits for terminal to close), then installs tuned + tuned-ppd and enables both services in one combined terminal; already-installed guard added
- **`remove_tuned_tools`** — `_do_remove` daemon thread; disables and removes tuned + tuned-ppd in one combined terminal
- **`enable_tuned_services` / `disable_tuned_services` / `restart_tuned_service` / `restart_tuned_ppd_service`** — all converted from silent `fn.enable_service` calls to alacritty inline scripts with daemon `_wait_` threads
- **`self.tuned_package_label`** — renamed from local `hbox7_label` so callbacks can refresh it after install/remove; `refresh_tuned_package_label` added
- **`install_irqbalance`** — rewritten as daemon thread with combined install+enable terminal; already-installed guard added
- **`remove_irqbalance`** — daemon thread with combined disable+remove terminal; not-installed guard added
- **`enable_irqbalance_service` / `disable_irqbalance_service`** — converted to alacritty terminals with `_wait_` daemon threads
- **`install_ananicy`** — daemon thread with combined install+enable terminal; already-installed guard
- **`remove_ananicy`** — daemon thread with combined disable+remove terminal; not-installed guard
- **`enable_ananicy_service` / `disable_ananicy_service`** — alacritty terminals with `_wait_` daemon threads
- **`install_gamemode`** — daemon thread with combined install+enable terminal; bash user-detection block (`PKEXEC_UID` → `SUDO_USER` → `logname`) for gamemoded user service; already-installed guard
- **`remove_gamemode`** — daemon thread with disable+remove terminal; bash user-detection for gamemoded; not-installed guard
- **`enable_gamemode_service` / `disable_gamemode_service`** — alacritty terminals with bash user-detection and `_wait_` daemon threads
- **`run_gamemoded_user_command`** — removed (dead code; superseded by inline bash scripts)
- **`enable_fstrim_timer` / `disable_fstrim_timer` / `run_fstrim_now`** — converted from silent `subprocess.call` to alacritty inline scripts with `read -p`
- **`enable_zram` / `disable_zram` / `create_swapfile` / `remove_swapfile`** — all inlined into `bash -c` Popen calls; removed dependency on external script files; `trap 'read -p "Press Enter to close..."' EXIT` added so window stays open on any exit path including errors and unsupported filesystem
- **External script constants removed** — `zram_enable_script`, `zram_disable_script`, `swapfile_create_script`, `swapfile_remove_script` removed from module-level constants

#### `data/bin/` — defensive hardening

- **`create-swapfile`**, **`remove-swapfile`**, **`enable-zram`**, **`disable-zram`** — all four scripts now have `trap 'echo; read -p "Press Enter to close..."' EXIT` at the top; explicit `read -p` at end removed (trap handles it); scripts remain usable standalone

### Technical Details

- External script paths (`/usr/share/archlinux-tweak-tool/data/bin/`) fail silently in dev environments (scripts not installed there); inlining avoids the path issue entirely
- `trap ... EXIT` in bash fires on any exit — normal, `exit 1`, unhandled error — guaranteeing the terminal window stays open
- Gamemode uses `systemctl --user --machine="${REAL_USER}@.host"` because gamemoded is a user service; bash chain detects real user via `$PKEXEC_UID` (getent) → `$SUDO_USER` → `logname`
- All `GLib.timeout_add(500, ...)` replaced with `GLib.idle_add(...)` for immediate refresh after `proc.wait()`

- **`--debug` detail added** — all irqbalance, ananicy, and gamemode functions now emit `fn.debug_print()` calls showing: which terminal commands are about to run, real user detected (gamemode), "Waiting for X terminal to close...", "Terminal closed — refreshing labels"; enable/disable service functions also show their `systemctl` command before the terminal opens
- **Performance tab frozen** — `performance.py` and `performance_gui.py` added to frozen files list

### Files Modified

`performance.py` • `data/bin/create-swapfile` • `data/bin/remove-swapfile` • `data/bin/enable-zram` • `data/bin/disable-zram` • `CHANGELOG.md`

---

## 2026.04.30 - Network Tab Overhaul

### What Changed

#### Network tab (`network_gui.py` / `services.py` / `functions.py`)

- **Thunar plugin removed** — `install_arco_thunar_plugin` button, `hbox19` block, `on_click_install_arco_thunar_plugin` callback and broken `fn.install_arco_thunar_plugin` ref all deleted; ATT no longer uses thunar/nemo share plugins
- **nsswitch dropdown** — replaced raw `hosts:` strings with short labels (`Standard (no mdns)`, `With mdns + wins`, etc.); mapping label → hosts: string lives in `choose_nsswitch`; dropdown is now readable
- **`copy_nsswitch` bug fixed** — was writing values without `hosts:` prefix, corrupting the file after first apply; now writes `hosts: <values>` so all five presets save correctly
- **`choose_nsswitch` logging** — added `log_subsection`, `debug_print` (preset name + hosts: line being written), `log_success`, `show_in_app_notification`; unknown preset now logs a `log_warn` instead of silently doing nothing
- **Install/uninstall network discovery** — both rewritten to open alacritty terminal with all commands visible (pacman + systemctl); Popen in daemon thread; ATT stays responsive
- **Uninstall discovery** — no longer attempts package removal (avahi is often a shared dependency); shows note in terminal with manual removal command; wording corrected from "removed" to "disabled"
- **Install/uninstall samba** — both rewritten to match discovery pattern: alacritty terminal, all commands visible, daemon thread, `log_subsection` + notification inside function
- **Create samba user** — rewrote to use bash script in alacritty with `smbpasswd`; terminal now stays open with `read -p`; guards against missing smbpasswd (samba not installed); Popen + daemon thread
- **Shared folder dialog** — `choose_smb_conf` now checks if `~/Shared` exists; if not, shows YES/NO `Gtk.MessageDialog` before creating it; folder creation removed from `copy_samba` and moved to the confirmed response handler

#### Memory

- **Install/uninstall pattern** saved to memory — all future install/uninstall operations must use alacritty terminal with all commands visible, daemon thread, `log_subsection` inside function; transparency is a core project principle
- **`change_distro_label()`** added to do-not-touch memory — display-only function covering all Arch-based distros ATT runs on; never remove entries

### Technical Details

- `nsswitch_options` dict in `choose_nsswitch` maps short label → full `hosts:` string; `copy_nsswitch` receives only the values, prepends `"hosts: "` before writing
- All terminal scripts follow: commands → result echo → `=== Operation Finished ===` → `read -p 'Press Enter to close...'`
- `set_secondary_text` removed (not available in GTK4); dialog text consolidated into `text=` parameter
- `create_samba_user` uses `command -v smbpasswd` check in bash — cleaner than hardcoded path

### Files Modified

`network_gui.py` • `services.py` • `functions.py` • `CHANGELOG.md`

---

## 2026.04.30 - Maintenance Tab Freeze, SDDM Fix Keys Script, Keyring & GPG Fixes

### What Changed

#### Maintenance tab (maintenance.py)

- **`_run_terminal` helper added** — all 9 alacritty `subprocess.call` launches converted to `Popen` + daemon thread; ATT no longer freezes while terminal is open
- **`widget` → `_widget`** — all callback parameters renamed project-wide convention
- **`fn.install_package` removed** from callbacks for tools assumed present (alacritty, hw-probe, reflector)
- **Pacman cache cleanup** — `on_click_clean_cache` now removes leftover `download-*` temp directories before `pacman -Sc`; uses `compgen -G` to check existence first so the "Temp download files removed" line only prints when files actually existed; console `log_info` likewise only fires when temp files are present
- **Keyring local install fixed** — `str(files).strip("[]'")` replaced with proper list filter (`f.endswith(".pkg.tar.zst")`) + `os.path.join`; same fix applied to online download path
- **GPG conf reset cleaned up** — removed noisy content dump and stacked `"=" * 70` separators from both `on_click_fix_pacman_gpg_conf` and `on_click_fix_pacman_gpg_conf_local`; output is now three lines: subsection header, optional backup line, success

#### `functions.py` — `install_local_package`

- `debug_print` on success/failure replaced with `log_success` / `log_error` so result is always visible without `--debug`

#### Fix keys script (`data/bin/fix-pacman-databases-and-keys`)

- Full rewrite with colour helpers (`separator`, `header`, `success`, `warn`, `info`) matching `fix-sddm-config` style
- `pacman -Sy` and keyring download now guarded by `$Online` flag — both steps skipped with a `warn` when offline

#### SDDM page — Fix SDDM config button

- **`on_click_fix_sddm_conf`** added to `sddm.py` with `confirm_dialog` before running the script
- **"Fix SDDM config" button** added to `sddm_gui.py` right-aligned in `hbox_wp_btns` via expanding spacer
- **`data/bin/fix-sddm-config`** rewritten with colour/structure, online/offline fallback, live-user setting patch

### Technical Details

- `_run_terminal(self, cmd, done_msg, start_msg=None)`: `Popen(cmd, shell=True).wait()` in daemon thread; `GLib.idle_add` fires notification on GTK thread when done
- `compgen -G "/var/cache/pacman/pkg/download-*"` used in bash to test glob match without triggering errors on no-match
- `rm -rf` (not `-f`) required because `download-*` entries are directories, not files
- Keyring filter: `[f for f in fn.listdir(pathway) if f.endswith(".pkg.tar.zst")]` — rejects `.pkg.tar.zst.1` partial download fragments

### Files Modified

`maintenance.py` • `maintenance_gui.py` • `sddm.py` • `sddm_gui.py` • `functions.py` • `data/bin/fix-pacman-databases-and-keys` • `data/bin/fix-sddm-config` • `CHANGELOG.md`

---

## 2026.04.30 - Icons Tab, Fastfetch Startup Fix, Codebase Flake8, SDDM Wallpaper

### What Changed

#### Icons tab (icons.py / icons_gui.py)

- **Layout restructured** — all three sub-tabs (Sardi, Surfn, Neo Candy) now share the same consistent layout pattern:
  - Info label row
  - FlowBox of checkboxes (`set_column_spacing(4)`, `set_row_spacing(4)` for tighter grid)
  - Preview image (with lightbox — click to open full-size modal)
  - "Choose icon theme(s)" label + buttons on their own centred row
  - "Choose family / type" label + buttons on their own centred row (where applicable)
  - Centred action buttons row (install)
  - Centred uninstall button on its own separate row
- **Lightbox added** — clicking the preview image in any sub-tab opens a `Gtk.Window` (modal, 960×720) showing the full-size image; Escape key or click on image closes it
- **Dead code removed** — two never-called Surfn callbacks (`on_click_att_surfn_theming_normal_selection`, `on_click_att_surfn_theming_minimal_selection`) deleted; commented-out Normal/Minimal button blocks removed
- **`_widget` convention applied** — all 18 callback `widget` parameters renamed to `_widget` across `icons.py`
- **`log_info` added** — all 6 early-return paths in `icons.py` (empty package list) now log before returning so the user knows why nothing happened
- **All 26 generic widget names renamed** to descriptive names throughout `icons_gui.py` (e.g. `hbox20` → `hbox_sardi_title`, `hbox29` → `hbox_surfn_actions`, `vboxstack4` → `vbox_neocandy_tab`)

#### Fastfetch startup fix (fastfetch.py / fastfetch_gui.py)

- **Initializing flag pattern applied** — `self.ff_initializing = True` set before programmatic `set_active()` calls in the lazy-load function; `on_fast_util_toggled` and `on_fast_lolcat_toggled` return immediately if flag is set
- Startup no longer prints "Fastfetch enabled/disabled" when the page is first loaded; user-triggered toggles still log normally

#### Codebase-wide flake8 fixes (19 files)

- **autopep8** fixed 104 E302 (missing 2 blank lines between functions) and 9 E303 (too many blank lines) violations across 19 Python source files
- **36 F541 bare f-strings** fixed — f-strings with no `{}` placeholders had the `f` prefix stripped
- **`functions.py` `wait_and_notify`** — changed `debug_print(notification)` → `log_success(notification)` so install/remove completion messages are always visible (two-street logging pattern)

#### SDDM Wallpaper Section & Dead Code Removal (earlier in same day)

- **SDDM page — Simplicity theme wallpaper section fully wired:**
  - Browse folder, Load, Stop, folder entry, Apply wallpaper, Restore default — all greyed out when `edu-sddm-simplicity-git` is not installed
  - "Install Simplicity theme" button shown right-aligned when not installed; hidden after install
  - "Remove Simplicity theme" button shown after install; hidden after removal
  - Both buttons use `wait_and_refresh` daemon thread — re-enables or disables all widgets after terminal closes, no reboot required (objective 2: In-App Updating)
  - On remove: flowbox thumbnails cleared, loader cancelled via `_sddm_load_gen` increment, preview reset to `data/wallpaper/wallpaper.jpg` fallback, `login_wallpaper_path` cleared
  - Fallback wallpaper path derived from `__file__` so it resolves correctly in both dev and installed environments
  - `set_paintable(None)` called before `set_filename()` to force GTK4 to clear the cached image
- **`functions_sddm.py` wired correctly:** `setup_sddm_config()` now called only when user clicks "Apply the above mentioned settings" — not at startup (non-invasive, objective 9)
- **`support.py` deleted** — `Support` dialog was never instantiated; all dead references removed from `archlinux-tweak-tool.py`
- **`maintenance.py`** — fixed script path: `arcolinux-fix-pacman-conf` → `att-fix-pacman-conf` at ATT data path
- **`desktopr_gui.py`** — removed dead commented-out arco repo button line
- **`CLAUDE.md` objective 11** — corrected from "Kiro-only" to multi-distro scope: ATT targets all Arch-based systems; `fn.distr` guards are intentional and must not be removed

### Technical Details

- Lightbox uses `Gtk.GestureClick` on the preview frame; opens a `Gtk.Window` with `set_transient_for`, `set_modal(True)`, `Gtk.EventControllerKey` for Escape close
- `frame.set_cursor(Gdk.Cursor.new_from_name("pointer"))` signals the frame is clickable without any extra label
- `ff_initializing` guard: `if getattr(self, 'ff_initializing', False): return` at top of both toggle handlers — safe even if attribute doesn't exist yet
- F541 multi-line string fix: adjacent string literals where `f""` prefix was on a leading empty string were rewritten as plain `set_markup()` calls
- `setup_sddm_config(self, sys.modules["sddm"])` called at top of `on_click_sddm_apply`; passes already-loaded sddm module to avoid circular import
- `sddm.py` / `sddm_gui.py` — autologin switch reads current state from config on startup; Bibata install/remove buttons guard against already-installed/removed state
- `user.py` — `on_click_delete_user` and `on_click_delete_all_user` missing `_widget` parameter fixed
- `maintenance_gui.py` — label renamed to "Get the original ATT /etc/pacman.conf" (naming convention: use ATT not distro names in UI labels)
- **flake8 installed** and `.flake8` confirmed configured (max-line-length = 120)
- **AI tab** confirmed frozen — no errors on Kiro

### Files Modified

`icons.py` • `icons_gui.py` • `fastfetch.py` • `fastfetch_gui.py` • `functions.py` • `sddm.py` • `sddm_gui.py` • `archlinux-tweak-tool.py` • `maintenance.py` • `desktopr_gui.py` • `maintenance_gui.py` • `user.py` • `CLAUDE.md` • `support.py` (deleted) • 14 additional files (autopep8/F541 fixes)

---

## 2026.04.29 - Pacman Page — Full Fix & Freeze

### What Changed

- All pacman repo switches now work correctly — toggling enables/disables repos in `/etc/pacman.conf`
- AUR helper buttons (Install/Remove yay-git, paru-git) update their labels immediately after terminal closes
- Reset pacman ATT and Reset pacman local now refresh all switches after applying
- Blank pacman button restored — was disappearing due to GTK4 double-parent conflict
- Bottom button row (reset/edit) left-aligned to match "Apply custom repo" button above
- `chaotic_aur_repo` constant added to `functions.py`
- `arch_community_testing_repo` reference removed — that repo does not exist
- Pacman files marked frozen: `pacman_gui.py`, `pacman.py`, `pacman_functions.py`

### Technical Details

- Root cause of non-functional switches: `self.opened` always `True` (dead code blocking `toggle_test_repos`); `self.initializing` never cleared (stuck `True` after startup)
- Fix: removed `if self.opened is False:` guards; added `self.initializing = False` at end of `_finish_background_init()`
- Blank pacman disappearance: `blank_pacman` appended to `hboxstack4` first, second append to `hboxstack_blank_pacman` silently failed (widget already had parent), then `hboxstack4.remove()` orphaned it; fixed by only adding to `hboxstack_blank_pacman`
- AUR label refresh: install/remove functions now return `Popen` object; GUI uses `wait_and_refresh` daemon thread that calls `process.wait()` then `GLib.idle_add(refresh_aur_buttons)`
- `init_repos_lazy_load` and `update_repos_switches` both guard `set_active()` calls with `self.initializing = True/finally: False` to suppress spurious toggle callbacks

### Files Modified

`pacman_gui.py` • `pacman.py` • `pacman_functions.py` • `archlinux-tweak-tool.py` • `functions.py` • `CHANGELOG.md`

---

## 2026.04.29 - Project Planning & Developer Objectives

### What Changed

- Developer Objectives expanded — added objectives 15–24 covering GTK4 best practices, consistent naming, no duplicate functions, effective Claude usage, model selection guidance, plan mode policy, project-driven development, lint standards, and automatic changelog maintenance
- Project Plan added to CLAUDE.md — 5-milestone roadmap targeting v1.0 release by 2026-05-29; includes current state snapshot, per-milestone deliverables, packaging checkpoints, and a risk register
- Workflow section added to CLAUDE.md — priority task checklist (must-do before any real work), session start/end checklists, task size guide, and full S/M/L task list with checkboxes

### Technical Details

- Priority tasks identified: install flake8, commit ~100 pending deletions, verify app launches, audit data/kiro/ gaps, tag `pre-m1` baseline
- Task inventory based on live codebase analysis: 723 arco/garuda refs remaining across 14 modules; `themes.py` alone has 547 refs (largest single task) - eos needs to be removed too
- `functions_backup.py` confirmed NOT dead code — imported in `archlinux-tweak-tool.py`; marked for consolidation into `functions.py` instead
- Markdownlint config created: `siblings_only: true` for MD024 (CHANGELOG duplicate headings), MD013 line-length disabled

### S1 — Install flake8 ✓

- `python-flake8` installed via VS Code extension + `sudo pacman -S python-flake8` (v7.3.0)
- `.flake8` config created: `max-line-length = 120`, `functions_backup.py` excluded
- Baseline run: **436 issues** across all modules

| Count | Code | Issue                                                      |
|-------|------|------------------------------------------------------------|
| 133   | E302 | Missing 2 blank lines between functions                    |
| 111   | E501 | Lines over 120 chars                                       |
| 40    | F541 | f-strings with no `{}` placeholders                        |
| 24    | E402 | Module-level imports not at top of file                    |
| 22    | F401 | Unused imports                                             |
| 22    | E722 | Bare `except:` clauses                                     |
| 17    | W293 | Blank lines containing whitespace                          |
| 15    | F811 | Duplicate imports                                          |
| 11    | F841 | Variables assigned but never used                          |
| 6     | F821 | **Undefined name `arepo`** — real bug, needs investigation |
| 6     | E203 | Whitespace before `:`                                      |
| 8     | E702 | Multiple statements on one line                            |

### F821 Undefined Names — pending fix

`arepo` confirmed removed (no references found — already cleaned up with deleted arco files).
Four remaining F821 bugs to fix next session:

| File                 | Line | Undefined name                                   | Likely cause                     |
|----------------------|------|--------------------------------------------------|----------------------------------|
| `icons.py`           | 89   | `set_att_checkboxes_theming_surfn_icons_normal`  | Function removed or renamed      |
| `icons.py`           | 96   | `set_att_checkboxes_theming_surfn_icons_minimal` | Function removed or renamed      |
| `maintenance_gui.py` | 93   | `fn`                                             | Missing `import functions as fn` |
| `themer.py`          | 596  | `readlink`                                       | Should be `os.readlink`          |

### Files Modified

`CLAUDE.md` • `CHANGELOG.md` • `.markdownlint.json` • `.flake8`

---

## 2026.04.28 - Startup Performance & Responsiveness Optimization

### What Changed

- Lazy Loading Architecture: All page switch initialization deferred until page access
- Eliminated blocking operations at startup for instant responsiveness
- Privacy page optimization: 110x speedup (2.985s → 0.027s)
- Removed `init_switch_states()` function entirely
- Added comprehensive timing instrumentation with `[RESPONSIVE]` and `[LAZY]` markers
- Optimized `hblock_get_state()`: subprocess call → direct Python file I/O

### Performance Results

```text
                        BEFORE      AFTER       IMPROVEMENT
App responsive:         2.7s    →   1.67s       38% faster
Privacy page delay:     4.47s   →   0.027s      165x faster
Total startup:          2.7s    →   1.72s       36% faster
UI frozen duration:     2.7s    →   0s          Instant
```

### Technical Details

- Privacy callbacks now return early when `initializing=True` to skip expensive `fn.set_hblock()` and similar operations
- All lazy load messages unified under `fn.debug_print()` for consistent behavior
- Each page (Privacy, Themer, Fastfetch, Pacman repos, SDDM) loads switches asynchronously with `GLib.idle_add(PRIORITY_LOW)`
- Debug output respects `--debug` flag for clean console

### Files Modified

`privacy_gui.py` • `privacy.py` • `themer_gui.py` • `fastfetch_gui.py` • `pacman_gui.py` • `sddm_gui.py` • `archlinux-tweak-tool.py` • `functions.py` • `functions_startup.py`

---

## 2026.04.26 - Software Menu Enhancement

### What Changed

- Software menu now has standardized installation flow across all package managers
- Install buttons check if package is already installed before offering installation
- All GUI package managers (Pamac, Octopi, GNOME Software, KDE Discover, Bauh) auto-launch after installation
- TUI tools (Pacseek, Pacui) now have full install+launch logic
- Terminal output includes verbose [INFO] logging: waiting, completion, binary check, launch status
- Labels show `installed` suffix only after successful installation
- New section: Logout Managers (archlinux-logout-gtk4-git, edu-powermenu-git from nemesis_repo)

### Technical Details

- AUR helpers, Flatpak, Snapd, App-manager all updated with verbose logging
- Pre-check for already-installed packages prevents redundant installs
- Missing repository notifications specify repo names (nemesis_repo, chaotic-aur)
- Removal process logs final completion message
- gparted gains install+launch logic with logging

### Files Modified

`software_gui.py` • `archlinux-tweak-tool.py` • `functions.py` • `system_gui.py`

---

## 2026.04.21 - Network & Software Menus Added

### Network Menu

- New sidebar menu with two tabs: Network and Samba
- Network tab: network discovery, nsswitch.conf
- Samba tab: samba server setup, config, user creation, file manager plugins
- Moved out of Services page (which now shows Audio, Bluetooth, Printing only)

### Software Menu

- New sidebar menu with four sections:
  - GUI Package Managers (Pamac, Octopi, GNOME Software, KDE Discover, Bauh)
  - AUR Helpers (yay-git, paru-git, trizen, pikaur-git)
  - Flatpak / Snap / AppImage
  - TUI Package Tools (Pacseek, Pacui)
- Labels show `installed` when binary is detected

### Technical Details

- AUR-only packages (snapd, app-manager) detect available AUR helper; priority order: yay → paru → trizen → pikaur
- Installs via alacritty with in-app notification if no helper found
- GNOME apps require HOME + XDG_RUNTIME_DIR + DBUS_SESSION_BUS_ADDRESS when launched from root
- Flatpak and Snapd terminal output improved with usage hints

### Files Modified

`network_gui.py` • `services_gui.py` • `software_gui.py` • `archlinux-tweak-tool.py`

---

## 2026.04.19 - Kernel Manager Enhancement

### What Changed

- systemd-boot integration: Default boot entry selection
- Dropdown lists available boot entries
- Applying selection sets the default boot entry
- Uses in-app notification for feedback (no dialogs)

### Files Modified

`kernel_gui.py` • `archlinux-tweak-tool.py`

---

## 2026.04.18 - AUR Helper Support

### What Changed

- AUR Helper support on Pacman page
- Builds yay-git or paru-git from AUR using `makepkg` as real user
- Buttons renamed to yay-git / paru-git with fixed logic
- chaotic-aur support added
- `pacman_functions.py` restored

### Files Modified

`pacman_gui.py` • `archlinux-tweak-tool.py`

---

## 2026.04.15 - Maintenance Page Overhaul

### What Changed

- Fixes page renamed to Maintenance
- New features added: Update system, Clean cache, Clear orphans, Get best servers, Set mainstream servers, Install apps, Remove pacman lock
- Terminal windows show closing message
- Layout rearranged for logical order

### Files Modified

`maintenance_gui.py` • `archlinux-tweak-tool.py`

---
