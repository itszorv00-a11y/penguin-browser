"""Bookmarks and history with simple JSON persistence."""
import json
import time
from pathlib import Path


def default_config_dir() -> Path:
    return Path.home() / ".config" / "penguin-browser"


class Bookmarks:
    def __init__(self, path: Path | None = None):
        self.path = Path(path) if path else default_config_dir() / "bookmarks.json"
        self.items = []
        self._load()

    def _load(self) -> None:
        try:
            self.items = json.loads(self.path.read_text())
        except (OSError, ValueError):
            self.items = []

    def _save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.items, indent=2))

    def has(self, url: str) -> bool:
        return any(b["url"] == url for b in self.items)

    def add(self, title: str, url: str) -> None:
        if url and not self.has(url):
            self.items.append({"title": title or url, "url": url,
                               "added": int(time.time())})
            self.items.sort(key=lambda b: b["title"].lower())
            self._save()

    def remove(self, url: str) -> None:
        before = len(self.items)
        self.items = [b for b in self.items if b["url"] != url]
        if len(self.items) != before:
            self._save()

    def toggle(self, title: str, url: str) -> bool:
        if self.has(url):
            self.remove(url)
            return False
        self.add(title, url)
        return True


class History:
    def __init__(self, path: Path | None = None, limit: int = 500):
        self.path = Path(path) if path else default_config_dir() / "history.json"
        self.limit = limit
        self.items = []
        self._load()

    def _load(self) -> None:
        try:
            self.items = json.loads(self.path.read_text())
        except (OSError, ValueError):
            self.items = []

    def _save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.items[-self.limit:], indent=2))

    def add(self, title: str, url: str) -> None:
        if not url or url.startswith(("penguin:", "data:", "about:")):
            return
        self.items.append({"title": title or url, "url": url,
                           "visited": int(time.time())})
        del self.items[:-self.limit]
        self._save()

    def recent(self, n: int = 50) -> list:
        return list(reversed(self.items[-n:]))

    def clear(self) -> None:
        self.items = []
        self._save()


class AppState:
    """Shared across windows: bookmarks, history, and the active profile."""

    def __init__(self, bookmarks: Bookmarks | None = None,
                 history: History | None = None):
        self.bookmarks = bookmarks or Bookmarks()
        self.history = history or History()
