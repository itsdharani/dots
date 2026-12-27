"""Entry point for the local, modular Qutebrowser setup."""

# Keep settings saved from Qutebrowser's GUI available, then apply this
# configuration as the final word.
config.load_autoconfig()

for _part in ("settings.py", "theme.py", "keys.py"):
    config.source(str(config.configdir / "config.d" / _part))
