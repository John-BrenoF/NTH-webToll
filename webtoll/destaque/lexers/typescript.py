if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parents[3] / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

from webtoll.destaque.lexers.base import LexerDeRegex, compilar
from webtoll.destaque.lexers.javascript import PADROES as PADROES_JS
from webtoll.destaque.lexers.javascript import TAGS as TAGS_JS

PADROES = PADROES_JS + (
    r"(?P<definicao_ts>\b(?:interface|type|enum)\s+)(?P<def_nome_ts>[A-Za-z_$][\w$]*)",
    r"(?P<keyword_ts>\b(?:interface|type|enum|implements|declare|namespace|module"
    r"|readonly|public|private|protected|abstract|override|satisfies|keyof|infer"
    r"|asserts|as|is)\b)",
    r"(?P<tipo_ts>\b(?:any|string|number|boolean|void|never|unknown|object|symbol"
    r"|bigint)\b)",
)

TAGS = dict(TAGS_JS)
TAGS.update(
    {
        "definicao_ts": "keyword",
        "def_nome_ts": "definition",
        "keyword_ts": "keyword",
        "tipo_ts": "builtin",
    }
)


class LexerTypescript(LexerDeRegex):
    PADROES = PADROES
    TAGS = TAGS
    MESTRE = compilar(PADROES)
