"""Main browser window v2: tabs, icons, bookmarks, history, find, zoom, downloads."""
from PySide6.QtCore import QTimer, QUrl
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import (QLabel, QMainWindow, QMenu,
                               QMessageBox, QStackedWidget, QTabBar,
                               QVBoxLayout, QWidget)
from PySide6.QtWebEngineCore import QWebEnginePage
from PySide6.QtWebEngineWidgets import QWebEngineView

from . import HOME_URL, __version__
from .findbar import FindBar
from .scheme import PenguinSchemeHandler
from .theme import stylesheet
from .toolbar import Toolbar
from .url_utils import normalize_input

INCOCNITO_SUFFIX = " 🕶"


class BrowserWindow(QMainWindow):
    _installed_profiles = set()
    _downloads_connected = set()

    def __init__(self, profile, state, incognito: bool = False, parent=None):
        super().__init__(parent)
        self.profile = profile
        self.state = state
        self.incognito = incognito
        self.setWindowTitle("Penguin Browser" + (INCOCNITO_SUFFIX if incognito else ""))
        self.resize(1100, 720)

        self.handler = PenguinSchemeHandler(
            state, lambda q: normalize_input(q) if q else HOME_URL, self)
        if profile not in BrowserWindow._installed_profiles:
            profile.installUrlSchemeHandler(b"penguin", self.handler)
            BrowserWindow._installed_profiles.add(profile)
        if profile not in BrowserWindow._downloads_connected:
            profile.downloadRequested.connect(self._on_download_requested)
            BrowserWindow._downloads_connected.add(profile)

        central = QWidget()
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.toolbar = Toolbar()
        layout.addWidget(self.toolbar)

        self.tab_bar = QTabBar()
        self.tab_bar.setObjectName("TabBar")
        self.tab_bar.setTabsClosable(True)
        self.tab_bar.setExpanding(False)
        self.tab_bar.setMovable(True)
        self.tab_bar.setUsesScrollButtons(True)
        self.tab_bar.currentChanged.connect(self._on_tab_changed)
        self.tab_bar.tabCloseRequested.connect(self.close_tab)
        layout.addWidget(self.tab_bar)

        self.find_bar = FindBar()
        layout.addWidget(self.find_bar)

        self.stack = QStackedWidget()
        layout.addWidget(self.stack, 1)
        self.setCentralWidget(central)

        self.status = QLabel(self)
        self.statusBar().addWidget(self.status, 1)

        self.toolbar.url_submitted.connect(self.navigate)
        self.toolbar.back_clicked.connect(lambda: self.view().back())
        self.toolbar.forward_clicked.connect(lambda: self.view().forward())
        self.toolbar.reload_clicked.connect(self._reload_or_stop)
        self.toolbar.home_clicked.connect(lambda: self.navigate(HOME_URL))
        self.toolbar.star_clicked.connect(self._toggle_bookmark)
        self.toolbar.menu_requested.connect(self._build_menu)

        self.find_bar.find_requested.connect(self._find_in_page)
        self.find_bar.closed.connect(lambda: self.view().page().findText(""))

        self._shortcuts()
        self.setStyleSheet(stylesheet())
        self._pending_loads = {}

        self.new_tab(HOME_URL, make_current=True)

    def _shortcuts(self) -> None:
        sc = (
            ("New Tab", "Ctrl+T", lambda: self.new_tab(HOME_URL, True)),
            ("Close Tab", "Ctrl+W", self.close_current_tab),
            ("Focus Bar", "Ctrl+L", self._focus_url_bar),
            ("Home", "Ctrl+H", lambda: self.navigate(HOME_URL)),
            ("Find", "Ctrl+F", self.find_bar.open_bar),
            ("Bookmark", "Ctrl+D", self._toggle_bookmark),
            ("Zoom In", "Ctrl++", lambda: self._zoom(0.1)),
            ("Zoom Out", "Ctrl+-", lambda: self._zoom(-0.1)),
            ("Zoom Reset", "Ctrl+0", lambda: self._zoom(reset=True)),
            ("Reload", "F5", self._reload_or_stop),
        )
        for name, key, slot in sc:
            a = QAction(self)
            a.setText(name)
            a.setShortcut(QKeySequence(key))
            a.triggered.connect(slot)
            self.addAction(a)

    def view(self) -> QWebEngineView:
        return self.stack.currentWidget()

    def toast(self, text: str) -> None:
        self.status.setText(text)
        self.statusBar().show()

    def new_tab(self, url: str = HOME_URL, make_current: bool = False) -> QWebEngineView:
        view = QWebEngineView(self.profile, self)
        view.urlChanged.connect(lambda u, v=view: self._on_url_changed(v, u))
        view.titleChanged.connect(lambda t, v=view: self._on_title_changed(v, t))
        view.loadStarted.connect(lambda v=view: self._on_load_started(v))
        view.loadFinished.connect(lambda ok, v=view: self._on_load_finished(ok, v))
        view.iconChanged.connect(lambda i, v=view: self._on_icon_changed(v, i))
        idx = self.stack.addWidget(view)
        self.tab_bar.addTab("New Tab")
        if make_current or self.stack.count() == 1:
            self._set_current(idx)
        view.load(QUrl(normalize_input(url)))
        return view

    def close_tab(self, index: int) -> None:
        if self.stack.count() == 1:
            w = self.stack.widget(0)
            self.stack.removeWidget(w)
            w.deleteLater()
            self.tab_bar.removeTab(0)
            self.new_tab(HOME_URL, True)
            return
        w = self.stack.widget(index)
        self.stack.removeWidget(w)
        w.deleteLater()
        self.tab_bar.removeTab(index)

    def close_current_tab(self) -> None:
        self.close_tab(self.stack.currentIndex())

    def _set_current(self, index: int) -> None:
        self.tab_bar.setCurrentIndex(index)
        self._on_tab_changed(index)

    def navigate(self, text: str) -> None:
        url = QUrl(normalize_input(text))
        view = self.view()
        if view.page().isLoading():
            self._pending_loads[id(view)] = url
        else:
            QTimer.singleShot(
                0, lambda: view.load(url) if self.view() is view else None)

    def _toggle_bookmark(self) -> None:
        if self.incognito:
            self.toast("No bookmarks in incognito 🕶")
            return
        view = self.view()
        url = view.url().toString()
        added = self.state.bookmarks.toggle(view.title(), url)
        self.toolbar.set_starred(added)
        self.toast("⭐ Bookmarked" if added else "Bookmark removed")

    def _zoom(self, delta: float = 0.0, reset: bool = False) -> None:
        view = self.view()
        if reset:
            view.setZoomFactor(1.0)
        else:
            view.setZoomFactor(max(0.3, min(3.0, view.zoomFactor() + delta)))
        self.toast(f"Zoom {int(view.zoomFactor() * 100)}%")

    def _find_in_page(self, text: str, backward: bool) -> None:
        flag = QWebEnginePage.FindFlag.FindBackward if backward else \
            QWebEnginePage.FindFlag(0)
        view = self.view()
        view.page().findText(text, flag,
                             lambda found: self.find_bar.result.setText(
                                 "found ✓" if found else "no match ✗"))

    def _reload_or_stop(self) -> None:
        v = self.view()
        (v.stop if v.page().isLoading() else v.reload)()

    def _focus_url_bar(self) -> None:
        self.toolbar.url_bar.setFocus()
        self.toolbar.url_bar.selectAll()

    def _build_menu(self, anchor) -> None:
        menu = QMenu(self)
        win = self.window()

        def act(label, slot, shortcut=None):
            a = menu.addAction(label)
            if shortcut:
                a.setShortcut(QKeySequence(shortcut))
            a.triggered.connect(slot)

        act("New Window", lambda: win.request_new_window(False), "Ctrl+N")
        act("New Incognito Window", lambda: win.request_new_window(True),
            "Ctrl+Shift+N")
        menu.addSeparator()
        act("Bookmark this Page", self._toggle_bookmark, "Ctrl+D")
        act("Bookmarks", lambda: self.navigate("penguin://bookmarks"))
        act("History", lambda: self.navigate("penguin://history"))
        menu.addSeparator()
        act("Zoom In", lambda: self._zoom(0.1), "Ctrl++")
        act("Zoom Out", lambda: self._zoom(-0.1), "Ctrl+-")
        act("Reset Zoom", lambda: self._zoom(reset=True), "Ctrl+0")
        menu.addSeparator()
        act("Find in Page", self.find_bar.open_bar, "Ctrl+F")
        menu.addSeparator()
        act("About Penguin Browser", self._about)
        menu.exec(anchor.mapToGlobal(anchor.rect().bottomLeft()))

    def _about(self) -> None:
        QMessageBox.about(
            self, "Penguin Browser",
            f"<b>🐧 Penguin Browser</b> v{__version__}<br>"
            "A minimal, cute browser on Chromium (Qt WebEngine).<br><br>"
            "Waddles wiggles so you don't have to.")

    def _sync_toolbar(self, view) -> None:
        if view is not self.view():
            return
        url = view.url().toString()
        display = url if url else HOME_URL
        if display.startswith("penguin://home"):
            display = ""
        self.toolbar.set_url(display)
        self.toolbar.set_loading(view.page().isLoading(),
                                 view.url().host() if view.page().isLoading() else "")
        self.toolbar.btn_back.setEnabled(view.history().canGoBack())
        self.toolbar.btn_forward.setEnabled(view.history().canGoForward())
        starred = (not self.incognito and
                   self.state.bookmarks.has(view.url().toString()))
        self.toolbar.set_starred(starred)

    def _window_title(self, page_title: str) -> str:
        name = "Penguin Browser" + (INCOCNITO_SUFFIX if self.incognito else "")
        return f"{page_title or 'New Tab'} — {name}"

    def _on_tab_changed(self, index: int) -> None:
        if index < 0:
            return
        self.stack.setCurrentIndex(index)
        view = self.view()
        self.setWindowTitle(self._window_title(view.title()))
        self._sync_toolbar(view)

    def _on_url_changed(self, view, url: QUrl) -> None:
        if view is self.view():
            self._sync_toolbar(view)

    def _on_title_changed(self, view, title: str) -> None:
        idx = self.stack.indexOf(view)
        if idx >= 0:
            shown = title or "New Tab"
            if len(shown) > 24:
                shown = shown[:23] + "…"
            self.tab_bar.setTabText(idx, shown)
        if view is self.view():
            self.setWindowTitle(self._window_title(title))

    def _on_icon_changed(self, view, icon_) -> None:
        idx = self.stack.indexOf(view)
        if idx >= 0 and not icon_.isNull():
            self.tab_bar.setTabIcon(idx, icon_)

    def _on_load_started(self, view) -> None:
        if view is self.view():
            self._sync_toolbar(view)

    def _on_load_finished(self, ok: bool, view) -> None:
        if view is self.view():
            self._sync_toolbar(view)
        if ok and not self.incognito:
            self.state.history.add(view.title(), view.url().toString())
        pending = self._pending_loads.pop(id(view), None)
        if pending is not None:
            view.load(pending)

    def _on_download_requested(self, download) -> None:
        from pathlib import Path
        downloads = Path.home() / "Downloads"
        if not download.downloadDirectory():
            download.setDownloadDirectory(str(downloads))
        if not download.downloadFileName():
            download.setDownloadFileName("penguin-download")
        downloads.mkdir(parents=True, exist_ok=True)
        name = download.downloadFileName()
        self.toast(f"⬇ downloading {name}...")

        def _done() -> None:
            from PySide6.QtWebEngineCore import QWebEngineDownloadRequest
            completed = download.state() == \
                QWebEngineDownloadRequest.DownloadState.DownloadCompleted
            self.toast(f"⬇ saved {name}" if completed
                       else f"⬇ {name} did not finish")

        download.finished.connect(_done)
        download.accept()

    def request_new_window(self, incognito: bool) -> None:
        from .app import open_window
        open_window(incognito)
