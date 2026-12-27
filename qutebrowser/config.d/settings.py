"""Behavior, fonts, search, and layout settings."""

# The local start page is also used when opening a new tab without a URL.
_start_page = (config.configdir / "start" / "index.html").resolve().as_uri()
c.url.start_pages = [_start_page]
c.url.default_page = _start_page

# Short aliases are available from the address bar, e.g. `gh qutebrowser` or
# `arch pacman`. DEFAULT is used for ordinary searches.
c.url.searchengines = {
    "DEFAULT": "https://duckduckgo.com/?q={}",
    "g": "https://www.google.com/search?q={}",
    "gh": "https://github.com/search?q={}&type=repositories",
    "code": "https://grep.app/search?q={}",
    "py": "https://docs.python.org/3/search.html?q={}&check_keywords=yes&area=default",
    "mdn": "https://developer.mozilla.org/en-US/search?q={}",
    "so": "https://stackoverflow.com/search?q={}",
    "arch": "https://wiki.archlinux.org/title/Special:Search?search={}",
    "pkg": "https://archlinux.org/packages/?q={}",
    "yt": "https://www.youtube.com/results?search_query={}",
    "lc": "https://leetcode.com/problemset/?search={}",
    "wiki": "https://en.wikipedia.org/w/index.php?search={}",
}

# Keep the standard dark color-scheme hint for sites that support it, and use
# Qutebrowser's WebEngine darkening for pages that do not.
c.colors.webpage.preferred_color_scheme = "dark"
c.colors.webpage.darkmode.enabled = True
c.colors.webpage.darkmode.algorithm = "lightness-cielab"

# Auto chooses the ABP blocker when its optional module is installed and falls
# back to the built-in hosts blocker otherwise.
c.content.blocking.enabled = True
c.content.blocking.method = "auto"

# Keep and restore a named session when Qutebrowser exits and starts again.
c.auto_save.session = True
c.session.default_name = "main"
c.session.lazy_restore = True

# Make focused sign-in fields accept typing like a conventional browser.
c.input.insert_mode.auto_enter = True
c.input.insert_mode.auto_load = True

# Compact, readable chrome. The app's tab bar stays visible, while completion
# only appears when requested by a command or URL prompt.
c.tabs.position = "top"
c.tabs.show = "always"
c.tabs.favicons.show = "never"
c.tabs.padding = {"top": 3, "bottom": 3, "left": 8, "right": 8}
c.tabs.min_width = 88
c.tabs.max_width = 220
c.tabs.indicator.width = 2
c.tabs.title.format = "{index}: {current_title}"

c.statusbar.position = "bottom"
c.statusbar.show = "always"
c.statusbar.padding = {"top": 2, "bottom": 2, "left": 5, "right": 5}
c.statusbar.widgets = [
    "keypress",
    "search_match",
    "url",
    "scroll",
    "history",
    "tabs",
    "progress",
]

c.completion.show = "auto"
c.completion.height = "36%"
c.completion.shrink = True
c.completion.scrollbar.width = 5

# These native widgets expose radius settings; setting them to zero keeps the
# prompts, link hints, and key hint box square.
c.prompt.radius = 0
c.hints.radius = 0
c.keyhint.radius = 0

# Qutebrowser's own transparent window background lets alpha colors in its
# chrome and local start page reveal the compositor backdrop.
c.window.transparent = True

# Prefer a pixel-style UI face when installed, with readable local fallbacks.
c.fonts.default_family = [
    "Cozette",
    "Terminus",
    "GohuFont",
    "JetBrains Mono",
    "DejaVu Sans Mono",
    "monospace",
]
c.fonts.default_size = "10pt"
c.fonts.tabs.selected = "bold 9pt default_family"
c.fonts.tabs.unselected = "9pt default_family"
c.fonts.statusbar = "9pt default_family"
c.fonts.completion.entry = "9pt default_family"
c.fonts.completion.category = "bold 9pt default_family"
c.fonts.hints = "bold 9pt default_family"
c.fonts.keyhint = "9pt default_family"
c.fonts.prompts = "9pt default_family"
c.fonts.downloads = "9pt default_family"
c.fonts.messages.error = "9pt default_family"
c.fonts.messages.info = "9pt default_family"
c.fonts.messages.warning = "9pt default_family"

# Use the installed, legible mono face for code blocks while leaving normal
# website typography alone.
c.fonts.web.family.fixed = "JetBrains Mono"
