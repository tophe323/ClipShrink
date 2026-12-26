"""The app's two looks, light and dark, and which one to show.

Every colour the app draws comes from here, so switching the look changes all of them at once.
"Auto" follows Windows: Settings > Personalisation > Colours > Choose your app mode.

These are the values of the ORB design: warm neutrals, and one meaning per colour. Orange is what you
can click or where you are, green is good, red is an alert, yellow asks for attention."""

MODES = ("auto", "light", "dark")

# The menu is dark in both looks.
_MENU = {"rail": "#1d1d1b", "rail_text": "#e8e6df", "rail_muted": "#a3a198", "rail_hover": "rgba(255, 255, 255, 20)",
         "rail_on": "#c2570a", "rail_check": "#62d08d", "on_primary": "#ffffff"}

LIGHT = {
    **_MENU,
    "text": "#1d1d1b", "hint": "#63635e", "page": "#f6f5f1", "surface": "#ffffff", "line": "#e7e6e2",
    "fill": "rgba(120, 114, 94, 33)", "fill_hover": "rgba(120, 114, 94, 56)", "field": "#f0efeb", "segment": "#ffffff",
    "accent": "#a84a06", "primary": "#c2570a", "primary_hover": "#a84a06", "focus": "#ea7a17",
    "good": "#1a7045", "danger": "#c62f26", "danger_hover": "#a9271f",
    "disabled_text": "#a19e94", "row_hover": "#faf9f5", "selected": "#fdf1e4", "selected_text": "#1d1d1b",
    "menu": "#ffffff", "scroll": "#cfccc2", "scroll_hover": "#a9a69b",
    "box_border": "#8d8a80", "box_bg": "#ffffff", "box_on": "#c2570a",
    "track": "#eceae2", "bar_all": "#ea7a17", "bar_file": "#2a78d6",
    "note_bg": "#e1f3e7",
    "amber": "#6b5a12", "muted": "#63635e",
    "img_down": "down-light.svg", "img_up": "up-light.svg",
    "pill_warn": ("#f7edca", "#6b5a12"), "pill_good": ("#e1f3e7", "#1a7045"), "pill_busy": ("#e1edfb", "#1b4f8a"),
    "pill_bad": ("#fdecea", "#b4231c"), "pill_other": ("#eeede8", "#44443f"),
}

DARK = {
    **_MENU,
    "text": "#f5f3ec", "hint": "#aaa79d", "page": "#121211", "surface": "#222220", "line": "#363632",
    "fill": "rgba(240, 236, 222, 26)", "fill_hover": "rgba(240, 236, 222, 43)", "field": "#32322f", "segment": "#5b5a54",
    "accent": "#ffa14d", "primary": "#b9520a", "primary_hover": "#c9600f", "focus": "#f08a2c",
    "good": "#62d08d", "danger": "#c8372d", "danger_hover": "#d9463b",
    "disabled_text": "#6f6d66", "row_hover": "#2a2a27", "selected": "#3a2a1a", "selected_text": "#f5f3ec",
    "menu": "#2c2c29", "scroll": "#4a4943", "scroll_hover": "#6a6860",
    "box_border": "#8d8a80", "box_bg": "#222220", "box_on": "#b9520a",
    "track": "#3d3c37", "bar_all": "#f08a2c", "bar_file": "#3987e5",
    "note_bg": "#1b3826",
    "amber": "#f0d272", "muted": "#aaa79d",
    "img_down": "down-dark.svg", "img_up": "up-dark.svg",
    "pill_warn": ("#3d3414", "#f0d272"), "pill_good": ("#1b3826", "#62d08d"), "pill_busy": ("#1a3350", "#9cc8fa"),
    "pill_bad": ("#42201d", "#ff7a70"), "pill_other": ("#383733", "#d6d3c9"),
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
