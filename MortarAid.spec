# python.exe -m PyInstaller --clean --noconfirm MortarAid.spec



# -*- mode: python ; coding: utf-8 -*-

import argparse
import sys
from pathlib import Path


parser = argparse.ArgumentParser()
parser.add_argument("--onefile", action="store_true", help="Build a standalone EXE.")
onefile = parser.parse_args().onefile
project_dir = Path(SPECPATH)


def collect_tk_runtime_binaries():
    binaries = []
    seen = set()
    base_prefix = Path(sys.base_prefix)
    candidate_dirs = [
        base_prefix / "Library" / "bin",
        base_prefix / "DLLs",
    ]
    required_dll_names = (
        "tcl86t.dll",
        "tk86t.dll",
        "libexpat.dll",
        "libssl-3-x64.dll",
        "libcrypto-3-x64.dll",
        "liblzma.dll",
        "libbz2.dll",
        "ffi.dll",
    )

    for folder in candidate_dirs:
        for dll_name in required_dll_names:
            dll_path = folder / dll_name
            if dll_path.exists():
                key = str(dll_path).lower()
                if key not in seen:
                    binaries.append((str(dll_path), "."))
                    seen.add(key)

    return binaries


tk_runtime_binaries = collect_tk_runtime_binaries()


a = Analysis(
    [str(project_dir / 'main.py')],
    pathex=[],
    binaries=tk_runtime_binaries,
    datas=[(str(project_dir / 'img' / filename), 'img') for filename in (
        'guide-step1.png',
        'guide-step2.png',
        'github-mark.png',
        'github-mark.LICENSE.txt',
        'icon.ico',
    )],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'numpy',
        'pandas',
        'scipy',
        'matplotlib',
        # PyAutoGUI is used for pointer position and screen size only.
        'pyscreeze',
        'mouseinfo',
        'pymsgbox',
        'PIL',
        'pkg_resources',
        'PyQt5',
        'PyQt6',
        'PySide2',
        'PySide6',
        'pyreadline3',
        'IPython',
        'jupyter',
        'notebook',
    ],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)
bundled_files = (a.binaries, a.datas) if onefile else ()

exe = EXE(
    pyz,
    a.scripts,
    *bundled_files,
    exclude_binaries=not onefile,
    name='MortarAid',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    uac_admin=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=[str(project_dir / 'img' / 'icon.ico')],
)

if not onefile:
    coll = COLLECT(
        exe,
        a.binaries,
        a.datas,
        strip=False,
        upx=False,
        upx_exclude=[],
        name='MortarAid',
    )
