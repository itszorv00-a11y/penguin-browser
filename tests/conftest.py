import atexit
import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault(
    "QTWEBENGINE_CHROMIUM_FLAGS",
    "--no-sandbox --disable-gpu --disable-software-rasterizer --single-process",
)
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest


@pytest.fixture(scope="session")
def qapp():
    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import QApplication
    from penguin_browser.scheme import register_scheme

    register_scheme()
    QApplication.setAttribute(Qt.ApplicationAttribute.AA_ShareOpenGLContexts, True)
    app = QApplication.instance() or QApplication(["penguin-browser-test"])
    yield app


@pytest.fixture()
def state(tmp_path):
    from penguin_browser.storage import AppState, Bookmarks, History

    return AppState(bookmarks=Bookmarks(tmp_path / "bm.json"),
                    history=History(tmp_path / "hist.json"))


@pytest.fixture()
def window(qapp, state):
    from PySide6.QtWebEngineCore import QWebEngineProfile
    from penguin_browser.main_window import BrowserWindow

    win = BrowserWindow(QWebEngineProfile.defaultProfile(), state)
    win.resize(800, 600)
    yield win
    win.close()
    win.deleteLater()
    for _ in range(5):
        qapp.processEvents()


_session_status = {"code": 0}


def pytest_sessionfinish(session, exitstatus):
    _session_status["code"] = int(exitstatus)
    atexit.register(os._exit, int(exitstatus))
