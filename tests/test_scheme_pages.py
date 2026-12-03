from PySide6.QtCore import QUrl

from penguin_browser.scheme import (PenguinSchemeHandler, home_page,
                                    history_page, bookmarks_page, query_value)
from penguin_browser.storage import Bookmarks, History


def test_query_parsing():
    assert query_value(QUrl("penguin://search?q=cute%20penguins")) == "cute penguins"
    assert query_value(QUrl("penguin://home")) == ""


def test_home_page_contains_expected_bits():
    page = home_page()
    assert "penguin://search" in page
    assert "penguin://history" in page
    assert "penguin://bookmarks" in page
    assert "Waddles" in page
    assert "<svg" in page
    assert "Ctrl" in page
    assert "beanie" not in page


def test_history_page_lists_entries(tmp_path):
    h = History(tmp_path / "h.json")
    h.items = [{"title": "Example Site", "url": "https://example.com",
                "visited": 1},
               {"title": "penguin://home", "url": "penguin://home",
                "visited": 2}]
    page = history_page(h)
    assert "Example Site" in page
    assert "https://example.com" in page


def test_bookmarks_page_lists_entries(tmp_path):
    b = Bookmarks(tmp_path / "b.json")
    b.items = [{"title": "Docs", "url": "https://docs.example.com",
                "added": 1}]
    page = bookmarks_page(b)
    assert "Docs" in page
    assert "https://docs.example.com" in page


def test_empty_pages_have_friendly_copy(tmp_path):
    h = History(tmp_path / "h.json")
    b = Bookmarks(tmp_path / "b.json")
    assert "Nothing yet" in history_page(h)
    assert "No bookmarks yet" in bookmarks_page(b)


def test_handler_holds_state_and_search_target(tmp_path):
    state = type("S", (), {"history": History(tmp_path / "h.json"),
                           "bookmarks": Bookmarks(tmp_path / "b.json")})()
    handler = PenguinSchemeHandler(
        state, lambda q: "https://duckduckgo.com/?q=" + q.replace(" ", "+"))
    assert handler.search_target("cute penguins") == \
        "https://duckduckgo.com/?q=cute+penguins"
    assert handler.state is state


def test_art_pack_functions():
    from penguin_browser import art

    for svg in (art.penguin_sitting(), art.penguin_aviator(),
                art.clouds(), art.penguin_stargazer(),
                art.penguin_scrolled(), art.penguin_incognito()):
        assert svg.startswith("<svg") and svg.endswith("</svg>")
    assert 'class="prop"' in art.penguin_aviator()


def test_home_page_has_aviator_and_sitting_penguin():
    page = home_page()
    assert 'class="plane"' in page
    assert 'class="prop"' in page
    assert 'class="sky"' in page
    assert 'class="waddle"' in page
    assert page.count("<svg") >= 3


def test_empty_pages_carry_art(tmp_path):
    h = History(tmp_path / "h.json")
    b = Bookmarks(tmp_path / "b.json")
    assert "class='art'" in history_page(h)
    assert "class='art'" in bookmarks_page(b)
