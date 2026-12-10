"""Objetos comuns a todos os andares (copa, corredor, mesas) e da recepção."""
from registro import Img, V, obj, escreve


@obj("geral",
     V("Espada-de-São-Jorge", "Snake Plant", "Lengua de Suegra",
       "Ninguém lembra quem trouxe. Ela cresce virada para a sala da diretoria.",
       "Nobody remembers who brought it. It grows toward the boardroom.",
       "Nadie recuerda quién la trajo. Crece hacia la sala de dirección.",
       "Nunca foi regada. O vaso está sempre úmido.",
       "It has never been watered. The pot is always damp.",
       "Nunca la han regado. La maceta siempre está húmeda."),
     V("Planta Seca", "Dead Plant", "Planta Seca",
       "Secou na semana em que o setor foi reestruturado.",
       "It died the week the department was restructured.",
       "Se secó la semana en que reestructuraron el área.",
       "Jogaram fora três vezes. Ela sempre volta para a mesa.",
       "It was thrown out three times. It always comes back to the desk.",
       "La tiraron tres veces. Siempre vuelve al escritorio."))
def planta(v):
    i = Img(14, 20)
    folha = "g" if v == 0 else "m"
    if v == 0:
        i.poli([(3, 14), (5.5, 14), (3, 2)], folha).poli([(5.5, 14), (8.5, 14), (7, 0)], folha)
        i.poli([(8, 14), (11, 14), (11.5, 3)], folha).poli([(4.5, 14), (6.5, 14), (5, 5)], folha)
        for x, y in [(3, 6), (7, 3), (7, 8), (11, 7), (4, 11), (10, 11)]:
            i.px(x, y, "y")
    else:
        i.poli([(4, 14), (6, 14), (5, 7)], folha).poli([(7, 14), (9, 14), (8, 6)], folha)
        i.linha(5, 7, 2, 9, folha).linha(2, 9, 1, 12, folha).linha(8, 6, 11, 8, folha).linha(11, 8, 12, 11, folha)
        i.px(1, 13, folha).px(12, 12, folha)
    i.ret(2, 13, 11, 14, "m").poli([(3, 15), (11, 15), (10, 19), (4, 19)], "o")
    return i


@obj("geral",
     V("Post-it", "Sticky Note", "Pósit",
       "Colado no seu monitor. Diz só: \"ainda dá tempo\".",
       "Stuck to your monitor. It only says: \"there's still time\".",
       "Pegado en tu monitor. Solo dice: \"aún hay tiempo\".",
       "Diz \"me liga\" e um ramal que não existe.",
       "It says \"call me\" and an extension that doesn't exist.",
       "Dice \"llámame\" y una extensión que no existe."),
     V("Post-it Riscado", "Crossed-Out Note", "Pósit Tachado",
       "Alguém riscou o lembrete com tanta força que furou a mesa.",
       "Someone crossed it out so hard it pierced the desk.",
       "Alguien lo tachó con tanta fuerza que perforó el escritorio.",
       "Por baixo do X ainda dá para ler o seu nome.",
       "Under the X you can still read your name.",
       "Debajo de la X todavía se lee tu nombre."))
def post_it(v):
    i = Img(14, 14)
    papel = "y" if v == 0 else "h"
    i.ret(1, 1, 12, 12, papel).px(12, 12, ".").px(11, 12, "o" if v == 0 else "w").px(12, 11, "o" if v == 0 else "w")
    i.ret(5, 0, 8, 1, "s")
    if v == 0:
        i.ret(3, 4, 10, 4, "b").ret(3, 6, 9, 6, "b").ret(3, 8, 7, 8, "b")
    else:
        i.ret(3, 5, 9, 5, "b").ret(3, 7, 8, 7, "b")
        i.linha(2, 3, 10, 10, "r").linha(3, 3, 11, 10, "r").linha(10, 3, 2, 10, "r").linha(11, 3, 3, 10, "r")
    return i


@obj("geral",
     V("Impressora", "Printer", "Impresora",
       "Imprime uma página em branco toda vez que alguém é demitido.",
       "It prints a blank page every time someone is fired.",
       "Imprime una página en blanco cada vez que despiden a alguien.",
       "O contador de páginas anda para trás.",
       "The page counter runs backward.",
       "El contador de páginas va hacia atrás."),
     V("Papel Atolado", "Paper Jam", "Papel Atascado",
       "O papel atolado é sempre o mesmo memorando. Ninguém consegue tirar.",
       "The jammed sheet is always the same memo. Nobody can pull it out.",
       "La hoja atascada es siempre el mismo memorando. Nadie logra sacarla.",
       "A luz vermelha pisca no ritmo de um coração.",
       "The red light blinks to the rhythm of a heartbeat.",
       "La luz roja parpadea al ritmo de un corazón."))
def impressora(v):
    i = Img(18, 15)
    i.ret(5, 0, 12, 4, "w").ret(6, 1, 11, 1, "a").ret(6, 3, 10, 3, "a")
    i.ret(1, 4, 16, 11, "k").ret(2, 5, 15, 5, "a").ret(3, 9, 14, 9, "w")
    if v == 0:
        i.px(14, 7, "g").ret(4, 10, 13, 14, "w").ret(5, 11, 11, 11, "b").ret(5, 13, 9, 13, "b")
    else:
        i.px(14, 7, "r").px(13, 7, "r")
        for x, y in [(5, 10), (6, 11), (7, 10), (8, 12), (9, 11), (10, 13), (11, 12), (12, 14)]:
            i.ret(x, y, x + 1, y + 1, "w")
    i.ret(1, 12, 2, 12, "k").ret(15, 12, 16, 12, "k")
    return i


@obj("geral",
     V("Micro-ondas da Copa", "Breakroom Microwave", "Microondas de la Cocina",
       "Esquenta qualquer marmita em 7 segundos. Ninguém pergunta como.",
       "It heats any lunch in 7 seconds. Nobody asks how.",
       "Calienta cualquier táper en 7 segundos. Nadie pregunta cómo.",
       "A fila do micro-ondas tem um lugar reservado para quem já saiu da empresa.",
       "The microwave line keeps a spot for someone who left the company.",
       "La fila del microondas guarda un lugar para alguien que ya no trabaja aquí."),
     V("Micro-ondas Ligado", "Running Microwave", "Microondas Encendido",
       "Está ligado sem nada dentro há três dias.",
       "It has been running empty for three days.",
       "Lleva tres días encendido y vacío.",
       "O relógio do painel conta para trás até uma data em 2031.",
       "The panel clock counts down to a date in 2031.",
       "El reloj del panel cuenta hacia atrás hasta una fecha de 2031."))
def micro_ondas(v):
    i = Img(20, 13)
    i.ret(0, 0, 19, 11, "w").ret(2, 2, 12, 9, "k" if v == 0 else "y").ret(4, 8, 10, 8, "a")
    i.circ(7, 6, 1.6, "o" if v == 0 else "r")
    i.ret(14, 2, 17, 3, "g" if v == 0 else "r")
    for y in (5, 7, 9):
        i.px(14, y, "a").px(16, y, "a")
    i.ret(1, 12, 2, 12, "k").ret(17, 12, 18, 12, "k")
    return i


@obj("geral",
     V("Geladeira da Copa", "Breakroom Fridge", "Nevera de la Cocina",
       "Tem uma marmita com etiqueta de 1998. Ainda está quente.",
       "There's a lunchbox labeled 1998 inside. It's still warm.",
       "Hay un táper etiquetado en 1998. Todavía está caliente.",
       "Os ímãs mudam de lugar à noite e formam uma seta para baixo.",
       "The magnets move at night and form an arrow pointing down.",
       "Los imanes se mueven de noche y forman una flecha hacia abajo."),
     V("Geladeira Trancada", "Locked Fridge", "Nevera con Candado",
       "Trancaram a geladeira por dentro. Ninguém tem a chave.",
       "The fridge was locked from the inside. Nobody has the key.",
       "Cerraron la nevera por dentro. Nadie tiene la llave.",
       "Às vezes alguém bate na porta dela. De dentro.",
       "Sometimes someone knocks on its door. From the inside.",
       "A veces alguien golpea su puerta. Desde dentro."))
def geladeira(v):
    i = Img(12, 22)
    i.ret(1, 0, 10, 20, "w").ret(1, 7, 10, 7, "k").ret(8, 2, 8, 5, "k").ret(8, 9, 8, 14, "k")
    i.px(2, 21, "k").px(9, 21, "k")
    if v == 0:
        i.ret(3, 2, 4, 3, "r").ret(5, 4, 6, 5, "b").px(3, 5, "y").ret(3, 10, 5, 12, "y").ret(4, 15, 6, 16, "h")
    else:
        i.linha(1, 9, 10, 14, "k").linha(1, 14, 10, 9, "k").ret(4, 11, 7, 13, "y").px(5, 10, "y").px(6, 10, "y")
        i.px(5, 12, "k")
    return i


@obj("geral",
     V("Máquina de Lanches", "Vending Machine", "Máquina Expendedora",
       "Aceita moedas de um país que não existe mais.",
       "It takes coins from a country that no longer exists.",
       "Acepta monedas de un país que ya no existe.",
       "O botão C4 entrega sempre o mesmo pacote, vencido em 1987.",
       "Button C4 always drops the same bag, expired in 1987.",
       "El botón C4 siempre da la misma bolsa, vencida en 1987."),
     V("Lanche Preso", "Stuck Snack", "Snack Atascado",
       "O pacote está preso ali desde a última demissão em massa.",
       "That bag has been stuck there since the last mass layoff.",
       "Esa bolsa está atascada desde el último despido masivo.",
       "Quem tenta sacudir a máquina não volta do intervalo.",
       "Whoever shakes the machine doesn't come back from break.",
       "Quien sacude la máquina no vuelve del descanso."))
def vending(v):
    i = Img(15, 22)
    i.ret(0, 0, 14, 21, "r").ret(2, 2, 10, 15, "k")
    for y in (5, 9, 13):
        i.ret(2, y, 10, y, "w")
    cores = ["y", "o", "g", "b", "h", "s", "y", "o", "g"]
    for linha, y in enumerate((3, 7, 11)):
        for col, x in enumerate((3, 6, 9)):
            if v == 0 or (linha, col) in [(0, 0), (2, 2)]:
                i.ret(x, y, x + 1, y + 1, cores[linha * 3 + col])
    if v == 1:
        i.ret(6, 6, 7, 7, "o").px(5, 8, "o").px(8, 6, "w")
    i.ret(12, 4, 13, 8, "w").px(12, 6, "k").ret(2, 17, 10, 19, "k")
    return i


@obj("geral",
     V("Rosquinha da Reunião", "Meeting Donut", "Dona de la Reunión",
       "Sobrou uma da reunião das 9h. A reunião ainda não acabou.",
       "One left over from the 9 a.m. meeting. The meeting hasn't ended.",
       "Sobró una de la reunión de las 9. La reunión aún no termina.",
       "A caixa tinha doze. Todos contaram treze.",
       "The box held twelve. Everyone counted thirteen.",
       "La caja traía doce. Todos contaron trece."),
     V("Rosquinha Mordida", "Bitten Donut", "Dona Mordida",
       "A marca da mordida não bate com a arcada de ninguém do andar.",
       "The bite mark doesn't match anyone's teeth on this floor.",
       "La mordida no coincide con los dientes de nadie del piso.",
       "Foi deixada na sua cadeira, com um bilhete de agradecimento.",
       "It was left on your chair with a thank-you note.",
       "La dejaron en tu silla, con una nota de agradecimiento."))
def donut(v):
    i = Img(16, 16)
    i.circ(7.5, 7.5, 7.2, "m").circ(7.5, 7.2, 6, "h")
    for x, y in [(2, 9), (13, 9), (4, 12), (11, 12), (7, 13)]:
        i.px(x, y, "m")
    i.circ(7.5, 7.5, 2, ".")
    for x, y, c in [(4, 4, "y"), (10, 3, "w"), (12, 7, "s"), (3, 8, "w"), (6, 11, "y"), (11, 10, "g"), (7, 2, "s")]:
        i.px(x, y, c)
    if v == 1:
        i.circ(14.5, 2.5, 3.6, ".").circ(13, 1, 2.4, ".")
    return i


@obj("geral",
     V("Pizza da Sexta", "Friday Pizza", "Pizza del Viernes",
       "A pizza da sexta chega toda segunda. Ninguém pediu.",
       "The Friday pizza arrives every Monday. Nobody ordered it.",
       "La pizza del viernes llega cada lunes. Nadie la pidió.",
       "Recompensa pela meta batida. A meta era sobreviver ao trimestre.",
       "A reward for hitting the target. The target was surviving the quarter.",
       "Premio por cumplir la meta. La meta era sobrevivir al trimestre."),
     V("Pizza Esquecida", "Forgotten Pizza", "Pizza Olvidada",
       "Está na copa desde o último aniversário de empresa.",
       "It's been in the breakroom since the last company anniversary.",
       "Está en la cocina desde el último aniversario de la empresa.",
       "O mofo forma o logotipo antigo da empresa.",
       "The mold forms the company's old logo.",
       "El moho forma el logotipo antiguo de la empresa."))
def pizza(v):
    i = Img(16, 18)
    i.poli([(0, 0), (16, 0), (8, 18)], "y").ret(0, 0, 15, 2, "m")
    for cx, cy, r in [(5, 5.5, 1.5), (10.5, 6, 1.5), (7.5, 11, 1.2)]:
        i.circ(cx, cy, r, "r")
    if v == 1:
        for x, y in [(4, 8), (9, 9), (11, 4), (8, 14), (6, 4), (10, 7)]:
            i.px(x, y, "g")
        i.px(5, 9, "p").px(8, 3, "p").px(7, 13, "p")
    return i


@obj("geral",
     V("Maçã na Mesa", "Apple on the Desk", "Manzana en el Escritorio",
       "Uma maçã por dia. O plano de saúde exige.",
       "An apple a day. The health plan requires it.",
       "Una manzana al día. El seguro médico lo exige.",
       "Aparece todo dia na mesa do estagiário. Ele não come maçã.",
       "It shows up on the intern's desk every day. He doesn't eat apples.",
       "Aparece cada día en el escritorio del becario. Él no come manzanas."),
     V("Maçã com Bicho", "Wormy Apple", "Manzana con Gusano",
       "O bicho já estava ali quando a maçã foi entregue.",
       "The worm was already inside when the apple was delivered.",
       "El gusano ya estaba dentro cuando entregaron la manzana.",
       "O bicho usa crachá.",
       "The worm wears a badge.",
       "El gusano lleva credencial."))
def maca(v):
    i = Img(14, 15)
    i.circ(6.5, 8.5, 6, "r").px(6, 3, ".").px(7, 3, ".")
    i.linha(7, 0, 6, 3, "m").poli([(8, 1), (13, 0), (11, 3.5)], "g")
    i.px(3, 6, "w").px(3, 7, "w").px(4, 5, "w")
    if v == 1:
        i.circ(9, 9, 1.2, "k").px(10, 10, "h").px(11, 10, "h").px(12, 11, "h").px(12, 12, "h")
    return i


@obj("geral",
     V("Garrafa Térmica", "Thermos", "Termo",
       "O café dela nunca acaba. Também nunca foi reabastecida.",
       "Its coffee never runs out. Nobody has ever refilled it.",
       "Su café nunca se acaba. Nadie la ha rellenado jamás.",
       "Tem o nome de um gerente gravado no fundo. Ele sumiu em 2002.",
       "A manager's name is engraved on the bottom. He vanished in 2002.",
       "Tiene grabado el nombre de un gerente. Desapareció en 2002."),
     V("Garrafa do Plantão", "Night Shift Thermos", "Termo del Turno de Noche",
       "Do turno da noite. O turno da noite foi extinto há anos.",
       "From the night shift. The night shift was cut years ago.",
       "Del turno de noche. El turno de noche se eliminó hace años.",
       "Está sempre cheia às 6h da manhã.",
       "It's always full at 6 a.m.",
       "Siempre está llena a las 6 de la mañana."))
def garrafa_termica(v):
    i = Img(11, 20)
    corpo = "s" if v == 0 else "r"
    i.ret(2, 4, 7, 19, corpo).ret(3, 0, 6, 3, "k").ret(7, 1, 8, 2, "k")
    i.ret(8, 6, 9, 6, "k").ret(9, 6, 9, 14, "k").ret(8, 14, 9, 14, "k")
    i.ret(2, 10, 7, 11, "w").ret(3, 5, 3, 8, "w")
    return i


@obj("geral",
     V("Ventilador de Mesa", "Desk Fan", "Ventilador de Mesa",
       "Gira para o lado de quem está falando mal da diretoria.",
       "It turns toward whoever is badmouthing the board.",
       "Gira hacia quien habla mal de la dirección.",
       "Desligado da tomada. Ainda gira.",
       "Unplugged. Still spinning.",
       "Desenchufado. Sigue girando."),
     V("Ventilador Quebrado", "Broken Fan", "Ventilador Roto",
       "Falta uma pá. Ninguém achou a pá. Procuraram muito.",
       "One blade is missing. Nobody found it. They looked hard.",
       "Falta una aspa. Nadie la encontró. Buscaron mucho.",
       "Quebrou no dia em que a sala ficou sem janelas.",
       "It broke the day the room lost its windows.",
       "Se rompió el día que la sala se quedó sin ventanas."))
def ventilador(v):
    i = Img(16, 20)
    i.circ(7.5, 7, 6.8, "w", cheio=False)
    pas = [[(7.5, 7), (5, 1.5), (9, 1.5)], [(7.5, 7), (13.5, 9), (11, 12)], [(7.5, 7), (4, 12.5), (1.8, 9.5)]]
    for k, p in enumerate(pas):
        if v == 1 and k == 1:
            continue
        i.poli(p, "b")
    if v == 1:
        i.px(13, 4, ".").px(14, 5, ".").px(14, 6, ".")
    i.circ(7.5, 7, 1.3, "k").ret(7, 14, 8, 17, "k").ret(3, 18, 12, 19, "k").px(5, 18, "r")
    return i


@obj("geral",
     V("Ar-Condicionado", "Air Conditioner", "Aire Acondicionado",
       "Fica em 17 graus. O controle está trancado na diretoria.",
       "It's set to 17 degrees. The remote is locked in the boardroom.",
       "Está a 17 grados. El control está guardado en la dirección.",
       "Às vezes sopra um cheiro de perfume que ninguém usa.",
       "Sometimes it blows a perfume nobody wears.",
       "A veces sopla un perfume que nadie usa."),
     V("Ar-Condicionado Pingando", "Dripping Air Conditioner", "Aire Acondicionado Goteando",
       "Pinga desde a reforma. A reforma foi cancelada.",
       "It's been dripping since the renovation. The renovation was cancelled.",
       "Gotea desde la reforma. La reforma se canceló.",
       "As gotas caem sempre na mesma cadeira vazia.",
       "The drops always land on the same empty chair.",
       "Las gotas caen siempre en la misma silla vacía."))
def ar_condicionado(v):
    i = Img(22, 13)
    i.ret(0, 0, 21, 7, "w").ret(2, 5, 19, 6, "k").ret(2, 2, 8, 2, "a").px(18, 2, "g")
    if v == 0:
        for x in (4, 9, 14, 18):
            i.linha(x, 9, x - 1, 11, "s")
    else:
        for x, y in [(5, 8), (5, 10), (5, 12), (12, 8), (12, 9), (12, 11), (17, 8), (17, 12)]:
            i.px(x, y, "s")
        i.px(18, 2, "r")
    return i


@obj("geral",
     V("Quadro Branco", "Whiteboard", "Pizarra Blanca",
       "O gráfico sobe. Ninguém sabe o que ele mede.",
       "The chart goes up. Nobody knows what it measures.",
       "El gráfico sube. Nadie sabe qué mide.",
       "Escrito com marcador permanente. Já tentaram de tudo.",
       "Written in permanent marker. They've tried everything.",
       "Escrito con rotulador permanente. Ya lo intentaron todo."),
     V("Quadro Mal Apagado", "Half-Erased Whiteboard", "Pizarra Mal Borrada",
       "Apagaram a reunião inteira, menos o olho no canto.",
       "They erased the whole meeting except the eye in the corner.",
       "Borraron toda la reunión menos el ojo de la esquina.",
       "O olho reaparece toda manhã, um pouco mais aberto.",
       "The eye comes back every morning, a little wider.",
       "El ojo vuelve cada mañana, un poco más abierto."))
def quadro_branco(v):
    i = Img(22, 16)
    i.borda(0, 0, 21, 13, "k").ret(1, 1, 20, 12, "w").ret(2, 14, 19, 14, "k")
    i.ret(4, 13, 5, 13, "r").ret(7, 13, 8, 13, "b").ret(15, 13, 16, 13, "g")
    if v == 0:
        for k, x in enumerate((4, 7, 10, 13)):
            i.ret(x, 10 - k * 2, x + 1, 10, "b")
        i.linha(3, 8, 9, 5, "r").linha(9, 5, 12, 6, "r").linha(12, 6, 17, 2, "r").px(16, 2, "r").px(17, 3, "r")
    else:
        i.elipse(10.5, 6.5, 5, 3, "r").elipse(10.5, 6.5, 4, 2, "w").circ(10.5, 6.5, 1.5, "k")
        for x, y in [(3, 3), (4, 10), (17, 10), (18, 4)]:
            i.px(x, y, "a")
    return i


@obj("recepcao",
     V("Porta-Retrato", "Picture Frame", "Portarretratos",
       "Veio com a mesa. A foto de exemplo nunca foi trocada.",
       "It came with the desk. The sample photo was never replaced.",
       "Vino con el escritorio. Nadie cambió la foto de muestra.",
       "A pessoa da foto aparece em todas as festas da empresa.",
       "The person in the photo appears at every company party.",
       "La persona de la foto aparece en todas las fiestas de la empresa."),
     V("Retrato Riscado", "Scratched Photo", "Foto Rayada",
       "Alguém riscou o próprio rosto da foto antes de ir embora.",
       "Someone scratched their own face out before leaving.",
       "Alguien rayó su propia cara de la foto antes de irse.",
       "Do lado de trás está escrito: \"quem era?\"",
       "Written on the back: \"who was this?\"",
       "Detrás dice: \"¿quién era?\""))
def porta_retrato(v):
    i = Img(14, 17)
    i.ret(0, 0, 13, 16, "m").ret(2, 2, 11, 14, "s")
    i.circ(6.5, 6, 2.2, "a").poli([(3, 14), (4, 10), (9, 10), (10, 14)], "b")
    if v == 0:
        i.px(5, 6, "k").px(8, 6, "k")
    else:
        for x, y in [(4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (8, 4), (7, 5), (5, 7), (4, 8), (9, 5), (4, 6)]:
            i.px(x, y, "r")
    return i


@obj("recepcao",
     V("Sineta da Recepção", "Front Desk Bell", "Timbre de Recepción",
       "Toque para ser atendido. Ninguém atende desde 1996.",
       "Ring for service. No one has answered since 1996.",
       "Toque para ser atendido. Nadie atiende desde 1996.",
       "Toca sozinha quando alguém chega. Às vezes não chega ninguém.",
       "It rings itself when someone arrives. Sometimes no one arrives.",
       "Suena sola cuando alguien llega. A veces no llega nadie."),
     V("Sineta Tocando", "Ringing Bell", "Timbre Sonando",
       "Está tocando há onze minutos. A recepção está vazia.",
       "It has been ringing for eleven minutes. The front desk is empty.",
       "Lleva once minutos sonando. La recepción está vacía.",
       "O som chega ao 40º andar. Os elevadores não.",
       "The sound reaches the 40th floor. The elevators don't.",
       "El sonido llega al piso 40. Los ascensores no."))
def sino(v):
    i = Img(16, 12)
    i.elipse(7.5, 8, 5.5, 5, "y" if v == 0 else "w").ret(1, 9, 14, 11, "k" if v == 0 else "m")
    i.ret(7, 1, 8, 2, "k").px(5, 5, "w" if v == 0 else "a").px(5, 6, "w" if v == 0 else "a")
    if v == 1:
        for x, y in [(1, 3), (0, 5), (2, 1), (14, 3), (15, 5), (13, 1)]:
            i.px(x, y, "y")
    return i


@obj("recepcao",
     V("Aquário da Recepção", "Lobby Aquarium", "Acuario del Vestíbulo",
       "O peixe acompanha com os olhos quem entra no elevador.",
       "The fish follows everyone into the elevator with its eyes.",
       "El pez sigue con la mirada a quien entra al ascensor.",
       "Tinha cinco peixes. Agora tem um, bem maior.",
       "There were five fish. Now there's one, much bigger.",
       "Había cinco peces. Ahora hay uno, mucho más grande."),
     V("Aquário Turvo", "Murky Aquarium", "Acuario Turbio",
       "A água turvou no dia da auditoria.",
       "The water went cloudy on audit day.",
       "El agua se enturbió el día de la auditoría.",
       "O peixe boia de barriga para cima. Ainda respira.",
       "The fish floats belly up. It's still breathing.",
       "El pez flota panza arriba. Todavía respira."))
def aquario(v):
    i = Img(20, 15)
    agua = "s" if v == 0 else "g"
    i.borda(0, 1, 19, 14, "k").ret(1, 3, 18, 13, agua).ret(1, 12, 18, 13, "a")
    i.linha(4, 11, 3, 7, "g" if v == 0 else "m").linha(5, 11, 6, 8, "g" if v == 0 else "m").linha(15, 11, 16, 6, "g" if v == 0 else "m")
    if v == 0:
        i.ret(9, 7, 12, 8, "o").px(13, 6, "o").px(13, 9, "o").px(10, 7, "k")
        i.px(8, 5, "w").px(7, 3, "w")
    else:
        i.ret(8, 3, 11, 4, "o").px(7, 2, "o").px(7, 5, "o").px(10, 4, "w")
    return i


@obj("recepcao",
     V("Cabideiro", "Coat Rack", "Perchero",
       "O chapéu é do fundador. Ele morreu em 1971.",
       "The hat belongs to the founder. He died in 1971.",
       "El sombrero es del fundador. Murió en 1971.",
       "Quando venta, o casaco acena.",
       "When there's a draft, the coat waves.",
       "Cuando hay corriente, el abrigo saluda."),
     V("Casaco Esquecido", "Forgotten Coat", "Abrigo Olvidado",
       "No bolso, um crachá com a sua foto e o nome de outra pessoa.",
       "In the pocket, a badge with your photo and someone else's name.",
       "En el bolsillo, una credencial con tu foto y el nombre de otra persona.",
       "Ninguém veio buscar. Está quente por dentro.",
       "Nobody came to get it. It's warm inside.",
       "Nadie vino a buscarlo. Está tibio por dentro."))
def cabideiro(v):
    i = Img(14, 22)
    i.ret(6, 2, 7, 20, "m").ret(3, 20, 10, 21, "m").linha(5, 3, 3, 1, "m").linha(8, 3, 10, 1, "m")
    casaco = "b" if v == 0 else "r"
    i.poli([(1.5, 3), (6, 3), (6, 14), (0.5, 14)], casaco).ret(3, 4, 3, 13, "k")
    if v == 0:
        i.ret(9, 2, 12, 3, "k").ret(8, 4, 13, 4, "k")
    else:
        i.ret(8, 4, 9, 11, "y").px(9, 12, "y").px(8, 12, "y")
    return i


@obj("geral",
     V("Filtro de Linha", "Power Strip", "Regleta",
       "Todas as tomadas ocupadas. Ninguém sabe o que está ligado.",
       "Every outlet is taken. Nobody knows what's plugged in.",
       "Todos los enchufes ocupados. Nadie sabe qué está conectado.",
       "O botão vermelho desliga o andar inteiro. Não aperte.",
       "The red button shuts down the whole floor. Don't press it.",
       "El botón rojo apaga todo el piso. No lo pulses."),
     V("Filtro Sobrecarregado", "Overloaded Power Strip", "Regleta Sobrecargada",
       "Solta faíscas desde a fusão com a outra empresa.",
       "It has sparked ever since the merger.",
       "Echa chispas desde la fusión con la otra empresa.",
       "Já pegou fogo duas vezes. O incêndio apagou sozinho.",
       "It caught fire twice. The fire went out on its own.",
       "Se incendió dos veces. El fuego se apagó solo."))
def extensao(v):
    i = Img(20, 12)
    i.ret(0, 6, 19, 10, "w").ret(1, 7, 2, 8, "r")
    for x in (5, 9, 13, 17):
        i.ret(x - 1, 4, x + 1, 6, "k").linha(x, 4, x + (x % 3) - 1, 0, "k")
    i.ret(4, 9, 18, 9, "a")
    if v == 1:
        for x, y in [(3, 3), (7, 1), (11, 2), (15, 0), (19, 3), (8, 3), (16, 2)]:
            i.px(x, y, "y")
        i.ret(10, 10, 15, 11, "k")
    return i


@obj("geral",
     V("Interruptor", "Light Switch", "Interruptor",
       "Acende a luz de uma sala que não está na planta.",
       "It turns on the light in a room that isn't on the floor plan.",
       "Enciende la luz de una sala que no está en el plano.",
       "Está sempre morno ao toque.",
       "It's always warm to the touch.",
       "Siempre está tibio al tacto."),
     V("Interruptor Proibido", "Forbidden Switch", "Interruptor Prohibido",
       "Uma fita vermelha. Ninguém lembra por que não pode desligar.",
       "Red tape on it. Nobody remembers why it can't be turned off.",
       "Cinta roja. Nadie recuerda por qué no se puede apagar.",
       "A única vez que desligaram, o elevador parou entre andares.",
       "The one time it was switched off, the elevator stopped between floors.",
       "La única vez que lo apagaron, el ascensor se detuvo entre pisos."))
def interruptor(v):
    i = Img(11, 15)
    i.ret(0, 0, 10, 14, "w").px(5, 1, "a").px(5, 13, "a").ret(3, 4, 7, 10, "a")
    if v == 0:
        i.ret(4, 4, 6, 7, "k")
    else:
        i.ret(4, 7, 6, 10, "k").ret(1, 11, 9, 12, "r").ret(1, 2, 9, 3, "r")
    return i


@obj("geral",
     V("Encomenda", "Parcel", "Paquete",
       "Endereçada ao seu cargo, que ainda não existe.",
       "Addressed to your job title, which doesn't exist yet.",
       "Dirigida a tu puesto, que todavía no existe.",
       "Não tem remetente. Tem o carimbo do subsolo.",
       "No sender. It has the basement's stamp.",
       "No tiene remitente. Tiene el sello del sótano."),
     V("Encomenda Frágil", "Fragile Parcel", "Paquete Frágil",
       "Frágil. Este lado para cima. Não abrir depois das 18h.",
       "Fragile. This side up. Do not open after 6 p.m.",
       "Frágil. Este lado hacia arriba. No abrir después de las 18 h.",
       "Algo dentro se mexe quando ninguém está olhando.",
       "Something inside moves when nobody is looking.",
       "Algo dentro se mueve cuando nadie mira."))
def pacote(v):
    i = Img(18, 16)
    i.poli([(1, 5), (5, 1), (17, 1), (13, 5)], "a").ret(1, 5, 12, 15, "m").poli([(13, 5), (17, 1), (17, 11), (13, 15)], "o")
    i.ret(6, 5, 7, 15, "a").poli([(6, 5), (10, 1), (12, 1), (8, 5)], "m")
    i.ret(2, 10, 5, 13, "w").ret(3, 11, 4, 11, "k")
    if v == 1:
        i.ret(9, 8, 11, 12, "r").px(10, 13, "r").ret(9, 14, 11, 14, "r")
    return i


@obj("geral",
     V("Marca-Texto", "Highlighter", "Resaltador",
       "Marca sempre a mesma frase, em qualquer documento.",
       "It always highlights the same sentence, in any document.",
       "Siempre resalta la misma frase, en cualquier documento.",
       "Seca em todo papel, menos nos contratos.",
       "It dries out on every page except contracts.",
       "Se seca en todas las hojas menos en los contratos."),
     V("Marca-Texto Rosa", "Pink Highlighter", "Resaltador Rosa",
       "Só o RH usa o rosa. Ele marca nomes.",
       "Only HR uses the pink one. It marks names.",
       "Solo RR. HH. usa el rosa. Marca nombres.",
       "A tinta rosa não apaga nem com corretivo.",
       "The pink ink won't come off, not even with correction fluid.",
       "La tinta rosa no se borra ni con corrector."))
def marca_texto(v):
    i = Img(21, 11)
    c = "y" if v == 0 else "h"
    i.poli([(1, 4), (4, 2), (4, 7)], c).ret(4, 2, 14, 7, c).ret(14, 1, 20, 8, "k").ret(15, 2, 15, 7, c)
    i.ret(6, 3, 12, 3, "w").ret(0, 9, 12, 10, c).px(0, 4, "o" if v == 0 else "r").px(1, 4, "o" if v == 0 else "r")
    return i


@obj("geral",
     V("Chaleira da Copa", "Breakroom Kettle", "Hervidor de la Cocina",
       "Ferve sozinha às 15h em ponto. É o chá da diretoria.",
       "It boils itself at exactly 3 p.m. It's the board's tea time.",
       "Hierve sola a las 15 h en punto. Es el té de la dirección.",
       "O apito soa como alguém chamando o seu nome.",
       "The whistle sounds like someone calling your name.",
       "El silbido suena como alguien diciendo tu nombre."),
     V("Chaleira Vermelha", "Red Kettle", "Hervidor Rojo",
       "Presente de um cliente que nunca pagou.",
       "A gift from a client who never paid.",
       "Regalo de un cliente que nunca pagó.",
       "A água sai sempre com gosto de ferro.",
       "The water always tastes of iron.",
       "El agua siempre sabe a hierro."))
def chaleira(v):
    i = Img(17, 16)
    c = "w" if v == 0 else "r"
    i.elipse(7.5, 10.5, 6.5, 4.5, c).ret(2, 14, 13, 15, "k").ret(5, 5, 10, 6, "k").ret(7, 4, 8, 4, "k")
    i.poli([(13, 9), (16, 5), (16, 7), (13.5, 12)], c).linha(3, 7, 2, 4, "k").linha(2, 4, 4, 2, "k").linha(4, 2, 11, 2, "k").linha(11, 2, 12, 5, "k")
    i.px(4, 9, "a" if v == 0 else "h").px(4, 10, "a" if v == 0 else "h")
    if v == 0:
        i.px(15, 3, "w").px(16, 1, "w").px(14, 2, "w")
    return i


@obj("geral",
     V("Relógio Digital", "Digital Clock", "Reloj Digital",
       "Marca 07:59 desde a reforma. Ninguém se atrasa.",
       "It's shown 07:59 since the renovation. Nobody is ever late.",
       "Marca 07:59 desde la reforma. Nadie llega tarde.",
       "Adianta um minuto por dia para cada falta.",
       "It runs a minute fast for every absence.",
       "Se adelanta un minuto por cada falta."),
     V("Relógio das 3h33", "3:33 Clock", "Reloj de las 3:33",
       "Para às 03:33 toda madrugada, em todos os andares.",
       "It stops at 03:33 every night, on every floor.",
       "Se detiene a las 03:33 cada madrugada, en todos los pisos.",
       "A pilha foi tirada em 2015.",
       "The battery was removed in 2015.",
       "Le quitaron la pila en 2015."))
def despertador(v):
    i = Img(20, 11)
    i.ret(0, 0, 19, 9, "w").ret(1, 1, 18, 8, "k")
    escreve(i, 2, 2, "07:59" if v == 0 else "03:33", "r")
    i.ret(1, 10, 3, 10, "w").ret(16, 10, 18, 10, "w")
    return i


@obj("recepcao",
     V("Sofá da Recepção", "Lobby Sofa", "Sofá del Vestíbulo",
       "Para quem aguarda entrevista. Alguns ainda aguardam.",
       "For people waiting for interviews. Some are still waiting.",
       "Para quien espera una entrevista. Algunos siguen esperando.",
       "As almofadas guardam a forma de quem sentou por último.",
       "The cushions keep the shape of whoever sat last.",
       "Los cojines guardan la forma de quien se sentó al final."),
     V("Sofá Afundado", "Sunken Sofa", "Sofá Hundido",
       "Afundou no meio. Ninguém se senta ali.",
       "It sank in the middle. Nobody sits there.",
       "Se hundió en el medio. Nadie se sienta ahí.",
       "O afundado tem o tamanho exato de uma pessoa.",
       "The dent is exactly the size of a person.",
       "El hundimiento tiene el tamaño exacto de una persona."))
def sofa(v):
    i = Img(22, 13)
    c = "b" if v == 0 else "g"
    i.ret(2, 0, 19, 6, c).ret(0, 4, 3, 10, c).ret(18, 4, 21, 10, c).ret(3, 7, 18, 10, c)
    i.ret(10, 1, 11, 6, "k").ret(4, 7, 17, 7, "k").ret(10, 8, 11, 10, "k")
    i.px(1, 11, "m").px(1, 12, "m").px(20, 11, "m").px(20, 12, "m")
    if v == 1:
        i.elipse(10.5, 9, 4, 1.5, "k")
    return i


@obj("geral",
     V("Janela com Persiana", "Window Blinds", "Persiana",
       "A única janela do andar dá para outra janela igual.",
       "The floor's only window faces an identical window.",
       "La única ventana del piso da a otra ventana igual.",
       "A persiana fecha sozinha às 18h. Abrir é contra a política.",
       "The blinds close themselves at 6 p.m. Opening them is against policy.",
       "La persiana se cierra sola a las 18 h. Abrirla va contra la política."),
     V("Persiana Entreaberta", "Parted Blinds", "Persiana Entreabierta",
       "Alguém está olhando pela fresta. O andar fica a 90 metros de altura.",
       "Someone is peeking through the gap. This floor is 90 meters up.",
       "Alguien mira por la rendija. Este piso está a 90 metros de altura.",
       "A fresta abre um pouco mais a cada hora extra.",
       "The gap opens a little more with every hour of overtime.",
       "La rendija se abre un poco más con cada hora extra."))
def persiana(v):
    i = Img(18, 21)
    i.borda(0, 0, 17, 20, "k").ret(1, 1, 16, 19, "b")
    for y in range(1, 19, 2):
        i.ret(1, y, 16, y, "w")
    i.linha(14, 1, 14, 19, "a")
    if v == 1:
        i.ret(4, 9, 12, 12, "b").elipse(8, 10.5, 3, 1.2, "w").px(8, 10, "k").px(8, 11, "k").px(7, 10, "r")
    return i


@obj("geral",
     V("Sanduíche do Almoço", "Lunch Sandwich", "Sándwich del Almuerzo",
       "Almoço em 12 minutos. A política diz 11.",
       "Lunch in 12 minutes. Policy says 11.",
       "Almuerzo en 12 minutos. La política dice 11.",
       "Tem uma etiqueta com o seu nome. Você trouxe salada.",
       "It's labeled with your name. You brought salad.",
       "Tiene una etiqueta con tu nombre. Tú trajiste ensalada."),
     V("Sanduíche de Ninguém", "Nobody's Sandwich", "Sándwich de Nadie",
       "Sempre há um sanduíche mordido na geladeira. Nunca é de ninguém.",
       "There's always a bitten sandwich in the fridge. It's never anyone's.",
       "Siempre hay un sándwich mordido en la nevera. Nunca es de nadie.",
       "A mordida é recente. A pessoa, não.",
       "The bite is fresh. The person isn't.",
       "La mordida es reciente. La persona, no."))
def sanduiche(v):
    i = Img(19, 13)
    i.elipse(9, 3, 8.5, 3, "a").ret(0, 3, 18, 4, "a")
    for x in range(0, 19, 2):
        i.px(x, 5, "g").px(x + 1, 6, "g")
    i.ret(1, 5, 17, 5, "g").ret(1, 7, 17, 7, "r").ret(0, 8, 18, 8, "y").ret(1, 9, 17, 9, "h").ret(1, 10, 17, 12, "a")
    i.px(5, 1, "w").px(9, 1, "w").px(13, 1, "w")
    if v == 1:
        i.circ(18.5, 6, 3, ".").circ(17, 3.5, 1.7, ".")
    return i


@obj("geral",
     V("Rádio da Portaria", "Front Desk Radio", "Radio de Portería",
       "Só pega uma estação. Ela lê a lista de funcionários em voz baixa.",
       "It only gets one station. It reads the staff list in a whisper.",
       "Solo sintoniza una emisora. Lee la lista de empleados en voz baja.",
       "Toca o jingle da empresa de trás para frente às 3h.",
       "It plays the company jingle backward at 3 a.m.",
       "Pone el jingle de la empresa al revés a las 3 de la mañana."),
     V("Rádio Fora do Ar", "Dead Air Radio", "Radio Sin Señal",
       "Só chiado. No meio do chiado, alguém responde quando você fala.",
       "Only static. In the static, someone answers when you speak.",
       "Solo estática. En la estática, alguien contesta cuando hablas.",
       "Desligaram da tomada. O chiado continua.",
       "They unplugged it. The static goes on.",
       "Lo desenchufaron. La estática sigue."))
def radio(v):
    i = Img(20, 15)
    c = "m" if v == 0 else "r"
    i.linha(15, 0, 17, 4, "k").ret(0, 4, 19, 14, c).circ(5.5, 9.5, 3.6, "k")
    for x, y in [(4, 8), (6, 8), (5, 10), (4, 11), (6, 11), (7, 9), (3, 9)]:
        i.px(x, y, "a")
    i.ret(11, 6, 17, 8, "a").px(13 if v == 0 else 16, 6, "r").px(13 if v == 0 else 16, 7, "r").px(13 if v == 0 else 16, 8, "r")
    i.circ(12.5, 11.5, 1.3, "k").circ(16.5, 11.5, 1.3, "k")
    return i


@obj("recepcao",
     V("Livro de Visitas", "Visitor Log", "Libro de Visitas",
       "A última visita assinou com a data de amanhã.",
       "The last visitor signed with tomorrow's date.",
       "La última visita firmó con la fecha de mañana.",
       "Todas as assinaturas de 1987 têm a mesma letra.",
       "Every signature from 1987 is in the same handwriting.",
       "Todas las firmas de 1987 tienen la misma letra."),
     V("Assinatura Vermelha", "Red Signature", "Firma Roja",
       "Uma assinatura ocupa a página inteira. A caneta da recepção é azul.",
       "One signature fills the whole page. The front desk pen is blue.",
       "Una firma ocupa toda la página. El bolígrafo de recepción es azul.",
       "Entrada registrada. Saída, não.",
       "Entry logged. Exit, never.",
       "Entrada registrada. Salida, nunca."))
def livro_visitas(v):
    i = Img(21, 15)
    i.ret(0, 1, 20, 14, "r" if v == 0 else "k").ret(1, 2, 9, 13, "w").ret(11, 2, 19, 13, "w").ret(10, 2, 10, 13, "a")
    for y in (4, 6, 8, 10, 12):
        i.ret(2, y, 3 + (y * 3) % 6, y, "b")
    if v == 0:
        for y in (4, 6, 8):
            i.ret(12, y, 13 + (y * 5) % 6, y, "b")
        i.linha(14, 12, 20, 6, "k")
    else:
        i.linha(12, 10, 14, 4, "r").linha(14, 4, 15, 11, "r").linha(15, 11, 17, 5, "r").linha(17, 5, 18, 12, "r")
    return i
