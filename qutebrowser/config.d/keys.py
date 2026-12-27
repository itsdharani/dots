"""Conventional browser shortcuts plus three small display toggles."""

# Use the same browser shortcuts whether the page or Qutebrowser has focus.
_browser_bindings = {
    "<Ctrl-T>": "open -t",
    "<Ctrl-W>": "tab-close",
    "<Ctrl-Shift-T>": "undo",
    "<Ctrl-N>": "open -w",
    "<Ctrl-Shift-N>": "open -p",
    "<Ctrl-L>": "cmd-set-text -s :open",
    "<Ctrl-,>": "set",
    "<Ctrl-H>": "history",
    "<Ctrl-R>": "reload",
    "<Ctrl-Shift-R>": "reload -f",
    "<Ctrl-F>": "cmd-set-text /",
    "<Ctrl-Tab>": "tab-next",
    "<Ctrl-Shift-Tab>": "tab-prev",
    "<Alt-Left>": "back",
    "<Alt-Right>": "forward",
    "<Ctrl-+>": "zoom-in",
    "<Ctrl-Shift-=>": "zoom-in",
    "<Ctrl-->": "zoom-out",
    "<Ctrl-0>": "zoom 100%",
}

for _mode in ("normal", "insert"):
    for _key, _command in _browser_bindings.items():
        config.bind(_key, _command, mode=_mode)

# Comma, then a letter, toggles the less common display options.
config.bind(",t", "config-cycle tabs.show always never")
config.bind(",d", "config-cycle colors.webpage.darkmode.enabled true false")
config.bind(",s", "config-cycle statusbar.show always never")
