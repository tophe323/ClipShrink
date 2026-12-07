"""The app's two looks, light and dark, and which one to show.

Every colour the app draws comes from here, so switching the look changes all of them at once.
"Auto" follows Windows: Settings > Personalisation > Colours > Choose your app mode."""

MODES = ("auto", "light", "dark")

LIGHT = {
    "text": "#1f2933", "page": "#f7f8fa", "surface": "#ffffff", "table": "#ffffff", "header": "#ffffff", "border": "#e3e7ec", "control_border": "#cdd4db",
    "row_line": "#f0f2f5", "hover": "#eef1f4", "row_hover": "#f6f8fa", "hint": "#52606d", "stat_title": "#3e4c59",
    "big": "#0b6e4f", "good": "#0b7a55",
    "primary": "#0b6e4f", "primary_hover": "#095c42", "primary_off": "#b6c9c2", "on_primary": "#ffffff",
    "next": "#16202b", "next_hover": "#2c3a48", "next_off": "#b8c0c8",
    "danger": "#b42318", "danger_off": "#e0bdb9",
    "disabled_bg": "#f0f1f3", "disabled_text": "#a0a8b0",
    "selected": "#bfe3d4", "selected_text": "#1f2933", "view_on": "#dcefe7",
    "box_border": "#52606d", "box_bg": "#ffffff", "box_on": "#0b6e4f",
    "bar": "#2fa37c", "green_track": "#dcefe7", "green_bar": "#0f9d6f", "blue_track": "#e1ebfa", "blue_bar": "#4a90e2",
    "note_bg": "#eaf6f0", "note_border": "#b9dfcc",
    "amber": "#b45309", "muted": "#7b8794", "placeholder": "#7b8794",
    "rail": "#16202b",
    "pill_warn": ("#fdecc8", "#92400e"), "pill_good": ("#d7f0e4", "#0b6e4f"), "pill_busy": ("#dbeafe", "#1d4ed8"),
    "pill_bad": ("#fde2df", "#b42318"), "pill_other": ("#e8ebef", "#4b5563"),
}

# From the owner's mockup: zinc greys, off-white text, emerald for what's good.
DARK = {
    "text": "#f4f4f5", "page": "#18181b", "surface": "#27272a", "table": "#18181b", "header": "#27272a", "border": "#3f3f46", "control_border": "#3f3f46",
    "row_line": "#27272a", "hover": "#3f3f46", "row_hover": "#27272a", "hint": "#a1a1aa", "stat_title": "#a1a1aa",
    "big": "#34d399", "good": "#34d399",
    "primary": "#059669", "primary_hover": "#047857", "primary_off": "#27272a", "on_primary": "#ffffff",
    "next": "#3f3f46", "next_hover": "#52525b", "next_off": "#27272a",
    "danger": "#dc2626", "danger_off": "#27272a",
    "disabled_bg": "#18181b", "disabled_text": "#52525b",
    "selected": "#064e3b", "selected_text": "#f4f4f5", "view_on": "#064e3b",
    "box_border": "#52525b", "box_bg": "#18181b", "box_on": "#059669",
    "bar": "#10b981", "green_track": "#064e3b", "green_bar": "#10b981", "blue_track": "#1e3a5f", "blue_bar": "#60a5fa",
    "note_bg": "#052e22", "note_border": "#065f46",
    "amber": "#fbbf24", "muted": "#71717a", "placeholder": "#71717a",
    "rail": "#1a2332",
    "pill_warn": ("#451a03", "#fbbf24"), "pill_good": ("#064e3b", "#6ee7b7"), "pill_busy": ("#1e3a8a", "#93c5fd"),
    "pill_bad": ("#450a0a", "#fca5a5"), "pill_other": ("#3f3f46", "#d4d4d8"),
}

_current = dict(LIGHT)
_name = "light"


def windows_is_dark():
    """True when Windows asks apps to use their dark mode."""
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize") as key:
            return winreg.QueryValueEx(key, "AppsUseLightTheme")[0] == 0
    except (OSError, ImportError):
        return False


def resolve(mode):
    """The look a setting means right now: "light" or "dark"."""
    if mode == "auto":
        return "dark" if windows_is_dark() else "light"
    return mode if mode in ("light", "dark") else "light"


def use(mode):
    """Makes every colour below follow mode. Returns "light" or "dark"."""
    global _name
    _name = resolve(mode)
    _current.clear()
    _current.update(DARK if _name == "dark" else LIGHT)
    return _name


def name():
    return _name


def c(key):
    """One colour of the look in use."""
    return _current[key]
