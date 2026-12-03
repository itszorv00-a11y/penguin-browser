"""Render the Waddles art pack to PNGs for docs (offscreen).

Usage: python scripts/gen_art.py
"""
import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from PySide6.QtCore import QByteArray
from PySide6.QtGui import QColor, QImage, QPainter
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QApplication

from penguin_browser.art import (clouds, penguin_aviator, penguin_incognito,
                                 penguin_scrolled, penguin_sitting,
                                 penguin_stargazer)
from penguin_browser.app import waddles_icon

DOCS = os.path.join(os.path.dirname(os.path.dirname(__file__)), "docs")


def render_svg(svg: str, name: str, bg: str = "#ffffff", scale: int = 2) -> None:
    renderer = QSvgRenderer(QByteArray(svg.encode()))
    size = renderer.defaultSize() * scale
    image = QImage(size, QImage.Format.Format_ARGB32)
    image.fill(QColor(bg))
    painter = QPainter(image)
    renderer.render(painter)
    painter.end()
    image.save(os.path.join(DOCS, name))
    print("wrote", name, f"{size.width()}x{size.height()}", flush=True)


if __name__ == "__main__":
    os.makedirs(DOCS, exist_ok=True)
    app = QApplication(["gen-art"])
    render_svg(penguin_sitting(200), "art-sitting.png", "#ff9a3c")
    render_svg(penguin_aviator(340, 190), "art-aviator.png", "#eaf6fc")
    render_svg(clouds(340, 90), "art-clouds.png", "#eaf6fc")
    render_svg(penguin_stargazer(150), "art-stargazer.png", "#f7fcff")
    render_svg(penguin_scrolled(150), "art-scrolled.png", "#f7fcff")
    render_svg(penguin_incognito(150), "art-incognito.png", "#f7fcff")
    waddles_icon(64).pixmap(64, 64).save(os.path.join(DOCS, "app-icon.png"))
    print("wrote app-icon.png 64x64", flush=True)
    os._exit(0)
