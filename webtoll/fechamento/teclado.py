if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parents[2] / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

from webtoll.extensoes import eh_html
from webtoll.fechamento.analise import JANELA, tag_para_fechar


class FechadorDeTags:
    def __init__(self, ctx):
        self.ctx = ctx
        editor = getattr(ctx, "editor", None)
        if editor:
            editor.bind_key("<KeyPress>", self.ao_teclar)

    def ao_teclar(self, evento):
        if evento.char != ">":
            return None
        editor = getattr(self.ctx, "editor", None)
        if not editor:
            return None
        if not eh_html(self.ctx.current_file):
            return None
        if editor.get_selection_range():
            return None
        cursor = editor.get_cursor_index()
        if editor.get_char_at(cursor) == ">":
            return None
        inicio = editor.index_offset(cursor, -JANELA)
        antes = editor.get_text(inicio, cursor)
        nome = tag_para_fechar(antes)
        if not nome:
            return None
        fechamento = f"</{nome}>"
        if editor.get_text(cursor, editor.index_offset(cursor, len(fechamento))) == fechamento:
            return None
        editor.insert(f">{fechamento}", cursor)
        editor.set_cursor(editor.index_offset(cursor, 1))
        return "break"
