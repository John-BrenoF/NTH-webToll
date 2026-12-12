if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parents[3] / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

import re

from webtoll.destaque.lexers.base import LexerDeRegex, compilar
from webtoll.destaque.lexers.css import LexerCss
from webtoll.destaque.lexers.javascript import LexerJavascript

_JAVASCRIPT = LexerJavascript()
_CSS = LexerCss()

SUBLINGUAGENS = {
    "script": _JAVASCRIPT,
    "style": _CSS,
}

PADROES = (
    r"(?P<comentario><!--[\s\S]*?-->)",
    r"(?P<declaracao><![^>]*>)",
    r"(?P<tag_sinal></?)(?P<tag_nome>[A-Za-z][\w:-]*)",
    r"(?P<atributo>\b[A-Za-z_:][\w:.-]*)(?=\s*=)",
    r"(?P<valor>\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')",
)

TAGS = {
    "comentario": "comment",
    "declaracao": "comment",
    "tag_nome": "definition",
    "atributo": "builtin",
    "valor": "string",
}


class LexerHtml(LexerDeRegex):
    PADROES = PADROES
    TAGS = TAGS
    MESTRE = compilar(PADROES)
    FAIXAS = re.compile(r"<(script|style)\b[^>]*>([\s\S]*?)</\1\s*>", re.IGNORECASE)

    def extrair(self, conteudo, validas, deslocamento=0):
        tokens = []
        inicio = 0
        for casamento in self.FAIXAS.finditer(conteudo):
            tokens.extend(
                super().extrair(
                    conteudo[inicio:casamento.start(2)], validas, deslocamento + inicio
                )
            )
            sub = SUBLINGUAGENS[casamento.group(1).lower()]
            tokens.extend(
                sub.extrair(
                    conteudo[casamento.start(2):casamento.end(2)],
                    validas,
                    deslocamento + casamento.start(2),
                )
            )
            inicio = casamento.end(2)
        tokens.extend(super().extrair(conteudo[inicio:], validas, deslocamento + inicio))
        return tokens
