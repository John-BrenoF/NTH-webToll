if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parents[1] / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

POR_EXTENSAO = {
    ".html": "html",
    ".htm": "html",
    ".js": "javascript",
    ".mjs": "javascript",
    ".cjs": "javascript",
    ".jsx": "javascript",
    ".ts": "typescript",
    ".tsx": "typescript",
    ".css": "css",
    ".json": "json",
    ".jsonc": "json",
}


def linguagem_de(caminho):
    if not caminho:
        return None
    nome = str(caminho).lower()
    for extensao, linguagem in POR_EXTENSAO.items():
        if nome.endswith(extensao):
            return linguagem
    return None


def eh_html(caminho):
    return linguagem_de(caminho) == "html"
