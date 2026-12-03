
from penguin_browser.url_utils import (looks_like_host, normalize_input,
                                       search_url)


def test_blank_goes_home():
    assert normalize_input("") == "penguin://home"
    assert normalize_input("   ") == "penguin://home"


def test_home_passthrough():
    assert normalize_input("penguin://home") == "penguin://home"
    assert normalize_input("PENGUIN://home") == "penguin://home"
    assert normalize_input("penguin:home") == "penguin://home"


def test_full_urls_passthrough():
    assert normalize_input("https://example.com/a?b=1") == "https://example.com/a?b=1"
    assert normalize_input("http://localhost:8080/x") == "http://localhost:8080/x"
    assert normalize_input("file:///tmp/x.html") == "file:///tmp/x.html"


def test_bare_host_gets_https():
    assert normalize_input("example.com") == "https://example.com"
    assert normalize_input("example.com/path") == "https://example.com/path"
    assert normalize_input("example.com:8080") == "https://example.com:8080"
    assert normalize_input("localhost:3000") == "https://localhost:3000"


def test_search_phrases():
    assert normalize_input("cute penguins") == search_url("cute penguins")
    assert "duckduckgo.com" in normalize_input("cute penguins")
    assert "+" in normalize_input("cute penguins")


def test_looks_like_host_edge_cases():
    assert looks_like_host("example.com")
    assert not looks_like_host("hello world")
    assert not looks_like_host("no dots")
    assert not looks_like_host("trailing.")
    assert not looks_like_host("a.b.c")


def test_search_url_encoding():
    assert "cute+penguins" in search_url("cute penguins")


def test_all_penguin_pages_passthrough():
    assert normalize_input("penguin://bookmarks") == "penguin://bookmarks"
    assert normalize_input("penguin://history") == "penguin://history"
    assert normalize_input("penguin://search?q=x") == "penguin://search?q=x"
    assert normalize_input("PENGUIN://BOOKMARKS") == "penguin://bookmarks"
