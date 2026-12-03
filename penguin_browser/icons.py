"""Hand-drawn vector icons so the browser needs no icon theme or font glyphs."""
from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import (QBrush, QColor, QIcon, QPainter, QPainterPath,
                           QPen, QPixmap, QPolygonF)

INK = QColor("#24323c")
ACCENT = QColor("#f57f17")


def _pix(size: int, draw, color, dpr: float = 2.0) -> QPixmap:
    pm = QPixmap(int(size * dpr), int(size * dpr))
    pm.setDevicePixelRatio(dpr)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing, True)
    p.setPen(Qt.NoPen)
    draw(p, size, color)
    p.end()
    return pm


def _pen(color, w):
    pen = QPen(color, w, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
    return pen


def _chevron(direction: int):
    def draw(p, s, c):
        p.setBrush(Qt.NoBrush)
        p.setPen(_pen(c, s * 0.12))
        x = s * (0.62 if direction > 0 else 0.38)
        path = QPainterPath()
        path.moveTo(x - direction * s * 0.18, s * 0.28)
        path.lineTo(x + direction * s * 0.10, s * 0.5)
        path.lineTo(x - direction * s * 0.18, s * 0.72)
        p.drawPath(path)
    return draw


def _reload(p, s, c):
    p.setBrush(Qt.NoBrush)
    p.setPen(_pen(c, s * 0.11))
    r = QRectF(s * 0.22, s * 0.22, s * 0.56, s * 0.56)
    p.drawArc(r, 45 * 16, 270 * 16)
    tip = QPolygonF([
        QPointF(s * 0.86, s * 0.30),
        QPointF(s * 0.60, s * 0.34),
        QPointF(s * 0.80, s * 0.55),
    ])
    p.setPen(Qt.NoPen)
    p.setBrush(c)
    p.drawPolygon(tip)


def _home(p, s, c):
    p.setBrush(Qt.NoBrush)
    p.setPen(_pen(c, s * 0.10))
    roof = QPolygonF([
        QPointF(s * 0.5, s * 0.16),
        QPointF(s * 0.88, s * 0.5),
        QPointF(s * 0.76, s * 0.5),
        QPointF(s * 0.76, s * 0.84),
        QPointF(s * 0.24, s * 0.84),
        QPointF(s * 0.24, s * 0.5),
        QPointF(s * 0.12, s * 0.5),
    ])
    p.drawPolyline(roof)
    p.drawRect(QRectF(s * 0.42, s * 0.6, s * 0.16, s * 0.24))


def _star(filled: bool):
    def draw(p, s, c):
        import math
        pts = []
        for i in range(10):
            r = s * 0.38 if i % 2 == 0 else s * 0.16
            a = math.pi / 2 + i * math.pi / 5
            pts.append(QPointF(s * 0.5 + r * math.cos(a),
                               s * 0.52 - r * math.sin(a)))
        poly = QPolygonF(pts)
        if filled:
            p.setBrush(QBrush(c))
            p.setPen(Qt.NoPen)
            p.drawPolygon(poly)
        else:
            p.setBrush(Qt.NoBrush)
            p.setPen(_pen(c, s * 0.09))
            p.drawPolygon(poly)
    return draw


def _menu(p, s, c):
    p.setBrush(QBrush(c))
    for y in (0.26, 0.5, 0.74):
        p.drawEllipse(QPointF(s * 0.5, s * y), s * 0.07, s * 0.07)


def _plus(p, s, c):
    p.setBrush(Qt.NoBrush)
    p.setPen(_pen(c, s * 0.11))
    p.drawLine(QPointF(s * 0.28, s * 0.5), QPointF(s * 0.72, s * 0.5))
    p.drawLine(QPointF(s * 0.5, s * 0.28), QPointF(s * 0.5, s * 0.72))


def _close(p, s, c):
    p.setBrush(Qt.NoBrush)
    p.setPen(_pen(c, s * 0.10))
    p.drawLine(QPointF(s * 0.3, s * 0.3), QPointF(s * 0.7, s * 0.7))
    p.drawLine(QPointF(s * 0.7, s * 0.3), QPointF(s * 0.3, s * 0.7))


def _incognito(p, s, c):
    p.setBrush(QBrush(c))
    p.drawRoundedRect(QRectF(s * 0.16, s * 0.34, s * 0.68, s * 0.12), 4, 4)
    p.drawRoundedRect(QRectF(s * 0.28, s * 0.18, s * 0.44, s * 0.2), 3, 3)
    p.setBrush(Qt.NoBrush)
    p.setPen(_pen(c, s * 0.09))
    p.drawEllipse(QRectF(s * 0.20, s * 0.56, s * 0.24, s * 0.2))
    p.drawEllipse(QRectF(s * 0.56, s * 0.56, s * 0.24, s * 0.2))
    p.drawLine(QPointF(s * 0.44, s * 0.64), QPointF(s * 0.56, s * 0.64))


def _find(p, s, c):
    p.setBrush(Qt.NoBrush)
    p.setPen(_pen(c, s * 0.10))
    p.drawEllipse(QRectF(s * 0.22, s * 0.22, s * 0.4, s * 0.4))
    p.setPen(_pen(c, s * 0.12))
    p.drawLine(QPointF(s * 0.58, s * 0.58), QPointF(s * 0.78, s * 0.78))


def _zoom_in(p, s, c):
    _find(p, s, c)
    p.setPen(_pen(c, s * 0.07))
    p.drawLine(QPointF(s * 0.32, s * 0.42), QPointF(s * 0.52, s * 0.42))
    p.drawLine(QPointF(s * 0.42, s * 0.32), QPointF(s * 0.42, s * 0.52))


DRAWERS = {
    "back": _chevron(-1),
    "forward": _chevron(1),
    "reload": _reload,
    "home": _home,
    "star": _star(False),
    "star-filled": _star(True),
    "menu": _menu,
    "plus": _plus,
    "close": _close,
    "incognito": _incognito,
    "find": _find,
    "zoom-in": _zoom_in,
}


def icon(name: str, color=INK, size: int = 20) -> QIcon:
    draw = DRAWERS[name]
    ico = QIcon()
    for s in (16, 20, 24, 32):
        ico.addPixmap(_pix(s, draw, color))
    return ico
