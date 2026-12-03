"""Waddles — a hand-painted QPainter penguin mascot with blink + flap states."""
import math
import random

from PySide6.QtCore import QPointF, QRectF, Qt, QTimer
from PySide6.QtGui import (QColor, QPainter, QPen,
                           QPolygonF)
from PySide6.QtWidgets import QWidget

INK = QColor("#2b333b")
BELLY = QColor("#ffffff")
ORANGE = QColor("#ff9a3c")
ORANGE_DEEP = QColor("#f57f17")
CHEEK = QColor("#ffb9a3")
WHITE = QColor("#ffffff")
SKY = QColor("#cfeaf7")


class PenguinWidget(QWidget):
    """Small cute penguin. Blinks occasionally, flaps while a page loads."""

    def __init__(self, size: int = 34, parent=None):
        super().__init__(parent)
        self.setFixedSize(size, size)
        self.blink = 0.0
        self.flap = 0.0
        self.busy = False
        self._blink_t = 0.0

        self._anim = QTimer(self)
        self._anim.timeout.connect(self._tick)
        self._anim.start(40)

        self._next_blink = random.uniform(1.5, 4.0)
        self._phase = 0.0

    def set_busy(self, busy: bool) -> None:
        self.busy = busy

    def _tick(self) -> None:
        dt = 0.04
        self._phase = (self._phase + dt) % (2 * math.pi)
        if self.busy:
            self.flap = min(1.0, self.flap + dt * 4)
        else:
            self.flap = max(0.0, self.flap - dt * 4)
        self._next_blink -= dt
        if self._next_blink <= 0:
            self._blink_t = 0.25
            self._next_blink = random.uniform(2.0, 5.0)
        if self._blink_t > 0:
            self._blink_t -= dt
            self.blink = 1.0
        else:
            self.blink = 0.0
        self.update()

    def mouseReleaseEvent(self, event) -> None:
        self._blink_t = 0.4
        super().mouseReleaseEvent(event)

    def paintEvent(self, _event) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing, True)
        w, h = self.width(), self.height()
        cx = w / 2

        body_w, body_h = w * 0.70, h * 0.78
        body_top = h * 0.14
        body = QRectF(cx - body_w / 2, body_top, body_w, body_h)

        flap_angle = math.sin(self._phase * 10) * 12 * self.flap

        p.setPen(Qt.NoPen)
        p.setBrush(ORANGE)
        for side in (-1, 1):
            foot = QPointF(cx + side * body_w * 0.30, body.bottom() - h * 0.01)
            p.drawEllipse(foot, body_w * 0.20, h * 0.07)

        p.setBrush(INK)
        p.drawRoundedRect(body, body_w * 0.5, body_h * 0.48)

        for side in (-1, 1):
            p.save()
            wing_x = body.left() if side < 0 else body.right()
            p.translate(wing_x, body.top() + body_h * 0.32)
            p.rotate(flap_angle * side)
            wing = QRectF(-body_w * 0.14 if side < 0 else 0, 0,
                          body_w * 0.14, body_h * 0.36)
            p.setBrush(INK)
            p.drawRoundedRect(wing, body_w * 0.07, body_w * 0.07)
            p.restore()

        belly = QRectF(body.left() + body_w * 0.16, body.top() + body_h * 0.30,
                       body_w * 0.68, body_h * 0.62)
        p.setBrush(BELLY)
        p.drawRoundedRect(belly, body_w * 0.30, body_h * 0.30)

        eye_y = body.top() + body_h * 0.24
        eye_dx = body_w * 0.21
        eye_r = max(2.4, w * 0.085)
        p.setBrush(WHITE)
        for side in (-1, 1):
            p.drawEllipse(QPointF(cx + side * eye_dx, eye_y), eye_r, eye_r)
        if self.blink > 0.5:
            p.setPen(QPen(INK, max(1.0, w * 0.02)))
            for side in (-1, 1):
                p.drawLine(QPointF(cx + side * eye_dx - eye_r, eye_y),
                           QPointF(cx + side * eye_dx + eye_r, eye_y))
        else:
            p.setBrush(INK)
            look = 0.0 if self.busy else math.sin(self._phase) * eye_r * 0.15
            for side in (-1, 1):
                p.drawEllipse(QPointF(cx + side * eye_dx + look, eye_y),
                              eye_r * 0.5, eye_r * 0.6)

        beak = QPolygonF([
            QPointF(cx - body_w * 0.13, eye_y + body_h * 0.09),
            QPointF(cx + body_w * 0.13, eye_y + body_h * 0.09),
            QPointF(cx, eye_y + body_h * 0.21),
        ])
        p.setBrush(ORANGE)
        p.drawPolygon(beak)

        p.setBrush(CHEEK)
        cheek_y = eye_y + body_h * 0.10
        for side in (-1, 1):
            p.drawEllipse(QPointF(cx + side * body_w * 0.32, cheek_y),
                          body_w * 0.09, h * 0.045)

        hat_top = body.top() - h * 0.015
        hat_w, hat_h = body_w * 0.56, h * 0.115
        p.setBrush(ORANGE)
        p.drawRoundedRect(QRectF(cx - hat_w / 2, hat_top, hat_w, hat_h),
                          hat_w * 0.45, hat_h * 0.45)
        p.setBrush(ORANGE_DEEP)
        p.drawRoundedRect(QRectF(cx - hat_w / 2,
                                 hat_top + hat_h * 0.55,
                                 hat_w, hat_h * 0.35),
                          hat_w * 0.2, hat_h * 0.2)
        p.setBrush(BELLY)
        p.drawEllipse(QPointF(cx, hat_top - h * 0.005),
                      body_w * 0.09, body_w * 0.09)
        p.end()
