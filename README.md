# Shutdown button for the Omarchy bar

A single power glyph (, U+F011) sits between the menu and workspaces. It uses the bar’s own font, colors and spacing, with the tooltip **Shut down now**. The original button is always visible. The optional hover module below reveals it when the pointer enters the bar instead.

![Shutdown button in the bar](preview.png)

**One click in immediate mode requests power-off without a confirmation dialog. Unsaved work can be lost.** The supplied `button.json` looks like the original but its action is `true` (do nothing). Leave that in place during setup and testing.

## Manual setup

Requires an Omarchy **Quickshell** bar with command entries in `shell.json` (not Waybar), and a bar font containing the power glyph, such as a Nerd Font. The real action requires systemd and permission to power off in the current session. No root access or policy changes are needed for the widget itself.

1. From this package directory set `cfg="${XDG_CONFIG_HOME:-$HOME/.config}/omarchy"`. Locate your active `shell.json`; if your version has no compatible `bar.layout.left` array, stop rather than replacing the file. Back it up: `cp -p -- "$cfg/shell.json" "$cfg/shell.json.before-shutdown-$(date +%Y%m%d-%H%M%S)"`.
2. In `bar.layout.left`, insert the **object** from `button.json` immediately after the `omarchy.menu` object and before `omarchy.workspaces`, using commas between objects. Do not replace the whole array or file. If `local.shutdown` already exists, do not duplicate it; check its action before touching the bar.
3. Validate: `python3 -m json.tool "$cfg/shell.json" >/dev/null`. If needed, reload just the shell with `omarchy-restart-shell`. Check placement and tooltip with the no-op action still set.

### Optional: show only while the pointer is over the bar

For a horizontal, full-width Omarchy bar. From the package directory run `mkdir -p "$cfg/bar/modules"` and `cp -n shutdown-hover.qml "$cfg/bar/modules/"` (stop and inspect any existing file with that name). Add this second object to the same `left` array, after the button:

```json
{"id": "shutdown-hover", "type": "qml"}
```

The module occupies no space and manages only `local.shutdown`; no `hoverOnly` flag or personal hover controller is needed. Validate and reload as above. Move the pointer onto the bar **away from the button** to reveal it, then off the bar to hide it. If your shell version has a different widget host or strip geometry the button may stay visible; remove the module entry to revert to the original always-visible style.

### Choose an action after testing

Change **only** the button’s `onClick` string. These are config values, not commands to run for testing.

| Mode | `onClick` value |
|---|---|
| Safe preview (default) | `true` |
| Ask first | `confirm-shutdown` |
| Immediate, matching original | `systemctl poweroff` |

For **Ask first**, install Zenity and place the included helper on the **bar’s** PATH, for example `install -Dm755 confirm-shutdown "$HOME/.local/bin/confirm-shutdown"` if that name is unused and that directory is on the bar’s PATH. Otherwise specify the installed helper’s absolute path as `onClick`. Optionally change the tooltip to `Shut down…`. Cancel, closing the dialog, or a missing dialog program sends no power request. For immediate mode no helper is required. Validate JSON after editing. **Do not click either armed configuration to verify installation.**

## Harmless tests

Run from the package directory, without installing anything:

```sh
python3 -m json.tool button.json >/dev/null
python3 test-confirm.py
QT_QPA_PLATFORM=offscreen QT_QUICK_BACKEND=software /usr/lib/qt6/bin/qmltestrunner -input tests
```

The Python test supplies fake `zenity` and `systemctl` executables on an isolated PATH. The Qt 6 Quick Test runner uses a simulated bar and pointer, not your desktop. Adjust its executable path if your distribution places it elsewhere.

## Uninstall

Remove only the `local.shutdown` entry and, if added, the `shutdown-hover` QML entry from `bar.layout.left`. If the button predated this installation, restore its backed-up entry instead. Validate and reload. Delete only the module and confirmation helper you installed for this package. Keep other modules and user settings; restore the entire backup only if no later edits need preserving.

## Prompt for an AI assistant

Set up the shutdown button from this folder on my Omarchy Quickshell bar. Read README.md first, check compatibility, and back up my current config. Merge only this widget after the menu; keep my theme, other widgets and unrelated settings. Start with the no-op action. Offer always-visible or the included bar-hover module and ask before enabling either confirmed or immediate shutdown. Never test a real shutdown or click an armed button. Run only the isolated tests, show the changed files and explain how to undo your edits.
