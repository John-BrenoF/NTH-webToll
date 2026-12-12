if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parents[2] / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

import bisect
import re


def inicios_de_linha(conteudo):
    inicios = [0]
    for casamento in re.finditer("\n", conteudo):
        inicios.append(casamento.end())
    return inicios


def para_indice_tk(deslocamento, inicios):
    linha = bisect.bisect_right(inicios, deslocamento) - 1
    coluna = deslocamento - inicios[linha]
    return f"{linha + 1}.{coluna}"
