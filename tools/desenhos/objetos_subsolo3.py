"""Objetos do Alojamento (-9 a -12): onde os funcionários do subsolo moram."""
from registro import Img, V, obj, escreve


@obj("alojamento",
     V("Beliche", "Bunk Bed", "Litera",
       "Trinta beliches, sessenta camas, sessenta crachás nos travesseiros.",
       "Thirty bunks, sixty beds, sixty badges on the pillows.",
       "Treinta literas, sesenta camas, sesenta gafetes en las almohadas.",
       "A cama de cima está sempre quente.",
       "The top bunk is always warm.",
       "La cama de arriba siempre está tibia."),
     V("Beliche Desfeito", "Unmade Bunk", "Litera Deshecha",
       "Alguém levantou com pressa. O alarme não tocou.",
       "Someone got up in a hurry. The alarm didn't ring.",
       "Alguien se levantó con prisa. La alarma no sonó.",
       "No colchão, o desenho de um corpo encolhido.",
       "On the mattress, the outline of a curled-up body.",
       "En el colchón, la silueta de un cuerpo encogido."))
def beliche(v):
    i = Img(20, 22)
    i.ret(0, 0, 1, 21, "m").ret(18, 0, 19, 21, "m")
    for y in (6, 17):
        i.ret(2, y, 17, y + 1, "m").ret(2, y - 2, 17, y - 1, "w").ret(2, y - 3, 6, y - 2, "a")
    for y in range(3, 20, 3):
        i.ret(17, y, 19, y, "k")
    if v == 1:
        i.ret(7, 12, 17, 14, "b").ret(3, 15, 6, 15, "a")
    return i


@obj("alojamento",
     V("Travesseiro", "Pillow", "Almohada",
       "Bordado: \"Durma no trabalho. Sonhe com o trabalho.\"",
       "Embroidered: \"Sleep at work. Dream of work.\"",
       "Bordado: \"Duerme en el trabajo. Sueña con el trabajo.\"",
       "Tem o formato de uma cabeça que não é a sua.",
       "It has the shape of a head that isn't yours.",
       "Tiene la forma de una cabeza que no es la tuya."),
     V("Travesseiro Rasgado", "Torn Pillow", "Almohada Rota",
       "Dentro não há penas. Há memorandos.",
       "There are no feathers inside. There are memos.",
       "Dentro no hay plumas. Hay memorandos.",
       "O mais antigo é de 1951.",
       "The oldest is from 1951.",
       "El más antiguo es de 1951."))
def travesseiro(v):
    i = Img(22, 14)
    i.poli([(1, 2), (21, 1), (20, 12), (0, 12)], "w").ret(1, 6, 20, 6, "a")
    i.ret(0, 1, 1, 2, "w").ret(20, 0, 21, 1, "w").ret(0, 12, 1, 13, "w").ret(20, 12, 21, 13, "w")
    if v == 0:
        i.ret(6, 8, 15, 8, "b")
    else:
        i.ret(8, 3, 14, 7, "k").ret(9, 2, 11, 4, "a").ret(12, 1, 15, 3, "a")
    return i


@obj("alojamento",
     V("Escova de Dentes", "Toothbrush", "Cepillo de Dientes",
       "Com o seu nome, no copo do -10.",
       "With your name, in a cup on B10.",
       "Con tu nombre, en el vaso del -10.",
       "As cerdas estão molhadas.",
       "The bristles are wet.",
       "Las cerdas están mojadas."),
     V("Copo de Escovas", "Toothbrush Cup", "Vaso de Cepillos",
       "Sessenta escovas. Uma é nova toda segunda.",
       "Sixty brushes. A new one every Monday.",
       "Sesenta cepillos. Uno nuevo cada lunes.",
       "Nunca há sessenta e uma.",
       "There are never sixty-one.",
       "Nunca hay sesenta y uno."))
def escova(v):
    if v == 0:
        i = Img(22, 10)
        i.ret(0, 4, 15, 6, "s").ret(15, 3, 21, 4, "w")
        for x in range(15, 22, 2):
            i.ret(x, 0, x, 2, "w")
    else:
        i = Img(16, 22)
        for x, c in [(4, "s"), (7, "h"), (10, "y"), (12, "g")]:
            i.ret(x, 0, x + 1, 12, c).ret(x - 1, 0, x + 2, 2, "w")
        i.poli([(1, 10), (14, 10), (13, 21), (2, 21)], "a")
    return i


@obj("alojamento",
     V("Marmita", "Lunchbox", "Fiambrera",
       "Arroz, feijão e um bilhete: \"volte cedo\".",
       "Rice, beans and a note: \"come home early\".",
       "Arroz, porotos y una nota: \"vuelve temprano\".",
       "O bilhete é de 1970.",
       "The note is from 1970.",
       "La nota es de 1970."),
     V("Marmita Fria", "Cold Lunchbox", "Fiambrera Fría",
       "Nunca foi aberta. A comida ainda parece fresca.",
       "It was never opened. The food still looks fresh.",
       "Nunca la abrieron. La comida todavía parece fresca.",
       "Ninguém veio buscar.",
       "Nobody came for it.",
       "Nadie vino a buscarla."))
def marmita(v):
    i = Img(22, 16)
    i.ret(1, 5, 20, 15, "a").ret(0, 4, 21, 6, "w")
    if v == 0:
        i.ret(2, 0, 19, 3, "w").ret(3, 7, 10, 12, "w").ret(11, 7, 18, 12, "m").ret(5, 13, 16, 14, "y")
    else:
        i.ret(8, 1, 13, 3, "k").ret(4, 9, 17, 11, "k").ret(6, 10, 15, 10, "s")
    return i


@obj("alojamento",
     V("Chinelo", "Slipper", "Chancla",
       "Um só. O outro está no -20.",
       "Just one. The other is on B20.",
       "Solo una. La otra está en el -20.",
       "Tamanho 44. Ninguém aqui calça 44.",
       "Size 44. Nobody here wears 44.",
       "Talle 44. Nadie aquí calza 44."),
     V("Par de Chinelos", "Pair of Slippers", "Par de Chanclas",
       "Alinhados na porta, apontando para dentro.",
       "Lined up by the door, pointing inside.",
       "Alineadas en la puerta, apuntando hacia dentro.",
       "Toda manhã estão um passo mais perto da cama.",
       "Every morning they're one step closer to the bed.",
       "Cada mañana están un paso más cerca de la cama."))
def chinelo(v):
    i = Img(20, 22)
    xs = [5] if v == 0 else [1, 10]
    for x in xs:
        i.elipse(x + 4, 11, 4, 10, "b").elipse(x + 4, 11, 3, 9, "w")
        i.linha(x + 1, 7, x + 4, 10, "b").linha(x + 7, 7, x + 4, 10, "b")
    return i


@obj("alojamento",
     V("Despertador", "Alarm Clock", "Despertador",
       "Toca às 5h. Não tem botão para desligar.",
       "It rings at 5 a.m. It has no off button.",
       "Suena a las 5. No tiene botón para apagarlo.",
       "Quando ninguém levanta, ele toca mais baixo. Mais perto.",
       "When nobody gets up, it rings softer. Closer.",
       "Cuando nadie se levanta, suena más bajo. Más cerca."),
     V("Despertador Quebrado", "Broken Alarm", "Despertador Roto",
       "Jogado contra a parede. Ainda marca 5h.",
       "Thrown at the wall. It still says 5 a.m.",
       "Lanzado contra la pared. Todavía marca las 5.",
       "Às 5h, ele ainda toca.",
       "At 5 a.m., it still rings.",
       "A las 5, todavía suena."))
def despertador_5h(v):
    i = Img(20, 20)
    i.circ(3, 3, 2.5, "y").circ(16, 3, 2.5, "y").ret(9, 0, 10, 2, "k")
    i.circ(9.5, 10.5, 7.5, "r").circ(9.5, 10.5, 6, "w")
    i.ret(9, 6, 10, 11, "k").ret(6, 10, 10, 11, "k")
    i.ret(3, 18, 4, 19, "k").ret(15, 18, 16, 19, "k")
    if v == 1:
        i.linha(5, 6, 9, 13, "k").linha(9, 13, 14, 12, "k").ret(14, 2, 18, 4, ".")
    return i


@obj("alojamento",
     V("Terno no Cabide", "Suit on Hanger", "Traje en la Percha",
       "Passado e pronto. A etiqueta tem a data de hoje.",
       "Pressed and ready. The tag has today's date.",
       "Planchado y listo. La etiqueta tiene la fecha de hoy.",
       "É do seu tamanho. Sempre é.",
       "It's your size. It always is.",
       "Es de tu talla. Siempre lo es."),
     V("Terno Vazio de Pé", "Standing Empty Suit", "Traje Vacío de Pie",
       "Está de pé, sem cabide, sem ninguém dentro.",
       "It stands, no hanger, no one inside.",
       "Está de pie, sin percha, sin nadie dentro.",
       "A gravata está bem apertada.",
       "The tie is tightly knotted.",
       "La corbata está bien ajustada."))
def terno(v):
    i = Img(20, 24)
    if v == 0:
        i.circ(9.5, 1.5, 1.5, "a", cheio=False).linha(9, 3, 2, 7, "a").linha(10, 3, 17, 7, "a")
    i.poli([(3, 6), (16, 6), (19, 13), (17, 14), (16, 10), (16, 23), (3, 23), (3, 10), (2, 14), (0, 13)], "k")
    i.poli([(7, 6), (12, 6), (9.5, 12)], "w").ret(9, 8, 10, 16, "r")
    if v == 1:
        i.ret(5, 21, 8, 23, "m").ret(11, 21, 14, 23, "m")
    return i


@obj("alojamento",
     V("Armário de Aço", "Steel Locker", "Casillero de Acero",
       "Armário 0137. Dentro, roupas de vinte anos atrás. Limpas.",
       "Locker 0137. Inside, clothes from twenty years ago. Clean.",
       "Casillero 0137. Dentro, ropa de hace veinte años. Limpia.",
       "Alguém as lava toda semana.",
       "Someone washes them every week.",
       "Alguien la lava cada semana."),
     V("Armário Arrombado", "Forced Locker", "Casillero Forzado",
       "Arrombado por dentro.",
       "Forced open from the inside.",
       "Forzado desde dentro.",
       "Na porta, riscos contando dias. Param no 400.",
       "On the door, tally marks counting days. They stop at 400.",
       "En la puerta, rayas contando días. Paran en 400."))
def armario(v):
    i = Img(14, 24)
    i.ret(0, 0, 13, 23, "s").ret(0, 0, 13, 0, "k").ret(6, 0, 7, 23, "k")
    for y in (2, 4, 6):
        i.ret(2, y, 4, y, "k").ret(9, y, 11, y, "k")
    i.ret(4, 12, 4, 14, "a").ret(9, 12, 9, 14, "a")
    if v == 1:
        i.ret(8, 0, 13, 23, "k").ret(9, 2, 12, 21, "w").linha(2, 16, 4, 20, "k").linha(3, 16, 3, 20, "k")
    return i


@obj("alojamento",
     V("Chuveiro", "Shower", "Ducha",
       "A água sai na temperatura exata do corpo.",
       "The water comes out at exactly body temperature.",
       "El agua sale a la temperatura exacta del cuerpo.",
       "Ninguém consegue saber se está ligado.",
       "Nobody can tell if it's on.",
       "Nadie sabe si está abierta."),
     V("Chuveiro Pingando", "Dripping Shower", "Ducha que Gotea",
       "Pinga às 3h17, quando o gerador liga.",
       "It drips at 3:17 a.m., when the generator starts.",
       "Gotea a las 3:17, cuando arranca el generador.",
       "O ralo engole mais do que pinga.",
       "The drain swallows more than drips.",
       "El desagüe traga más de lo que gotea."))
def chuveiro(v):
    i = Img(18, 22)
    i.ret(0, 0, 1, 6, "a").ret(0, 0, 9, 1, "a").elipse(10, 4, 5, 2, "a").ret(5, 5, 15, 5, "k")
    if v == 0:
        for x in range(6, 15, 2):
            for y in range(8, 20, 3):
                i.px(x + (y % 2), y, "s")
    else:
        i.px(10, 9, "s").px(10, 14, "s")
    i.elipse(10, 20.5, 3, 1, "k")
    return i


@obj("alojamento",
     V("Caneca com Nome", "Named Mug", "Taza con Nombre",
       "\"Melhor funcionário do mundo\". Ninguém daqui comprou.",
       "\"World's best employee\". Nobody here bought it.",
       "\"Mejor empleado del mundo\". Nadie de aquí la compró.",
       "O café dentro está quente desde 1983.",
       "The coffee in it has been hot since 1983.",
       "El café de adentro está caliente desde 1983."),
     V("Caneca Rachada", "Cracked Mug", "Taza Rajada",
       "Vaza só quando alguém mente perto dela.",
       "It only leaks when someone lies near it.",
       "Solo gotea cuando alguien miente cerca.",
       "Está sempre vazando.",
       "It is always leaking.",
       "Siempre está goteando."))
def caneca(v):
    i = Img(20, 18)
    i.ret(2, 2, 13, 17, "h").ret(14, 5, 17, 6, "h").ret(17, 5, 18, 12, "h").ret(14, 12, 17, 13, "h")
    i.ret(3, 2, 12, 3, "m").ret(4, 7, 11, 11, "w")
    if v == 0:
        i.ret(6, 8, 9, 10, "r").px(7, 0, "a").px(9, 1, "a")
    else:
        i.linha(5, 4, 8, 12, "k").linha(8, 12, 6, 17, "k").px(5, 17, "m").px(4, 17, "m")
    return i


@obj("alojamento",
     V("Foto de Família", "Family Photo", "Foto Familiar",
       "Uma família sorrindo na praia. Ninguém aqui a reconhece.",
       "A family smiling on the beach. Nobody here recognizes them.",
       "Una familia sonriendo en la playa. Nadie aquí la reconoce.",
       "Atrás: \"para o papai, que volta logo\".",
       "On the back: \"for daddy, who's coming home soon\".",
       "Atrás: \"para papá, que vuelve pronto\"."),
     V("Foto Desbotada", "Faded Photo", "Foto Desteñida",
       "A cada dia no subsolo, uma pessoa da foto desaparece.",
       "Each day in the basement, one person fades from the photo.",
       "Cada día en el sótano, una persona desaparece de la foto.",
       "Só sobrou o mar.",
       "Only the sea is left.",
       "Solo quedó el mar."))
def foto_familia(v):
    i = Img(20, 18)
    i.ret(0, 0, 19, 17, "m").ret(2, 2, 17, 15, "s").ret(2, 11, 17, 15, "y")
    if v == 0:
        for x, h in [(5, 4), (9, 6), (13, 3)]:
            i.circ(x, 13 - h - 1, 1, "h").ret(x - 1, 13 - h, x + 1, 13, "r" if x != 9 else "b")
    else:
        i.ret(2, 2, 17, 15, "a").ret(2, 11, 17, 15, "w")
    return i


@obj("alojamento",
     V("Calendário Riscado", "Crossed-Off Calendar", "Calendario Tachado",
       "Todos os dias riscados. O mês é sempre março.",
       "Every day crossed off. The month is always March.",
       "Todos los días tachados. El mes siempre es marzo.",
       "Alguém conta os dias para algo que não chega.",
       "Someone is counting down to something that never comes.",
       "Alguien cuenta los días para algo que no llega."),
     V("Calendário em Branco", "Blank Calendar", "Calendario en Blanco",
       "Nenhum dia riscado. Ninguém mais conta.",
       "No days crossed off. Nobody counts anymore.",
       "Ningún día tachado. Nadie cuenta ya.",
       "O ano impresso é o que vem.",
       "The printed year is next year.",
       "El año impreso es el que viene."))
def calendario(v):
    i = Img(20, 20)
    i.ret(0, 2, 19, 19, "w").ret(0, 2, 19, 5, "r").ret(4, 0, 5, 3, "k").ret(14, 0, 15, 3, "k")
    for y in range(7, 19, 3):
        for x in range(2, 18, 3):
            if v == 0:
                i.linha(x, y, x + 1, y + 1, "r").linha(x + 1, y, x, y + 1, "r")
            else:
                i.ret(x, y, x + 1, y + 1, "a")
    return i


@obj("alojamento",
     V("Cobertor Xadrez", "Plaid Blanket", "Manta a Cuadros",
       "Esquenta sozinho quando alguém se deita.",
       "It warms up by itself when someone lies down.",
       "Se calienta sola cuando alguien se acuesta.",
       "Às vezes, aperta.",
       "Sometimes, it squeezes.",
       "A veces, aprieta."),
     V("Cobertor Dobrado", "Folded Blanket", "Manta Doblada",
       "Dobrado com perfeição militar. Ninguém dorme aqui há anos.",
       "Folded with military precision. Nobody has slept here in years.",
       "Doblada con precisión militar. Nadie duerme aquí hace años.",
       "Todo dia está dobrado de novo.",
       "Every day it is folded again.",
       "Cada día está doblada de nuevo."))
def cobertor(v):
    if v == 0:
        i = Img(22, 18)
        i.ret(0, 0, 21, 17, "r")
        for k in range(0, 22, 5):
            i.ret(k, 0, k + 1, 17, "k").ret(0, k, 21, k + 1, "k")
    else:
        i = Img(22, 14)
        for y, c in [(0, "r"), (4, "k"), (8, "r")]:
            i.ret(1, y, 20, y + 4, c).ret(0, y + 1, 0, y + 3, "m")
        i.ret(0, 12, 21, 13, "m")
    return i


@obj("alojamento",
     V("Pijama Listrado", "Striped Pajamas", "Pijama a Rayas",
       "Uniforme noturno obrigatório. Tem crachá costurado.",
       "Mandatory night uniform. It has a badge sewn on.",
       "Uniforme nocturno obligatorio. Tiene un gafete cosido.",
       "As listras são as cores dos departamentos.",
       "The stripes are the department colors.",
       "Las rayas son los colores de los departamentos."),
     V("Pijama Rasgado", "Torn Pajamas", "Pijama Rasgado",
       "Rasgado nos joelhos, como quem engatinhou muito.",
       "Torn at the knees, as if from much crawling.",
       "Roto en las rodillas, como quien gateó mucho.",
       "A sujeira é do poço do elevador.",
       "The dirt is from the elevator shaft.",
       "La suciedad es del foso del ascensor."))
def pijama(v):
    i = Img(20, 22)
    i.poli([(4, 0), (15, 0), (19, 6), (16, 8), (16, 12), (3, 12), (3, 8), (0, 6)], "w")
    i.ret(3, 13, 9, 21, "w").ret(10, 13, 16, 21, "w")
    for y in range(1, 22, 3):
        i.ret(0, y, 19, y, "b").ret(9, 13, 10, 21, ".")
    i.ret(11, 3, 13, 5, "y")
    if v == 1:
        i.ret(4, 17, 7, 18, ".").ret(12, 16, 15, 18, ".")
    return i


@obj("alojamento",
     V("Rádio-Relógio", "Clock Radio", "Radio Reloj",
       "Toca sempre a mesma música de elevador.",
       "It always plays the same elevator music.",
       "Siempre suena la misma música de ascensor.",
       "Mais lenta a cada andar que você desce.",
       "Slower with each floor you go down.",
       "Más lenta con cada piso que bajas."),
     V("Rádio Desligado", "Radio Unplugged", "Radio Desenchufado",
       "Desligado da tomada. A música continua.",
       "Unplugged. The music goes on.",
       "Desenchufado. La música sigue.",
       "Agora alguém cantarola junto.",
       "Now someone hums along.",
       "Ahora alguien tararea con ella."))
def radio_relogio(v):
    i = Img(22, 14)
    i.ret(0, 2, 21, 13, "m").ret(2, 4, 11, 9, "k")
    escreve(i, 3, 4, "5:00", "r" if v == 0 else "k", 3)
    for y in (4, 6, 8, 10):
        i.ret(13, y, 19, y, "k")
    if v == 1:
        i.linha(21, 12, 21, 13, "k").ret(16, 0, 21, 1, "k")
    return i


@obj("alojamento",
     V("Pente", "Comb", "Peine",
       "Penteia sozinho o cabelo de quem dorme.",
       "It combs the hair of whoever sleeps.",
       "Peina solo el pelo de quien duerme.",
       "Os fios presos nele são grisalhos.",
       "The hairs caught in it are gray.",
       "Los pelos enredados son canosos."),
     V("Pente Quebrado", "Broken Comb", "Peine Roto",
       "Faltam três dentes. Foram achados num travesseiro.",
       "Three teeth are missing. They turned up in a pillow.",
       "Faltan tres dientes. Aparecieron en una almohada.",
       "O travesseiro era seu.",
       "The pillow was yours.",
       "La almohada era tuya."))
def pente(v):
    i = Img(22, 12)
    i.ret(0, 0, 21, 3, "k")
    for x in range(0, 22, 2):
        if v == 1 and x in (8, 10, 12):
            continue
        i.ret(x, 4, x, 10 if x > 4 else 7, "k")
    if v == 0:
        i.linha(3, 5, 9, 9, "w").linha(12, 4, 18, 8, "w")
    else:
        i.ret(7, 5, 13, 6, "r")
    return i


@obj("alojamento",
     V("Sabonete", "Soap Bar", "Jabón",
       "Com o logo da Vellum em relevo. Nunca diminui.",
       "With the Vellum logo embossed. It never wears down.",
       "Con el logo de Vellum en relieve. Nunca se gasta.",
       "Deixa um cheiro de papel novo.",
       "It leaves a smell of new paper.",
       "Deja olor a papel nuevo."),
     V("Sabonete Usado", "Used Soap", "Jabón Usado",
       "Gasto até o osso. O logo ainda aparece.",
       "Worn to the bone. The logo still shows.",
       "Gastado hasta el hueso. El logo todavía se ve.",
       "Dentro, um clipe de papel.",
       "Inside, a paper clip.",
       "Dentro, un clip de papel."))
def sabonete(v):
    i = Img(22, 14)
    if v == 0:
        i.elipse(10.5, 7, 10, 6, "h").elipse(10.5, 7, 6, 3, "w").ret(8, 6, 13, 8, "h")
    else:
        i.elipse(10.5, 7, 6, 3.5, "h").ret(8, 6, 13, 7, "a")
    return i


@obj("alojamento",
     V("Toalha no Gancho", "Towel on Hook", "Toalla en el Gancho",
       "Molhada. Ninguém tomou banho.",
       "Wet. Nobody showered.",
       "Mojada. Nadie se duchó.",
       "Tem bordadas as iniciais de um ex-diretor.",
       "It has a former director's initials embroidered.",
       "Tiene bordadas las iniciales de un exdirector."),
     V("Toalha no Chão", "Towel on the Floor", "Toalla en el Suelo",
       "Caiu do gancho. O gancho caiu também.",
       "It fell off the hook. The hook fell too.",
       "Se cayó del gancho. El gancho también.",
       "A parede atrás estava úmida em forma de gente.",
       "The wall behind was damp in the shape of a person.",
       "La pared de atrás estaba húmeda con forma de persona."))
def toalha(v):
    if v == 0:
        i = Img(14, 22)
        i.ret(5, 0, 8, 2, "a").ret(1, 3, 12, 21, "s").ret(1, 17, 12, 18, "w").ret(1, 3, 12, 4, "k")
    else:
        i = Img(22, 12)
        i.poli([(0, 11), (3, 4), (8, 6), (13, 3), (19, 6), (21, 11)], "s").ret(2, 9, 19, 9, "w").ret(15, 0, 17, 2, "a")
    return i


@obj("alojamento",
     V("Abajur", "Bedside Lamp", "Velador",
       "Acende sozinho quando você tenta dormir.",
       "It turns on by itself when you try to sleep.",
       "Se prende solo cuando intentas dormir.",
       "A lâmpada é do mesmo lote das do 40º andar.",
       "The bulb is from the same batch as the 40th floor.",
       "La bombilla es del mismo lote que las del piso 40."),
     V("Abajur Torto", "Crooked Lamp", "Velador Torcido",
       "A cúpula aponta sempre para a porta.",
       "The shade always points at the door.",
       "La pantalla siempre apunta a la puerta.",
       "Ninguém entra. Mesmo assim, ilumina alguém.",
       "Nobody comes in. Still, it lights someone up.",
       "Nadie entra. Aun así, ilumina a alguien."))
def abajur(v):
    i = Img(18, 22)
    if v == 0:
        i.poli([(4, 0), (13, 0), (17, 9), (0, 9)], "y")
    else:
        i.poli([(2, 2), (11, 0), (17, 6), (3, 10)], "y")
    i.ret(8, 9, 9, 18, "m").ret(4, 19, 13, 21, "k")
    return i


@obj("alojamento",
     V("Carta Não Enviada", "Unsent Letter", "Carta sin Enviar",
       "\"Mãe, está tudo bem. Volto no Natal.\" Escrita em 1966.",
       "\"Mom, all is well. Home for Christmas.\" Written in 1966.",
       "\"Mamá, todo bien. Vuelvo en Navidad.\" Escrita en 1966.",
       "O selo é novo.",
       "The stamp is new.",
       "La estampilla es nueva."),
     V("Carta Rasgada", "Torn Letter", "Carta Rota",
       "Rasgada em oito pedaços e colada de novo.",
       "Torn into eight pieces and taped back together.",
       "Rota en ocho pedazos y pegada de nuevo.",
       "A fita adesiva é do seu andar.",
       "The tape is from your floor.",
       "La cinta es de tu piso."))
def carta(v):
    i = Img(18, 22)
    i.ret(0, 0, 17, 21, "w")
    for y in range(3, 20, 3):
        i.linha(2, y, 15, y, "b")
    i.ret(13, 1, 16, 4, "r")
    if v == 1:
        i.linha(0, 10, 17, 12, "a").linha(8, 0, 9, 21, "a")
    return i


@obj("alojamento",
     V("Ursinho de Pelúcia", "Teddy Bear", "Osito de Peluche",
       "Esquecido num beliche do -11. Ninguém aqui tem filhos.",
       "Left on a bunk on B11. Nobody here has children.",
       "Olvidado en una litera del -11. Nadie aquí tiene hijos.",
       "Tem um crachá de visitante preso na orelha.",
       "It has a visitor badge pinned to its ear.",
       "Tiene un gafete de visita en la oreja."),
     V("Ursinho Remendado", "Patched Teddy", "Osito Remendado",
       "Remendado com fio de grampeador.",
       "Patched with staples.",
       "Remendado con grapas.",
       "Um olho é botão. O outro pisca.",
       "One eye is a button. The other blinks.",
       "Un ojo es un botón. El otro parpadea."))
def ursinho(v):
    i = Img(20, 22)
    i.circ(4, 3, 2.5, "m").circ(15, 3, 2.5, "m").circ(9.5, 7, 5.5, "m").elipse(9.5, 16, 7, 5.5, "m")
    i.circ(9.5, 9, 2, "a").px(9, 9, "k").px(10, 9, "k").px(7, 6, "k").px(12, 6, "k")
    i.elipse(9.5, 16, 3.5, 3, "a")
    if v == 0:
        i.ret(13, 1, 16, 3, "w")
    else:
        i.linha(4, 12, 8, 19, "w").ret(12, 6, 12, 6, "r")
    return i


@obj("alojamento",
     V("Colchão Enrolado", "Rolled Mattress", "Colchón Enrollado",
       "Enrolado e amarrado, pronto para a próxima transferência.",
       "Rolled and tied, ready for the next transfer.",
       "Enrollado y atado, listo para el próximo traslado.",
       "Pesa como se tivesse algo dentro.",
       "It weighs as if something were inside.",
       "Pesa como si tuviera algo adentro."),
     V("Colchão Afundado", "Sunken Mattress", "Colchón Hundido",
       "Afundado no meio. A cama está vazia há anos.",
       "Sunken in the middle. The bed has been empty for years.",
       "Hundido en el medio. La cama está vacía hace años.",
       "O afundado muda de lado durante a noite.",
       "The dip changes sides during the night.",
       "El hundido cambia de lado durante la noche."))
def colchao(v):
    if v == 0:
        i = Img(18, 22)
        i.ret(2, 0, 15, 21, "w").ret(2, 0, 15, 0, "a")
        for y in range(2, 21, 3):
            i.ret(2, y, 15, y, "a")
        i.ret(0, 5, 17, 6, "m").ret(0, 15, 17, 16, "m")
    else:
        i = Img(22, 12)
        i.ret(0, 3, 21, 9, "w").poli([(6, 3), (15, 3), (12, 7), (9, 7)], ".").ret(0, 10, 21, 11, "m")
        i.linha(6, 3, 9, 7, "a").linha(15, 3, 12, 7, "a")
    return i


@obj("alojamento",
     V("Quadro de Escala", "Shift Board", "Tablero de Turnos",
       "Turnos de 24 horas. Ninguém tem folga até 2091.",
       "24-hour shifts. Nobody has a day off until 2091.",
       "Turnos de 24 horas. Nadie tiene franco hasta 2091.",
       "O seu nome está em todos os turnos.",
       "Your name is on every shift.",
       "Tu nombre está en todos los turnos."),
     V("Escala Apagada", "Erased Shift Board", "Turnos Borrados",
       "Apagaram tudo. Os nomes voltaram durante a noite.",
       "They erased it all. The names came back overnight.",
       "Lo borraron todo. Los nombres volvieron durante la noche.",
       "Escritos de baixo para cima.",
       "Written from the bottom up.",
       "Escritos de abajo hacia arriba."))
def escala(v):
    i = Img(22, 18)
    i.ret(0, 0, 21, 17, "m").ret(1, 1, 20, 16, "g")
    for y in range(3, 16, 3):
        i.ret(2, y, 20, y, "w" if v == 0 else "a")
        if v == 0:
            i.ret(3, y - 1, 7, y - 1, "w")
    if v == 1:
        i.ret(4, 5, 11, 9, "w")
    return i


@obj("alojamento",
     V("Cartão Postal", "Postcard", "Postal",
       "Uma praia. \"Saudades do sol.\" Sem remetente.",
       "A beach. \"Miss the sun.\" No sender.",
       "Una playa. \"Extraño el sol.\" Sin remitente.",
       "Carimbado no -12.",
       "Postmarked B12.",
       "Matasellado en el -12."),
     V("Postal Desbotado", "Faded Postcard", "Postal Desteñida",
       "O sol desbotou primeiro.",
       "The sun faded first.",
       "El sol se destiñó primero.",
       "Agora parece uma janela para o escuro.",
       "Now it looks like a window into the dark.",
       "Ahora parece una ventana a la oscuridad."))
def postal(v):
    i = Img(22, 16)
    i.ret(0, 0, 21, 15, "w").ret(1, 1, 20, 14, "s" if v == 0 else "k").ret(1, 10, 20, 14, "y" if v == 0 else "a")
    if v == 0:
        i.circ(15, 4, 2.5, "o")
    i.ret(2, 8, 20, 9, "b" if v == 0 else "k")
    return i
