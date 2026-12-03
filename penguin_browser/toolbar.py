"""Toolbar v2: vector icon buttons, smart address bar, star, menu, Waddles."""
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (QHBoxLayout, QLabel, QLineEdit, QMenu,
                               QToolButton, QWidget)

from .icons import ACCENT, INK, icon
from .mascot import PenguinWidget


def _button(icon_name, tip, parent=None, color=INK) -> QToolButton:
    b = QToolButton(parent)
    b.setIcon(icon(icon_name, color))
    b.setToolTip(tip)
    b.setCursor(Qt.PointingHandCursor)
    return b


class Toolbar(QWidget):
    back_clicked = Signal()
    forward_clicked = Signal()
    reload_clicked = Signal()
    home_clicked = Signal()
    star_clicked = Signal()
    menu_requested = Signal(object)
    url_submitted = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("Toolbar")
        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 4, 8, 4)
        layout.setSpacing(4)

        self.btn_back = _button("back", "Back (Alt+Left)")
        self.btn_forward = _button("forward", "Forward (Alt+Right)")
        self.btn_reload = _button("reload", "Reload (F5)")
        self.btn_home = _button("home", "Home (Ctrl+H)")
        for b, sig in ((self.btn_back, self.back_clicked),
                       (self.btn_forward, self.forward_clicked),
                       (self.btn_reload, self.reload_clicked),
                       (self.btn_home, self.home_clicked)):
            b.clicked.connect(sig.emit)
            layout.addWidget(b)

        self.url_bar = QLineEdit()
        self.url_bar.setObjectName("UrlBar")
        self.url_bar.setPlaceholderText("Search the web or type a URL...")
        self.url_bar.setClearButtonEnabled(True)
        self.url_bar.returnPressed.connect(
            lambda: self.url_submitted.emit(self.url_bar.text()))
        layout.addWidget(self.url_bar, 1)

        self.btn_star = _button("star", "Bookmark this page (Ctrl+D)",
                                color=INK)
        self.btn_star.clicked.connect(self.star_clicked.emit)
        layout.addWidget(self.btn_star)

        self.mascot = PenguinWidget(34, self)
        self.mascot.setToolTip("Waddles — click for a blink!")
        layout.addWidget(self.mascot)

        self.btn_menu = _button("menu", "Menu")
        self.btn_menu.clicked.connect(
            lambda: self.menu_requested.emit(self.btn_menu))
        layout.addWidget(self.btn_menu)

        self.loading_label = QLabel(self)
        self.loading_label.setStyleSheet("color:#5d7684; font-size:11px;")
        self.loading_label.hide()
        layout.addWidget(self.loading_label)

        self._menu = QMenu(self)
        self.btn_menu.setMenu(self._menu)
        self.btn_menu.setPopupMode(QToolButton.InstantPopup)

    @property
    def menu(self) -> QMenu:
        return self._menu

    def set_starred(self, starred: bool) -> None:
        self.btn_star.setIcon(icon("star-filled" if starred else "star",
                                   ACCENT if starred else INK))
        self.btn_star.setToolTip(
            "Remove bookmark (Ctrl+D)" if starred
            else "Bookmark this page (Ctrl+D)")

    def set_url(self, url: str) -> None:
        if url and not self.url_bar.hasFocus():
            self.url_bar.setText(url)

    def set_loading(self, loading: bool, host: str = "") -> None:
        self.mascot.set_busy(loading)
        if loading:
            self.loading_label.setText(f"waddling to {host}..." if host
                                       else "waddling...")
            self.loading_label.show()
        else:
            self.loading_label.hide()
