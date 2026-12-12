if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parents[2] / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

import hashlib

from webtoll.destaque.coordenadas import inicios_de_linha, para_indice_tk
from webtoll.destaque.lexers.registro import LEXERS
from webtoll.extensoes import linguagem_de

CORES_PADRAO = {
    "keyword": "#ff79c6",
    "builtin": "#8be9fd",
    "string": "#f1fa8c",
    "comment": "#6272a4",
    "number": "#bd93f9",
    "definition": "#50fa7b",
}


class DestaqueDeSintaxe:
    def __init__(self, ctx):
        self.ctx = ctx
        self.tags = tuple(CORES_PADRAO)
        self.assinatura = None

    def _cores(self):
        cores = dict(CORES_PADRAO)
        try:
            cores.update(self.ctx.theme.get("syntax", {}) or {})
        except Exception:
            pass
        return cores

    def configurar_tags(self):
        editor = self.ctx.editor
        if not editor:
            return
        for nome_tag, cor in self._cores().items():
            if cor:
                editor.configure_tag(nome_tag, foreground=cor)

    def _limpar(self):
        editor = self.ctx.editor
        self.assinatura = None
        if not editor:
            return
        for nome_tag in self.tags:
            editor.remove_tag(nome_tag, "1.0", "end")

    def _destacar(self, conteudo):
        editor = self.ctx.editor
        arquivo = self.ctx.current_file
        if not editor or not arquivo:
            return
        linguagem = linguagem_de(arquivo)
        if linguagem is None:
            return
        lexer = LEXERS[linguagem]
        digest = hashlib.md5(conteudo.encode("utf-8", errors="ignore")).hexdigest()
        assinatura = (str(arquivo), digest)
        if assinatura == self.assinatura:
            return
        cores = self._cores()
        validas = {tag for tag in self.tags if cores.get(tag)}
        for nome_tag in validas:
            editor.remove_tag(nome_tag, "1.0", "end")
        inicios = inicios_de_linha(conteudo)
        for nome_tag, inicio, fim in lexer.extrair(conteudo, validas):
            editor.apply_tag(
                nome_tag,
                para_indice_tk(inicio, inicios),
                para_indice_tk(fim, inicios),
            )
        self.assinatura = assinatura

    def ao_mudar_arquivo(self, arquivo):
        try:
            self.assinatura = None
            self.configurar_tags()
            editor = self.ctx.editor
            if editor and arquivo and linguagem_de(arquivo) is not None:
                self._destacar(editor.get_text())
            else:
                self._limpar()
        except Exception as erro:
            print(f"[webtoll] ao_mudar_arquivo: {erro}")

    def ao_mudar_conteudo(self, conteudo):
        try:
            if conteudo is None:
                return
            self._destacar(conteudo)
        except Exception as erro:
            print(f"[webtoll] ao_mudar_conteudo: {erro}")

    def ao_mudar_tema(self, *args):
        try:
            self.configurar_tags()
        except Exception as erro:
            print(f"[webtoll] ao_mudar_tema: {erro}")
