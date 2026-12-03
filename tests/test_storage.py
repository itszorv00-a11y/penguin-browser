from pathlib import Path

from penguin_browser.storage import AppState, Bookmarks, History


def test_bookmarks_toggle_and_persist(tmp_path):
    b = Bookmarks(tmp_path / "bookmarks.json")
    assert b.items == []
    assert b.toggle("Example", "https://example.com") is True
    assert b.has("https://example.com")
    assert b.toggle("Example", "https://example.com") is False
    assert not b.has("https://example.com")


def test_bookmarks_no_duplicates_and_sorted(tmp_path):
    b = Bookmarks(tmp_path / "bookmarks.json")
    b.add("Zeta", "https://z.com")
    b.add("Alpha", "https://a.com")
    b.add("Alpha again", "https://z.com")
    assert [i["title"] for i in b.items] == ["Alpha", "Zeta"]


def test_bookmarks_persist_to_disk(tmp_path):
    p = tmp_path / "bookmarks.json"
    b1 = Bookmarks(p)
    b1.add("Example", "https://example.com")
    b2 = Bookmarks(p)
    assert b2.has("https://example.com")


def test_history_add_and_recent(tmp_path):
    h = History(tmp_path / "history.json")
    h.add("First", "https://a.com")
    h.add("Second", "https://b.com")
    assert [i["url"] for i in h.recent(2)] == ["https://b.com", "https://a.com"]


def test_history_skips_internal_pages(tmp_path):
    h = History(tmp_path / "history.json")
    h.add("Home", "penguin://home")
    h.add("Blank", "about:blank")
    assert h.items == []


def test_history_limit_and_clear(tmp_path):
    h = History(tmp_path / "history.json", limit=3)
    for i in range(10):
        h.add(f"T{i}", f"https://x.com/{i}")
    assert len(h.items) == 3
    h.clear()
    assert h.items == []


def test_history_persist_to_disk(tmp_path):
    p = tmp_path / "history.json"
    h1 = History(p)
    h1.add("A", "https://a.com")
    h2 = History(p)
    assert h2.recent(1)[0]["url"] == "https://a.com"


def test_app_state_defaults():
    state = AppState(bookmarks=Bookmarks(Path("/tmp/nonexistent-bm.json")),
                     history=History(Path("/tmp/nonexistent-h.json")))
    assert state.bookmarks.items == []
    assert state.history.items == []
