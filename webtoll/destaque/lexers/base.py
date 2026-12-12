if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parents[3] / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

import re


class LexerDeRegex:
    PADROES = ()
    TAGS = {}
    MESTRE = None

    def extrair(self, conteudo, validas, deslocamento=0):
        tokens = []
        if self.MESTRE is None:
            return tokens
        for casamento in self.MESTRE.finditer(conteudo):
            for nome, tag in self.TAGS.items():
                if tag not in validas:
                    continue
                if casamento.group(nome) is None:
                    continue
                tokens.append(
                    (tag, casamento.start(nome) + deslocamento, casamento.end(nome) + deslocamento)
                )
        return tokens


def compilar(padroes):
    return re.compile("|".join(padroes))
