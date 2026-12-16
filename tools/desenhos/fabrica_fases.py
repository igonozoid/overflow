"""Monta os desenhos das fases 51 a 1000 a partir do catálogo de objetos.

Cada andar é um setor da Vellum Corp (TI, RH, Financeiro...). O andar
mostra todos os objetos do setor e completa com objetos comuns e de outros
setores, sempre os menos usados até ali, sem repetir objeto no mesmo andar
nem no andar anterior. A última fase de cada andar é a porta do elevador.

Nos andares mais fundos o objeto aparece como prova fotografada: polaroide,
ficha, saco de prova ou foto de perícia com régua. A moldura aumenta o
desenho e põe mais cores, para a dificuldade continuar subindo.

Saídas:
  levels/catalogo.json                  desenhos, cores e textos em português
  tools/desenhos/fabrica_textos.json    títulos e legendas em pt, en e es
  tools/capturas/fabrica_andares.png    prévia de alguns andares

Uso: python3 tools/desenhos/fabrica_fases.py
"""
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
import catalogo  # noqa: E402,F401
from pincel import Img  # noqa: E402
from registro import CORES, OBJETOS, escreve  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
POR_ANDAR = 25
SUBSOLOS = 20
TOTAL = 1000 + SUBSOLOS * POR_ANDAR
PRIMEIRA = 50
# A curva de dificuldade vai de 0 (fase 51) a 1 (térreo) e segue subindo no subsolo.
FIM_CURVA = 1000
ANDARES = [40, 39, 38, 37, 36, 35, 34, 33, 32, 31, 30, 29, 28, 27, 26, 25, 24, 23, 22, 21, 20, 19, 18, 17,
           16, 15, 14, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0] + [-n for n in range(1, SUBSOLOS + 1)]
# Subsolo: cada quatro andares são um setor, só com objetos próprios do subsolo.
SETORES_SUBSOLO = ["maquinas", "arquivo_morto", "alojamento", "laboratorio", "fundo"]
ORDEM_SETORES = ["ti", "rh", "financeiro", "limpeza", "juridico", "marketing", "almoxarifado", "pesquisa",
                 "diretoria", "operacoes", "arquivo", "seguranca"]
COR_SETOR = {"ti": "s", "rh": "h", "financeiro": "g", "limpeza": "w", "juridico": "b", "marketing": "o",
             "almoxarifado": "m", "pesquisa": "p", "diretoria": "r", "operacoes": "y", "arquivo": "a",
             "seguranca": "k", "recepcao": "b", "maquinas": "y", "arquivo_morto": "a", "alojamento": "m",
             "laboratorio": "p", "fundo": "r"}
FUNDOS_RESERVA = ["k", "a", "b", "m", "g", "p", "s", "h", "o", "y", "r", "w"]
LADO_MAX = 30
# Ordem em que as combinações (variante, legenda) de um objeto aparecem.
COMBOS = [(0, 0), (1, 0), (0, 1), (1, 1)]

PORTA = ("Porta do Elevador", "Elevator Door", "Puerta del Ascensor")
LEGENDAS_PORTA = [
    ("Fim do expediente neste andar. O elevador só desce.",
     "End of the workday on this floor. The elevator only goes down.",
     "Fin de la jornada en este piso. El ascensor solo baja."),
    ("O botão de subir foi removido na última reforma.",
     "The up button was removed in the last renovation.",
     "El botón de subir se quitó en la última reforma."),
    ("A porta abre antes de alguém apertar o botão.",
     "The door opens before anyone presses the button.",
     "La puerta se abre antes de que alguien pulse el botón."),
    ("Lá dentro, a música ambiente toca um pouco mais devagar a cada andar.",
     "Inside, the elevator music plays a little slower on every floor.",
     "Dentro, la música suena un poco más lenta en cada piso."),
    ("O espelho do elevador mostra uma pessoa a mais.",
     "The elevator mirror shows one extra person.",
     "El espejo del ascensor muestra a una persona de más."),
    ("O painel não mostra este andar. Você está nele mesmo assim.",
     "The panel doesn't show this floor. You're on it anyway.",
     "El panel no muestra este piso. Igual estás en él."),
    ("Capacidade: 8 pessoas. Sempre entram 9.",
     "Capacity: 8 people. Nine always get in.",
     "Capacidad: 8 personas. Siempre entran 9."),
    ("As portas fecham sozinhas exatamente às 18h.",
     "The doors close themselves at exactly 6 p.m.",
     "Las puertas se cierran solas a las 18 h en punto."),
]
FINAL = ("A Última Porta", "The Last Door", "La Última Puerta")
LEGENDA_FINAL = ("Não tem número, nem maçaneta. Do outro lado, alguém bate o ponto por você.",
                 "No number, no handle. On the other side, someone clocks in for you.",
                 "Sin número ni picaporte. Del otro lado, alguien ficha por ti.")
SAIDA = ("Porta Giratória", "Revolving Door", "Puerta Giratoria")
LEGENDA_SAIDA = ("A saída do prédio. Ela gira, gira e sempre devolve você para dentro.",
                 "The way out of the building. It spins and spins and always lets you back in.",
                 "La salida del edificio. Gira y gira, y siempre te devuelve adentro.")


# ------------------------------------------------------------------ molduras

def cola(dst, src, ox, oy):
    for y, linha in enumerate(src.linhas()):
        for x, ch in enumerate(linha):
            if ch != ".":
                dst.px(ox + x, oy + y, ch)
    return dst


def livre(usadas, preferidas):
    for c in preferidas:
        if c not in usadas:
            return c
    return preferidas[0]


def polaroide(obj, fundo):
    i = Img(obj.w + 6, obj.h + 9)
    i.ret(0, 0, i.w - 1, i.h - 1, "w").ret(2, 2, i.w - 3, obj.h + 3, fundo)
    cola(i, obj, 3, 3)
    caneta = "b" if fundo != "b" else "k"
    y = obj.h + 6
    i.linha(3, y, 3 + max(3, obj.w // 2), y, caneta).px(4 + max(3, obj.w // 2), y - 1, caneta)
    return i


def ficha(obj, fundo):
    usadas = set(obj.cores_usadas())
    papel = livre(usadas, ["w", "a"])
    i = Img(obj.w + 4, obj.h + 10)
    i.ret(0, 1, i.w - 1, i.h - 1, papel).ret(0, 1, i.w - 1, 3, fundo)
    cola(i, obj, 2, 5)
    linha = "k" if fundo != "k" else "b"
    i.ret(2, obj.h + 6, 2 + (obj.w * 2) // 3, obj.h + 6, linha).ret(2, obj.h + 8, 2 + obj.w // 3, obj.h + 8, linha)
    i.ret(i.w - 4, 0, i.w - 3, 5, "k" if papel != "k" else "a").px(i.w - 4, 6, "k")
    return i


def saco(obj, fundo):
    i = Img(obj.w + 4, obj.h + 9)
    i.borda(0, 2, i.w - 1, i.h - 1, "s").ret(0, 0, i.w - 1, 1, "r")
    cola(i, obj, 2, 4)
    lx = i.w - 9 if i.w >= 12 else 1
    i.ret(lx, obj.h + 5, i.w - 2, i.h - 2, "w").ret(lx + 1, obj.h + 6, i.w - 3, obj.h + 6, "k")
    return i


def pericia(obj, fundo):
    i = Img(obj.w + 4, obj.h + 8)
    i.ret(0, 0, i.w - 1, i.h - 1, fundo)
    cola(i, obj, 2, 2)
    a, b = ("w", "k") if fundo not in ("w", "k") else ("y", "m")
    y = obj.h + 4
    for x in range(1, i.w - 6):
        i.ret(x, y, x, y + 1, a if (x // 2) % 2 == 0 else b)
    tx = i.w - 5
    i.poli([(tx, y + 3), (tx + 2, y - 1), (tx + 4, y + 3)], "y" if fundo != "y" else "o").px(tx + 2, y + 1, "k")
    return i


MOLDURAS = [("polaroide", 0.10, polaroide), ("ficha", 0.25, ficha), ("saco", 0.40, saco), ("pericia", 0.55, pericia)]


# --------------------------------------------------------------- portas

def porta(andar, k):
    w = int(16 + 6 * k)
    h = w + 4
    i = Img(w, h)
    i.ret(0, 0, w - 1, h - 1, "k").ret(2, 8, w - 3, h - 1, "w").ret(w // 2 - 1, 8, w // 2, h - 1, "a")
    i.ret(3, 1, w - 4, 6, "m").ret(4, 2, w - 5, 5, "k")
    txt = "T" if andar == 0 else str(andar)
    if andar == 0:
        i.ret(w // 2 - 2, 2, w // 2 + 1, 2, "y").ret(w // 2 - 1, 3, w // 2, 5, "y")
    else:
        x = w // 2 - (len(txt) * 4 - 1) // 2
        for ch in txt:
            escreve(i, x, 1, ch, "y")
            x += 4
    for y in range(10, h - 2, 4):
        i.px(3, y, "a").px(w - 4, y, "a")
    i.ret(w // 2 - 4, h - 3, w // 2 + 3, h - 3, "s")
    return i


def porta_giratoria():
    i = Img(24, 26)
    i.ret(0, 0, 23, 3, "k").ret(2, 1, 21, 2, "y").ret(0, 4, 1, 25, "k").ret(22, 4, 23, 25, "k")
    i.ret(2, 4, 21, 24, "s").ret(11, 4, 12, 24, "k").linha(3, 7, 10, 12, "w").linha(13, 12, 20, 7, "w")
    i.ret(4, 13, 9, 13, "a").ret(14, 13, 19, 13, "a").ret(0, 25, 23, 25, "a")
    for x, y in [(5, 20), (17, 18), (8, 6)]:
        i.px(x, y, "w")
    return i


def porta_final():
    i = Img(24, 28)
    i.ret(0, 0, 23, 27, "k").ret(3, 3, 20, 27, "r").ret(5, 5, 18, 27, "k")
    i.ret(6, 6, 17, 26, "r").ret(11, 6, 12, 26, "k")
    for y in range(9, 26, 4):
        i.px(8, y, "k").px(15, y, "k")
    i.ret(9, 0, 14, 1, "y").ret(10, 1, 13, 1, "o")
    i.ret(2, 27, 21, 27, "w")
    return i


# ------------------------------------------------------------- desenho único

def chave_desenho(img):
    return "\n".join(img.linhas())


def espelho(img):
    i = Img(img.w, img.h)
    for y, linha in enumerate(img.linhas()):
        for x, ch in enumerate(linha):
            if ch != ".":
                i.px(img.w - 1 - x, y, ch)
    return i


def unico(img_base, img, k, setor, vistos):
    """Devolve um desenho que nenhuma fase anterior usou.

    Se o objeto já apareceu igual (mesma variante, mesma moldura, mesmas
    cores), troca a moldura ou a cor do fundo; só em último caso espelha.
    Não sorteia nada, para as outras fases continuarem iguais."""
    if chave_desenho(img) not in vistos:
        return img
    usadas = img_base.cores_usadas()
    fundos = [COR_SETOR[setor]] + [c for c in FUNDOS_RESERVA if c != COR_SETOR[setor]]
    fundos = [c for c in fundos if c not in usadas] or fundos
    permitidas = [m for m in MOLDURAS if k >= m[1]]
    outras = [m for m in MOLDURAS if k < m[1]]
    for grupo in (permitidas, outras):
        for _, _, f in grupo:
            for fundo in fundos:
                nova = f(img_base, fundo)
                if max(nova.w, nova.h) <= LADO_MAX and chave_desenho(nova) not in vistos:
                    return nova
    # Objetos altos demais para as molduras: só um fundo de cor, com 1 de margem.
    for fundo in fundos:
        nova = Img(img_base.w + 2, img_base.h + 2)
        nova.ret(0, 0, nova.w - 1, nova.h - 1, fundo)
        cola(nova, img_base, 1, 1)
        if max(nova.w, nova.h) <= LADO_MAX and chave_desenho(nova) not in vistos:
            return nova
    for cand in (espelho(img_base), espelho(img)):
        if chave_desenho(cand) not in vistos:
            return cand
    raise RuntimeError("sem desenho único: %dx%d\n%s" % (img_base.w, img_base.h, chave_desenho(img_base)))


# ------------------------------------------------------------- montagem

def montar():
    rng = random.Random(1000)
    usos = {id(o): 0 for o in OBJETOS}
    ultimo_andar = {id(o): -9 for o in OBJETOS}
    titulos, legendas = [], []

    def idx(lista, trio):
        if trio not in lista:
            lista.append(trio)
        return lista.index(trio)

    fases = []
    vistos = set()
    for a_idx in range(PRIMEIRA // POR_ANDAR, TOTAL // POR_ANDAR):
        andar = ANDARES[a_idx]
        subsolo = andar < 0
        if subsolo:
            setor = SETORES_SUBSOLO[min((-andar - 1) * len(SETORES_SUBSOLO) // SUBSOLOS, len(SETORES_SUBSOLO) - 1)]
        else:
            setor = "recepcao" if andar == 0 else ORDEM_SETORES[(a_idx - 2) % len(ORDEM_SETORES)]
        base = a_idx * POR_ANDAR
        k = (base - PRIMEIRA) / (FIM_CURVA - PRIMEIRA)
        maxc = 4 + int(k * 6)

        def chave(o):
            v, _ = COMBOS[usos[id(o)] % len(COMBOS)]
            ncores = len(o["fn"](v).cores_usadas())
            return (ncores > maxc, usos[id(o)], rng.random())

        livres = [o for o in OBJETOS if ultimo_andar[id(o)] < a_idx - 1 and (o["setor"] != "recepcao" or andar <= 1)
                  and (o["setor"] in SETORES_SUBSOLO) == subsolo]
        proprios = sorted([o for o in livres if o["setor"] == setor], key=chave)
        outros = sorted([o for o in livres if o["setor"] != setor], key=chave)
        n_proprios = min(len(proprios), 14 if subsolo else 11)
        escolha = proprios[:n_proprios] + outros[:24 - n_proprios]
        itens = []
        for o in escolha:
            v, lg = COMBOS[usos[id(o)] % len(COMBOS)]
            usos[id(o)] += 1
            ultimo_andar[id(o)] = a_idx
            itens.append((o, v, lg))
        # Moldura: nenhuma no começo, quase sempre no fim.
        desenhos = []
        for o, v, lg in itens:
            img = o["fn"](v)
            usadas = img.cores_usadas()
            fundo = livre(usadas, [COR_SETOR[setor]] + FUNDOS_RESERVA)
            prob = 0.0 if k < 0.06 else 0.25 + 0.7 * k
            if subsolo:
                # Objetos novos: metade aparece sem moldura, para serem vistos.
                prob = 0.5
            if rng.random() < prob:
                opcoes = [m for m in MOLDURAS if k >= m[1]]
                rng.shuffle(opcoes)
                for _, _, f in opcoes:
                    nova = f(img, fundo)
                    if max(nova.w, nova.h) <= LADO_MAX:
                        img = nova
                        break
            # No subsolo, objeto pequeno ou com poucas cores sempre ganha moldura:
            # a dificuldade não pode cair abaixo da dos andares de cima.
            if subsolo and img.w * img.h == o["fn"](v).w * o["fn"](v).h:
                celulas = sum(ch != "." for linha in img.linhas() for ch in linha)
                if celulas < 260 or len(img.cores_usadas()) < 5:
                    for _, _, f in sorted(MOLDURAS, key=lambda m: (len(o["nome"]) + MOLDURAS.index(m)) % len(MOLDURAS)):
                        nova = f(img, fundo)
                        if max(nova.w, nova.h) <= LADO_MAX:
                            img = nova
                            break
                    else:
                        # Alto demais para as molduras: placa de fundo com 3 de margem.
                        nova = Img(img.w + 6, img.h + 4)
                        nova.ret(0, 0, nova.w - 1, nova.h - 1, fundo).borda(0, 0, nova.w - 1, nova.h - 1, "k" if fundo != "k" else "a")
                        img = cola(nova, img, 3, 2)
            # Nenhuma fase repete o desenho de outra.
            img = unico(o["fn"](v), img, k, setor, vistos)
            vistos.add(chave_desenho(img))
            desenhos.append((img, o, v, lg))
        # Dente de serra: os desenhos com mais cores nos picos (fases 5, 10...),
        # os mais simples logo depois deles.
        desenhos.sort(key=lambda d: (len(d[0].cores_usadas()), d[0].w * d[0].h))
        simples, dificeis, meio = desenhos[:5], desenhos[-4:], desenhos[5:-4]
        rng.shuffle(meio)
        ordem = []
        for pos in range(24):
            if pos % 5 == 0:
                ordem.append(simples.pop(0))
            elif pos % 5 == 4:
                ordem.append(dificeis.pop(0))
            else:
                ordem.append(meio.pop(0))
        for img, o, v, lg in ordem:
            var = o["var"][v]
            fases.append(dict(t=idx(titulos, var["t"]), l=idx(legendas, var["l"][lg]), img=img, nome=o["nome"],
                              setor=setor, andar=andar))
        if andar == -SUBSOLOS:
            img = porta_final()
            fases.append(dict(t=idx(titulos, FINAL), l=idx(legendas, LEGENDA_FINAL), img=img, nome="final",
                              setor=setor, andar=andar))
        elif andar == 0:
            img = porta_giratoria()
            fases.append(dict(t=idx(titulos, SAIDA), l=idx(legendas, LEGENDA_SAIDA), img=img, nome="saida",
                              setor=setor, andar=andar))
        else:
            img = porta(andar, k)
            leg = LEGENDAS_PORTA[a_idx % len(LEGENDAS_PORTA)]
            fases.append(dict(t=idx(titulos, PORTA), l=idx(legendas, leg), img=img, nome="porta", setor=setor,
                              andar=andar))
    return fases, titulos, legendas, usos


def main():
    fases, titulos, legendas, usos = montar()
    assert len(fases) == TOTAL - PRIMEIRA, len(fases)
    n_sub = sum(1 for f in fases if f["andar"] < 0)
    print("subsolo: %d fases" % n_sub)
    saida = {
        "titulos": [t[0] for t in titulos],
        "legendas": [l[0] for l in legendas],
        "fases": [{"t": f["t"], "l": f["l"], "cores": {c: CORES[c] for c in f["img"].cores_usadas()},
                   "pixels": f["img"].linhas()} for f in fases],
    }
    with open(os.path.join(RAIZ, "levels", "catalogo.json"), "w", encoding="utf-8") as fp:
        json.dump(saida, fp, ensure_ascii=False, separators=(",", ":"))
    textos = {lng: {"titulos": [t[n] for t in titulos], "legendas": [l[n] for l in legendas]}
              for n, lng in enumerate(("pt", "en", "es"))}
    with open(os.path.join(os.path.dirname(__file__), "fabrica_textos.json"), "w", encoding="utf-8") as fp:
        json.dump(textos, fp, ensure_ascii=False, indent=1)
    n = [usos[id(o)] for o in OBJETOS]
    lados = [max(f["img"].w, f["img"].h) for f in fases]
    cores = [len(f["img"].cores_usadas()) for f in fases]
    print("%d fases, %d títulos, %d legendas; usos por objeto %d a %d; lado %d a %d; cores %d a %d"
          % (len(fases), len(titulos), len(legendas), min(n), max(n), min(lados), max(lados), min(cores), max(cores)))
    previa(fases)


def previa(fases):
    from previa_catalogo import desenha
    from PIL import Image, ImageDraw, ImageFont
    andares = [0, 12, 25, 37]
    cel, col, lado = 5, 25, 31 * 5
    fonte = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 11)
    im = Image.new("RGB", (col * lado, len(andares) * (lado + 16)), (12, 14, 20))
    d = ImageDraw.Draw(im)
    for r, a in enumerate(andares):
        for c in range(25):
            f = fases[a * 25 + c]
            img = f["img"]
            ox, oy = c * lado, r * (lado + 16)
            desenha(im, img, ox + (lado - img.w * cel) // 2, oy + (lado - img.h * cel) // 2, cel)
            d.text((ox + 2, oy + lado + 1), f["nome"][:22], fill=(200, 200, 200), font=fonte)
    destino = os.path.join(RAIZ, "tools", "capturas", "fabrica_andares.png")
    im.save(destino)
    print("prévia:", destino)


if __name__ == "__main__":
    main()
