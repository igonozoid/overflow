"""Registro do catálogo de objetos da Vellum Corp para as fases 51 a 1000.

Cada objeto é uma função que recebe a variante (0, 1...) e devolve um Img.
Cada variante tem título e duas legendas, em português, inglês e espanhol.
As cores são letras com sentido fixo (veja CORES): o desenho escolhe a cor
pelo que o objeto é (planta verde, papel claro), como nas fases à mão.
"""
from pincel import Img  # noqa: F401  (reexportado para os módulos de objetos)

CORES = {
    "k": "seguranca", "w": "limpeza", "b": "juridico", "r": "diretoria", "y": "operacoes",
    "g": "financeiro", "o": "marketing", "p": "pesquisa", "s": "ti", "a": "arquivo",
    "m": "almoxarifado", "h": "rh",
}

OBJETOS = []


def V(t_pt, t_en, t_es, *legendas):
    """Variante: título nas três línguas e legendas em trios (pt, en, es)."""
    assert len(legendas) % 3 == 0 and legendas, t_pt
    return dict(t=(t_pt, t_en, t_es), l=[tuple(legendas[k:k + 3]) for k in range(0, len(legendas), 3)])


def obj(setor, *variantes):
    def reg(fn):
        OBJETOS.append(dict(setor=setor, var=list(variantes), fn=fn, nome=fn.__name__))
        return fn
    return reg


# Fonte 3x5 para números e símbolos pintados nos objetos (sem palavras: o
# jogo tem vários idiomas e o desenho não deve depender de um deles).
FONTE = {
    "0": "111101101101111", "1": "010110010010111", "2": "111001111100111", "3": "111001111001111",
    "4": "101101111001001", "5": "111100111001111", "6": "111100111101111", "7": "111001001001001",
    "8": "111101111101111", "9": "111101111001111", "!": "010010010000010", "?": "110001010000010",
    "-": "000000111000000", ":": "000100000100000", "X": "101101010101101", "+": "000010111010000",
    "$": "011110010011110", "%": "101001010100101",
}


def escreve(img, x, y, texto, c, passo=4):
    """Escreve números e símbolos de 3x5 a partir de (x, y)."""
    for ch in texto:
        mapa = FONTE.get(ch)
        if mapa:
            for k in range(15):
                if mapa[k] == "1":
                    img.px(x + k % 3, y + k // 3, c)
        x += passo if ch != ":" else 2
    return img
