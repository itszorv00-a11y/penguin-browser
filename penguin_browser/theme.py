"""Ice-and-orange palette shared by widgets and the stylesheet."""

PALETTE = {
    "bg": "#eaf6fc",
    "panel": "#f7fcff",
    "ice": "#cfeaf7",
    "ice_deep": "#a8d8ee",
    "ink": "#24323c",
    "ink_soft": "#5d7684",
    "accent": "#ff9a3c",
    "accent_deep": "#f57f17",
    "belly": "#ffffff",
    "danger": "#e2574c",
}

def page_css() -> str:
    p = PALETTE
    return f"""
    body {{
        margin: 0; padding: 32px;
        background: {p['bg']};
        color: {p['ink']};
        font-family: 'Segoe UI', 'Noto Sans', sans-serif;
    }}
    .wrap {{ max-width: 720px; margin: 0 auto; }}
    h2 {{ color: {p['ink']}; }}
    ul.list {{ list-style: none; padding: 0; }}
    ul.list li {{
        background: {p['panel']};
        border: 1px solid {p['ice']};
        border-radius: 10px;
        padding: 8px 14px; margin: 6px 0;
    }}
    ul.list a {{ color: {p['ink']}; text-decoration: none; }}
    ul.list a:hover {{ color: {p['accent_deep']}; }}
    .empty {{ color: {p['ink_soft']}; font-style: italic; }}
    .art {{ display: flex; justify-content: center; margin: 18px 0 6px 0; }}
    """

def stylesheet() -> str:
    p = PALETTE
    return f"""
    QMainWindow, #TabBar {{ background: {p['bg']}; }}
    QWidget#Toolbar {{
        background: {p['panel']};
        border-bottom: 1px solid {p['ice_deep']};
    }}
    QTabBar::tab {{
        background: {p['ice']};
        color: {p['ink']};
        padding: 6px 12px;
        margin: 4px 2px 0 2px;
        border-top-left-radius: 8px;
        border-top-right-radius: 8px;
        border: none;
    }}
    QTabBar::tab:selected {{ background: {p['panel']}; }}
    QTabBar::tab:!selected {{ color: {p['ink_soft']}; }}
    QLineEdit#UrlBar {{
        background: {p['ice']};
        color: {p['ink']};
        border: 1px solid transparent;
        border-radius: 14px;
        padding: 5px 12px;
        font-size: 13px;
        selection-background-color: {p['accent']};
    }}
    QLineEdit#UrlBar:focus {{
        background: white;
        border: 1px solid {p['accent']};
    }}
    QToolButton {{
        background: transparent;
        border: none;
        border-radius: 12px;
        padding: 4px;
        font-size: 14px;
        color: {p['ink']};
    }}
    QToolButton:hover {{ background: {p['ice']}; }}
    QToolButton:pressed {{ background: {p['ice_deep']}; }}
    QToolButton:disabled {{ color: {p['ice_deep']}; }}
    QMenu {{
        background: {p['panel']};
        color: {p['ink']};
        border: 1px solid {p['ice_deep']};
        border-radius: 8px;
        padding: 4px;
    }}
    QMenu::item:selected {{ background: {p['ice']}; border-radius: 6px; }}
    QScrollArea {{ border: none; }}
    """

def newtab_css() -> str:
    p = PALETTE
    return f"""
    body {{
        margin: 0; height: 100vh;
        display: flex; flex-direction: column;
        background: linear-gradient(180deg, {p['bg']} 0%, #dceef9 55%, #ffe0b2 100%);
        font-family: 'Segoe UI', 'Noto Sans', sans-serif;
        color: {p['ink']};
        overflow: hidden;
    }}
    .sky {{
        position: fixed; inset: 0 0 auto 0; height: 46vh;
        pointer-events: none;
    }}
    .plane {{
        position: fixed; top: 9vh; left: -360px;
        animation: fly 26s linear infinite;
    }}
    @keyframes fly {{
        0%   {{ transform: translateX(0) translateY(0); }}
        25%  {{ transform: translateX(38vw) translateY(-2vh); }}
        50%  {{ transform: translateX(76vw) translateY(1vh); }}
        75%  {{ transform: translateX(105vw) translateY(-1.5vh); }}
        100% {{ transform: translateX(140vw) translateY(0); }}
    }}
    .prop {{
        transform-origin: 318px 100px;
        animation: spin 0.5s linear infinite;
    }}
    @keyframes spin {{
        from {{ transform: rotate(0deg); }}
        to   {{ transform: rotate(180deg); }}
    }}
    .card {{
        flex: 1;
        display: flex; flex-direction: column; align-items: center;
        justify-content: center;
    }}
    h1 {{ font-size: 30px; margin: 8px 0 2px 0; letter-spacing: 0.5px; }}
    h1 .orange {{ color: {p['accent']}; }}
    .tag {{ color: {p['ink_soft']}; margin: 0 0 18px 0; font-size: 14px; }}
    form {{ width: min(560px, 80vw); }}
    .search {{
        width: 100%; box-sizing: border-box;
        padding: 12px 20px;
        font-size: 16px;
        border: 2px solid {p['ice_deep']};
        border-radius: 24px;
        outline: none;
        background: white;
        color: {p['ink']};
        transition: border-color .2s, box-shadow .2s;
    }}
    .search:focus {{
        border-color: {p['accent']};
        box-shadow: 0 0 0 4px rgba(255, 154, 60, .18);
    }}
    .shortcut-hint {{
        margin-top: 26px; color: {p['ink_soft']}; font-size: 12.5px;
    }}
    .shortcut-hint a {{ color: {p['accent_deep']}; text-decoration: none; }}
    kbd {{
        background: {p['ice']}; border-radius: 5px;
        padding: 2px 7px; font-size: 11.5px; color: {p['ink']};
    }}
    .bubble {{
        margin-top: 4px;
        background: white; color: {p['ink']};
        border: 2px solid {p['ice_deep']};
        padding: 8px 16px; border-radius: 16px;
        font-size: 14px;
        position: relative;
    }}
    .bubble::after {{
        content: ''; position: absolute; top: -10px; left: 50%;
        margin-left: -6px;
        border: 6px solid transparent;
        border-bottom-color: {p['ice_deep']};
    }}
    .waddle {{
        animation: bob 3s ease-in-out infinite;
    }}
    @keyframes bob {{
        0%, 100% {{ transform: translateY(0); }}
        50% {{ transform: translateY(-7px); }}
    }}
    """


base_css = newtab_css
