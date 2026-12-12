if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parent / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from notohiis_core import CONTENT_CHANGED, FILE_CHANGED, THEME_CHANGED

from webtoll.destaque.aplicacao import DestaqueDeSintaxe
from webtoll.fechamento.teclado import FechadorDeTags


def setup(ctx):
    destaque = DestaqueDeSintaxe(ctx)
    ctx.external_plugins.append(destaque)
    ctx.events.on(FILE_CHANGED, destaque.ao_mudar_arquivo)
    ctx.events.on(CONTENT_CHANGED, destaque.ao_mudar_conteudo)
    ctx.events.on(THEME_CHANGED, destaque.ao_mudar_tema)
    destaque.ao_mudar_arquivo(ctx.current_file)

    fechador = FechadorDeTags(ctx)
    ctx.external_plugins.append(fechador)
    return None
