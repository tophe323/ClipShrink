"""1.11: the new look. Readable in both looks, one obvious button at a time, and a menu that shows where you are."""
import re
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def win(workspace, qapp_instance):
    from clipshrink.ui import MainWindow, apply_theme
    w = MainWindow(db_path=workspace / "work" / "s.db", work_dir=workspace / "work" / "t")
    w.show()
    yield w
    w.set_language("en")
    w.close()
    apply_theme(qapp_instance, "light")


def _scanned(w, folder="D:/Videos"):
    from clipshrink.scan import MediaInfo, ScanResult
    f = MediaInfo(path=f"{folder}/x.mp4", size=10**8, mtime_ns=1, codec="h264", width=1920, height=1080, fps=30.0,
                  duration=5.0, frames=150, video_bytes=9 * 10**7)
    w._show_scan(ScanResult(h264=[f]))
    return f


def _contrast(a, b):
    def light(c):
        parts = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in parts]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    hi, lo = sorted((light(a), light(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


@pytest.mark.parametrize("look", ["LIGHT", "DARK"])
def test_text_is_readable_in_both_looks(look):
    from clipshrink import theme
    d = getattr(theme, look)
    pairs = [(d[t], d[b]) for t in ("text", "hint", "accent", "good", "amber", "muted") for b in ("page", "surface", "selected")]
    pairs += [(d["on_primary"], d[b]) for b in ("primary", "danger", "rail_on")]
    pairs += [(d["rail_text"], d["rail"]), (d["rail_muted"], d["rail"]), (d["text"], d["note_bg"]), (d["text"], d["field"])]
    pairs += [d[k] for k in d if k.startswith("pill_")]
    assert [(a, b, round(_contrast(a, b), 2)) for a, b in pairs if _contrast(a, b) < 4.5] == []


def test_every_picture_of_the_stylesheet_exists_and_is_in_the_build():
    from clipshrink import theme, ui
    for look in ("light", "dark"):
        theme.use(look)
        files = re.findall(r'url\("([^"]+)"\)', ui.stylesheet())
        assert len(files) >= 4 and all(Path(f).is_file() for f in files), files
    theme.use("light")
    assert "assets\\ui;assets\\ui" in (ROOT / "build.bat").read_text(encoding="utf-8")


def test_every_icon_draws_something(qapp_instance):
    from clipshrink import icons
    for name in icons.PATHS:
        img = icons.pixmap(name, "#c2570a").toImage()
        inked = sum(img.pixelColor(x, y).alpha() > 128 for x in range(img.width()) for y in range(img.height()))
        assert inked > 40, name


def test_a_ticked_box_in_settings_shows_a_tick(win):
    win.go(4)
    box = win.show_welcome_box
    box.setChecked(True)
    img = box.grab().toImage()
    colours = {img.pixelColor(x, y).name() for x in range(24) for y in range(img.height())}
    assert "#c2570a" in colours and "#ffffff" in colours


def test_one_filled_button_at_a_time_on_the_first_two_steps(win):
    from clipshrink.estimate import Estimate
    assert win.pick_btn.objectName() == "primary" and not win.to_estimate.isEnabled()
    _scanned(win)
    assert win.pick_btn.objectName() == "" and win.to_estimate.isEnabled()
    win.go(1)
    assert win.est_btn.objectName() == "primary" and not win.to_convert.isEnabled()
    win._estimate_done(Estimate(10**8, 6 * 10**7, 5 * 10**7, 7 * 10**7, 60, "x265", [], 1))
    assert win.est_btn.objectName() == "" and win.to_convert.isEnabled()
    win.scan_table.item(0, 0).setCheckState(__import__("PySide6.QtCore", fromlist=["Qt"]).Qt.Unchecked)
    assert win.pick_btn.objectName() == "primary" and win.est_btn.objectName() == "primary"


def test_the_menu_shows_where_you_are(win):
    states = lambda: [r.property("state") for r in win.step_rows]
    win.go(1)
    assert states() == ["done", "on", "off", "off"] and not win.settings_btn.isChecked()
    win.settings_btn.click()
    assert states() == ["done", "here", "off", "off"] and win.settings_btn.isChecked()
    win.settings_btn.click()        # clicking it again stays there, still marked
    assert win.stack.currentIndex() == 4 and win.settings_btn.isChecked()
    win.step_rows[1].clicked.emit()
    assert states() == ["done", "on", "off", "off"] and not win.settings_btn.isChecked()


def test_attention_box_only_when_something_needs_it(win, workspace):
    from clipshrink import db
    db.save(win.db_path, db.Record(source="C:/v/a.mp4", status="verified", source_size=100, output_size=40, vmaf_mean=97.0, vmaf_p1=93.0))
    win.go(3)
    assert win.problems.isHidden() and win.problem_title.isHidden()
    db.save(win.db_path, db.Record(source="C:/v/b.mp4", status="failed", source_size=100, reason="x"))
    win.refresh_review()
    assert not win.problems.isHidden() and "b.mp4" in win.problems.toPlainText()


MEASURE = """
import json, sys
from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication
from clipshrink import db, i18n
from clipshrink.ui import MainWindow
app = QApplication([])
work = Path(sys.argv[1])
db.save(work / "s.db", db.Record(source="C:/v/a.mp4", status="verified", source_size=5 * 10**11, output_size=10**9, vmaf_mean=97.0, vmaf_p1=93.0))
w = MainWindow(work / "s.db", work / "t")
w._offer_resume = lambda: None
w.setAttribute(Qt.WA_DontShowOnScreen)
w.show()
out = {}
for code in i18n.LANGUAGES:
    w.set_language(code)
    for page in range(6):
        w.go(page)
        app.processEvents()
        out[f"{code} {page}"] = w.minimumSizeHint().width()
print(json.dumps(out), flush=True)
w.close()
"""


def test_long_translations_do_not_stretch_the_window(tmp_path):
    """Measured with the real Windows fonts, in a window that is never shown: the test display has none."""
    import json, os, subprocess, sys
    r = subprocess.run([sys.executable, "-c", MEASURE, str(tmp_path)], cwd=ROOT, capture_output=True, text=True, timeout=60,
                       env={**os.environ, "QT_QPA_PLATFORM": "windows"})
    widths = json.loads(r.stdout.strip().splitlines()[-1])
    assert len(widths) == 42 and {k: v for k, v in widths.items() if v > 1360} == {}


PLAYER_WINDOWS = """
import sys
sys.path.insert(0, "tests")
from PySide6.QtWidgets import QApplication
from clipshrink import db, ui
from test_version_1_5 import FakePlayer
ui.SideBySidePlayer = type("Fake", (FakePlayer,), {"window": lambda self: (480, 540, 0, 0), "seek": lambda self, t: None})
app = QApplication([])
for _ in range(4):
    w = ui.PlayerWindow(None, db.Record(source="a.mp4", output="b.mp4", vmaf_mean=97.0, vmaf_p1=93.0))
    w.show()
    w.begin()
    w.view_btns[4].click()
    app.processEvents()
    w.close()
print("closed", flush=True)
"""


def test_the_app_ends_cleanly_after_side_by_side():
    """The zoom buttons once sat in a strip without a window, which crashed about half the exits."""
    import os, subprocess, sys
    runs = [subprocess.Popen([sys.executable, "-c", PLAYER_WINDOWS], cwd=ROOT, stdout=subprocess.PIPE, text=True,
                             env={**os.environ, "QT_QPA_PLATFORM": "offscreen"}) for _ in range(24)]
    out = [(p.communicate(timeout=60)[0].strip(), p.returncode) for p in runs]
    assert out == [("closed", 0)] * 24


def test_version_is_1_11():
    from clipshrink import config
    iss = (ROOT / "installer" / "clipshrink.iss").read_text(encoding="utf-8-sig")
    assert config.VERSION == "1.11" and "AppVersion=1.11\n" in iss
