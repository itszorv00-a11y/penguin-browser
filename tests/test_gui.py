import time

def wait_for(condition, timeout_ms=10000, qapp=None):
    from PySide6.QtWidgets import QApplication
    app = qapp or QApplication.instance()
    deadline = time.monotonic() + timeout_ms / 1000.0
    while time.monotonic() < deadline:
        app.processEvents()
        if condition():
            return True
        time.sleep(0.02)
    return False


def test_window_boots_with_home_tab(window, qapp):
    view = window.view()
    loaded = wait_for(lambda: view.url().host() == "home", qapp=qapp)
    assert loaded, f"home tab never loaded, url={view.url()}"


def test_home_page_renders_penguin_dom(window, qapp):
    view = window.view()
    wait_for(lambda: view.url().host() == "home", qapp=qapp)
    wait_for(lambda: not view.page().isLoading(), qapp=qapp)
    result = {}
    view.page().runJavaScript(
        "document.querySelector('h1').textContent", 5000,
        lambda r: result.__setitem__("h1", r))
    assert wait_for(lambda: "h1" in result, qapp=qapp)
    assert result["h1"] == "Penguin Browser"
    view.page().runJavaScript(
        "!!document.querySelector('svg')", 5000,
        lambda r: result.__setitem__("svg", r))
    assert wait_for(lambda: "svg" in result, qapp=qapp)
    assert result["svg"] is True


def test_history_and_bookmarks_links_work(window, qapp):
    view = window.view()
    wait_for(lambda: view.url().host() == "home", qapp=qapp)
    wait_for(lambda: not view.page().isLoading(), qapp=qapp)
    result = {}
    view.page().runJavaScript(
        "!!document.querySelector('a[href=\"penguin://history\"]') && "
        "!!document.querySelector('a[href=\"penguin://bookmarks\"]')", 5000,
        lambda r: result.__setitem__("links", r))
    assert wait_for(lambda: "links" in result, qapp=qapp)
    assert result["links"] is True


def test_toolbar_clears_on_home_and_shows_url_elsewhere(window, qapp):
    view = window.view()
    wait_for(lambda: view.url().host() == "home", qapp=qapp)
    wait_for(lambda: not view.page().isLoading(), qapp=qapp)
    assert window.toolbar.url_bar.text() == ""
    window.navigate("https://example.com/somewhere")
    wait_for(lambda: window.toolbar.url_bar.text()
             == "https://example.com/somewhere", qapp=qapp)


def test_new_and_close_tabs(window, qapp):
    assert window.stack.count() == 1
    v2 = window.new_tab("penguin://home", make_current=True)
    assert window.stack.count() == 2
    assert window.view() is v2
    window.close_current_tab()
    assert window.stack.count() == 1


def test_close_last_tab_opens_fresh_home(window, qapp):
    window.close_current_tab()
    assert window.stack.count() == 1
    loaded = wait_for(lambda: window.view().url().host() == "home", qapp=qapp)
    assert loaded, f"fresh home tab never loaded, url={window.view().url()}"


def test_mascot_blink_and_flap(qapp):
    from penguin_browser.mascot import PenguinWidget

    p = PenguinWidget(34)
    p._blink_t = 0.2
    p._tick()
    assert p.blink == 1.0
    p._blink_t = 0.0
    p._tick()
    assert p.blink == 0.0

    p.set_busy(True)
    for _ in range(30):
        p._tick()
    assert p.flap == 1.0
    p.set_busy(False)
    for _ in range(40):
        p._tick()
    assert p.flap == 0.0


def test_url_bar_submit_navigates(window, qapp):
    view = window.view()
    wait_for(lambda: view.url().host() == "home", qapp=qapp)
    window.toolbar.url_bar.setText("penguin://home")
    window.toolbar.url_bar.returnPressed.emit()
    wait_for(lambda: view.url().host() == "home" and not view.page().isLoading(),
             qapp=qapp)
    assert view.url().host() == "home"


def test_star_toggles_bookmark(window, qapp):
    view = window.view()
    wait_for(lambda: view.url().host() == "home", qapp=qapp)
    wait_for(lambda: not view.page().isLoading(), qapp=qapp)
    url = view.url().toString()
    assert not window.state.bookmarks.has(url)
    window.toolbar.star_clicked.emit()
    assert window.state.bookmarks.has(url)
    assert window.toolbar.btn_star.toolTip() == "Remove bookmark (Ctrl+D)"
    window.toolbar.star_clicked.emit()
    assert not window.state.bookmarks.has(url)


def test_history_records_page_visits(window, qapp):
    view = window.view()
    wait_for(lambda: view.url().host() == "home", qapp=qapp)
    assert all(not i["url"].startswith("penguin:")
               for i in window.state.history.items)
    window.navigate("penguin://bookmarks")
    wait_for(lambda: view.url().host() == "bookmarks", qapp=qapp)
    urls = [i["url"] for i in window.state.history.items]
    assert not any(u.startswith("penguin:") for u in urls), \
        "internal pages must not be recorded"


def test_find_bar_opens_and_finds(window, qapp):
    view = window.view()
    wait_for(lambda: view.url().host() == "home", qapp=qapp)
    wait_for(lambda: not view.page().isLoading(), qapp=qapp)
    assert window.find_bar.isHidden()
    window.find_bar.open_bar()
    assert not window.find_bar.isHidden()
    window.find_bar.edit.setText("Waddles")
    found = wait_for(lambda: window.find_bar.result.text() == "found ✓",
                     qapp=qapp)
    assert found, f"find result: {window.find_bar.result.text()!r}"


def test_zoom_changes(window, qapp):
    view = window.view()
    wait_for(lambda: view.url().host() == "home", qapp=qapp)
    window._zoom(0.1)
    assert view.zoomFactor() > 1.0
    window._zoom(reset=True)
    assert view.zoomFactor() == 1.0


def test_incognito_window_is_flagged(qapp, state):
    from PySide6.QtWebEngineCore import QWebEngineProfile
    from penguin_browser.main_window import BrowserWindow

    win = BrowserWindow(QWebEngineProfile.defaultProfile(), state, incognito=True)
    try:
        assert "🕶" in win.windowTitle()
        win._toggle_bookmark()
        assert win.state.bookmarks.items == []
        assert win.toolbar.btn_star.toolTip() != "Remove bookmark (Ctrl+D)"
    finally:
        win.close()
        win.deleteLater()


def test_navigate_right_after_boot_is_not_dropped(qapp, state):
    from PySide6.QtWebEngineCore import QWebEngineProfile
    from penguin_browser.main_window import BrowserWindow

    win = BrowserWindow(QWebEngineProfile.defaultProfile(), state)
    try:
        win.resize(800, 600)
        win.show()
        win.navigate("penguin://bookmarks")
        loaded = wait_for(lambda: win.view().url().host() == "bookmarks"
                          and not win.view().page().isLoading(), qapp=qapp)
        assert loaded, f"url after boot-navigate: {win.view().url()}"
    finally:
        win.close()
        win.deleteLater()


def test_waddles_app_icon(qapp):
    from penguin_browser.app import waddles_icon

    ico = waddles_icon(64)
    assert not ico.isNull()
    pm = ico.pixmap(64, 64)
    assert not pm.isNull() and pm.width() == 64
