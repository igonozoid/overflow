"""Prévia do catálogo: cada variante de cada objeto, com o título embaixo.

Uso: python3 tools/desenhos/previa_catalogo.py [setor]
Salva em tools/capturas/catalogo_<setor ou tudo>.png
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

import catalogo  # noqa: E402,F401
from registro import CORES, OBJETOS  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HEX = {"seguranca": "464c5a", "limpeza": "c9ccd1", "juridico": "3d66b8", "diretoria": "b83a3a",
       "operacoes": "cfa437", "financeiro": "3c9149", "marketing": "cf6d2e", "pesquisa": "7a52b8",
       "ti": "38a9b4", "arquivo": "b3a586", "almoxarifado": "875c42", "rh": "c04e86"}


def rgb(depto):
    h = HEX[depto]
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def desenha(im, img, ox, oy, cel):
    d = ImageDraw.Draw(im)
    for y, linha in enumerate(img.linhas()):
        for x, ch in enumerate(linha):
            if ch != ".":
                d.rectangle([ox + x * cel, oy + y * cel, ox + x * cel + cel - 2, oy + y * cel + cel - 2], fill=rgb(CORES[ch]))


def main():
    setor = sys.argv[1] if len(sys.argv) > 1 else None
    itens = []
    for o in OBJETOS:
        if setor and o["setor"] != setor:
            continue
        for v, var in enumerate(o["var"]):
            itens.append((var["t"][0], o["fn"](v)))
    cel, col, lado = 7, 8, 30 * 7
    fonte = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13) \
        if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") else ImageFont.load_default()
    linhas = (len(itens) + col - 1) // col
    im = Image.new("RGB", (col * lado, linhas * (lado + 20)), (12, 14, 20))
    d = ImageDraw.Draw(im)
    for k, (titulo, img) in enumerate(itens):
        ox, oy = (k % col) * lado, (k // col) * (lado + 20)
        desenha(im, img, ox + (lado - img.w * cel) // 2, oy + (lado - img.h * cel) // 2, cel)
        d.text((ox + 4, oy + lado + 2), "%s %dx%d %d" % (titulo, img.w, img.h, len(img.cores_usadas())),
               fill=(220, 220, 220), font=fonte)
    destino = os.path.join(RAIZ, "tools", "capturas", "catalogo_%s.png" % (setor or "tudo"))
    im.save(destino)
    print(len(itens), "variantes ->", destino)


if __name__ == "__main__":
    main()
