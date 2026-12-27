"""Dusty rose, charcoal, and translucent native Qutebrowser surfaces."""

# Edit these alpha values to tune the frosted surfaces. Set an alpha to 255
# for a solid fallback. Text colors remain fully opaque for legibility.
BASE = "#19171C"
SURFACE = "#241E26"
INACTIVE = "#302730"
MAUVE = "#825B70"
ROSE = "#C48B9F"
TEXT = "#E7CCD4"
MUTED_TEXT = "#A58C99"

BASE_ALPHA = 209       # about 82% opacity
SURFACE_ALPHA = 212    # about 83% opacity
INACTIVE_ALPHA = 204   # about 80% opacity
ACTIVE_ALPHA = 240     # about 94% opacity
BORDER_ALPHA = 150     # thin, quiet accent borders


def rgba(color, alpha):
    """Return a Qt stylesheet color using an 8-bit alpha value."""
    red = int(color[1:3], 16)
    green = int(color[3:5], 16)
    blue = int(color[5:7], 16)
    return f"rgba({red}, {green}, {blue}, {alpha})"


base_glass = rgba(BASE, BASE_ALPHA)
surface_glass = rgba(SURFACE, SURFACE_ALPHA)
inactive_glass = rgba(INACTIVE, INACTIVE_ALPHA)
active_glass = rgba(ROSE, ACTIVE_ALPHA)
accent_border = rgba(ROSE, BORDER_ALPHA)

# Tabs: short, even rows; rose active state; muted inactive states.
c.colors.tabs.bar.bg = base_glass
c.colors.tabs.odd.fg = MUTED_TEXT
c.colors.tabs.odd.bg = inactive_glass
c.colors.tabs.even.fg = MUTED_TEXT
c.colors.tabs.even.bg = inactive_glass
c.colors.tabs.selected.odd.fg = BASE
c.colors.tabs.selected.odd.bg = active_glass
c.colors.tabs.selected.even.fg = BASE
c.colors.tabs.selected.even.bg = active_glass
c.colors.tabs.pinned.odd.fg = TEXT
c.colors.tabs.pinned.odd.bg = surface_glass
c.colors.tabs.pinned.even.fg = TEXT
c.colors.tabs.pinned.even.bg = surface_glass
c.colors.tabs.pinned.selected.odd.fg = BASE
c.colors.tabs.pinned.selected.odd.bg = active_glass
c.colors.tabs.pinned.selected.even.fg = BASE
c.colors.tabs.pinned.selected.even.bg = active_glass
c.colors.tabs.indicator.start = ROSE
c.colors.tabs.indicator.stop = MAUVE
c.colors.tabs.indicator.error = MAUVE

# Completion menu and selected row.
c.colors.completion.fg = [TEXT, MUTED_TEXT, TEXT]
c.colors.completion.odd.bg = surface_glass
c.colors.completion.even.bg = inactive_glass
c.colors.completion.category.fg = ROSE
c.colors.completion.category.bg = base_glass
c.colors.completion.category.border.top = accent_border
c.colors.completion.category.border.bottom = accent_border
c.colors.completion.item.selected.fg = TEXT
c.colors.completion.item.selected.bg = rgba(MAUVE, ACTIVE_ALPHA)
c.colors.completion.item.selected.border.top = accent_border
c.colors.completion.item.selected.border.bottom = accent_border
c.colors.completion.item.selected.match.fg = ROSE
c.colors.completion.match.fg = ROSE
c.colors.completion.scrollbar.fg = MAUVE
c.colors.completion.scrollbar.bg = base_glass

# Link hints are readable at a glance, with a muted rose chip and dark text.
c.colors.hints.fg = BASE
c.colors.hints.bg = active_glass
c.colors.hints.match.fg = MAUVE
c.hints.border = f"1px solid {accent_border}"

# Key hints, menus, and tooltips.
c.colors.keyhint.fg = TEXT
c.colors.keyhint.suffix.fg = ROSE
c.colors.keyhint.bg = base_glass
c.colors.contextmenu.menu.bg = surface_glass
c.colors.contextmenu.menu.fg = TEXT
c.colors.contextmenu.selected.bg = rgba(MAUVE, ACTIVE_ALPHA)
c.colors.contextmenu.selected.fg = TEXT
c.colors.contextmenu.disabled.bg = inactive_glass
c.colors.contextmenu.disabled.fg = MUTED_TEXT
c.colors.tooltip.bg = surface_glass
c.colors.tooltip.fg = TEXT

# Download progress uses the same accent family without bright status colors.
c.colors.downloads.bar.bg = base_glass
c.colors.downloads.start.fg = BASE
c.colors.downloads.start.bg = ROSE
c.colors.downloads.stop.fg = BASE
c.colors.downloads.stop.bg = MAUVE
c.colors.downloads.error.fg = TEXT
c.colors.downloads.error.bg = MAUVE

# Prompts and notifications use thin accent borders and opaque text.
c.colors.prompts.fg = TEXT
c.colors.prompts.bg = surface_glass
c.colors.prompts.border = f"1px solid {accent_border}"
c.colors.prompts.selected.fg = TEXT
c.colors.prompts.selected.bg = rgba(MAUVE, ACTIVE_ALPHA)

c.colors.messages.info.fg = TEXT
c.colors.messages.info.bg = surface_glass
c.colors.messages.info.border = accent_border
c.colors.messages.warning.fg = TEXT
c.colors.messages.warning.bg = surface_glass
c.colors.messages.warning.border = accent_border
c.colors.messages.error.fg = TEXT
c.colors.messages.error.bg = rgba(MAUVE, ACTIVE_ALPHA)
c.colors.messages.error.border = ROSE

# Each Vim mode has its own quiet color so the status bar doubles as a mode cue.
c.colors.statusbar.normal.fg = TEXT
c.colors.statusbar.normal.bg = base_glass
c.colors.statusbar.insert.fg = TEXT
c.colors.statusbar.insert.bg = rgba(MAUVE, ACTIVE_ALPHA)
c.colors.statusbar.command.fg = BASE
c.colors.statusbar.command.bg = active_glass
c.colors.statusbar.command.private.fg = TEXT
c.colors.statusbar.command.private.bg = rgba(MAUVE, ACTIVE_ALPHA)
c.colors.statusbar.caret.fg = TEXT
c.colors.statusbar.caret.bg = rgba(MAUVE, ACTIVE_ALPHA)
c.colors.statusbar.caret.selection.fg = BASE
c.colors.statusbar.caret.selection.bg = active_glass
c.colors.statusbar.passthrough.fg = TEXT
c.colors.statusbar.passthrough.bg = rgba(MAUVE, ACTIVE_ALPHA)
c.colors.statusbar.private.fg = TEXT
c.colors.statusbar.private.bg = inactive_glass
c.colors.statusbar.progress.bg = ROSE
c.colors.statusbar.url.fg = TEXT
c.colors.statusbar.url.error.fg = ROSE
c.colors.statusbar.url.hover.fg = ROSE
c.colors.statusbar.url.success.http.fg = MUTED_TEXT
c.colors.statusbar.url.success.https.fg = TEXT
c.colors.statusbar.url.warn.fg = ROSE

# Keep the WebEngine page backdrop fully transparent so the compositor can
# show through the start page. Semi-transparent webpage.bg colors crash this
# QtWebEngine build during renderer startup; the HTML page draws its own 82%
# surface and ordinary sites still supply their own page background.
c.colors.webpage.bg = "transparent"
