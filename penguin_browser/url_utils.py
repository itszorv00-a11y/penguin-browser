"""URL / query normalization helpers (pure logic, unit-tested)."""

from urllib.parse import quote_plus

SEARCH_ENGINE = "https://duckduckgo.com/?q={}"

SPECIAL_URLS = {"penguin://home", "penguin://about"}

def normalize_input(text: str) -> str:
    """Turn whatever the user typed into a loadable URL string.

    - blank            -> penguin://home
    - penguin://...    -> as-is
    - has scheme       -> as-is
    - looks like host  -> https://host
    - anything else    -> search query
    """
    text = (text or "").strip()
    if not text:
        return "penguin://home"
    if text.lower().startswith("penguin:"):
        lowered = text.lower()
        return lowered if lowered in SPECIAL_URLS or lowered.startswith(
            "penguin://") else "penguin://home"
    if "://" in text:
        return text
    if looks_like_host(text):
        return "https://" + text
    return search_url(text)

def looks_like_host(text: str) -> bool:
    text = text.strip()
    if " " in text:
        return False
    if text.startswith("localhost"):
        return True
    host = text.split("/")[0].split(":")[0]
    if not host:
        return False
    if host.endswith(".") or "." not in host:
        return False
    tld = host.rsplit(".", 1)[-1].lower()
    return tld.isalpha() and 2 <= len(tld) <= 24

def search_url(query: str) -> str:
    return SEARCH_ENGINE.format(quote_plus(query.strip()))
