if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parents[3] / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

from webtoll.destaque.lexers.base import LexerDeRegex, compilar

PADROES = (
    r"(?P<comentario>//[^\n]*|/\*[\s\S]*?\*/)",
    r"(?P<chave>\"(?:\\.|[^\"\\])*\"(?=\s*:))",
    r"(?P<texto>\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\\n])*')",
    r"(?P<numero>-?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)",
    r"(?P<palavra>\b(?:true|false|null)\b)",
)

TAGS = {
    "comentario": "comment",
    "chave": "definition",
    "texto": "string",
    "numero": "number",
    "palavra": "keyword",
}


class LexerJson(LexerDeRegex):
    PADROES = PADROES
    TAGS = TAGS
    MESTRE = compilar(PADROES)
