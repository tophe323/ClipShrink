"""1.9.1: a discreet way to support the project, in the About column, that never gets in the way."""
from pathlib import Path
import pytest


@pytest.fixture
def win(workspace, qapp_instance):
    from clipshrink.ui import MainWindow
    w = MainWindow(db_path=workspace / "work" / "s.db", work_dir=workspace / "work" / "t")
    w.show()
    yield w
    w.set_language("en")
    w.close()


def test_buy_me_a_coffee_opens_ko_fi_in_the_browser(win, monkeypatch):
    from PySide6.QtGui import QDesktopServices
    from clipshrink import config
    assert config.KOFI_URL == "https://ko-fi.com/tophe323"
    opened = []
    monkeypatch.setattr(QDesktopServices, "openUrl", lambda u: opened.append(u.toString()) or True)
    assert win.coffee.text() == "Buy me a coffee"
    assert "support it with a coffee on Ko-fi" in win.about_text()
    win.coffee.click()
    assert opened == [config.KOFI_URL]


def test_the_coffee_button_is_only_in_the_about_column(win):
    from PySide6.QtWidgets import QPushButton
    found = [b for b in win.findChildren(QPushButton) if "coffee" in b.text().lower()]
    assert found == [win.coffee] and win.about_box.isAncestorOf(win.coffee)


def test_the_coffee_button_speaks_french(win):
    win.set_language("fr")
    assert win.coffee.text() == "Offrez-moi un café"
    assert "soutenir avec un café sur Ko-fi" in win.about_text()


def test_github_shows_the_ko_fi_link():
    root = Path(__file__).resolve().parents[1]
    assert (root / ".github" / "FUNDING.yml").read_text(encoding="utf-8").strip() == "ko_fi: tophe323"
    readme = (root / "README.md").read_text(encoding="utf-8")
    assert "[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/tophe323)" in readme


def test_version_is_1_9_1():
    from clipshrink import config
    root = Path(__file__).resolve().parents[1]
    iss = (root / "installer" / "clipshrink.iss").read_text(encoding="utf-8-sig")
    assert config.VERSION == "1.9.1" and "AppVersion=1.9.1\n" in iss
