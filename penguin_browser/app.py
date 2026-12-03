"""Application factory: scheme registration, shared state, window management."""
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtWidgets import QApplication
import PySide6.QtWebEngineWidgets  # noqa: F401  (must load before QApplication)
from PySide6.QtWebEngineCore import QWebEngineProfile

from . import APP_NAME, HOME_URL
from .main_window import BrowserWindow
from .mascot import PenguinWidget
from .scheme import register_scheme
from .storage import AppState
from .theme import stylesheet

_WINDOWS = []


def waddles_icon(size: int = 64) -> QIcon:
    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.transparent)
    PenguinWidget(size).render(pixmap)
    return QIcon(pixmap)


def create_app(argv=None) -> QApplication:
    register_scheme()
    QApplication.setAttribute(Qt.ApplicationAttribute.AA_ShareOpenGLContexts, True)
    args = list(argv if argv is not None else sys.argv)
    app = QApplication(args)
    app.setApplicationName(APP_NAME)
    app.setWindowIcon(waddles_icon())
    app.setStyleSheet(stylesheet())
    return app


def app_state() -> AppState:
    global _STATE
    try:
        return _STATE
    except NameError:
        _STATE = AppState()
        return _STATE


def open_window(incognito: bool = False) -> BrowserWindow:
    app = QApplication.instance()
    state = app_state()
    if incognito:
        profile = QWebEngineProfile(app)
        win = BrowserWindow(profile, state, incognito=True)
    else:
        win = BrowserWindow(QWebEngineProfile.defaultProfile(), state)
    _WINDOWS.append(win)
    win.destroyed.connect(lambda: _WINDOWS.remove(win) if win in _WINDOWS else None)
    win.show()
    return win


def create_window(app: QApplication) -> BrowserWindow:
    return open_window(incognito=False)


def main(argv=None) -> int:
    app = create_app(argv)
    args = list(argv if argv is not None else sys.argv[1:])
    start_url = args[0] if args else HOME_URL
    win = open_window(incognito=False)
    if start_url != HOME_URL:
        win.navigate(start_url)
    return app.exec()
