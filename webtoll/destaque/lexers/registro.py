if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parents[3] / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

from webtoll.destaque.lexers.css import LexerCss
from webtoll.destaque.lexers.html import LexerHtml
from webtoll.destaque.lexers.javascript import LexerJavascript
from webtoll.destaque.lexers.json import LexerJson
from webtoll.destaque.lexers.typescript import LexerTypescript

LEXERS = {
    "html": LexerHtml(),
    "javascript": LexerJavascript(),
    "typescript": LexerTypescript(),
    "css": LexerCss(),
    "json": LexerJson(),
}
