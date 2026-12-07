"""1.10: light, dark or the same as Windows, chosen in Settings, and the step called See the savings."""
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


def test_the_dark_look_uses_the_mockup_colours():
    from clipshrink import theme
    d = theme.DARK
    assert (d["page"], d["surface"], d["border"], d["text"], d["hint"]) == ("#18181b", "#27272a", "#3f3f46", "#f4f4f5", "#a1a1aa")
    assert (d["big"], d["primary"], d["danger"], d["selected"]) == ("#34d399", "#059669", "#dc2626", "#064e3b")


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
    assert "background: #18181b" in win.styleSheet()
    assert qapp_instance.palette().color(QPalette.Window).name() == "#18181b"
    assert settings.load(win.db_path).theme == "dark"
    win.theme_box.setCurrentIndex(win.theme_box.findData("light"))
    assert "background: #f7f8fa" in win.styleSheet() and theme.name() == "light"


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
    assert theme.name() == "dark" and "background: #18181b" in win.styleSheet()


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


def test_version_is_1_10():
    from pathlib import Path
    from clipshrink import config
    root = Path(__file__).resolve().parents[1]
    iss = (root / "installer" / "clipshrink.iss").read_text(encoding="utf-8-sig")
    assert config.VERSION == "1.10" and "AppVersion=1.10\n" in iss
