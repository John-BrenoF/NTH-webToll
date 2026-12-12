if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parents[3] / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

from webtoll.destaque.lexers.base import LexerDeRegex, compilar

PADROES = (
    r"(?P<comentario>/\*[\s\S]*?\*/)",
    r"(?P<texto>\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*')",
    r"(?P<regra>@[a-zA-Z-]+)",
    r"(?P<hexa>#[0-9a-fA-F]{3,8}\b)",
    r"(?P<numero>-?(?:\b\d+\.?\d*|\.\d+)(?:px|em|rem|vh|vw|vmin|vmax|s|ms|deg|fr|ch|ex|pt|cm|mm|in|rad|turn)?\b)",
    r"(?P<pseudo>::[a-zA-Z][\w-]*)",
    r"(?P<propriedade>[{;]\s*)(?P<prop_nome>[-a-zA-Z]+)(?=\s*:)",
)

TAGS = {
    "comentario": "comment",
    "texto": "string",
    "regra": "keyword",
    "hexa": "number",
    "numero": "number",
    "pseudo": "keyword",
    "prop_nome": "builtin",
}


class LexerCss(LexerDeRegex):
    PADROES = PADROES
    TAGS = TAGS
    MESTRE = compilar(PADROES)
