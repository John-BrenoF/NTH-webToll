if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parents[2] / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

import re

from webtoll.fechamento.elementos import VAZIAS

PADRAO = re.compile(r"<(/?)([A-Za-z][\w:-]*)([^<>]*)$")

JANELA = 2000


def _em_comentario(texto):
    return texto.rfind("<!--") > texto.rfind("-->")


def _em_bloco(texto, inicio, fim):
    return texto.rfind(inicio) > texto.rfind(fim)


def _aspas_equilibradas(texto):
    return texto.count('"') % 2 == 0


def contexto_de_fechamento(texto):
    fim = texto.rfind(">")
    if fim >= 0:
        return texto[fim + 1:]
    return texto


def tag_para_fechar(texto_antes):
    baixo = texto_antes.lower()
    if _em_comentario(baixo):
        return None
    if _em_bloco(baixo, "<script", "</script"):
        return None
    if _em_bloco(baixo, "<style", "</style"):
        return None
    contexto = contexto_de_fechamento(texto_antes)
    if not _aspas_equilibradas(contexto):
        return None
    casamento = PADRAO.search(contexto)
    if not casamento:
        return None
    barra, nome, resto = casamento.groups()
    if barra:
        return None
    if nome.lower() in VAZIAS:
        return None
    if resto.rstrip().endswith("/"):
        return None
    return nome
