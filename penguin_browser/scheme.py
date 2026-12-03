"""Built-in penguin:// scheme: home, search redirect, history, bookmarks."""
import html as html_mod

from PySide6.QtCore import QBuffer, QIODevice, QUrl, QUrlQuery
from PySide6.QtWebEngineCore import (QWebEngineUrlRequestJob,
                                     QWebEngineUrlScheme,
                                     QWebEngineUrlSchemeHandler)

from . import __version__
from . import art
from .theme import base_css, page_css


def register_scheme() -> None:
    scheme = QWebEngineUrlScheme(b"penguin")
    scheme.setFlags(QWebEngineUrlScheme.Flag.SecureScheme
                    | QWebEngineUrlScheme.Flag.LocalScheme
                    | QWebEngineUrlScheme.Flag.LocalAccessAllowed)
    QWebEngineUrlScheme.registerScheme(scheme)


def query_value(url: QUrl) -> str:
    q = QUrlQuery(url)
    return q.queryItemValue("q", QUrl.ComponentFormattingOption.FullyDecoded) or ""


def make_buffer(data: bytes, parent=None) -> QBuffer:
    buf = QBuffer(parent)
    buf.setData(data)
    buf.open(QIODevice.ReadOnly)
    return buf


PENGUIN_SVG = art.penguin_sitting(190)
AVIATOR_SVG = art.penguin_aviator(340, 190)
CLOUDS_SVG = art.clouds(340, 90)


def _page(title: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>{html_mod.escape(title)}</title>
<style>{page_css()}</style></head>
<body><div class="wrap">{body}</div></body></html>"""


def home_page() -> str:
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<title>New Tab</title>
<style>{base_css()}</style></head>
<body>
  <div class="sky">{CLOUDS_SVG}</div>
  <div class="plane">{AVIATOR_SVG}</div>
  <div class="card">
    <div class="waddle">{PENGUIN_SVG}</div>
    <h1>Penguin <span class="orange">Browser</span></h1>
    <p class="tag">Waddles is keeping your tabs warm &middot; v{html_mod.escape(__version__)}</p>
    <form action="penguin://search" method="get">
      <input class="search" name="q" type="text" placeholder="Search the web or type a URL..." autofocus>
    </form>
    <div class="bubble">Hi! I'm Waddles. I wiggle while pages load.</div>
    <p class="shortcut-hint">
      <kbd>Ctrl</kbd>+<kbd>T</kbd> new tab &nbsp;
      <kbd>Ctrl</kbd>+<kbd>W</kbd> close tab &nbsp;
      <kbd>Ctrl</kbd>+<kbd>L</kbd> address bar &nbsp;
      <kbd>Ctrl</kbd>+<kbd>F</kbd> find &nbsp;
      <kbd>F5</kbd> refresh &nbsp;
      <a href="penguin://history">history</a> &middot;
      <a href="penguin://bookmarks">bookmarks</a>
    </p>
  </div>
</body></html>"""


def history_page(history) -> str:
    rows = []
    for entry in history.recent(200):
        rows.append(
            f'<li><a href="{html_mod.escape(entry["url"], quote=True)}">'
            f'{html_mod.escape(entry["title"])}</a></li>')
    empty_art = f"""<div class='art'>{art.penguin_scrolled(140)}</div>"""
    body = ("<h2>🧊 History</h2>"
            + ("<ul class='list'>" + "".join(rows) + "</ul>"
               if rows else empty_art
               + "<p class='empty'>Nothing yet — Waddles forgets nothing, "
               "but you have not been anywhere.</p>"))
    return _page("History", body)


def bookmarks_page(bookmarks) -> str:
    rows = []
    for b in bookmarks.items:
        rows.append(
            f'<li><a href="{html_mod.escape(b["url"], quote=True)}">'
            f'{html_mod.escape(b["title"])}</a></li>')
    empty_art = f"""<div class='art'>{art.penguin_stargazer(140)}</div>"""
    body = ("<h2>⭐ Bookmarks</h2>"
            + ("<ul class='list'>" + "".join(rows) + "</ul>"
               if rows else empty_art
               + "<p class='empty'>No bookmarks yet. "
               "Tap the star in the toolbar to pin a page.</p>"))
    return _page("Bookmarks", body)


class PenguinSchemeHandler(QWebEngineUrlSchemeHandler):
    """Serves penguin:// pages and redirects penguin://search?q=... outward."""

    def __init__(self, state, search_target, parent=None):
        super().__init__(parent)
        self.state = state
        self.search_target = search_target
        self.last_search = None

    def requestStarted(self, job: QWebEngineUrlRequestJob) -> None:
        url = job.requestUrl()
        host = url.host()
        if host in ("home", ""):
            job.reply(b"text/html",
                      make_buffer(home_page().encode("utf-8"), job))
        elif host == "search":
            query = query_value(url)
            self.last_search = query
            target = self.search_target(query) if self.search_target else url
            job.redirect(QUrl(target))
        elif host == "history":
            job.reply(b"text/html",
                      make_buffer(history_page(self.state.history).encode(), job))
        elif host == "bookmarks":
            job.reply(b"text/html",
                      make_buffer(bookmarks_page(self.state.bookmarks).encode(), job))
        else:
            job.fail(QWebEngineUrlRequestJob.Error.UrlNotFound)
