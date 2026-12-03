# 🐧 Penguin Browser

A minimal, cute browser built on **Chromium** (via Qt WebEngine) with a hand-painted
penguin mascot named **Waddles** — ice-blue and orange theme, tabs, bookmarks,
history, find-in-page, incognito windows, and a custom `penguin://` home page.

![toolbar](docs/toolbar.png)

Waddles blinks every few seconds, flaps his wings while a page loads, and blinks
twice if you click him:

![waddles](docs/waddles-34px.png)

## 🎨 Waddles art pack

Every illustration is generated in-code as SVG (`penguin_browser/art.py`) in the
flat-illustration style of the mascot references — orange planes, yellow perches,
soft skies. Regenerate the PNG set with `python scripts/gen_art.py`.

| | |
|---|---|
| ![sitting](docs/art-sitting.png) | ![aviator](docs/art-aviator.png) |
| Sitting pose (new-tab hero) | Pilot Waddles (flies across the new tab) |
| ![stargazer](docs/art-stargazer.png) | ![scrolled](docs/art-scrolled.png) |
| Empty bookmarks page | Empty history page |
| ![incognito](docs/art-incognito.png) | ![app icon](docs/app-icon.png) |
| Incognito Waddles | App/window icon |

The new-tab page (rendered by Chromium itself — see
[docs/new-tab-page-preview.pdf](docs/new-tab-page-preview.pdf)) has the sitting
penguin, drifting clouds, and Pilot Waddles crossing the sky in his orange
propeller plane, plus a search box that goes straight to DuckDuckGo.

## Features

- **Chromium engine** — full web compatibility via Qt WebEngine
- **Waddles the mascot** — pure `QPainter` penguin: blink animation, wing flapping
  while loading, orange beanie included
- **Smart address bar** — type a URL *or* a search phrase; `penguin://home`,
  `penguin://history`, `penguin://bookmarks` built in
- **Tabs** — `Ctrl+T` new, `Ctrl+W` close (last tab reopens home), movable, closable,
  favicons
- **Bookmarks** — star button / `Ctrl+D`, persisted to JSON, `penguin://bookmarks` page
- **History** — recorded per session, persisted to JSON, `penguin://history` page
  (internal pages never recorded; incognito records nothing)
- **Find in page** — `Ctrl+F` with match feedback
- **Zoom** — `Ctrl++` / `Ctrl+-` / `Ctrl+0`, 30%–300%
- **Downloads** — accepted automatically to `~/Downloads` with status-bar toasts
- **Incognito windows** — `Ctrl+Shift+N`, off-the-record Chromium profile
- **Multiple windows** — `Ctrl+N`
- **Vector icons** — every icon hand-drawn with `QPainter`, no icon theme needed
- **Shortcuts** — `Ctrl+L` address bar, `Ctrl+H` home, `F5` reload, `Alt+←/→`
  back/forward, hamburger menu for everything

## Run it

```bash
pip install -r requirements.txt
python -m penguin_browser                 # opens penguin://home
python -m penguin_browser https://example.com
```

Needs Python 3.10+ and a desktop (X11/Wayland/Windows/macOS). On a minimal Linux box
you may need system libs:
`sudo apt install libgl1 libnss3 libxkbcommon0 libfontconfig1 libasound2`.

Settings live in `~/.config/penguin-browser/` (`bookmarks.json`, `history.json`).

## Download / build the app (exe)

Every push to `main` runs [`.github/workflows/build.yml`](.github/workflows/build.yml),
which tests the code and builds a single-file executable on three platforms with
PyInstaller (the exe icon is `assets/penguin.ico`):

| OS | Artifact (Actions → build → artifacts) |
|---|---|
| Windows | `penguin-browser-windows-x64.exe` — just double-click |
| Linux | `penguin-browser-linux-x64` — `chmod +x` then run |
| macOS | `penguin-browser-macos` — `chmod +x` then run |

Get them from the repo's **Actions** tab (any `build` run) — or, once a `v*` tag is
pushed (e.g. `git tag v0.1.0 && git push --tags`), the artifacts are attached to a
GitHub **Release** automatically.

Build locally instead:

```bash
pip install -r requirements.txt pyinstaller
pyinstaller penguin-browser.spec --noconfirm
./dist/penguin-browser        # dist\penguin-browser.exe on Windows
```

Or install as a `penguin-browser` command from the repo root:

```bash
pip install .
penguin-browser
```

## Tests

42 tests: pure unit tests (URL normalization, bookmarks/history stores, scheme pages,
icons, art pack) plus headless GUI tests that boot the real Chromium engine (offscreen), render
`penguin://home`, read the DOM, and exercise tabs, the toolbar, star bookmarking,
find-in-page, zoom, incognito mode, and the navigate-during-load race.

```bash
pip install pytest
pytest
```

GUI tests run with `QT_QPA_PLATFORM=offscreen` and software rendering flags set in
`tests/conftest.py`, so they work in CI without a display.

## Project layout

```
penguin_browser/
├── app.py          # QApplication factory, shared state, window management
├── main_window.py  # tabs, navigation, bookmarks, find, zoom, downloads
├── toolbar.py      # icon buttons + smart address bar + star + menu + mascot
├── findbar.py      # find-in-page bar
├── mascot.py       # Waddles: QPainter penguin (blink/flap/beanie)
├── icons.py        # hand-drawn vector icon set
├── art.py          # SVG illustration pack (aviator, sitting, empty states)
├── ../scripts/gen_art.py  # renders the art pack to docs/*.png
├── scheme.py       # penguin:// scheme handler + built-in pages
├── storage.py      # Bookmarks + History (JSON persistence)
├── theme.py        # ice/orange palette + stylesheet
└── url_utils.py    # URL vs. search normalization
tests/
├── conftest.py     # offscreen Qt env + fixtures
├── test_gui.py     # headless Chromium integration tests
├── test_icons.py
├── test_scheme_pages.py
├── test_storage.py
└── test_url_utils.py
```

## Credits

Mascot design inspired by a pilot penguin in an orange plane — Waddles wears his
orange beanie at all times. 🧡
