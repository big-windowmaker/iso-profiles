"""Big WindowMaker ships Big WM FileViewer as its only file manager.

It depends on libthunarx, which provides and conflicts with thunar: the
plugins below resolve without the Thunar program, and naming thunar here
would break the installation.
"""

from __future__ import annotations

from pathlib import Path

PACKAGES = Path(__file__).resolve().parent.parent / "bigcommunity/wmaker/Packages-Desktop"


def _names() -> set[str]:
    names = set()
    for line in PACKAGES.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            names.add(line.split()[-1] if line.startswith(">") else line.split()[0])
    return names


def test_fileviewer_is_the_only_file_manager() -> None:
    names = _names()
    assert "big-wm-fileviewer" in names
    assert not {"thunar", "thunar-git"} & names
    # plugins and thumbnails keep working on top of it
    assert {"thunar-archive-plugin", "thunar-volman", "tumbler"} <= names


def test_tumbler_plugins_have_their_libraries() -> None:
    # tumbler installs the ODF, EPUB and RAW plugins but they load only with
    # these optional libraries (Beta 1: "not found" in ldd, no thumbnails)
    assert {"libgsf", "libgepub", "libopenraw"} <= _names()
