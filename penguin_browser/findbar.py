"""Slim find-in-page bar."""
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import (QFrame, QHBoxLayout, QLabel, QLineEdit,
                               QToolButton)

from .icons import INK, icon


class FindBar(QFrame):
    find_requested = Signal(str, bool)
    closed = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("FindBar")
        self.setStyleSheet(
            "QFrame#FindBar { background: #f7fcff;"
            " border-top: 1px solid #a8d8ee; }")
        self.hide()
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 4, 10, 4)
        layout.setSpacing(6)

        self.label = QLabel("find:")
        layout.addWidget(self.label)
        self.edit = QLineEdit()
        self.edit.setPlaceholderText("search in page...")
        self.edit.returnPressed.connect(lambda: self._emit(False))
        self.edit.textChanged.connect(lambda _t: self._emit(False))
        layout.addWidget(self.edit, 1)

        self.result = QLabel("")
        self.result.setStyleSheet("color:#5d7684; font-size:11px;")
        layout.addWidget(self.result)

        btn_prev = QToolButton()
        btn_prev.setIcon(icon("forward", INK, 14))
        btn_prev.setAutoRaise(True)
        btn_prev.setToolTip("Previous match")
        btn_prev.clicked.connect(lambda: self._emit(True))
        btn_next = QToolButton()
        btn_next.setIcon(icon("back", INK, 14))
        btn_next.setAutoRaise(True)
        btn_next.setToolTip("Next match")
        btn_next.clicked.connect(lambda: self._emit(False))
        layout.addWidget(btn_prev)
        layout.addWidget(btn_next)

        btn_close = QToolButton()
        btn_close.setIcon(icon("close", INK, 14))
        btn_close.setAutoRaise(True)
        btn_close.clicked.connect(self.close_bar)
        layout.addWidget(btn_close)

        QShortcut(QKeySequence("Escape"), self, self.close_bar)

    def open_bar(self) -> None:
        self.show()
        self.edit.setFocus()
        self.edit.selectAll()

    def close_bar(self) -> None:
        self.hide()
        self.closed.emit()

    def _emit(self, backward: bool) -> None:
        if self.edit.text():
            self.find_requested.emit(self.edit.text(), backward)

    def keyPressEvent(self, event) -> None:
        if event.key() == Qt.Key_Escape:
            self.close_bar()
        super().keyPressEvent(event)
