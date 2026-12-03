# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller spec: builds a single-file executable for the current platform."""
import os

import PySide6

block_cipher = None
pyside_dir = os.path.dirname(PySide6.__file__)
qt_dir = os.path.join(pyside_dir, "Qt")


def qt_tree(name):
    entries = []
    src = os.path.join(qt_dir, name)
    if not os.path.isdir(src):
        return entries
    for root, _dirs, files in os.walk(src):
        for f in files:
            path = os.path.join(root, f)
            rel = os.path.join("PySide6", os.path.relpath(os.path.dirname(path), pyside_dir))
            entries.append((path, rel))
    return entries


plugin_groups = [
    "plugins/platforms",
    "plugins/platformthemes",
    "plugins/platforminputcontexts",
    "plugins/imageformats",
    "plugins/iconengines",
    "plugins/styles",
    "plugins/tls",
    "plugins/generic",
    "plugins/networkinformation",
    "plugins/xcbglintegrations",
    "resources",
    "translations/qtwebengine_locales",
    "translations/qtwebengine_*.qm",
]
datas = []
for group in plugin_groups:
    if "*" in group:
        import glob
        for path in glob.glob(os.path.join(qt_dir, group)):
            rel = os.path.join("PySide6", os.path.relpath(os.path.dirname(path), pyside_dir))
            datas.append((path, rel))
    else:
        datas += qt_tree(group)

webengine_process = os.path.join(qt_dir, "libexec", "QtWebEngineProcess")
binaries = []
if os.path.exists(webengine_process):
    binaries.append((webengine_process, os.path.join("PySide6", "Qt", "libexec")))

a = Analysis(
    ["run.py"],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=[
        "PySide6.QtWebEngineCore",
        "PySide6.QtWebEngineWidgets",
        "PySide6.QtWebChannel",
    ],
    hookspath=[],
    hooksconfig={},
    excludes=["tkinter"],
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="penguin-browser",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon="assets/penguin.ico",
)
