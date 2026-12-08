"""Gera a arte da página do itch.io e do README a partir dos quadros que o
próprio jogo captura (tools/divulgacao.tscn): telas 720x1280, capa 630x500,
banner 960x300, emblema 512, fundo repetível 512, logo e o GIF de jogo.
Uso, na raiz do repositório:
  godot --path . res://tools/divulgacao.tscn
  python3 docs/itch/gerar_arte.py"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import glob
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Q = os.path.join(RAIZ, "docs/itch/imagens/quadros")
SAI = os.path.join(RAIZ, "docs/itch/imagens")
FONTE = os.path.join(RAIZ, "fontes/NotoSansMono-SemiCondensedBlack.ttf")
FONTE_B = os.path.join(RAIZ, "fontes/NotoSansMono-SemiCondensedBold.ttf")

FUNDO = (8, 11, 17)
MENTA = (143, 217, 194)
CREME = (233, 230, 223)
CINZA = (138, 147, 166)
VERMELHO = (226, 60, 50)


def q(nome):
    return Image.open(os.path.join(Q, nome + ".png")).convert("RGB")


def cobre(img, w, h, fx=0.5, fy=0.5):
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = int((img.width - w) * fx)
    y = int((img.height - h) * fy)
    return img.crop((x, y, x + w, y + h))


def escurece(img, forca=0.55):
    return Image.blend(img, Image.new("RGB", img.size, FUNDO), forca)


def logo():
    """O letreiro OVER FLOW / VELLUM CORP recortado do menu, com fundo escuro."""
    m = q("menu")
    return m.crop((290, 220, 790, 680)).copy()


def logo_alfa():
    """Logo com transparência: tira o fundo escuro pelo brilho."""
    l = logo()
    a = l.convert("L").point(lambda v: 0 if v < 34 else min(255, (v - 34) * 4))
    out = l.convert("RGBA")
    out.putalpha(a)
    return out


def moldura(tela, w):
    """Tela de celular com borda e sombra, para colar nas composições."""
    h = round(w * 16 / 9)
    t = tela.resize((w, h), Image.LANCZOS)
    b = 6
    c = Image.new("RGBA", (w + b * 2, h + b * 2), (30, 36, 48, 255))
    ImageDraw.Draw(c).rectangle((0, 0, c.width - 1, c.height - 1), outline=(70, 82, 100, 255), width=2)
    c.paste(t, (b, b))
    return c


def cola_com_sombra(fundo, img, pos, raio=18):
    s = Image.new("RGBA", fundo.size, (0, 0, 0, 0))
    sombra = Image.new("RGBA", img.size, (0, 0, 0, 200))
    s.paste(sombra, (pos[0] + 8, pos[1] + 12))
    s = s.filter(ImageFilter.GaussianBlur(raio))
    fundo.alpha_composite(s)
    fundo.alpha_composite(img, pos)


def texto_centro(d, cx, y, txt, fonte, cor):
    w = d.textlength(txt, font=fonte)
    d.text((cx - w / 2, y), txt, font=fonte, fill=cor)


def main():
    os.makedirs(SAI, exist_ok=True)
    # Telas em 720x1280.
    telas = [("1_menu", "menu"), ("2_fase", "fase"), ("3_prova", "fase_fim"),
             ("4_torre", "torre"), ("5_loja", "loja"), ("6_natal", "natal_menu"),
             ("7_natal_prova", "natal_fim")]
    for nome, q_nome in telas:
        q(q_nome).resize((720, 1280), Image.LANCZOS).save(os.path.join(SAI, f"tela_{nome}.png"), optimize=True)

    la = logo_alfa()
    la.save(os.path.join(SAI, "logo.png"))
    f_tag = ImageFont.truetype(FONTE_B, 20)

    # Banner 960x300: fase ao fundo, escurecida; logo à esquerda; duas telas à direita.
    b = escurece(cobre(q("torre"), 960, 300, fy=0.35), 0.5).convert("RGBA")
    grad = Image.new("L", (960, 1))
    for x in range(960):
        grad.putpixel((x, 0), int(235 * max(0.0, 1 - x / 620)))
    b.paste(Image.new("RGBA", (960, 300), FUNDO + (255,)), (0, 0), grad.resize((960, 300)))
    lb = la.resize((round(la.width * 0.4), round(la.height * 0.4)), Image.LANCZOS)
    b.alpha_composite(lb, (48, 22))
    d = ImageDraw.Draw(b)
    d.text((48, 232), "Puzzle de cores · 1.000 fases", font=f_tag, fill=CREME)
    d.text((48, 260), "Uma mão só. Sem anúncio forçado.", font=ImageFont.truetype(FONTE_B, 16), fill=CINZA)
    cola_com_sombra(b, moldura(q("fase"), 150), (620, 26))
    cola_com_sombra(b, moldura(q("fase_fim"), 150), (790, 44))
    b.convert("RGB").save(os.path.join(SAI, "banner_960x300.png"), optimize=True)

    # Capa 630x500: logo em cima, tela de jogo e prova arquivada.
    c = escurece(cobre(q("torre"), 630, 500, fx=0.9, fy=0.55), 0.6).convert("RGBA")
    lc = la.resize((round(la.width * 0.36), round(la.height * 0.36)), Image.LANCZOS)
    c.alpha_composite(lc, (30, 24))
    d = ImageDraw.Draw(c)
    d.text((34, 200), "Desmonte o arquivo.", font=ImageFont.truetype(FONTE, 24), fill=CREME)
    d.text((34, 232), "Não deixe a esteira", font=ImageFont.truetype(FONTE, 24), fill=CREME)
    d.text((34, 264), "transbordar.", font=ImageFont.truetype(FONTE, 24), fill=VERMELHO)
    d.text((34, 440), "1.000 FASES · PT EN ES", font=ImageFont.truetype(FONTE_B, 16), fill=MENTA)
    cola_com_sombra(c, moldura(q("fase"), 230), (366, 40))
    c.convert("RGB").save(os.path.join(SAI, "capa_630x500.png"), optimize=True)

    # Prévia social do GitHub 1280x640 (Settings > Social preview).
    g = escurece(cobre(q("torre"), 1280, 640, fx=0.9, fy=0.5), 0.6).convert("RGBA")
    lg = la.resize((round(la.width * 0.8), round(la.height * 0.8)), Image.LANCZOS)
    g.alpha_composite(lg, (70, 60))
    d = ImageDraw.Draw(g)
    d.text((80, 450), "Puzzle de cores de uma mão só", font=ImageFont.truetype(FONTE, 36), fill=CREME)
    d.text((80, 500), "1.000 fases · Android, Windows e Linux", font=ImageFont.truetype(FONTE_B, 26), fill=MENTA)
    cola_com_sombra(g, moldura(q("fase"), 300), (780, 50))
    g.convert("RGB").save(os.path.join(SAI, "github_social_1280x640.png"), optimize=True)

    # Emblema 512: o ícone do jogo com halo.
    icone = Image.open(os.path.join(RAIZ, "icons/icone_1024.png")).convert("RGBA")
    icone.save(os.path.join(SAI, "icone_1024.png"))
    e = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    halo = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((40, 40, 472, 472), fill=MENTA + (70,))
    e.alpha_composite(halo.filter(ImageFilter.GaussianBlur(30)))
    e.alpha_composite(icone.resize((420, 420), Image.LANCZOS), (46, 46))
    e.save(os.path.join(SAI, "emblema_512.png"))

    # Fundo repetível 512: grade de cubículos quase invisível.
    f = Image.new("RGB", (512, 512), FUNDO)
    d = ImageDraw.Draw(f)
    for k in range(0, 512, 32):
        d.line((k, 0, k, 511), fill=(14, 18, 26))
        d.line((0, k, 511, k), fill=(14, 18, 26))
    for i, (x, y) in enumerate([(3, 2), (9, 5), (13, 11), (6, 13), (1, 9), (11, 1)]):
        cor = [(40, 34, 18), (16, 34, 30), (34, 16, 16)][i % 3]
        d.rectangle((x * 32 + 4, y * 32 + 4, x * 32 + 27, y * 32 + 27), fill=cor)
    f.save(os.path.join(SAI, "fundo_512.png"), optimize=True)

    # GIF de jogo: 270x480, quadros do próprio jogo.
    quadros = sorted(glob.glob(os.path.join(Q, "gif_*.png")))
    if quadros:
        imgs = [Image.open(p).convert("RGB").resize((270, 480), Image.LANCZOS) for p in quadros[::2]]
        pal = imgs[len(imgs) // 2].quantize(colors=64, method=Image.MEDIANCUT)
        gif = [im.quantize(palette=pal, dither=Image.NONE) for im in imgs]
        gif[0].save(os.path.join(SAI, "gif_jogo.gif"), save_all=True, append_images=gif[1:],
                    duration=120, loop=0, optimize=True, disposal=1)
    print("ok:", sorted(os.listdir(SAI)))


if __name__ == "__main__":
    main()
