"""Light, dark or the same as Windows, chosen in Settings, and the step called See the savings."""
import re
import pytest


@pytest.fixture
def win(workspace, qapp_instance):
    from clipshrink.ui import MainWindow, apply_theme
    w = MainWindow(db_path=workspace / "work" / "s.db", work_dir=workspace / "work" / "t")
    w.show()
    yield w
    w.set_language("en")
    w.close()
    apply_theme(qapp_instance, "light")


def test_both_looks_name_every_colour_the_app_uses():
    from clipshrink import theme, ui
    assert set(theme.LIGHT) == set(theme.DARK)
    used = set(re.findall(r"@([a-z_]+)", ui.STYLE))
    assert used <= set(theme.LIGHT), used - set(theme.LIGHT)
    for look in ("light", "dark"):
        theme.use(look)
        assert "@" not in ui.stylesheet()
    theme.use("light")


def test_both_looks_use_the_orb_colours():
    from clipshrink import theme
    pick = lambda d: [d[k] for k in ("page", "surface", "text", "hint", "accent", "primary", "good", "rail")]
    assert pick(theme.LIGHT) == ["#f6f5f1", "#ffffff", "#1d1d1b", "#63635e", "#a84a06", "#c2570a", "#1a7045", "#1d1d1b"]
    assert pick(theme.DARK) == ["#121211", "#222220", "#f5f3ec", "#aaa79d", "#ffa14d", "#b9520a", "#62d08d", "#1d1d1b"]


def test_same_as_windows_follows_windows(monkeypatch):
    from clipshrink import theme
    assert theme.resolve("auto") == "light"
    monkeypatch.setattr(theme, "windows_is_dark", lambda: True)
    assert theme.resolve("auto") == "dark"
    assert theme.resolve("light") == "light" and theme.resolve("nonsense") == "light"


def test_the_choice_is_saved_and_a_bad_value_means_same_as_windows(workspace):
    import json
    from clipshrink import settings
    db = workspace / "work" / "s.db"
    assert settings.load(db).theme == "auto"
    s = settings.load(db)
    s.theme = "dark"
    settings.save(db, s)
    assert settings.load(db).theme == "dark"
    settings.path_for(db).write_text(json.dumps({"theme": "purple"}), encoding="utf-8")
    assert settings.load(db).theme == "auto"


def test_dark_changes_everything_on_screen_at_once(win, qapp_instance):
    from PySide6.QtGui import QPalette
    from clipshrink import settings, theme
    win.theme_box.setCurrentIndex(win.theme_box.findData("dark"))
    assert theme.name() == "dark" and win.settings.theme == "dark"
    assert "background: #121211" in win.styleSheet()
    assert qapp_instance.palette().color(QPalette.Window).name() == "#121211"
    assert settings.load(win.db_path).theme == "dark"
    win.theme_box.setCurrentIndex(win.theme_box.findData("light"))
    assert "background: #f6f5f1" in win.styleSheet() and theme.name() == "light"


def test_warning_colours_follow_the_look(win):
    from PySide6.QtWidgets import QTableWidgetItem
    from clipshrink import theme, ui
    item = ui.tone(QTableWidgetItem("⚠ 93"), "amber")
    win.scan_table.setRowCount(1)
    win.scan_table.setItem(0, 1, item)
    assert item.foreground().color().name() == theme.LIGHT["amber"]
    win.set_theme("dark")
    assert win.scan_table.item(0, 1).foreground().color().name() == theme.DARK["amber"]
    assert ui.pill_colours("Ready") == theme.DARK["pill_good"]


def test_a_windows_switch_shows_without_a_restart(win, monkeypatch):
    from clipshrink import theme
    assert win.settings.theme == "auto" and theme.name() == "light"
    monkeypatch.setattr(theme, "windows_is_dark", lambda: True)
    win._follow_windows()
    assert theme.name() == "dark" and "background: #121211" in win.styleSheet()


def test_back_to_the_defaults_keeps_the_look(win):
    win.set_theme("dark")
    win._reset_settings()
    assert win.settings.theme == "dark"


def test_the_look_is_translated(win):
    win.set_language("fr")
    assert [win.theme_box.itemText(i) for i in range(3)] == ["Comme Windows", "Clair", "Sombre"]


def test_step_two_is_see_the_savings(win):
    assert win.steps[1].text() == "2  See the savings"
    assert win.to_estimate.text() == "Next: see the savings  →"
