# -*- mode: python ; coding: utf-8 -*-
"""Linux sender build for PyInstaller.

The Windows spec intentionally remains separate because it collects pywin32
modules and Windows runtime DLLs that do not exist on Linux.
"""
from PyInstaller.utils.hooks import collect_data_files
from PyInstaller.utils.hooks import collect_dynamic_libs

from build_metadata import executable_name


datas = [
    ("airscan/ui.html", "."),
    ("airscan/ui.css", "."),
    ("airscan/ui.js", "."),
    ("airscan/icon.ico", "."),
]
datas += collect_data_files("webview")

binaries = collect_dynamic_libs("pyzbar")

a = Analysis(
    ["main.py"],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=[
        "webview.dom",
        "webview.platforms.gtk",
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        "win32api", "win32clipboard", "win32con", "win32gui", "win32ui",
        "pywin32", "pystray._win32",
        "numpy", "tkinter", "PySide6", "PyQt5", "PyQt6",
        "matplotlib", "scipy", "pandas",
        "PIL.AvifImagePlugin", "PIL.WebPImagePlugin", "PIL.ImageTk",
        "cryptography", "bcrypt",
    ],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name=executable_name("AirScan-QR", "version_info.txt"),
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    icon="airscan/icon.ico",
)
