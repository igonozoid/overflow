"""Desenhos das fases 11 a 50 (fim do 40º andar e o 39º inteiro).

Gera levels/fNNN.json com pixels, textos em PT e EN e os parâmetros do
gerador; depois rode tools/gerar_fases.gd para criar os cubículos e medir a
dificuldade. Também salva uma prévia em tools/capturas/previa_fases.png.

Uso: python3 tools/desenhos/fases_andar_40_39.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from pincel import Img  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

CORES = {
    "k": "seguranca", "w": "limpeza", "b": "juridico", "r": "diretoria", "y": "operacoes",
    "g": "financeiro", "o": "marketing", "p": "pesquisa", "s": "ti", "a": "arquivo",
    "m": "almoxarifado", "h": "rh",
}

FASES = []


def fase(titulo, titulo_en, legenda, legenda_en, dica=None, dica_en=None):
    def reg(f):
        FASES.append(dict(titulo=titulo, titulo_en=titulo_en, legenda=legenda, legenda_en=legenda_en,
                          dica=dica, dica_en=dica_en, desenho=f))
        return f
    return reg


@fase("Grampeador", "Stapler", "O grampeador da recepção. Ninguém sabe o que ele grampeia à noite.",
      "The front desk stapler. Nobody knows what it staples at night.")
def _():
    i = Img(16, 11)
    i.ret(1, 6, 14, 9, "k").ret(2, 2, 14, 5, "r").ret(1, 3, 2, 5, "r").ret(3, 1, 13, 2, "r")
    i.ret(12, 6, 14, 7, "w").ret(1, 10, 15, 10, "a").ret(4, 3, 10, 3, "h")
    return i


@fase("Café da Copa", "Breakroom Coffee", "O café da copa. Está sempre quente, e ninguém nunca fez.",
      "The breakroom coffee. Always hot, and nobody ever made it.")
def _():
    i = Img(15, 15)
    for x, y in [(5, 0), (6, 1), (5, 2), (8, 1), (9, 2), (8, 3)]:
        i.px(x, y, "w")
    i.ret(3, 5, 11, 13, "w").ret(4, 6, 10, 7, "m").ret(12, 7, 13, 11, "w").apaga(12, 8, 12, 10)
    i.ret(2, 14, 12, 14, "a").ret(5, 9, 9, 11, "r")
    return i


@fase("Calendário", "Calendar", "Folha de calendário. Todos os dias do mês são 29 de fevereiro.",
      "A calendar page. Every day of the month is February 29th.")
def _():
    i = Img(15, 16)
    i.ret(1, 2, 13, 15, "w").ret(1, 2, 13, 5, "r").px(4, 1, "k").px(10, 1, "k").px(4, 0, "k").px(10, 0, "k")
    for y in range(7, 15, 2):
        for x in range(2, 13, 2):
            i.px(x, y, "a")
    # 29 grande em vermelho
    i.ret(3, 8, 5, 8, "r").ret(5, 8, 5, 10, "r").ret(3, 10, 5, 10, "r").ret(3, 10, 3, 13, "r").ret(3, 13, 5, 13, "r")
    i.ret(7, 8, 9, 8, "r").ret(7, 8, 7, 10, "r").ret(9, 8, 9, 13, "r").ret(7, 10, 9, 10, "r").ret(7, 13, 9, 13, "r")
    return i


@fase("Mouse do Computador", "Computer Mouse", "Um mouse com fio. O fio não está ligado em nada.",
      "A corded mouse. The cord isn't plugged into anything.")
def _():
    i = Img(13, 17)
    i.linha(6, 0, 6, 3, "k").linha(6, 0, 9, 0, "k")
    i.elipse(6, 10, 5, 6, "a").ret(6, 4, 6, 9, "k").ret(2, 9, 10, 9, "k").ret(5, 6, 7, 7, "s")
    return i


@fase("Luminária de Mesa", "Desk Lamp", "Luminária de mesa. Acende sozinha às 3h da manhã.",
      "A desk lamp. It turns itself on at 3 a.m.")
def _():
    i = Img(17, 17)
    i.poli([(9, 1), (15, 4), (12, 8), (6, 5)], "g").linha(7, 6, 4, 11, "k").linha(8, 6, 5, 11, "k")
    i.linha(4, 11, 7, 14, "k").ret(2, 15, 10, 16, "k").ret(12, 6, 13, 7, "y")
    for x, y in [(13, 9), (14, 11), (15, 13), (11, 10), (12, 12)]:
        i.px(x, y, "y")
    return i


@fase("Troféu do Ano", "Trophy of the Year", "Troféu de Funcionário do Ano. A placa com o nome foi arrancada.",
      "Employee of the Year trophy. The name plate was ripped off.")
def _():
    i = Img(17, 18)
    i.ret(4, 1, 12, 7, "y").ret(5, 8, 11, 9, "y").ret(7, 10, 9, 12, "y").ret(2, 2, 3, 5, "y").ret(13, 2, 14, 5, "y")
    i.px(3, 6, "y").px(13, 6, "y").ret(5, 2, 6, 5, "w")
    i.ret(4, 13, 12, 17, "m").ret(6, 15, 10, 15, "k")
    return i


@fase("Telefone Fixo", "Desk Phone", "O ramal 0000 toca toda noite. Do outro lado, só respiração.",
      "Extension 0000 rings every night. On the other end, only breathing.")
def _():
    i = Img(18, 14)
    i.ret(1, 1, 16, 3, "k").ret(1, 4, 3, 5, "k").ret(14, 4, 16, 5, "k")
    i.poli([(3, 6), (14, 6), (17, 13), (0, 13)], "k")
    for y in (8, 10):
        for x in (5, 8, 11):
            i.ret(x, y, x + 1, y, "w")
    i.ret(5, 12, 12, 12, "r")
    return i


@fase("Arquivo de Aço", "Filing Cabinet", "Arquivo de aço. A gaveta de baixo está trancada por dentro.",
      "A steel filing cabinet. The bottom drawer is locked from the inside.")
def _():
    i = Img(13, 19)
    i.ret(1, 0, 11, 18, "k")
    for y0 in (1, 7, 13):
        i.ret(2, y0, 10, y0 + 4, "a").ret(5, y0 + 1, 7, y0 + 1, "w").ret(4, y0 + 3, 8, y0 + 3, "m")
    i.ret(5, 15, 7, 16, "r")
    return i


@fase("Fragmentadora", "Paper Shredder", "A fragmentadora. Nas tiras, sempre o mesmo nome.",
      "The paper shredder. The strips always spell the same name.")
def _():
    i = Img(16, 18)
    i.ret(3, 0, 12, 5, "w").ret(4, 1, 11, 1, "a").ret(4, 3, 9, 3, "a")
    i.ret(1, 6, 14, 9, "k").ret(2, 7, 13, 7, "r").ret(2, 10, 13, 17, "s")
    for x in range(3, 13, 2):
        i.ret(x, 10, x, 10 + (x % 5) + 2, "w")
    return i


@fase("Bebedouro", "Water Cooler", "O bebedouro faz um gorgolejo quando alguém mente perto dele.",
      "The water cooler gurgles whenever someone lies near it.")
def _():
    i = Img(13, 20)
    i.ret(3, 0, 9, 7, "s").ret(4, 1, 5, 6, "w").ret(5, 8, 7, 8, "s")
    i.ret(2, 9, 10, 19, "w").ret(3, 11, 4, 12, "b").ret(8, 11, 9, 12, "r").ret(3, 15, 9, 16, "a")
    return i


@fase("Extintor", "Fire Extinguisher", "Extintor. A etiqueta de inspeção é de 1911.",
      "A fire extinguisher. The inspection tag is dated 1911.")
def _():
    i = Img(12, 20)
    i.ret(5, 0, 7, 2, "k").linha(7, 1, 10, 3, "k").linha(10, 3, 10, 8, "k")
    i.ret(3, 3, 8, 19, "r").ret(4, 3, 4, 18, "h").ret(3, 9, 8, 12, "w").ret(4, 10, 7, 10, "k")
    return i


@fase("Saída de Emergência", "Emergency Exit", "A placa de saída. A seta aponta para a parede.",
      "The exit sign. The arrow points at the wall.")
def _():
    i = Img(20, 11)
    i.ret(0, 0, 19, 10, "g").borda(0, 0, 19, 10, "k")
    # boneco correndo
    i.circ(5, 2.5, 1, "w").linha(5, 4, 4, 7, "w").linha(4, 5, 7, 5, "w").linha(4, 7, 2, 9, "w").linha(4, 7, 6, 9, "w")
    # seta
    i.ret(9, 5, 15, 5, "w").poli([(14, 2), (18, 5.5), (14, 9)], "w")
    return i


@fase("Cadeira Giratória", "Swivel Chair", "Cadeira giratória. Ainda está morna. Ninguém sentou.",
      "A swivel chair. It's still warm. Nobody sat in it.")
def _():
    i = Img(16, 20)
    i.ret(4, 0, 11, 8, "k").ret(5, 1, 10, 7, "p").ret(2, 9, 13, 11, "k").ret(3, 9, 12, 10, "p")
    i.ret(7, 12, 8, 15, "k").linha(7, 16, 2, 18, "k").linha(8, 16, 13, 18, "k").ret(7, 16, 8, 19, "k")
    i.px(2, 19, "a").px(13, 19, "a").px(7, 19, "a")
    return i


@fase("Maleta Executiva", "Briefcase", "A maleta da diretoria. Pesa mais do que deveria.",
      "The board's briefcase. It weighs more than it should.")
def _():
    i = Img(18, 14)
    i.borda(6, 0, 11, 3, "k").ret(0, 3, 17, 13, "m").ret(0, 7, 17, 7, "k").ret(7, 6, 10, 8, "y")
    i.ret(1, 4, 16, 4, "o")
    return i


@fase("Guarda-chuva", "Umbrella", "Esquecido no saguão. Pinga mesmo em dia de sol.",
      "Left in the lobby. It drips even on sunny days.")
def _():
    i = Img(19, 19)
    i.poli([(1, 9), (4, 3), (9, 1), (14, 3), (17, 9)], "b")
    for x in (1, 5, 9, 13):
        i.poli([(x, 9), (x + 2, 11), (x + 4, 9)], "b")
    i.linha(9, 1, 9, 10, "s").linha(5, 4, 4, 9, "s").linha(13, 4, 14, 9, "s")
    i.ret(9, 10, 9, 16, "k").ret(6, 16, 8, 17, "k").px(6, 15, "k")
    for x, y in [(3, 13), (15, 14), (12, 17)]:
        i.px(x, y, "s")
    return i


@fase("Relógio de Parede", "Wall Clock", "O relógio de parede não tem ponteiros, mas faz tique-taque.",
      "The wall clock has no hands, but it still ticks.")
def _():
    i = Img(19, 19)
    i.circ(9, 9, 8.5, "k").circ(9, 9, 7, "w")
    for x, y in [(9, 3), (15, 9), (9, 15), (3, 9), (13, 5), (13, 13), (5, 13), (5, 5)]:
        i.px(x, y, "k")
    i.circ(9, 9, 1, "r")
    return i


@fase("Cacto da Mesa", "Desk Cactus", "Um cacto de mesa. Os espinhos crescem para dentro.",
      "A desk cactus. The spines grow inward.")
def _():
    i = Img(15, 19)
    i.ret(5, 1, 9, 12, "g").ret(6, 0, 8, 0, "g").ret(1, 4, 3, 8, "g").ret(3, 7, 5, 8, "g").ret(11, 3, 13, 7, "g").ret(9, 6, 11, 7, "g")
    for x, y in [(6, 3), (8, 5), (6, 8), (8, 10), (2, 5), (12, 4)]:
        i.px(x, y, "w")
    i.px(7, 0, "h")
    i.poli([(3, 13), (12, 13), (11, 18), (4, 18)], "o").ret(3, 13, 11, 14, "m")
    return i


@fase("Cafeteira", "Coffee Machine", "A cafeteira só serve um sabor: \"Lealdade\".",
      "The coffee machine serves a single flavor: \"Loyalty\".")
def _():
    i = Img(16, 20)
    i.ret(1, 0, 14, 19, "k").ret(2, 1, 13, 5, "a").ret(3, 2, 6, 3, "r").ret(9, 2, 12, 3, "g")
    i.ret(4, 7, 11, 8, "a").ret(5, 9, 10, 9, "a")
    i.ret(5, 12, 9, 15, "w").ret(6, 13, 8, 13, "m").ret(7, 10, 7, 11, "m").ret(3, 16, 12, 17, "a")
    return i


@fase("Clipes de Papel", "Paper Clips", "Clipes de papel. A moeda corrente do 39º andar.",
      "Paper clips. The official currency of the 39th floor.")
def _():
    i = Img(18, 18)
    def clipe(x, y, c):
        i.borda(x, y, x + 4, y + 11, c).borda(x + 1, y + 2, x + 3, y + 9, c).apaga(x + 3, y + 10, x + 3, y + 11)
    clipe(1, 1, "s")
    clipe(7, 4, "a")
    clipe(13, 2, "h")
    return i


@fase("Tesoura", "Scissors", "A tesoura do RH. Usada para cortar custos. E outras coisas.",
      "HR's scissors. Used to cut costs. And other things.")
def _():
    i = Img(17, 18)
    i.linha(3, 0, 10, 11, "w").linha(4, 0, 11, 11, "w").linha(13, 0, 6, 11, "a").linha(12, 0, 5, 11, "a")
    i.circ(8, 11, 1, "k")
    i.circ(4, 14.5, 3, "r", cheio=False).circ(12, 14.5, 3, "r", cheio=False)
    return i


@fase("Envelope Lacrado", "Sealed Envelope", "Envelope interno. Destinatário: você. Remetente: você.",
      "Interoffice envelope. Recipient: you. Sender: you.")
def _():
    i = Img(20, 14)
    i.ret(0, 0, 19, 13, "a").linha(0, 0, 9, 7, "m").linha(19, 0, 10, 7, "m").linha(0, 13, 7, 7, "m").linha(19, 13, 12, 7, "m")
    i.circ(10, 7, 2, "r").px(10, 7, "h")
    return i


@fase("Gráfico de Pizza", "Pie Chart", "Relatório trimestral. A maior fatia se chama \"perdas humanas\".",
      "Quarterly report. The biggest slice is labeled \"human losses\".")
def _():
    i = Img(19, 19)
    i.circ(9, 9, 8.5, "b")
    i.poli([(9.5, 9.5), (9.5, 0), (19, 4), (19, 12)], "y")
    i.poli([(9.5, 9.5), (19, 12), (14, 19), (6, 19)], "g")
    i.poli([(9.5, 9.5), (0, 5), (0, 0), (9.5, 0)], "r")
    for y in range(19):
        for x in range(19):
            if ((x - 9) ** 2 + (y - 9) ** 2) ** 0.5 > 8.8:
                i.px(x, y, ".")
    i.linha(9, 9, 9, 0, "k").linha(9, 9, 18, 13, "k")
    return i


@fase("Gráfico em Queda", "Falling Chart", "Gráfico de produtividade. Desce até sair do papel.",
      "Productivity chart. It falls until it leaves the paper.")
def _():
    i = Img(20, 16)
    i.ret(0, 0, 0, 15, "k").ret(0, 15, 19, 15, "k")
    for x, h in [(2, 12), (5, 10), (8, 11), (11, 7), (14, 4), (17, 2)]:
        i.ret(x, 15 - h, x + 1, 14, "g" if h > 6 else "r")
    i.linha(2, 2, 18, 13, "o")
    return i


@fase("Chave Mestra", "Master Key", "A chave mestra. Abre todas as portas, menos a de saída.",
      "The master key. It opens every door except the way out.")
def _():
    i = Img(21, 12)
    i.circ(4, 5.5, 4, "y").circ(4, 5.5, 1.5, ".").ret(8, 4, 19, 6, "y").ret(15, 7, 16, 9, "y").ret(18, 7, 19, 10, "y")
    i.ret(2, 2, 3, 3, "w")
    return i


@fase("Cadeado", "Padlock", "O cadeado do arquivo B. Por dentro, alguém bate de volta.",
      "The padlock on archive room B. From inside, someone knocks back.")
def _():
    i = Img(15, 18)
    i.circ(7, 6, 5, "a", cheio=False, esp=2.0).apaga(0, 7, 14, 17)
    i.ret(1, 7, 13, 17, "y").ret(2, 8, 12, 8, "w").circ(7, 11.5, 1.5, "k").ret(7, 12, 7, 15, "k")
    return i


@fase("Porta Sem Número", "Unnumbered Door", "A porta sem número não aparece na planta do prédio.",
      "The unnumbered door isn't on the building's floor plan.")
def _():
    i = Img(14, 21)
    i.ret(0, 0, 13, 20, "k").ret(2, 2, 11, 20, "m").ret(3, 3, 10, 9, "o").ret(3, 11, 10, 18, "o")
    # Um "?" no lugar do número.
    i.ret(5, 4, 8, 4, "w").ret(8, 4, 8, 6, "w").ret(6, 6, 8, 6, "w").ret(6, 6, 6, 7, "w").px(6, 9, "w")
    i.ret(9, 13, 10, 14, "y")
    return i


@fase("Painel do Elevador", "Elevator Panel", "Painel do elevador. Abaixo do T, os botões vão até -12.",
      "The elevator panel. Below L, the buttons go down to -12.")
def _():
    i = Img(12, 22)
    i.ret(0, 0, 11, 21, "k").ret(1, 1, 10, 20, "a")
    for k, y in enumerate(range(2, 19, 3)):
        c = "r" if k == 5 else "w"
        i.circ(3.5, y + 0.5, 1, c).circ(8, y + 0.5, 1, "y" if k == 2 else c)
    return i


@fase("Lâmpada Queimada", "Burnt-out Bulb", "Lâmpada queimada. Ainda brilha quando ninguém olha.",
      "A burnt-out bulb. It still glows when no one is looking.")
def _():
    i = Img(15, 21)
    i.circ(7, 7, 6.5, "y").circ(7, 7, 4, "w", cheio=False).ret(5, 13, 9, 14, "y")
    i.ret(5, 15, 9, 19, "k").ret(5, 16, 9, 16, "a").ret(5, 18, 9, 18, "a").ret(6, 20, 8, 20, "k")
    i.linha(6, 9, 7, 6, "o").linha(7, 6, 8, 9, "o")
    return i


@fase("Bateria Fraca", "Low Battery", "Nível de energia do funcionário médio no fim do expediente.",
      "The average employee's energy level at the end of the shift.")
def _():
    i = Img(21, 12)
    i.borda(0, 0, 18, 11, "k").borda(1, 1, 17, 10, "k").ret(19, 3, 20, 8, "k").ret(2, 2, 4, 9, "r")
    i.ret(8, 3, 11, 8, "w").apaga(9, 4, 10, 7).ret(13, 5, 15, 6, "w")
    return i


@fase("Ampulheta", "Hourglass", "A ampulheta da sala de reuniões. A areia sobe.",
      "The conference room hourglass. The sand flows upward.")
def _():
    i = Img(15, 21)
    i.ret(0, 0, 14, 1, "m").ret(0, 19, 14, 20, "m")
    i.poli([(2, 2), (13, 2), (8, 10.5), (7, 10.5)], "s").poli([(7, 10.5), (8, 10.5), (13, 19), (2, 19)], "s")
    i.poli([(4, 3), (11, 3), (8, 8), (7, 8)], "a").ret(7, 9, 7, 12, "a").poli([(6, 17), (9, 17), (11, 18), (4, 18)], "a")
    return i


@fase("Óculos", "Glasses", "Óculos achados no arquivo morto. As lentes mostram outra sala.",
      "Glasses found in the dead files. The lenses show a different room.")
def _():
    i = Img(22, 10)
    i.ret(0, 2, 2, 2, "k").ret(19, 2, 21, 2, "k").ret(9, 3, 12, 3, "k")
    for x0 in (2, 12):
        i.ret(x0, 1, x0 + 7, 8, "k").ret(x0 + 1, 2, x0 + 6, 7, "s").ret(x0 + 1, 2, x0 + 2, 3, "w")
    return i


@fase("Gravata", "Necktie", "A gravata do uniforme. Aperta um pouco mais a cada promoção.",
      "The uniform tie. It gets a little tighter with every promotion.")
def _():
    i = Img(13, 22)
    i.poli([(2, 0), (10, 0), (8, 4), (4, 4)], "r").poli([(4, 4), (8, 4), (11, 17), (6, 21), (1, 17)], "r")
    i.ret(5, 9, 7, 9, "y").ret(6, 8, 6, 10, "y")
    i.poli([(0, 0), (2, 0), (4, 4)], "w").poli([(10, 0), (12, 0), (8, 4)], "w")
    return i


@fase("Pasta Confidencial", "Confidential Folder", "Pasta vermelha. Dentro, a sua ficha, com foto de amanhã.",
      "A red folder. Inside, your file, with a photo taken tomorrow.")
def _():
    i = Img(21, 16)
    i.ret(0, 2, 7, 3, "r").ret(0, 3, 20, 15, "r").ret(1, 6, 19, 6, "h")
    i.ret(4, 9, 16, 12, "w").ret(5, 10, 15, 11, "r")
    return i


@fase("O Olho", "The Eye", "O olho do logotipo antigo. Foi trocado em 1974. Continua olhando.",
      "The eye from the old logo. Replaced in 1974. It keeps watching.")
def _():
    i = Img(23, 15)
    i.elipse(11, 7, 11, 6, "w").circ(11, 7, 4.5, "b").circ(11, 7, 2, "k").ret(12, 5, 12, 5, "w")
    for x in range(1, 22):
        y = round(7 - 6 * (1 - ((x - 11) / 11) ** 2) ** 0.5) if abs(x - 11) <= 11 else 7
        i.px(x, y, "k")
        i.px(x, 14 - y, "k")
    return i


@fase("Mascote Sem Olhos", "Eyeless Mascot", "O Vellinho de novo. Alguém apagou os olhos. Ele ainda sorri.",
      "Vellie again. Someone erased the eyes. He's still smiling.")
def _():
    i = Img(18, 18)
    i.circ(8.5, 8.5, 8.3, "y").ret(4, 5, 6, 7, "a").ret(11, 5, 13, 7, "a")
    for x, y in [(4, 11), (5, 12), (6, 13), (7, 13), (8, 13), (9, 13), (10, 13), (11, 13), (12, 12), (13, 11)]:
        i.px(x, y, "k")
    i.ret(2, 9, 3, 10, "h").ret(14, 9, 15, 10, "h")
    return i


@fase("Câmera Dupla", "Twin Cameras", "Duas câmeras no fim do corredor. Uma vigia a outra.",
      "Two cameras at the end of the hall. One watches the other.")
def _():
    i = Img(22, 14)
    i.ret(0, 0, 21, 1, "a").ret(4, 2, 5, 4, "a").ret(16, 2, 17, 4, "a")
    i.ret(1, 5, 9, 9, "k").ret(7, 6, 10, 8, "w").px(9, 7, "b").px(2, 6, "r")
    i.ret(12, 5, 20, 9, "k").ret(11, 6, 14, 8, "w").px(12, 7, "b").px(19, 6, "r")
    i.linha(6, 10, 4, 13, "k").linha(15, 10, 17, 13, "k")
    return i


@fase("Organograma Novo", "New Org Chart", "Organograma atualizado. O seu cargo está numa caixa sozinha, sem linha.",
      "The updated org chart. Your job title sits alone in a box, with no line.")
def _():
    i = Img(23, 17)
    i.ret(9, 0, 13, 2, "r").ret(11, 3, 11, 4, "k").ret(3, 4, 19, 4, "k")
    for x in (3, 11, 19):
        i.ret(x, 5, x, 6, "k").ret(x - 2, 7, x + 2, 9, "b")
    i.ret(3, 10, 3, 11, "k").ret(1, 12, 5, 13, "g").ret(19, 10, 19, 11, "k").ret(17, 12, 21, 13, "g")
    i.ret(9, 14, 13, 16, "o")
    return i


@fase("Cartão de Ponto", "Time Card", "Seu cartão de ponto. A entrada já está marcada para amanhã.",
      "Your time card. Tomorrow's clock-in is already stamped.")
def _():
    i = Img(14, 22)
    i.ret(0, 0, 13, 21, "a").ret(1, 1, 12, 3, "m")
    for y in range(5, 20, 2):
        i.ret(1, y, 12, y, "w")
    for y in (6, 8, 10):
        i.ret(2, y, 5, y, "b").ret(8, y, 11, y, "b")
    i.ret(2, 12, 5, 12, "r").ret(8, 12, 11, 12, "r")
    return i


@fase("Carimbo", "Rubber Stamp", "O carimbo \"APROVADO\". A tinta é vermelha demais.",
      "The \"APPROVED\" stamp. The ink is a little too red.")
def _():
    i = Img(18, 20)
    i.circ(8.5, 2.5, 2.5, "m").ret(7, 4, 10, 9, "m").ret(3, 10, 14, 13, "k").ret(2, 14, 15, 15, "r")
    for x, y in [(1, 17), (4, 18), (8, 17), (12, 18), (15, 17), (6, 19), (11, 19)]:
        i.px(x, y, "r")
    return i


@fase("Elevador Aberto", "Open Elevator", "O elevador abriu no 39º. Lá dentro, só uma luz vermelha.",
      "The elevator opened on the 39th. Inside, only a red light.")
def _():
    i = Img(20, 22)
    i.ret(0, 0, 19, 21, "k").ret(2, 3, 17, 21, "a").ret(6, 3, 13, 21, "r").ret(7, 4, 12, 20, "k")
    i.ret(8, 0, 11, 1, "y").ret(2, 3, 5, 21, "a").ret(14, 3, 17, 21, "a").circ(9.5, 8, 1, "r")
    return i


def gerar_parametros(n):
    """Parâmetros do gerador e o alvo de vitória do jogador aleatório para a fase n (11 a 50)."""
    k = (n - 11) / 39.0
    alvo = 0.9 - 0.42 * k
    if n % 5 == 0:
        alvo -= 0.1      # pico
    elif n % 5 == 1:
        alvo += 0.06     # respiro
    alvo = round(max(0.35, min(0.95, alvo)), 2)
    colunas = 3 if n < 30 else 4
    caixa_min = 4 + int(4 * k)
    caixa_max = 9 + int(9 * k)
    secretas = 0.0 if n < 15 else round(0.15 + 0.25 * k, 2)
    vagas = 5 if n % 5 == 1 else 4
    return dict(semente=n * 10 + 1, colunas=colunas, caixa_min=caixa_min, caixa_max=caixa_max,
                alvo=alvo, secretas=secretas), vagas


def main():
    previas = []
    for idx, f in enumerate(FASES):
        n = 11 + idx
        img = f["desenho"]()
        usadas = img.cores_usadas()
        cores = {c: CORES[c] for c in usadas}
        gerar, vagas = gerar_parametros(n)
        andar = 40 - (n - 1) // 25
        d = {"id": "f%03d" % n, "titulo": f["titulo"], "andar": andar,
             "legenda": "Prova %03d — %s" % (n, f["legenda"])}
        en = {"titulo": f["titulo_en"], "legenda": "Exhibit %03d — %s" % (n, f["legenda_en"])}
        if n == 15:
            d["dica"] = "Fichas sigilosas: na fila, alguns cubículos escondem a cor até chegarem à frente."
            en["dica"] = "Classified files: some cubicles in line hide their color until they reach the front."
        if n == 26:
            d["dica"] = "39º andar. Daqui para baixo, mais departamentos e mais fichas sigilosas."
            en["dica"] = "39th floor. From here down, more departments and more classified files."
        d["en"] = en
        d["cores"] = cores
        d["pixels"] = img.linhas()
        d["vagas"] = vagas
        d["gerar"] = gerar
        d["colunas"] = []
        caminho = os.path.join(RAIZ, "levels", "f%03d.json" % n)
        with open(caminho, "w", encoding="utf-8") as fp:
            json.dump(d, fp, ensure_ascii=False, indent=1)
        previas.append((n, img, cores))
    print("%d fases escritas" % len(FASES))
    try:
        from PIL import Image
        hexes = {"seguranca": "464c5a", "limpeza": "c9ccd1", "juridico": "3d66b8", "diretoria": "b83a3a",
                 "operacoes": "cfa437", "financeiro": "3c9149", "marketing": "cf6d2e", "pesquisa": "7a52b8",
                 "ti": "38a9b4", "arquivo": "b3a586", "almoxarifado": "875c42", "rh": "c04e86"}
        cel, col = 8, 8
        larg = 26 * cel
        linhas = (len(previas) + col - 1) // col
        im = Image.new("RGB", (col * larg, linhas * larg), (12, 14, 20))
        for k, (n, img, cores) in enumerate(previas):
            ox, oy = (k % col) * larg, (k // col) * larg
            for y, linha in enumerate(img.linhas()):
                for x, ch in enumerate(linha):
                    if ch != ".":
                        h = hexes[CORES[ch]]
                        cor = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
                        for yy in range(cel - 1):
                            for xx in range(cel - 1):
                                im.putpixel((ox + x * cel + xx + 2, oy + y * cel + yy + 2), cor)
        destino = os.path.join(RAIZ, "tools", "capturas", "previa_fases.png")
        im.save(destino)
        print("prévia:", destino)
    except ImportError:
        pass


if __name__ == "__main__":
    main()
