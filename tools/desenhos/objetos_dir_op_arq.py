"""Objetos da Diretoria, das Operações e do Arquivo."""
import math

from registro import Img, V, obj, escreve

# ------------------------------------------------------------ Diretoria


@obj("diretoria",
     V("Charuto do Diretor", "Director's Cigar", "Puro del Director",
       "Proibido fumar no prédio. Menos aqui.",
       "No smoking in the building. Except here.",
       "Prohibido fumar en el edificio. Menos aquí.",
       "Ainda está aceso. O diretor viajou há uma semana.",
       "It's still lit. The director left on a trip a week ago.",
       "Sigue encendido. El director se fue de viaje hace una semana."),
     V("Cinzeiro Cheio", "Full Ashtray", "Cenicero Lleno",
       "As cinzas formam números. A Diretoria anota.",
       "The ashes form numbers. The board writes them down.",
       "Las cenizas forman números. La dirección los anota.",
       "Nunca é esvaziado. Nunca transborda.",
       "It's never emptied. It never overflows.",
       "Nunca se vacía. Nunca rebosa."))
def charuto(v):
    i = Img(22, 13)
    i.elipse(10.5, 9.5, 10, 3, "w").elipse(10.5, 9, 8, 2, "a")
    if v == 0:
        i.ret(4, 7, 18, 8, "m").ret(14, 7, 15, 8, "y").ret(19, 7, 19, 8, "o").px(20, 5, "a").px(21, 3, "a").px(20, 1, "a")
    else:
        for x in (5, 9, 13, 16):
            i.ret(x, 7, x + 3, 7, "m").px(x + 3, 7, "k")
        i.ret(6, 8, 15, 9, "k").px(9, 5, "a").px(10, 3, "a").px(12, 4, "a")
    return i


@obj("diretoria",
     V("Taça de Champanhe", "Champagne Glass", "Copa de Champán",
       "Para brindar o recorde de demissões do trimestre.",
       "For toasting the quarter's record layoffs.",
       "Para brindar por el récord de despidos del trimestre.",
       "As bolhas sobem e nunca acabam.",
       "The bubbles rise and never run out.",
       "Las burbujas suben y nunca se acaban."),
     V("Taça de Vinho", "Wine Glass", "Copa de Vino",
       "Vinho da adega da diretoria. Safra: ano da fundação.",
       "Wine from the board's cellar. Vintage: the founding year.",
       "Vino de la bodega de la dirección. Cosecha: el año de fundación.",
       "Deixou uma marca na mesa que não sai com nada.",
       "It left a ring on the desk that nothing removes.",
       "Dejó una marca en la mesa que no sale con nada."))
def taca(v):
    i = Img(13, 22)
    if v == 0:
        i.poli([(3, 0), (10, 0), (9, 9), (4, 9)], "w").poli([(3.6, 3), (9.4, 3), (8.8, 8.6), (4.2, 8.6)], "y")
        i.px(6, 5, "w").px(7, 7, "w").px(5, 7, "w")
    else:
        i.elipse(6.5, 5, 5, 5, "w").apaga(0, 0, 12, 1).elipse(6.5, 6, 4, 3.5, "r").apaga(0, 0, 12, 3).ret(2, 3, 10, 3, "w")
    i.ret(6, 10, 7, 18, "w").elipse(6.5, 20, 5, 1.6, "w")
    return i


@obj("diretoria",
     V("Poltrona do Presidente", "President's Armchair", "Sillón del Presidente",
       "Couro legítimo. Ninguém sabe de qual animal.",
       "Genuine leather. Nobody knows from which animal.",
       "Cuero auténtico. Nadie sabe de qué animal.",
       "É sempre um pouco mais alta que as outras.",
       "It's always slightly higher than the others.",
       "Siempre es un poco más alta que las demás."),
     V("Poltrona Virada", "Turned Armchair", "Sillón Girado",
       "Está virada para a janela. Ninguém viu quem está sentado.",
       "It's turned toward the window. Nobody saw who's sitting there.",
       "Está girado hacia la ventana. Nadie vio quién está sentado.",
       "Gira devagar quando alguém entra na sala.",
       "It turns slowly when someone enters the room.",
       "Gira despacio cuando alguien entra en la sala."))
def poltrona(v):
    i = Img(18, 22)
    if v == 0:
        i.ret(3, 0, 14, 12, "m").ret(2, 2, 2, 12, "m").ret(15, 2, 15, 12, "m")
        for x in (5, 8, 11):
            for y in (2, 5, 8):
                i.px(x + (y // 3) % 2, y, "y")
        i.ret(1, 12, 16, 15, "m").ret(0, 10, 2, 15, "r").ret(15, 10, 17, 15, "r").ret(3, 15, 14, 15, "k")
    else:
        i.ret(3, 0, 14, 15, "m").ret(2, 1, 2, 14, "m").ret(15, 1, 15, 14, "m").ret(4, 1, 13, 1, "r")
        i.ret(5, 4, 12, 13, "r").px(1, 9, "a").px(0, 10, "a")
    i.ret(8, 16, 9, 18, "k").linha(8, 19, 2, 21, "k").linha(9, 19, 15, 21, "k").ret(8, 19, 9, 21, "k")
    i.px(2, 21, "w").px(15, 21, "w").px(8, 21, "w")
    return i


@obj("diretoria",
     V("Globo da Diretoria", "Boardroom Globe", "Globo de la Dirección",
       "Os países onde a empresa atua estão pintados. São todos.",
       "The countries the company operates in are painted. All of them.",
       "Los países donde opera la empresa están pintados. Son todos.",
       "Gira sozinho e para sempre no mesmo ponto do oceano.",
       "It spins by itself and always stops at the same spot in the ocean.",
       "Gira solo y siempre se detiene en el mismo punto del océano."),
     V("Globo com Alfinetes", "Pinned Globe", "Globo con Alfileres",
       "Cada alfinete é uma filial fechada. Há gente em todas.",
       "Each pin is a closed branch. There are people in all of them.",
       "Cada alfiler es una sucursal cerrada. Hay gente en todas.",
       "O último alfinete está em cima deste prédio.",
       "The last pin is right on top of this building.",
       "El último alfiler está sobre este edificio."))
def globo(v):
    i = Img(19, 22)
    i.circ(9, 8, 7, "b")
    for x, y, rx, ry in [(6, 5, 2.5, 2), (11, 10, 2, 3), (12, 4, 1.4, 1), (5, 11, 1.2, 1.4)]:
        i.elipse(x, y, rx, ry, "g")
    i.circ(9, 8, 8.6, "y", cheio=False, esp=0.6).apaga(0, 0, 18, 1).apaga(0, 15, 18, 21).apaga(0, 0, 1, 21)
    i.ret(8, 17, 10, 18, "y").ret(4, 19, 14, 21, "m").px(9, 16, "y").px(9, 0, "y")
    if v == 1:
        for x, y in [(6, 4), (11, 9), (5, 11), (12, 4), (9, 7)]:
            i.px(x, y, "r")
        i.px(10, 6, "r").px(11, 5, "w")
    return i


@obj("diretoria",
     V("Relógio de Bolso", "Pocket Watch", "Reloj de Bolsillo",
       "Do fundador. Marca a hora de um fuso que não existe.",
       "The founder's. It shows the time in a nonexistent time zone.",
       "Del fundador. Marca la hora de un huso que no existe.",
       "Bate junto com o relógio de ponto do térreo.",
       "It ticks in time with the punch clock on the ground floor.",
       "Late al compás del reloj de fichar de la planta baja."),
     V("Relógio Sem Ponteiros", "Watch Without Hands", "Reloj Sin Agujas",
       "Os ponteiros caíram. O tique-taque ficou.",
       "The hands fell off. The ticking stayed.",
       "Las agujas se cayeron. El tictac se quedó.",
       "O vidro rachou às 3h33 em ponto.",
       "The glass cracked at exactly 3:33.",
       "El cristal se rajó a las 3:33 en punto."))
def relogio_bolso(v):
    i = Img(17, 22)
    pts = [(14, 0), (16, 2), (15, 5)]
    for a, b in zip(pts, pts[1:]):
        i.linha(a[0], a[1], b[0], b[1], "y")
    i.ret(7, 3, 9, 4, "y").circ(8, 13, 7.6, "y").circ(8, 13, 6.2, "w")
    for a in range(12):
        t = a * math.pi / 6
        i.px(int(round(8 + 5.2 * math.cos(t))), int(round(13 + 5.2 * math.sin(t))), "k")
    if v == 0:
        i.linha(8, 13, 8, 9, "k").linha(8, 13, 11, 14, "k").px(8, 13, "r")
    else:
        i.linha(4, 9, 9, 14, "a").linha(9, 14, 8, 18, "a").linha(9, 14, 12, 12, "a").px(8, 13, "k")
    return i


@obj("diretoria",
     V("Retrato do Fundador", "Founder's Portrait", "Retrato del Fundador",
       "Pintado em 1938. O fundador nasceu em 1940.",
       "Painted in 1938. The founder was born in 1940.",
       "Pintado en 1938. El fundador nació en 1940.",
       "Os olhos seguem quem atravessa a sala de reuniões.",
       "The eyes follow anyone crossing the boardroom.",
       "Los ojos siguen a quien cruza la sala de reuniones."),
     V("Retrato Sem Olhos", "Eyeless Portrait", "Retrato Sin Ojos",
       "Os olhos foram recortados. Do outro lado da parede, ninguém.",
       "The eyes were cut out. On the other side of the wall, nobody.",
       "Le recortaron los ojos. Del otro lado de la pared, nadie.",
       "Depois do recorte, as reuniões ficaram mais curtas.",
       "After the cutting, the meetings got shorter.",
       "Después del recorte, las reuniones se acortaron."))
def retrato(v):
    i = Img(18, 22)
    i.ret(0, 0, 17, 21, "y").ret(2, 2, 15, 19, "m")
    i.elipse(8.5, 7.5, 3.5, 4.4, "a").ret(6, 3, 11, 4, "k")
    i.poli([(2, 19), (3.5, 13), (13.5, 13), (15, 19)], "k").poli([(7, 13), (10, 13), (8.5, 17)], "w").ret(8, 13, 9, 17, "r")
    if v == 0:
        i.px(7, 7, "k").px(10, 7, "k").ret(7, 10, 10, 10, "m")
    else:
        i.px(7, 7, ".").px(10, 7, ".").px(7, 8, ".").px(10, 8, ".").ret(7, 10, 10, 10, "m")
    i.px(1, 1, "o").px(16, 1, "o").px(1, 20, "o").px(16, 20, "o")
    return i


@obj("diretoria",
     V("Uísque da Diretoria", "Boardroom Whiskey", "Whisky de la Dirección",
       "Servido só depois das reuniões de corte. Há muitas.",
       "Served only after cost-cutting meetings. There are many.",
       "Se sirve solo tras las reuniones de recorte. Hay muchas.",
       "O gelo no copo nunca derrete.",
       "The ice in the glass never melts.",
       "El hielo del vaso nunca se derrite."),
     V("Garrafa Vazia", "Empty Bottle", "Botella Vacía",
       "Vazia de manhã, cheia à noite. Ninguém compra.",
       "Empty in the morning, full at night. Nobody buys it.",
       "Vacía por la mañana, llena por la noche. Nadie la compra.",
       "O rótulo mudou. Agora tem o seu nome.",
       "The label changed. It has your name now.",
       "La etiqueta cambió. Ahora tiene tu nombre."))
def uisque(v):
    i = Img(19, 22)
    vidro = "o" if v == 0 else "w"
    i.ret(5, 0, 7, 2, "k").ret(5, 3, 7, 6, vidro).ret(2, 7, 10, 21, vidro).px(2, 7, ".").px(10, 7, ".")
    i.ret(3, 11, 9, 16, "w" if v == 0 else "a").ret(4, 13, 8, 13, "r").ret(4, 15, 7, 15, "k")
    if v == 0:
        i.ret(12, 14, 18, 21, "w").ret(13, 17, 17, 21, "o").ret(13, 15, 15, 16, "s").ret(15, 18, 16, 19, "s")
    else:
        i.ret(12, 14, 18, 21, "w").ret(13, 15, 17, 20, "a")
    return i


@obj("diretoria",
     V("Minigolfe do Diretor", "Director's Mini Golf", "Minigolf del Director",
       "O diretor nunca errou uma tacada. Ninguém nunca o viu jogar.",
       "The director has never missed a putt. Nobody has seen him play.",
       "El director nunca falló un golpe. Nadie lo ha visto jugar.",
       "O buraco é mais fundo do que o andar.",
       "The hole is deeper than the floor.",
       "El hoyo es más profundo que el piso."),
     V("Bola no Buraco", "Ball in the Hole", "Bola en el Hoyo",
       "Entrou. Do subsolo, alguém devolveu a bola.",
       "It went in. From the basement, someone sent the ball back.",
       "Entró. Desde el sótano, alguien devolvió la bola.",
       "Cada tacada certa é uma vaga a menos.",
       "Every putt that sinks is one less job opening.",
       "Cada golpe acertado es una vacante menos."))
def golfe(v):
    i = Img(22, 18)
    i.elipse(11, 14.5, 10.5, 3.2, "g").elipse(15, 14.5, 1.8, 0.9, "k")
    i.ret(15, 2, 15, 14, "w").poli([(16, 2), (21, 4), (16, 6)], "r")
    i.linha(2, 1, 6, 13, "m").ret(5, 13, 8, 14, "k")
    if v == 0:
        i.circ(10, 13.6, 1, "w")
    else:
        i.px(15, 14, "w")
    return i


@obj("diretoria",
     V("Placa de Mesa", "Desk Nameplate", "Placa de Escritorio",
       "O nome gravado muda a cada reestruturação. A mesa, não.",
       "The engraved name changes with every restructuring. The desk doesn't.",
       "El nombre grabado cambia con cada reestructuración. La mesa, no.",
       "Folheada a ouro. Por baixo, outra placa. E outra.",
       "Gold-plated. Underneath, another plate. And another.",
       "Bañada en oro. Debajo, otra placa. Y otra."),
     V("Placa Riscada", "Scratched Nameplate", "Placa Rayada",
       "Riscaram o nome com uma chave. Foi o próprio diretor.",
       "The name was scratched out with a key. By the director himself.",
       "Rayaron el nombre con una llave. Fue el propio director.",
       "A placa diz \"vago\". A cadeira está quente.",
       "The plate says \"vacant\". The chair is warm.",
       "La placa dice \"vacante\". La silla está caliente."))
def placa_mesa(v):
    i = Img(23, 11)
    i.poli([(1, 9), (4, 1), (18, 1), (21, 9)], "m").poli([(3, 8), (5, 2), (17, 2), (19, 8)], "y")
    i.ret(7, 4, 15, 4, "k").ret(8, 6, 14, 6, "k").ret(0, 9, 22, 10, "k")
    if v == 1:
        i.linha(5, 7, 10, 3, "r").linha(9, 7, 14, 3, "r").linha(13, 7, 17, 3, "r")
    return i


@obj("diretoria",
     V("Caneta de Ouro", "Gold Pen", "Pluma de Oro",
       "Só assina demissões e aumentos da diretoria.",
       "It only signs dismissals and board raises.",
       "Solo firma despidos y aumentos de la dirección.",
       "Pesa mais do que uma caneta deveria.",
       "It's heavier than a pen should be.",
       "Pesa más de lo que debería pesar un bolígrafo."),
     V("Caneta Vazando", "Leaking Pen", "Pluma Goteando",
       "Vaza tinta vermelha. O cartucho é azul.",
       "It leaks red ink. The cartridge is blue.",
       "Gotea tinta roja. El cartucho es azul.",
       "A mancha no bolso do paletó tem forma de mão.",
       "The stain on the jacket pocket is shaped like a hand.",
       "La mancha del bolsillo de la chaqueta tiene forma de mano."))
def caneta_ouro(v):
    i = Img(22, 13)
    i.poli([(0, 10), (2, 8), (3, 9), (1, 11)], "y").linha(2, 9, 15, 2, "k").linha(3, 10, 16, 3, "k").linha(3, 9, 16, 2, "k")
    i.linha(15, 2, 20, 0, "y").linha(16, 3, 21, 1, "y").linha(12, 3, 18, 1, "y")
    if v == 0:
        i.px(0, 11, "w")
    if v == 1:
        i.ret(0, 11, 3, 12, "r").px(4, 12, "r").px(1, 10, "r")
    return i


@obj("diretoria",
     V("Bandeira da Empresa", "Company Flag", "Bandera de la Empresa",
       "Hasteada todo dia às 8h. Ninguém sabe quem hasteia.",
       "Raised every day at 8 a.m. Nobody knows who raises it.",
       "Se iza cada día a las 8. Nadie sabe quién la iza.",
       "O olho do emblema pisca quando venta.",
       "The eye on the emblem blinks when the wind blows.",
       "El ojo del emblema parpadea cuando hay viento."),
     V("Bandeira a Meio Mastro", "Flag at Half-Mast", "Bandera a Media Asta",
       "A meio mastro. O comunicado de luto ainda não saiu.",
       "At half-mast. The mourning notice hasn't been sent yet.",
       "A media asta. El comunicado de luto todavía no salió.",
       "Abaixa sozinha um dia antes de alguém sair.",
       "It lowers itself a day before someone leaves.",
       "Baja sola un día antes de que alguien se vaya."))
def bandeira(v):
    i = Img(19, 22)
    i.ret(1, 0, 2, 21, "y").ret(0, 0, 3, 0, "y").ret(0, 21, 4, 21, "k")
    y0 = 1 if v == 0 else 8
    i.ret(3, y0, 18, y0 + 10, "r").elipse(10.5, y0 + 5, 4, 2.6, "w").circ(10.5, y0 + 5, 1.4, "k")
    if v == 1:
        i.ret(17, y0 + 1, 18, y0 + 9, "h")
    return i


# ------------------------------------------------------------- Operações


@obj("operacoes",
     V("Capacete de Obra", "Hard Hat", "Casco de Obra",
       "Da obra do 12º subsolo. A planta só mostra até o 3º.",
       "From the work on basement level 12. The plans only go to level 3.",
       "De la obra del sótano 12. Los planos solo llegan al 3.",
       "Tem um nome por dentro. Nenhum operário com esse nome.",
       "There's a name inside. No worker by that name.",
       "Tiene un nombre por dentro. Ningún obrero se llama así."),
     V("Capacete Amassado", "Dented Hard Hat", "Casco Abollado",
       "Amassado de cima para baixo. Não havia nada em cima.",
       "Dented from above. There was nothing above.",
       "Abollado desde arriba. No había nada encima.",
       "O relatório do acidente tem uma página em branco.",
       "The accident report has one blank page.",
       "El informe del accidente tiene una página en blanco."))
def capacete(v):
    i = Img(21, 14)
    i.elipse(10, 8, 8, 7, "y").apaga(0, 10, 20, 13).ret(0, 10, 20, 11, "y").ret(9, 1, 11, 9, "o")
    i.ret(3, 8, 17, 8, "w").ret(1, 12, 19, 12, "k")
    if v == 1:
        i.apaga(6, 0, 13, 2).linha(6, 3, 13, 3, "o").linha(7, 4, 10, 6, "k").linha(10, 6, 9, 8, "k")
    return i


@obj("operacoes",
     V("Cone de Sinalização", "Traffic Cone", "Cono de Señalización",
       "Interditando um corredor que não leva a lugar nenhum.",
       "Blocking a hallway that leads nowhere.",
       "Bloqueando un pasillo que no lleva a ninguna parte.",
       "Muda de corredor sozinho durante a noite.",
       "It moves to another hallway on its own at night.",
       "Cambia de pasillo solo durante la noche."),
     V("Cone Derrubado", "Knocked-Over Cone", "Cono Caído",
       "Derrubado. Ninguém passou pelo corredor.",
       "Knocked over. Nobody went down the hallway.",
       "Derribado. Nadie pasó por el pasillo.",
       "Quem levanta o cone fica com o turno da noite.",
       "Whoever stands it back up gets the night shift.",
       "Quien lo levanta se queda con el turno de noche."))
def cone(v):
    if v == 0:
        i = Img(16, 21)
        i.poli([(6, 0), (9, 0), (14, 18), (1, 18)], "o").ret(0, 18, 15, 20, "k")
        for y0, y1 in [(5, 7), (11, 13)]:
            i.poli([(6 - y0 * 0.28, y0), (9 + y0 * 0.28, y0), (9 + y1 * 0.28, y1), (6 - y1 * 0.28, y1)], "w")
        return i
    i = Img(22, 14)
    i.poli([(1, 6), (19, 1), (19, 13), (1, 8)], "o").ret(19, 0, 21, 13, "k")
    i.poli([(7, 4.6), (10, 3.8), (10, 9.8), (7, 9.2)], "w").poli([(13, 3), (16, 2.2), (16, 11.6), (13, 10.6)], "w")
    return i


@obj("operacoes",
     V("Engrenagem", "Gear", "Engranaje",
       "Peça da máquina que mantém o prédio funcionando. Sobrou uma.",
       "A part from the machine that keeps the building running. One was left over.",
       "Pieza de la máquina que mantiene el edificio. Sobró una.",
       "Gira um dente por dia, sem motor.",
       "It turns one tooth a day, without a motor.",
       "Gira un diente al día, sin motor."),
     V("Engrenagem Sem Dente", "Gear Missing a Tooth", "Engranaje Desdentado",
       "Falta um dente. A máquina gira mesmo assim, só que pior.",
       "A tooth is missing. The machine turns anyway, only worse.",
       "Le falta un diente. La máquina gira igual, solo que peor.",
       "O dente que falta foi achado na sua gaveta.",
       "The missing tooth was found in your drawer.",
       "El diente que falta apareció en tu cajón."))
def engrenagem(v):
    i = Img(21, 21)
    i.circ(10, 10, 7.2, "w")
    for k in range(8):
        if v == 1 and k == 2:
            continue
        t = k * math.pi / 4
        cx, cy = 10 + 8.2 * math.cos(t), 10 + 8.2 * math.sin(t)
        i.circ(cx, cy, 1.6, "w")
    i.circ(10, 10, 4.8, "a", cheio=False, esp=0.7).circ(10, 10, 2.4, "k").circ(10, 10, 1, ".")
    if v == 1:
        i.circ(17, 17, 2.4, "y").px(17, 17, "k")
    return i


@obj("operacoes",
     V("Chave Inglesa", "Wrench", "Llave Inglesa",
       "Ajusta qualquer porca. E algumas coisas que não são porcas.",
       "It fits any nut. And some things that aren't nuts.",
       "Ajusta cualquier tuerca. Y algunas cosas que no son tuercas.",
       "Encontrada dentro do motor do elevador, ainda apertando.",
       "Found inside the elevator motor, still tightening.",
       "Hallada dentro del motor del ascensor, todavía apretando."),
     V("Chave Enferrujada", "Rusty Wrench", "Llave Oxidada",
       "Ferrugem com cheiro de sangue. Laudo: ferrugem.",
       "Rust that smells like blood. Report: rust.",
       "Óxido con olor a sangre. Informe: óxido.",
       "Ninguém da manutenção admite que é dele.",
       "Nobody in maintenance admits it's theirs.",
       "Nadie de mantenimiento admite que sea suya."))
def chave_inglesa(v):
    i = Img(21, 21)
    c = "w" if v == 0 else "m"
    i.linha(5, 15, 15, 5, c).linha(6, 15, 15, 6, c).linha(5, 14, 14, 5, c).linha(6, 16, 16, 6, c)
    i.circ(16.5, 3.5, 3.4, c).ret(16, 1, 20, 3, ".").ret(15, 2, 20, 3, ".")
    i.circ(3.5, 17, 3.2, c).circ(3.5, 17, 1.2, ".")
    i.linha(9, 12, 12, 9, "a" if v == 0 else "o")
    if v == 1:
        i.px(10, 10, "r").px(4, 14, "o").px(15, 7, "o").px(18, 5, "r")
    return i


@obj("operacoes",
     V("Empilhadeira", "Forklift", "Montacargas",
       "Opera sozinha no galpão depois das 22h.",
       "It runs by itself in the warehouse after 10 p.m.",
       "Funciona sola en el depósito después de las 22 h.",
       "O assento está gasto no formato de alguém que não trabalha aqui.",
       "The seat is worn into the shape of someone who doesn't work here.",
       "El asiento está gastado con la forma de alguien que no trabaja aquí."),
     V("Carga Suspensa", "Raised Load", "Carga Elevada",
       "A caixa está lá em cima desde a inspeção. Ninguém quer descer.",
       "The crate has been up there since the inspection. Nobody wants it down.",
       "La caja está arriba desde la inspección. Nadie quiere bajarla.",
       "Da caixa, vem um som de alguém batendo à máquina.",
       "From the crate comes the sound of someone typing.",
       "De la caja sale el sonido de alguien escribiendo a máquina."))
def empilhadeira(v):
    i = Img(23, 20)
    i.ret(8, 9, 19, 16, "y").ret(10, 4, 18, 9, "k").ret(11, 5, 17, 8, "s").ret(17, 10, 18, 11, "o")
    i.ret(5, 0, 6, 17, "k").circ(10.5, 17, 2.4, "k").circ(17.5, 17, 2.4, "k").circ(10.5, 17, 0.8, "a").circ(17.5, 17, 0.8, "a")
    fy = 16 if v == 0 else 6
    i.ret(0, fy, 6, fy, "a")
    i.ret(0, fy - 5, 4, fy - 1, "m").ret(1, fy - 4, 3, fy - 4, "o")
    return i


@obj("operacoes",
     V("Palete Carregado", "Loaded Pallet", "Palé Cargado",
       "Despacho para um endereço que é o próprio prédio.",
       "A shipment to an address that is this very building.",
       "Un envío a una dirección que es este mismo edificio.",
       "As caixas são mais pesadas embaixo do que em cima.",
       "The boxes weigh more on the bottom than on top.",
       "Las cajas pesan más abajo que arriba."),
     V("Palete Torto", "Leaning Pallet", "Palé Inclinado",
       "Torto desde a última entrega. Ninguém quer encostar.",
       "Leaning since the last delivery. Nobody wants to touch it.",
       "Inclinado desde la última entrega. Nadie quiere tocarlo.",
       "Uma das caixas tem furos para respirar.",
       "One of the boxes has air holes.",
       "Una de las cajas tiene agujeros para respirar."))
def palete(v):
    i = Img(21, 20)
    i.ret(0, 17, 20, 17, "m").ret(0, 19, 20, 19, "m").ret(1, 18, 2, 18, "m").ret(9, 18, 11, 18, "m").ret(18, 18, 19, 18, "m")
    caixas = [(1, 11, 9, 16, "o"), (11, 11, 19, 16, "a"), (2, 5, 10, 10, "a"), (11, 5, 18, 10, "o"), (6, 0, 14, 4, "o")]
    for k, (x0, y0, x1, y1, c) in enumerate(caixas):
        dx = 0 if v == 0 else (y1 < 11) * (3 - k // 2) + (k == 4)
        i.ret(x0 + dx, y0, x1 + dx, y1, c).ret((x0 + x1) // 2 + dx, y0, (x0 + x1) // 2 + dx, y1, "m")
    if v == 1:
        for x, y in [(14, 7), (16, 7), (15, 9)]:
            i.px(x + 1, y, "k")
    return i


@obj("operacoes",
     V("Prancheta de Inspeção", "Inspection Clipboard", "Planilla de Inspección",
       "Tudo conferido. Até o que não existe.",
       "Everything checked. Even what doesn't exist.",
       "Todo verificado. Incluso lo que no existe.",
       "O último item da lista é \"você\". Está marcado.",
       "The last item on the list is \"you\". It's checked.",
       "El último ítem de la lista eres \"tú\". Está marcado."),
     V("Inspeção Reprovada", "Failed Inspection", "Inspección Reprobada",
       "Todos os itens reprovados. O prédio foi aprovado.",
       "Every item failed. The building passed.",
       "Todos los ítems reprobados. El edificio fue aprobado.",
       "O inspetor assinou e foi embora pela escada. Nunca chegou ao térreo.",
       "The inspector signed and took the stairs. He never reached the lobby.",
       "El inspector firmó y bajó por la escalera. Nunca llegó a la planta baja."))
def prancheta(v):
    i = Img(16, 22)
    i.ret(0, 2, 15, 21, "m").ret(2, 4, 13, 20, "w").ret(5, 0, 10, 3, "k").ret(6, 1, 9, 1, "a")
    for k, y in enumerate((6, 10, 14, 18)):
        if v == 0:
            i.px(3, y, "g").px(4, y + 1, "g").px(5, y, "g").px(6, y - 1, "g")
        else:
            i.px(3, y - 1, "r").px(5, y - 1, "r").px(4, y, "r").px(3, y + 1, "r").px(5, y + 1, "r")
        i.ret(8, y, 8 + (k * 3) % 4 + 2, y, "k")
    return i


@obj("operacoes",
     V("Giroflex", "Warning Beacon", "Baliza Giratoria",
       "Acende quando o elevador desce além do térreo.",
       "It lights up when the elevator goes below the lobby.",
       "Se enciende cuando el ascensor baja de la planta baja.",
       "Gira no sentido anti-horário. O fabricante diz que é impossível.",
       "It spins counterclockwise. The maker says that's impossible.",
       "Gira en sentido antihorario. El fabricante dice que es imposible."),
     V("Alarme Vermelho", "Red Alarm", "Alarma Roja",
       "Alerta vermelho. O manual diz: continue trabalhando.",
       "Red alert. The manual says: keep working.",
       "Alerta roja. El manual dice: siga trabajando.",
       "Tocou uma vez, em 1979. Ninguém fala sobre 1979.",
       "It went off once, in 1979. Nobody talks about 1979.",
       "Sonó una vez, en 1979. Nadie habla de 1979."))
def giroflex(v):
    i = Img(21, 17)
    c = "o" if v == 0 else "r"
    i.elipse(10, 8, 5, 6, c).apaga(4, 9, 16, 14).ret(5, 9, 15, 9, c).ret(4, 10, 16, 13, "k")
    i.ret(8, 4, 9, 8, "y" if v == 0 else "h")
    for x0, y0, x1, y1 in [(3, 3, 0, 1), (17, 3, 20, 1), (2, 7, 0, 7), (18, 7, 20, 7)]:
        i.linha(x0, y0, x1, y1, "y")
    i.ret(2, 14, 18, 16, "k")
    return i


@obj("operacoes",
     V("Leitor de Código", "Barcode Scanner", "Lector de Códigos",
       "Lê qualquer etiqueta. Também lê crachás de longe.",
       "It reads any label. It also reads badges from a distance.",
       "Lee cualquier etiqueta. También lee credenciales de lejos.",
       "Ao ler o próprio código, apita três vezes e desliga.",
       "Scanning its own code, it beeps three times and shuts off.",
       "Al leer su propio código, pita tres veces y se apaga."),
     V("Código Rejeitado", "Rejected Code", "Código Rechazado",
       "Produto não cadastrado. O produto é você.",
       "Product not registered. The product is you.",
       "Producto no registrado. El producto eres tú.",
       "A luz vermelha fica acesa mesmo depois de desligado.",
       "The red light stays on even after it's switched off.",
       "La luz roja sigue encendida aun apagado."))
def leitor(v):
    i = Img(22, 18)
    i.poli([(0, 2), (9, 0), (10, 5), (1, 7)], "k").poli([(4, 6), (8, 5), (10, 13), (6, 14)], "k").px(6, 7, "y")
    i.linha(10, 3, 15, 8, "r").linha(10, 4, 15, 12, "r")
    i.ret(14, 6, 21, 15, "w")
    for x in range(15, 21):
        if x % 3 != 1:
            i.ret(x, 7, x, 13, "k")
    if v == 1:
        i.linha(14, 6, 21, 15, "r").linha(21, 6, 14, 15, "r")
    return i


@obj("operacoes",
     V("Tambor de Produto", "Chemical Drum", "Bidón de Producto",
       "Conteúdo: \"produto\". Só isso. O Jurídico pediu para não abrir.",
       "Contents: \"product\". That's all. Legal asked not to open it.",
       "Contenido: \"producto\". Nada más. Jurídico pidió no abrirlo.",
       "Está no galpão desde antes do galpão.",
       "It's been in the warehouse since before the warehouse.",
       "Está en el depósito desde antes del depósito."),
     V("Tambor Vazando", "Leaking Drum", "Bidón con Fugas",
       "Vaza um líquido verde que sobe pela parede.",
       "It leaks a green liquid that climbs the wall.",
       "Pierde un líquido verde que sube por la pared.",
       "O vazamento forma sempre o mesmo número.",
       "The spill always forms the same number.",
       "La mancha siempre forma el mismo número."))
def tambor(v):
    i = Img(17, 21)
    i.ret(2, 0, 13, 18, "b").ret(1, 0, 14, 1, "k").ret(1, 6, 14, 6, "k").ret(1, 12, 14, 12, "k").ret(1, 17, 14, 18, "k")
    i.poli([(7.5, 7.5), (11.5, 11.5), (3.5, 11.5)], "y").ret(7, 9, 8, 10, "k")
    i.ret(4, 2, 5, 4, "w")
    if v == 1:
        i.ret(13, 14, 13, 18, "g").ret(12, 19, 16, 20, "g").px(14, 18, "g").ret(9, 19, 11, 20, "g")
    return i


@obj("operacoes",
     V("Painel de Controle", "Control Panel", "Panel de Control",
       "Controla as luzes, o ar e as portas. Ninguém controla o painel.",
       "It controls the lights, air and doors. Nobody controls the panel.",
       "Controla las luces, el aire y las puertas. Nadie controla el panel.",
       "A alavanca está travada em \"descer\".",
       "The lever is stuck on \"down\".",
       "La palanca está trabada en \"bajar\"."),
     V("Botão Vermelho", "Big Red Button", "Botón Rojo",
       "Alguém apertou. O manual não diz o que ele faz.",
       "Somebody pressed it. The manual doesn't say what it does.",
       "Alguien lo pulsó. El manual no dice qué hace.",
       "Depois do botão, o elevador parou de subir.",
       "After the button, the elevator stopped going up.",
       "Después del botón, el ascensor dejó de subir."))
def painel(v):
    i = Img(22, 16)
    i.ret(0, 3, 21, 15, "k").ret(1, 4, 20, 4, "a")
    for x, c in [(2, "g"), (5, "y"), (8, "g"), (2, "g")]:
        i.ret(x, 7, x + 1, 8, c)
    i.ret(2, 11, 9, 12, "w").ret(3, 11, 3, 12, "o")
    if v == 0:
        i.ret(13, 8, 17, 12, "r").ret(14, 7, 16, 7, "r").ret(19, 0, 19, 9, "w").ret(18, 0, 20, 1, "r")
    else:
        i.ret(13, 10, 17, 12, "r").ret(19, 6, 19, 9, "w").ret(18, 5, 20, 6, "r")
        for x, y in [(12, 6), (15, 5), (18, 7)]:
            i.px(x, y, "y")
    return i


# --------------------------------------------------------------- Arquivo


@obj("arquivo",
     V("Caixa de Arquivo Morto", "Archive Box", "Caja de Archivo Muerto",
       "Rotulada \"descartar em 1990\". Ninguém descartou.",
       "Labeled \"discard in 1990\". Nobody did.",
       "Rotulada \"descartar en 1990\". Nadie la descartó.",
       "Pesa um pouco mais a cada inventário.",
       "It weighs a little more at every inventory.",
       "Pesa un poco más en cada inventario."),
     V("Tampa Levantada", "Lifted Lid", "Tapa Levantada",
       "A tampa levanta sozinha. Por um segundo, aparecem dois olhos.",
       "The lid lifts itself. For a second, two eyes show.",
       "La tapa se levanta sola. Por un segundo, aparecen dos ojos.",
       "Arquivista avisa: não ponha a mão dentro.",
       "The archivist warns: don't put your hand inside.",
       "El archivista avisa: no metas la mano."))
def arquivo_morto(v):
    i = Img(21, 18)
    i.ret(1, 5, 19, 17, "a").ret(7, 12, 13, 14, "w").ret(8, 13, 12, 13, "k").ret(8, 7, 12, 8, "k")
    if v == 0:
        i.ret(0, 3, 20, 5, "m")
    else:
        i.ret(1, 4, 19, 5, "k").px(7, 4, "y").px(12, 4, "y").poli([(0, 2), (20, 0), (20, 2), (0, 4)], "m")
    return i


@obj("arquivo",
     V("Fichário de Cartões", "Card Catalog", "Fichero de Tarjetas",
       "Uma ficha para cada funcionário. Há mais fichas do que pessoas.",
       "One card for each employee. There are more cards than people.",
       "Una ficha por empleado. Hay más fichas que personas.",
       "A gaveta Z está trancada. A empresa não tem ninguém com Z.",
       "Drawer Z is locked. Nobody at the company has a Z name.",
       "El cajón Z está cerrado. Nadie en la empresa tiene nombre con Z."),
     V("Gaveta de Fichas Aberta", "Open Card Drawer", "Cajón de Fichas Abierto",
       "Aberta na letra do seu sobrenome.",
       "Open at the letter of your last name.",
       "Abierto en la letra de tu apellido.",
       "A última ficha está em branco e tem a sua foto.",
       "The last card is blank and has your photo.",
       "La última ficha está en blanco y tiene tu foto."))
def fichario(v):
    i = Img(20, 21)
    i.ret(0, 0, 19, 20, "m")
    for row in range(4):
        for col in range(3):
            x, y = 1 + col * 6, 1 + row * 5
            i.ret(x, y, x + 5, y + 3, "a").ret(x + 2, y + 2, x + 3, y + 2, "y").ret(x + 1, y + 1, x + 4, y + 1, "w")
    if v == 1:
        i.ret(6, 11, 13, 16, "a").ret(7, 9, 12, 13, "w").ret(7, 9, 12, 9, "b").ret(7, 11, 12, 11, "b").ret(9, 15, 10, 15, "y")
    return i


@obj("arquivo",
     V("Pasta Suspensa", "Hanging Folder", "Carpeta Colgante",
       "A etiqueta diz \"pendências\". Tem 60 anos de pendências.",
       "The tab says \"pending\". It holds 60 years of pending.",
       "La pestaña dice \"pendientes\". Guarda 60 años de pendientes.",
       "Toda vez que alguém tira um papel, aparecem dois.",
       "Each time someone takes out a sheet, two appear.",
       "Cada vez que alguien saca un papel, aparecen dos."),
     V("Pasta Transbordando", "Overflowing Folder", "Carpeta Desbordada",
       "Os papéis chegam sozinhos. Ninguém lembra de arquivar.",
       "The papers arrive by themselves. Nobody remembers filing them.",
       "Los papeles llegan solos. Nadie recuerda archivarlos.",
       "No fundo da pasta, um papel escrito à mão: \"não aguento mais\".",
       "At the bottom of the folder, a handwritten note: \"I can't take it anymore\".",
       "Al fondo de la carpeta, una nota a mano: \"ya no aguanto más\"."))
def pasta_suspensa(v):
    i = Img(22, 18)
    i.ret(0, 4, 21, 4, "k").poli([(2, 5), (19, 5), (18, 17), (3, 17)], "g").ret(12, 1, 17, 4, "y")
    i.ret(13, 2, 16, 2, "k")
    if v == 0:
        i.ret(5, 2, 10, 6, "w").ret(6, 3, 9, 3, "a")
    else:
        i.poli([(4, 1), (9, 0), (10, 6), (5, 6)], "w").poli([(9, 2), (13, 0), (14, 6), (10, 6)], "w").ret(15, 0, 18, 6, "a")
        i.linha(5, 3, 8, 2, "a").linha(10, 3, 12, 2, "a")
    return i


@obj("arquivo",
     V("Livro-Razão", "Ledger", "Libro Mayor",
       "Contabilidade de 1952 a 1953. A coluna de saldo é toda em vermelho.",
       "Accounts from 1952 to 1953. The balance column is all red.",
       "Contabilidad de 1952 a 1953. La columna de saldo es toda roja.",
       "Tem uma linha para cada funcionário. Algumas sem data de saída.",
       "One line per employee. Some with no exit date.",
       "Una línea por empleado. Algunas sin fecha de salida."),
     V("Razão Aberto", "Open Ledger", "Libro Mayor Abierto",
       "Aberto na última página escrita. A letra é de hoje.",
       "Open at the last written page. The handwriting is from today.",
       "Abierto en la última página escrita. La letra es de hoy.",
       "O total da coluna é o número de andares do prédio.",
       "The column's total is the building's number of floors.",
       "El total de la columna es el número de pisos del edificio."))
def livro_razao(v):
    if v == 0:
        i = Img(18, 21)
        i.ret(1, 0, 16, 20, "g").ret(1, 0, 3, 20, "m").ret(16, 1, 17, 19, "w").ret(6, 4, 13, 6, "y").ret(7, 5, 12, 5, "m")
        i.ret(1, 2, 3, 2, "y").ret(1, 17, 3, 17, "y")
        return i
    i = Img(23, 16)
    i.ret(0, 1, 22, 15, "g").ret(1, 2, 10, 14, "w").ret(12, 2, 21, 14, "w").ret(11, 1, 11, 15, "m")
    for x0 in (1, 12):
        i.ret(x0 + 6, 2, x0 + 6, 14, "r")
        for y in range(4, 14, 2):
            i.ret(x0 + 1, y, x0 + 4, y, "b").ret(x0 + 7, y, x0 + 8, y, "k")
    return i


@obj("arquivo",
     V("Rolo de Microfilme", "Microfilm Reel", "Rollo de Microfilm",
       "Documentos copiados em 1970. Em um deles, o seu crachá.",
       "Documents copied in 1970. One of them is your badge.",
       "Documentos copiados en 1970. En uno de ellos, tu credencial.",
       "O leitor de microfilme só liga quando você não está olhando.",
       "The microfilm reader only turns on when you're not looking.",
       "El lector de microfilm solo se enciende cuando no miras."),
     V("Filme Desenrolado", "Unwound Film", "Película Desenrollada",
       "Todos os quadros mostram o mesmo corredor, cada vez mais escuro.",
       "Every frame shows the same hallway, darker each time.",
       "Todos los fotogramas muestran el mismo pasillo, cada vez más oscuro.",
       "No último quadro, alguém olha para a câmera.",
       "In the last frame, someone looks at the camera.",
       "En el último fotograma, alguien mira a la cámara."))
def microfilme(v):
    i = Img(21, 19)
    i.circ(8, 8, 8, "k").circ(8, 8, 6, "m").circ(8, 8, 2.2, "w").circ(8, 8, 0.9, "k")
    for t in range(3):
        a = t * 2 * math.pi / 3
        i.circ(8 + 4 * math.cos(a), 8 + 4 * math.sin(a), 1.1, "k")
    if v == 1:
        i.ret(10, 13, 20, 18, "m")
        for k, x in enumerate(range(11, 20, 3)):
            i.ret(x, 14, x + 1, 17, ["a", "w", "k"][k])
    return i


@obj("arquivo",
     V("Máquina de Escrever", "Typewriter", "Máquina de Escribir",
       "Datilografa memorandos sozinha. São de 1964 e chegam hoje.",
       "It types memos by itself. They're from 1964 and arrive today.",
       "Escribe memorandos sola. Son de 1964 y llegan hoy.",
       "Falta a tecla do ponto final.",
       "The period key is missing.",
       "Le falta la tecla del punto final."),
     V("Página Vermelha", "Red Page", "Página Roja",
       "A fita é preta. A página saiu vermelha.",
       "The ribbon is black. The page came out red.",
       "La cinta es negra. La página salió roja.",
       "Escreveu a mesma frase 400 vezes. Ninguém tem coragem de ler.",
       "It typed the same sentence 400 times. Nobody dares read it.",
       "Escribió la misma frase 400 veces. Nadie se atreve a leerla."))
def maquina_escrever(v):
    i = Img(22, 19)
    i.ret(5, 0, 16, 8, "w")
    for y in (2, 4, 6):
        i.ret(6, y, 6 + (y * 5) % 7 + 3, y, "k" if v == 0 else "r")
    i.ret(1, 7, 20, 9, "k").ret(0, 8, 1, 8, "w").poli([(2, 10), (19, 10), (21, 18), (0, 18)], "k")
    for y in (12, 14):
        for x in range(3 + (y == 14), 19, 2):
            i.px(x, y, "a")
    i.ret(6, 16, 15, 16, "a")
    return i


@obj("arquivo",
     V("Envelope Pardo", "Manila Envelope", "Sobre Manila",
       "Fechado com barbante. Dentro, a planta de um andar que não existe.",
       "Tied with string. Inside, the plan of a floor that doesn't exist.",
       "Cerrado con cordel. Dentro, el plano de un piso que no existe.",
       "Carimbado \"confidencial\" dos dois lados, inclusive por dentro.",
       "Stamped \"confidential\" on both sides, and on the inside too.",
       "Sellado \"confidencial\" por ambos lados, y también por dentro."),
     V("Envelope Vazio", "Empty Envelope", "Sobre Vacío",
       "Vazio. O protocolo diz que continha \"tudo\".",
       "Empty. The log says it contained \"everything\".",
       "Vacío. El registro dice que contenía \"todo\".",
       "Quem abriu deixou o barbante amarrado de volta. Por dentro.",
       "Whoever opened it tied the string back. From the inside.",
       "Quien lo abrió volvió a atar el cordel. Por dentro."))
def envelope_pardo(v):
    i = Img(17, 22)
    i.ret(0, 0, 16, 21, "a").poli([(0, 0), (16, 0), (8, 7)], "m" if v == 0 else "a")
    if v == 1:
        i.poli([(0, 0), (16, 0), (8, -6)], "m").linha(0, 0, 8, 7, "m").linha(16, 0, 8, 7, "m")
    i.circ(8, 7, 1.3, "w").circ(8, 13, 1.3, "w").linha(8, 7, 8, 13, "r").linha(8, 13, 6, 16, "r").linha(8, 7, 10, 9, "r")
    i.ret(3, 17, 13, 19, "w").ret(4, 18, 10, 18, "k")
    return i


@obj("arquivo",
     V("Planta do Prédio", "Building Blueprint", "Plano del Edificio",
       "A planta original. Mostra uma escada entre o 14º e o 12º.",
       "The original blueprint. It shows a staircase between the 14th and 12th.",
       "El plano original. Muestra una escalera entre el 14 y el 12.",
       "As medidas não fecham. Sobram quatro metros em cada andar.",
       "The measurements don't add up. Four meters are left over on every floor.",
       "Las medidas no cuadran. Sobran cuatro metros en cada piso."),
     V("Sala a Mais", "Extra Room", "Sala de Más",
       "Uma sala marcada em vermelho. Não tem porta.",
       "One room is marked in red. It has no door.",
       "Una sala marcada en rojo. No tiene puerta.",
       "Alguém desenhou a sala depois. A tinta é nova.",
       "Someone drew the room in later. The ink is fresh.",
       "Alguien dibujó la sala después. La tinta es nueva."))
def planta_predio(v):
    i = Img(23, 17)
    i.ret(0, 0, 3, 16, "b").ret(1, 0, 2, 16, "s").ret(3, 1, 22, 15, "b")
    i.borda(5, 3, 20, 13, "w").ret(12, 3, 12, 13, "w").ret(5, 8, 12, 8, "w").ret(15, 9, 20, 9, "w")
    i.apaga(8, 8, 9, 8).ret(8, 8, 9, 8, "b").apaga(12, 5, 12, 6).ret(12, 5, 12, 6, "b")
    if v == 1:
        i.ret(16, 10, 19, 12, "r")
    return i


@obj("arquivo",
     V("Lata de Filme", "Film Can", "Lata de Película",
       "Filme institucional de 1958. Os atores ainda trabalham aqui.",
       "A 1958 corporate film. The actors still work here.",
       "Película institucional de 1958. Los actores aún trabajan aquí.",
       "Etiqueta: \"exibir só no último andar\".",
       "Label: \"screen only on the last floor\".",
       "Etiqueta: \"proyectar solo en el último piso\"."),
     V("Lata Aberta", "Open Film Can", "Lata Abierta",
       "Aberta. O filme saiu sozinho da lata.",
       "Open. The film crawled out of the can by itself.",
       "Abierta. La película salió sola de la lata.",
       "Cheira a cinema velho e a cabelo queimado.",
       "It smells of old cinema and burnt hair.",
       "Huele a cine viejo y a pelo quemado."))
def lata_filme(v):
    i = Img(21, 16)
    i.elipse(10, 8, 10, 6.5, "w").elipse(10, 8, 8, 5, "a").ret(6, 6, 14, 9, "r").ret(8, 7, 12, 8, "w")
    if v == 1:
        i.elipse(10, 8, 8, 5, "k").elipse(10, 8, 6, 3.6, "m").elipse(10, 8, 1.6, 1, "w")
        i.linha(16, 11, 20, 15, "m").linha(17, 11, 20, 14, "k")
    return i


@obj("arquivo",
     V("Chave do Arquivo", "Archive Key", "Llave del Archivo",
       "Abre a gaveta 7. Não existe gaveta 7.",
       "It opens drawer 7. There is no drawer 7.",
       "Abre el cajón 7. No existe el cajón 7.",
       "Passa de mão em mão. Ninguém lembra de quem recebeu.",
       "It passes from hand to hand. Nobody remembers who gave it to them.",
       "Pasa de mano en mano. Nadie recuerda quién se la dio."),
     V("Chave Zero", "Key Zero", "Llave Cero",
       "Etiqueta número 0. Abre a primeira gaveta, a de antes da empresa.",
       "Tag number 0. It opens the first drawer, from before the company.",
       "Etiqueta número 0. Abre el primer cajón, el de antes de la empresa.",
       "Fica sempre mais fria que o resto do molho.",
       "It's always colder than the rest of the ring.",
       "Siempre está más fría que el resto del llavero."))
def chave_arquivo(v):
    i = Img(22, 14)
    i.circ(4, 9, 3.5, "w").circ(4, 9, 1.3, ".").ret(7, 8, 18, 10, "w").ret(14, 11, 15, 12, "w").ret(17, 11, 18, 13, "w")
    i.linha(3, 5, 6, 1, "k").ret(6, 0, 13, 6, "a").circ(7, 3, 0.7, "k")
    escreve(i, 9, 1, "7" if v == 0 else "0", "r" if v == 1 else "m")
    return i
