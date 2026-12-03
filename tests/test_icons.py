from penguin_browser.icons import ACCENT, INK, icon


def test_all_icons_exist_and_have_pixmaps():
    names = ["back", "forward", "reload", "home", "star", "star-filled",
             "menu", "plus", "close", "incognito", "find", "zoom-in"]
    for name in names:
        ico = icon(name, INK)
        assert not ico.isNull(), name
        assert not ico.pixmap(20, 20).isNull(), name


def test_icon_renders_nonempty_pixels():
    ico = icon("star-filled", ACCENT)
    pm = ico.pixmap(32, 32)
    assert pm.width() == 32 and pm.height() == 32
    colors = set()
    for x in range(0, 32, 2):
        for y in range(0, 32, 2):
            colors.add(pm.toImage().pixelColor(x, y).rgba())
    assert len(colors) > 1, "icon should not be a single flat color"
