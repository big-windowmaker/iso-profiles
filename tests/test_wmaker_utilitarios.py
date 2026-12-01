"""Edição wmaker: o sistema instalado traz o Timeshift e o Filelight.

O instalador descompacta o rootfs (Packages-Root) e o desktopfs
(Packages-Desktop); os pacotes de Packages-Live ficam só na sessão live.
"""
from pathlib import Path

WMAKER = Path(__file__).resolve().parent.parent / "bigcommunity" / "wmaker"


def _packages(path: Path) -> set:
    return {line.split()[-1] for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.lstrip().startswith("#")}


def test_timeshift_e_filelight_no_sistema_instalado():
    instalado = _packages(WMAKER / "Packages-Root") | _packages(WMAKER / "Packages-Desktop")
    removido = _packages(WMAKER / "Root-remove") | _packages(WMAKER / "Desktop-remove")
    for pacote in ("timeshift", "filelight"):
        assert pacote in instalado and pacote not in removido
