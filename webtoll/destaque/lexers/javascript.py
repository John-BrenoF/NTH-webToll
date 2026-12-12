if __name__ == "__main__":
    from pathlib import Path
    import runpy

    runpy.run_path(str(Path(__file__).resolve().parents[3] / "aviso.py"), run_name="__main__")
    raise SystemExit(1)

from webtoll.destaque.lexers.base import LexerDeRegex, compilar

PADROES = (
    r"(?P<comentario_bloco>/\*[\s\S]*?\*/)",
    r"(?P<comentario_linha>//[^\n]*)",
    r"(?P<template>`(?:\\.|[^`\\])*`)",
    r"(?P<texto>\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*')",
    r"(?<![A-Za-z0-9_$])(?P<jsx_sinal></?)(?P<jsx_nome>[A-Za-z][\w.]*)",
    r"(?P<numero>\b(?:0[xXbBoO][0-9a-fA-F_]+|\d[\d_]*(?:\.\d[\d_]*)?(?:[eE][+-]?\d[\d_]*)))",
    r"(?P<definicao>\b(?:function|class)\s+)(?P<def_nome>[A-Za-z_$][\w$]*)",
    r"(?P<definicao_var>\b(?:const|let|var)\s+)(?P<def_nome_var>[A-Za-z_$][\w$]*)",
    r"(?P<keyword>\b(?:async|await|break|case|catch|class|const|continue|debugger"
    r"|default|delete|do|else|export|extends|finally|for|from|function|if|import|in"
    r"|instanceof|let|new|of|return|static|super|switch|this|throw|try|typeof|var"
    r"|void|while|with|yield|true|false|null|undefined)\b)",
    r"(?P<builtin>\b(?:console|window|document|Math|JSON|Promise|Array|Object|String"
    r"|Number|Boolean|Symbol|Map|Set|WeakMap|WeakSet|Date|RegExp|Error|TypeError"
    r"|NaN|Infinity|parseInt|parseFloat|isNaN|setTimeout|setInterval|clearTimeout"
    r"|clearInterval|fetch|globalThis|process|require|module|exports|localStorage"
    r"|navigator|location|history|alert)\b)",
)

TAGS = {
    "comentario_bloco": "comment",
    "comentario_linha": "comment",
    "template": "string",
    "texto": "string",
    "jsx_nome": "definition",
    "numero": "number",
    "definicao": "keyword",
    "def_nome": "definition",
    "definicao_var": "keyword",
    "def_nome_var": "definition",
    "keyword": "keyword",
    "builtin": "builtin",
}


class LexerJavascript(LexerDeRegex):
    PADROES = PADROES
    TAGS = TAGS
    MESTRE = compilar(PADROES)
