"""Objetos da Limpeza, do Almoxarifado e da Segurança."""
from registro import Img, V, obj, escreve

# --------------------------------------------------------------- Limpeza


@obj("limpeza",
     V("Balde e Esfregão", "Mop and Bucket", "Cubo y Fregona",
       "Limpa o mesmo trecho do corredor todas as noites. A mancha volta.",
       "It cleans the same stretch of hallway every night. The stain comes back.",
       "Limpia el mismo tramo del pasillo cada noche. La mancha vuelve.",
       "A água do balde nunca fica suja.",
       "The bucket water never gets dirty.",
       "El agua del cubo nunca se ensucia."),
     V("Balde da Madrugada", "Midnight Bucket", "Cubo de la Madrugada",
       "Usado às 3h no 22º andar. A água ficou vermelha.",
       "Used at 3 a.m. on the 22nd floor. The water turned red.",
       "Usado a las 3 en el piso 22. El agua se volvió roja.",
       "O faxineiro da noite nunca bateu o ponto.",
       "The night cleaner never once clocked in.",
       "El limpiador de noche nunca fichó."))
def balde(v):
    i = Img(18, 22)
    i.ret(12, 0, 13, 14, "m").poli([(9, 13), (16, 13), (18, 21), (7, 21)], "w")
    i.poli([(1, 10), (11, 10), (10, 21), (2, 21)], "b").ret(1, 10, 11, 11, "s" if v == 0 else "r")
    i.ret(3, 13, 9, 13, "s").linha(1, 10, 6, 6, "k").linha(6, 6, 11, 10, "k")
    for x in (8, 10, 12, 14, 16):
        i.ret(x, 19, x, 21, "a")
    return i


@obj("limpeza",
     V("Vassoura", "Broom", "Escoba",
       "Varre sempre para o mesmo canto, perto do elevador.",
       "It always sweeps toward the same corner, near the elevator.",
       "Siempre barre hacia la misma esquina, cerca del ascensor.",
       "Encostada na parede, ela cai na direção de quem está mentindo.",
       "Leaned on the wall, it falls toward whoever is lying.",
       "Apoyada en la pared, cae hacia quien miente."),
     V("Vassoura Quebrada", "Broken Broom", "Escoba Rota",
       "Quebrou ao tentar varrer algo que estava debaixo do tapete.",
       "It broke trying to sweep out something under the rug.",
       "Se rompió al intentar barrer algo que estaba bajo la alfombra.",
       "O cabo foi achado dois andares abaixo.",
       "The handle was found two floors down.",
       "El palo apareció dos pisos más abajo."))
def vassoura(v):
    i = Img(14, 22)
    if v == 0:
        i.ret(6, 0, 7, 12, "m")
    else:
        i.ret(6, 4, 7, 12, "m").linha(5, 3, 6, 4, "m").linha(8, 3, 7, 4, "m").ret(0, 0, 1, 5, "m")
    i.ret(4, 12, 9, 13, "r").poli([(4, 14), (9, 14), (13, 21), (0, 21)], "y")
    for x in (2, 5, 8, 11):
        i.linha(x + 1 - (x > 6), 15, x, 21, "o")
    return i


@obj("limpeza",
     V("Borrifador", "Spray Bottle", "Pulverizador",
       "Tira qualquer mancha. Menos as do 22º andar.",
       "It removes any stain. Except the ones on the 22nd floor.",
       "Quita cualquier mancha. Menos las del piso 22.",
       "O rótulo diz \"multiuso\". O Jurídico quer saber quais usos.",
       "The label says \"multipurpose\". Legal wants to know which purposes.",
       "La etiqueta dice \"multiuso\". Jurídico quiere saber qué usos."),
     V("Borrifador Verde", "Green Spray Bottle", "Pulverizador Verde",
       "Produto sem rótulo. Derrete o carpete, não a sujeira.",
       "Unlabeled product. It melts the carpet, not the dirt.",
       "Producto sin etiqueta. Derrite la alfombra, no la suciedad.",
       "Deixa um cheiro de hospital que dura semanas.",
       "It leaves a hospital smell that lasts for weeks.",
       "Deja un olor a hospital que dura semanas."))
def borrifador(v):
    i = Img(14, 22)
    liq = "b" if v == 0 else "g"
    i.ret(2, 0, 9, 3, "w").ret(0, 1, 1, 2, "w").ret(6, 4, 7, 6, "w").poli([(9, 3), (11, 3), (10, 8)], "w")
    i.ret(3, 7, 10, 21, liq).ret(4, 7, 9, 9, "w").ret(4, 12, 9, 17, "w" if v == 0 else "g")
    if v == 0:
        i.ret(5, 14, 8, 14, "r")
    for x, y in [(0, 5), (1, 7), (0, 9)]:
        i.px(x, y, "s")
    return i


@obj("limpeza",
     V("Placa de Piso Molhado", "Wet Floor Sign", "Cartel de Suelo Mojado",
       "Está no corredor há quatro anos. O piso continua molhado.",
       "It's been in the hallway for four years. The floor is still wet.",
       "Lleva cuatro años en el pasillo. El suelo sigue mojado.",
       "Quem escorrega ali nunca chega ao fim do corredor.",
       "Whoever slips there never reaches the end of the hallway.",
       "Quien resbala ahí nunca llega al final del pasillo."),
     V("Placa Caída", "Fallen Sign", "Cartel Caído",
       "Caiu sozinha. A poça ao lado tem a forma de uma pessoa.",
       "It fell over by itself. The puddle beside it is shaped like a person.",
       "Se cayó sola. El charco de al lado tiene forma de persona.",
       "Levantaram a placa. De manhã, caída de novo.",
       "They set it back up. By morning, down again.",
       "Volvieron a levantarlo. Por la mañana, caído otra vez."))
def placa_molhado(v):
    if v == 0:
        i = Img(15, 22)
        i.poli([(5, 0), (10, 0), (14, 21), (12, 21), (7.5, 3), (3, 21), (1, 21)], "y")
        i.poli([(4, 4), (11, 4), (13, 19), (2, 19)], "y").circ(7, 8, 1.2, "k").linha(7, 10, 6, 14, "k").linha(6, 14, 8, 17, "k")
        i.linha(6, 14, 4, 17, "k").linha(7, 11, 9, 12, "k").linha(6, 11, 4, 10, "k").ret(4, 18, 11, 18, "s")
        return i
    i = Img(23, 14)
    i.poli([(0, 6), (20, 2), (21, 7), (1, 11)], "y").circ(8, 6, 1.1, "k").linha(9, 7, 13, 6, "k").linha(13, 6, 16, 8, "k")
    i.elipse(14, 12, 8, 1.6, "s").elipse(11, 12.5, 2, 1, "b")
    return i


@obj("limpeza",
     V("Luvas de Borracha", "Rubber Gloves", "Guantes de Goma",
       "Do turno da limpeza. Estão quentes, como se alguém tivesse tirado agora.",
       "From the cleaning shift. Warm, as if someone just took them off.",
       "Del turno de limpieza. Tibios, como si alguien acabara de quitárselos.",
       "Os dedos ficam sempre apontando para o elevador.",
       "The fingers always end up pointing at the elevator.",
       "Los dedos siempre terminan apuntando al ascensor."),
     V("Luva Acenando", "Waving Glove", "Guante que Saluda",
       "Pendurada na pia, ela acena quando a porta abre.",
       "Hung on the sink, it waves when the door opens.",
       "Colgado en el fregadero, saluda cuando se abre la puerta.",
       "Uma luva só. A outra nunca foi encontrada.",
       "Just one glove. The other was never found.",
       "Un solo guante. El otro nunca apareció."))
def luvas(v):
    i = Img(17, 21)
    c = "y" if v == 0 else "h"
    i.ret(3, 8, 12, 15, c).ret(4, 16, 11, 20, c).ret(4, 19, 11, 19, "w" if v == 0 else "r")
    for k, x in enumerate((3, 6, 9)):
        i.ret(x, 2 + (k == 1) * -1 + 1, x + 1, 8, c)
    i.ret(12, 4, 13, 8, c).poli([(12, 11), (16, 7), (16, 9), (13, 13)], c)
    if v == 1:
        i.ret(3, 0, 4, 1, c)
    return i


@obj("limpeza",
     V("Carrinho de Limpeza", "Cleaning Cart", "Carrito de Limpieza",
       "Passa pelo corredor às 2h. Ninguém empurra.",
       "It rolls down the hallway at 2 a.m. Nobody pushes it.",
       "Pasa por el pasillo a las 2. Nadie lo empuja.",
       "O saco de lixo dele nunca enche.",
       "Its trash bag never fills up.",
       "Su bolsa de basura nunca se llena."),
     V("Carrinho Abandonado", "Abandoned Cart", "Carrito Abandonado",
       "Parado em frente à sala da diretoria desde a última sexta.",
       "Parked outside the boardroom since last Friday.",
       "Parado frente a la sala de dirección desde el viernes pasado.",
       "No saco de lixo, algo se mexe.",
       "Something moves in the trash bag.",
       "Algo se mueve en la bolsa de basura."))
def carrinho_limpeza(v):
    i = Img(22, 20)
    i.ret(0, 4, 13, 5, "k").ret(0, 14, 13, 15, "k").ret(0, 4, 1, 17, "k").ret(12, 4, 13, 17, "k")
    i.ret(3, 0, 5, 3, "b").ret(7, 1, 9, 3, "g").ret(3, 7, 10, 13, "y").ret(5, 9, 8, 9, "w")
    i.elipse(17.5, 10, 4, 6.5, "k" if v == 0 else "s").ret(15, 3, 20, 4, "w")
    if v == 1:
        i.px(16, 8, "w").px(18, 12, "w").px(17, 7, "k")
    i.circ(2, 18, 1.4, "k").circ(11, 18, 1.4, "k").circ(18, 18, 1.4, "k")
    return i


@obj("limpeza",
     V("Papel Higiênico", "Toilet Paper", "Papel Higiénico",
       "Racionado pelo Financeiro: duas folhas por pessoa por dia.",
       "Rationed by Finance: two sheets per person per day.",
       "Racionado por Finanzas: dos hojas por persona al día.",
       "Cada rolo tem uma folha escrita à mão. Sempre a mesma frase.",
       "Every roll has one handwritten sheet. Always the same sentence.",
       "Cada rollo tiene una hoja escrita a mano. Siempre la misma frase."),
     V("Rolo Desenrolado", "Unrolled Roll", "Rollo Desenrollado",
       "Desenrolado até a porta do banheiro. E além.",
       "Unrolled to the bathroom door. And beyond.",
       "Desenrollado hasta la puerta del baño. Y más allá.",
       "Segue o papel e ele leva até a escada de incêndio.",
       "Follow the paper and it leads to the fire stairs.",
       "Sigue el papel y te lleva a la escalera de incendios."))
def papel_higienico(v):
    i = Img(21, 17)
    i.elipse(5.5, 7.5, 5, 7, "w").ret(5, 1, 14, 14, "w").elipse(14, 7.5, 4.5, 6.6, "a").elipse(14, 7.5, 1.8, 2.6, "m")
    if v == 0:
        i.ret(5, 14, 8, 16, "w").px(6, 15, "a")
    else:
        i.ret(5, 14, 20, 16, "w").ret(9, 15, 9, 15, "a").ret(14, 15, 14, 15, "a").ret(19, 15, 19, 15, "a")
    i.linha(3, 3, 3, 12, "a")
    return i


@obj("limpeza",
     V("Esponja", "Sponge", "Esponja",
       "Esponja da copa. Ninguém lava. Ela está sempre limpa.",
       "The breakroom sponge. Nobody washes it. It's always clean.",
       "La esponja de la cocina. Nadie la lava. Siempre está limpia.",
       "Absorve tudo. Inclusive a conversa.",
       "It soaks up everything. Conversations included.",
       "Lo absorbe todo. Incluso las conversaciones."),
     V("Esponja com Espuma", "Soapy Sponge", "Esponja con Espuma",
       "Faz espuma sem sabão.",
       "It foams without soap.",
       "Hace espuma sin jabón.",
       "As bolhas sobem e estouram no teto, em silêncio.",
       "The bubbles rise and burst against the ceiling, silently.",
       "Las burbujas suben y revientan en el techo, en silencio."))
def esponja(v):
    i = Img(18, 15)
    i.ret(1, 6, 16, 11, "y").ret(1, 12, 16, 14, "g")
    for x, y in [(3, 7), (7, 9), (11, 7), (14, 10), (5, 10)]:
        i.px(x, y, "o")
    if v == 1:
        for x, y, r in [(4, 3, 1.6), (9, 2, 2), (13, 3.5, 1.4), (15, 0.8, 0.8), (7, 5, 1)]:
            i.circ(x, y, r, "w")
        i.px(9, 1, "s").px(4, 2, "s")
    return i


@obj("limpeza",
     V("Aspirador", "Vacuum Cleaner", "Aspiradora",
       "Liga sozinho e aspira o mesmo quadrado do carpete.",
       "It turns itself on and vacuums the same patch of carpet.",
       "Se enciende sola y aspira el mismo trozo de alfombra.",
       "O saco nunca foi trocado. Pesa como uma pessoa.",
       "The bag was never changed. It weighs as much as a person.",
       "La bolsa nunca se cambió. Pesa como una persona."),
     V("Aspirador Engasgado", "Choked Vacuum", "Aspiradora Atascada",
       "Engasgou com um crachá. O crachá continua lá dentro.",
       "It choked on a badge. The badge is still inside.",
       "Se atragantó con una credencial. Sigue dentro.",
       "Faz um barulho de tosse quando o desligam.",
       "It makes a coughing sound when switched off.",
       "Hace un ruido de tos cuando la apagan."))
def aspirador(v):
    i = Img(22, 17)
    i.elipse(16, 10, 5, 4.5, "r").ret(13, 14, 19, 15, "k").circ(13, 15, 1.4, "k").circ(19, 15, 1.4, "k").ret(14, 6, 18, 7, "k")
    i.linha(12, 9, 6, 5, "k").linha(6, 5, 4, 8, "k").linha(4, 8, 2, 14, "k").ret(0, 14, 5, 15, "k").px(17, 9, "w")
    if v == 1:
        i.ret(8, 4, 10, 7, "w").ret(9, 5, 9, 5, "b").px(7, 3, "a").px(11, 3, "a")
    return i


@obj("limpeza",
     V("Lixeira do Corredor", "Hallway Bin", "Papelera del Pasillo",
       "Toda manhã há um rascunho de carta de demissão aqui.",
       "Every morning there's a draft resignation letter in here.",
       "Cada mañana hay aquí un borrador de carta de renuncia.",
       "Nunca transborda, por mais papel que jogue.",
       "It never overflows, however much paper goes in.",
       "Nunca rebosa, por más papel que tires."),
     V("Lixeira Transbordando", "Overflowing Bin", "Papelera Desbordada",
       "Transbordou na semana do fechamento. O lixo é todo de memorandos.",
       "It overflowed during closing week. It's all memos.",
       "Rebosó en la semana de cierre. Toda la basura son memorandos.",
       "Um dos papéis amassados ainda tem tinta fresca.",
       "One of the crumpled sheets still has wet ink.",
       "Uno de los papeles arrugados aún tiene la tinta fresca."))
def lixeira(v):
    i = Img(16, 19)
    i.poli([(1, 5), (14, 5), (13, 18), (2, 18)], "k")
    for y in range(7, 18, 2):
        for x in range(3 + (y % 4 == 1), 13, 2):
            i.px(x, y, "a")
    i.ret(0, 4, 15, 5, "k")
    bolas = [(5, 3, 1.8), (10, 3.2, 1.6)] if v == 0 else [(4, 3, 2), (9, 2, 2.2), (13, 3, 1.6), (6, 0.5, 1.2), (11, -0.5, 1.4)]
    for x, y, r in bolas:
        i.circ(x, y, r, "w")
    if v == 1:
        i.px(9, 2, "r").px(10, 1, "r").circ(15, 17, 1.3, "w")
    return i


@obj("limpeza",
     V("Desentupidor", "Plunger", "Desatascador",
       "Do banheiro do 9º andar. Ninguém sabe o que entupiu.",
       "From the 9th-floor restroom. Nobody knows what clogged it.",
       "Del baño del piso 9. Nadie sabe qué se atascó.",
       "A ventosa grudou no chão e não sai mais.",
       "The suction cup stuck to the floor and won't come off.",
       "La ventosa se pegó al suelo y no sale."),
     V("Desentupidor Molhado", "Wet Plunger", "Desatascador Mojado",
       "Pinga água de um cano que foi desligado em 1990.",
       "It drips water from a pipe shut off in 1990.",
       "Gotea agua de una tubería cortada en 1990.",
       "Sempre que é usado, o andar de baixo ouve.",
       "Whenever it's used, the floor below hears it.",
       "Cada vez que se usa, el piso de abajo lo oye."))
def desentupidor(v):
    i = Img(13, 22)
    i.ret(5, 0, 7, 13, "m").ret(5, 0, 7, 0, "k")
    i.elipse(6, 17, 6, 4.5, "r").apaga(0, 18, 12, 21).ret(0, 18, 12, 19, "r").ret(1, 20, 11, 20, "k")
    if v == 1:
        for x, y in [(0, 21), (12, 21), (3, 21), (10, 14)]:
            i.px(x, y, "s")
    return i


# ----------------------------------------------------------- Almoxarifado


@obj("almoxarifado",
     V("Resmas de Papel", "Paper Reams", "Resmas de Papel",
       "Pedido: 1 resma. Entregue: 40. Assinado: ninguém.",
       "Ordered: 1 ream. Delivered: 40. Signed by: no one.",
       "Pedido: 1 resma. Entregado: 40. Firmado: nadie.",
       "Cada folha tem um número de série. Algumas faltam.",
       "Every sheet has a serial number. Some are missing.",
       "Cada hoja tiene número de serie. Faltan algunas."),
     V("Resma Rasgada", "Torn Ream", "Resma Rota",
       "Aberta à força. As folhas de dentro já vieram escritas.",
       "Torn open. The sheets inside came already written on.",
       "Abierta a la fuerza. Las hojas de dentro ya venían escritas.",
       "O almoxarife jura que lacrou de novo.",
       "The storekeeper swears he resealed it.",
       "El encargado jura que la volvió a sellar."))
def resmas(v):
    i = Img(21, 18)
    for k, (dx, y) in enumerate([(1, 12), (0, 6), (2, 0)]):
        i.ret(dx, y, dx + 17, y + 5, "w").ret(dx, y + 2, dx + 17, y + 3, "b" if k != 1 else "r")
        i.ret(dx + 18, y + 1, dx + 18, y + 5, "a")
    if v == 1:
        i.ret(4, 0, 12, 3, "w").linha(4, 0, 7, 3, "a").linha(7, 3, 10, 0, "a")
        for x in (8, 9, 11):
            i.px(x, 1, "k")
    return i


@obj("almoxarifado",
     V("Fita Adesiva", "Tape Dispenser", "Cinta Adhesiva",
       "Cola tudo, menos o que a diretoria quer colado.",
       "It sticks everything except what the board wants stuck.",
       "Pega todo menos lo que la dirección quiere pegar.",
       "O rolo nunca acaba. Tem 60 anos.",
       "The roll never runs out. It's 60 years old.",
       "El rollo nunca se acaba. Tiene 60 años."),
     V("Fita Marrom", "Packing Tape", "Cinta de Embalar",
       "Fita de lacrar caixas de demitidos.",
       "Tape for sealing laid-off staff's boxes.",
       "Cinta para cerrar las cajas de los despedidos.",
       "Arranca a tinta de qualquer etiqueta onde encosta.",
       "It strips the ink off any label it touches.",
       "Le arranca la tinta a cualquier etiqueta que toca."))
def fita_adesiva(v):
    i = Img(21, 15)
    i.poli([(0, 14), (2, 6), (14, 6), (20, 10), (20, 14)], "k").circ(8, 6, 5, "a" if v == 0 else "m").circ(8, 6, 2.4, "w")
    i.ret(16, 8, 20, 9, "a" if v == 0 else "m").ret(19, 7, 20, 7, "w")
    i.circ(8, 6, 1, "k")
    return i


@obj("almoxarifado",
     V("Lápis Número 2", "No. 2 Pencil", "Lápiz Número 2",
       "Para preencher formulários. A borracha apaga o funcionário inteiro.",
       "For filling in forms. The eraser erases the whole employee.",
       "Para llenar formularios. La goma borra al empleado entero.",
       "Sempre apontado. Ninguém aponta.",
       "Always sharp. Nobody sharpens it.",
       "Siempre con punta. Nadie le saca punta."),
     V("Lápis Mordido", "Chewed Pencil", "Lápiz Mordido",
       "Mordido até o grafite. Na reunião de metas.",
       "Chewed down to the lead. During the targets meeting.",
       "Mordido hasta la mina. En la reunión de metas.",
       "As marcas de dente são de alguém que não trabalha aqui.",
       "The tooth marks belong to someone who doesn't work here.",
       "Las marcas de dientes son de alguien que no trabaja aquí."))
def lapis(v):
    i = Img(23, 9)
    i.ret(5, 1, 18, 7, "y").ret(5, 3, 18, 3, "o").ret(5, 5, 18, 5, "o")
    i.poli([(0, 4), (5, 1), (5, 7)], "a").ret(0, 3, 1, 5, "k")
    i.ret(18, 1, 19, 7, "w").ret(20, 1, 22, 7, "h")
    if v == 1:
        for x in (8, 10, 13):
            i.px(x, 1, ".").px(x + 1, 7, ".")
        i.ret(20, 1, 22, 2, ".").px(22, 3, ".")
    return i


@obj("almoxarifado",
     V("Régua", "Ruler", "Regla",
       "Tem 31 centímetros. Ninguém nota o último.",
       "It's 31 centimeters long. Nobody notices the last one.",
       "Mide 31 centímetros. Nadie nota el último.",
       "Usada para medir o tamanho das mesas. Elas diminuem.",
       "Used to measure the desks. They're getting smaller.",
       "Se usa para medir los escritorios. Se están achicando."),
     V("Régua Quebrada", "Broken Ruler", "Regla Rota",
       "Quebrou no exato centímetro do seu nome na lista.",
       "It broke at the exact centimeter of your name on the list.",
       "Se rompió en el centímetro exacto de tu nombre en la lista.",
       "As duas metades medem o mesmo.",
       "Both halves measure the same.",
       "Las dos mitades miden lo mismo."))
def regua(v):
    i = Img(24, 8)
    i.ret(0, 1, 23, 6, "y")
    for x in range(1, 23):
        alt = 3 if x % 5 == 0 else 1
        i.ret(x, 1, x, alt, "k")
    i.circ(21, 4.5, 0.8, "k")
    if v == 1:
        i.apaga(11, 0, 12, 7).px(11, 3, "y").px(12, 5, "y").ret(13, 1, 23, 6, "y")
        for x in range(13, 23):
            i.ret(x, 1, x, 3 if x % 5 == 0 else 1, "k")
        i.apaga(11, 0, 11, 7)
    return i


@obj("almoxarifado",
     V("Caixa de Grampos", "Box of Staples", "Caja de Grapas",
       "5.000 grampos. Sempre faltam alguns.",
       "5,000 staples. There are always some missing.",
       "5.000 grapas. Siempre faltan algunas.",
       "Os grampos chegam tortos, como se alguém tivesse usado.",
       "The staples arrive bent, as if someone had used them.",
       "Las grapas llegan torcidas, como si alguien las hubiera usado."),
     V("Caixa Derramada", "Spilled Staples", "Grapas Derramadas",
       "Caíram no chão em forma de seta.",
       "They spilled on the floor in the shape of an arrow.",
       "Cayeron al suelo en forma de flecha.",
       "Ninguém consegue juntar o último grampo.",
       "Nobody can pick up the last staple.",
       "Nadie consigue recoger la última grapa."))
def grampos(v):
    i = Img(21, 16)
    i.ret(1, 4, 15, 13, "b").ret(1, 4, 15, 5, "s").ret(4, 7, 12, 10, "w").ret(5, 8, 11, 8, "k").ret(5, 9, 11, 9, "k")
    i.poli([(15, 4), (19, 1), (19, 10), (15, 13)], "b").poli([(1, 4), (5, 1), (19, 1), (15, 4)], "s")
    if v == 1:
        i.apaga(16, 0, 20, 15)
        for x, y in [(16, 13), (18, 11), (20, 9), (17, 15), (19, 14)]:
            i.ret(x - 1, y, x, y, "w")
    return i


@obj("almoxarifado",
     V("Escada do Almoxarifado", "Stockroom Stepladder", "Escalera del Almacén",
       "Tem um degrau a mais quando você desce.",
       "It has one more step on the way down.",
       "Tiene un peldaño más cuando bajas.",
       "Alcança a prateleira de cima, onde ninguém deveria mexer.",
       "It reaches the top shelf, where nobody should look.",
       "Llega a la estantería de arriba, donde nadie debería tocar."),
     V("Degrau Faltando", "Missing Step", "Peldaño Faltante",
       "Falta o degrau do meio. O almoxarife sobe mesmo assim.",
       "The middle step is gone. The storekeeper climbs anyway.",
       "Falta el peldaño del medio. El encargado sube igual.",
       "O degrau sumido foi visto numa sala sem porta.",
       "The missing step was seen in a room with no door.",
       "El peldaño perdido se vio en una sala sin puerta."))
def escada(v):
    i = Img(17, 22)
    i.linha(4, 0, 0, 21, "a").linha(5, 0, 1, 21, "a").linha(8, 0, 12, 21, "w").linha(9, 0, 13, 21, "w")
    i.ret(3, 0, 9, 1, "r")
    for k, y in enumerate((5, 10, 15)):
        if v == 1 and k == 1:
            continue
        x0 = int(4 - y * 4 / 21) + 1
        i.ret(x0, y, x0 + 4, y + 1, "a")
    i.linha(5, 12, 10, 12, "k")
    i.ret(0, 21, 2, 21, "k").ret(12, 21, 14, 21, "k")
    return i


@obj("almoxarifado",
     V("Carrinho de Carga", "Hand Truck", "Carretilla",
       "Leva caixas para o subsolo. Volta vazio, sempre.",
       "It takes boxes to the basement. It always comes back empty.",
       "Lleva cajas al sótano. Siempre vuelve vacía.",
       "As rodas deixam marca no carpete até a porta do elevador.",
       "The wheels leave tracks on the carpet up to the elevator door.",
       "Las ruedas dejan huella en la alfombra hasta el ascensor."),
     V("Carga Amarrada", "Strapped Load", "Carga Amarrada",
       "A caixa está amarrada com força demais para conter papel.",
       "The box is strapped too tightly to hold just paper.",
       "La caja está amarrada demasiado fuerte para llevar papel.",
       "Ninguém assinou a saída dessa caixa.",
       "Nobody signed this box out.",
       "Nadie firmó la salida de esta caja."))
def carrinho_carga(v):
    i = Img(16, 22)
    i.ret(12, 0, 13, 19, "r").ret(10, 0, 15, 1, "k").ret(4, 19, 13, 20, "r")
    i.circ(11.5, 19.5, 2.2, "k").circ(11.5, 19.5, 0.8, "a")
    i.ret(2, 6, 11, 18, "m").ret(2, 11, 11, 11, "o").ret(5, 8, 8, 9, "w")
    if v == 1:
        i.ret(2, 9, 12, 9, "y").ret(2, 15, 12, 15, "y").px(0, 12, "y").px(1, 13, "y")
    return i


@obj("almoxarifado",
     V("Etiquetadora", "Label Maker", "Etiquetadora",
       "Imprime o nome do dono antes de alguém digitar.",
       "It prints the owner's name before anyone types it.",
       "Imprime el nombre del dueño antes de que alguien lo escriba.",
       "Tudo no almoxarifado tem etiqueta. Inclusive o almoxarife.",
       "Everything in the stockroom has a label. Including the storekeeper.",
       "Todo en el almacén tiene etiqueta. Incluso el encargado."),
     V("Etiqueta Sem Fim", "Endless Label", "Etiqueta Sin Fin",
       "A etiqueta não para de sair. Já tem três metros.",
       "The label won't stop coming out. It's three meters long.",
       "La etiqueta no para de salir. Ya mide tres metros.",
       "Repete o mesmo número de matrícula.",
       "It repeats the same employee number.",
       "Repite el mismo número de legajo."))
def etiquetadora(v):
    i = Img(22, 18)
    i.ret(0, 2, 11, 17, "y").ret(2, 4, 9, 7, "k").ret(3, 5, 7, 6, "g")
    for y in (10, 12, 14):
        for x in (2, 5, 8):
            i.ret(x, y, x + 1, y, "k")
    if v == 0:
        i.ret(12, 3, 17, 5, "w").ret(13, 4, 16, 4, "k")
    else:
        i.ret(12, 3, 21, 5, "w").ret(19, 6, 21, 12, "w").ret(14, 13, 21, 15, "w")
        for x in (13, 15, 17, 19):
            i.px(x, 4, "k")
        i.px(20, 8, "k").px(20, 10, "k").px(17, 14, "k").px(15, 14, "k")
    return i


@obj("almoxarifado",
     V("Plástico-Bolha", "Bubble Wrap", "Plástico de Burbujas",
       "Embala as coisas frágeis. O almoxarifado conta os estouros.",
       "It wraps fragile things. The stockroom counts every pop.",
       "Envuelve lo frágil. El almacén cuenta cada explosión.",
       "Uma bolha tem algo dentro. Algo pequeno, que se mexe.",
       "One bubble has something inside. Something small that moves.",
       "Una burbuja tiene algo dentro. Algo pequeño que se mueve."),
     V("Bolhas Estouradas", "Popped Bubbles", "Burbujas Reventadas",
       "Estouradas na reunião de cinco horas.",
       "Popped during the five-hour meeting.",
       "Reventadas en la reunión de cinco horas.",
       "Quem estourou fez um desenho com as bolhas.",
       "Whoever popped them made a picture with the bubbles.",
       "Quien las reventó hizo un dibujo con las burbujas."))
def plastico_bolha(v):
    i = Img(22, 18)
    i.ret(0, 0, 21, 17, "s")
    for row in range(5):
        for col in range(6):
            x = 2 + col * 3.5 + (row % 2) * 1.6
            y = 2 + row * 3.4
            estourada = v == 1 and (row, col) in [(0, 1), (1, 2), (2, 3), (1, 4), (0, 5), (3, 2), (4, 1)]
            i.circ(x, y, 1.2, "k" if estourada else "w")
    if v == 0:
        i.px(9, 8, "k")
    return i


@obj("almoxarifado",
     V("Pilhas AA", "AA Batteries", "Pilas AA",
       "Pilhas novas, validade até 2091.",
       "New batteries, good until 2091.",
       "Pilas nuevas, vencen en 2091.",
       "Ficam quentes no bolso de quem mente.",
       "They warm up in a liar's pocket.",
       "Se calientan en el bolsillo de quien miente."),
     V("Pilha Vazando", "Leaking Battery", "Pila con Fuga",
       "Vazou dentro do relógio de ponto. O ponto parou.",
       "It leaked inside the punch clock. The clock stopped.",
       "Se derramó dentro del reloj de fichar. El reloj se detuvo.",
       "O vazamento é verde e brilha no escuro.",
       "The leak is green and glows in the dark.",
       "La fuga es verde y brilla en la oscuridad."))
def pilhas(v):
    i = Img(19, 20)
    for k, x in enumerate((2, 10)):
        i.ret(x, 3, x + 6, 18, "k").ret(x + 2, 1, x + 4, 2, "w").ret(x, 3, x + 6, 6, "o" if k == 0 else "y")
        escreve(i, x + 2, 10, "+", "w")
    if v == 1:
        i.ret(1, 18, 9, 19, "g").px(1, 15, "g").px(8, 12, "g").px(0, 17, "g")
    return i


@obj("almoxarifado",
     V("Lâmpada Fluorescente", "Fluorescent Tube", "Tubo Fluorescente",
       "Reposição para o corredor. O corredor nunca teve luz.",
       "A spare for the hallway. The hallway never had a light.",
       "Repuesto para el pasillo. El pasillo nunca tuvo luz.",
       "Acende na mão, sem estar ligada em nada.",
       "It lights up in your hand, plugged into nothing.",
       "Se enciende en la mano, sin estar conectada a nada."),
     V("Lâmpada Piscando", "Flickering Tube", "Tubo Parpadeante",
       "Pisca em código. A Segurança anota cada piscada.",
       "It flickers in code. Security logs every flicker.",
       "Parpadea en código. Seguridad anota cada parpadeo.",
       "Trocaram seis vezes. É sempre a mesma lâmpada que volta.",
       "Replaced six times. The same tube always comes back.",
       "La cambiaron seis veces. Siempre vuelve el mismo tubo."))
def lampada_tubo(v):
    i = Img(24, 9)
    i.ret(0, 3, 2, 5, "k").ret(21, 3, 23, 5, "k").ret(3, 2, 20, 6, "w").ret(4, 3, 19, 3, "y" if v == 0 else "a")
    if v == 1:
        i.ret(8, 2, 13, 6, "a").px(9, 0, "y").px(12, 0, "y").px(10, 8, "y").px(14, 8, "y")
    return i


# -------------------------------------------------------------- Segurança


@obj("seguranca",
     V("Rádio Comunicador", "Walkie-Talkie", "Walkie-Talkie",
       "Canal 4: Segurança. Canal 5: alguém que responde do subsolo.",
       "Channel 4: Security. Channel 5: someone answering from the basement.",
       "Canal 4: Seguridad. Canal 5: alguien que responde desde el sótano.",
       "Câmbio. Câmbio. Ninguém desliga do outro lado.",
       "Over. Over. Nobody hangs up on the other end.",
       "Cambio. Cambio. Nadie corta del otro lado."),
     V("Rádio Chamando", "Calling Radio", "Radio Llamando",
       "Chamando o vigia 03. O vigia 03 foi desligado em 2011.",
       "Calling guard 03. Guard 03 was let go in 2011.",
       "Llamando al vigilante 03. El vigilante 03 fue despedido en 2011.",
       "A luz vermelha acende antes de qualquer alarme.",
       "The red light comes on before any alarm.",
       "La luz roja se enciende antes de cualquier alarma."))
def radio_com(v):
    i = Img(17, 22)
    i.ret(3, 0, 4, 6, "k").ret(2, 6, 11, 21, "k").ret(4, 8, 9, 13, "a")
    for y in (9, 11):
        i.ret(5, y, 8, y, "k")
    i.ret(4, 15, 9, 16, "s").px(10, 7, "g" if v == 0 else "r").ret(12, 10, 12, 13, "k")
    if v == 1:
        i.linha(14, 3, 15, 5, "r").linha(15, 7, 14, 9, "r").linha(16, 1, 16, 2, "r")
    return i


@obj("seguranca",
     V("Lanterna da Ronda", "Patrol Flashlight", "Linterna de Ronda",
       "A ronda das 3h ilumina sempre a mesma porta.",
       "The 3 a.m. patrol always lights up the same door.",
       "La ronda de las 3 siempre ilumina la misma puerta.",
       "A pilha acabou em 2018. A luz, não.",
       "The battery died in 2018. The light didn't.",
       "La pila se acabó en 2018. La luz, no."),
     V("Lanterna Falhando", "Failing Flashlight", "Linterna Fallando",
       "Falha toda vez que aponta para o fim do corredor.",
       "It fails whenever it's pointed down the hallway.",
       "Falla cada vez que apunta al fondo del pasillo.",
       "No último segundo de luz, sempre aparece alguém.",
       "In the last second of light, someone always appears.",
       "En el último segundo de luz, siempre aparece alguien."))
def lanterna(v):
    i = Img(24, 13)
    i.ret(0, 4, 9, 8, "k").ret(9, 3, 12, 9, "k").ret(12, 2, 13, 10, "w").ret(3, 3, 5, 3, "r")
    if v == 0:
        i.poli([(14, 3), (23, 0), (23, 12), (14, 9)], "y")
    else:
        i.poli([(14, 4), (18, 2.5), (18, 9.5), (14, 8)], "y").px(20, 3, "y").px(21, 8, "y").px(22, 5, "y")
    return i


@obj("seguranca",
     V("Molho de Chaves", "Key Ring", "Llavero",
       "Uma chave para cada porta do prédio. E uma a mais.",
       "One key for every door in the building. And one extra.",
       "Una llave por cada puerta del edificio. Y una de más.",
       "Faz barulho de chaves mesmo guardado na gaveta.",
       "It jingles even locked in a drawer.",
       "Suena a llaves aun guardado en el cajón."),
     V("Chave Vermelha", "Red Key", "Llave Roja",
       "Pintada de vermelho para ninguém usar por engano.",
       "Painted red so nobody uses it by mistake.",
       "Pintada de rojo para que nadie la use por error.",
       "A fechadura dela fica do lado de dentro de uma parede.",
       "Its lock is on the inside of a wall.",
       "Su cerradura está del lado de dentro de una pared."))
def molho_chaves(v):
    i = Img(21, 22)
    i.circ(10, 6, 5.5, "w", cheio=False, esp=0.7)
    chaves = [(4, 10, "y"), (9, 11, "w"), (14, 10, "a"), (17, 8, "y")]
    for k, (x, y, c) in enumerate(chaves):
        if v == 1 and k == 1:
            c = "r"
        i.ret(x, y, x + 1, y + 9, c).circ(x + 0.5, y, 1.6, c).px(x + 2, y + 7, c).px(x + 2, y + 9, c)
    return i


@obj("seguranca",
     V("Catraca", "Turnstile", "Torniquete",
       "Registra a entrada de 300 funcionários e a saída de 299.",
       "It logs 300 employees coming in and 299 going out.",
       "Registra la entrada de 300 empleados y la salida de 299.",
       "Gira à noite, uma vez por hora.",
       "It turns at night, once an hour.",
       "Gira de noche, una vez por hora."),
     V("Catraca Bloqueada", "Blocked Turnstile", "Torniquete Bloqueado",
       "Luz vermelha: crachá não reconhecido. O crachá é o seu.",
       "Red light: badge not recognized. It's your badge.",
       "Luz roja: credencial no reconocida. Es la tuya.",
       "Só libera a saída depois das 23h.",
       "It only lets you out after 11 p.m.",
       "Solo deja salir después de las 23 h."))
def catraca(v):
    i = Img(21, 20)
    i.ret(0, 4, 8, 19, "w").ret(1, 5, 7, 7, "k").ret(2, 6, 3, 6, "g" if v == 0 else "r").ret(5, 6, 6, 6, "g" if v == 0 else "r")
    i.ret(3, 10, 5, 12, "k").circ(10.5, 9.5, 2, "k")
    i.ret(12, 9, 20, 10, "a").linha(10, 11, 13, 17, "a").linha(10, 7, 13, 1, "a")
    i.ret(0, 19, 8, 19, "k")
    return i


@obj("seguranca",
     V("Detector de Metais", "Metal Detector Wand", "Detector de Metales",
       "Apita para clipes, chaves e, às vezes, para nada.",
       "It beeps at clips, keys and, sometimes, at nothing.",
       "Pita con clips, llaves y, a veces, con nada.",
       "Apitou para o diretor. Ninguém revistou.",
       "It beeped at the director. Nobody searched him.",
       "Pitó con el director. Nadie lo revisó."),
     V("Detector Apitando", "Beeping Wand", "Detector Pitando",
       "Apita sem parar perto do poço do elevador.",
       "It won't stop beeping near the elevator shaft.",
       "No para de pitar cerca del hueco del ascensor.",
       "Desligado, ele ainda apita baixinho.",
       "Switched off, it still beeps softly.",
       "Apagado, sigue pitando bajito."))
def detector(v):
    i = Img(13, 23)
    i.elipse(6, 5, 5.5, 5, "k").elipse(6, 5, 3.6, 3.2, "y").ret(5, 10, 7, 21, "k").ret(4, 21, 8, 22, "k")
    i.ret(5, 13, 7, 14, "g" if v == 0 else "r")
    if v == 1:
        for x, y in [(0, 0), (12, 0), (0, 10), (12, 9)]:
            i.px(x, y, "r")
    return i


@obj("seguranca",
     V("Mural de Câmeras", "Camera Wall", "Muro de Cámaras",
       "Nove câmeras. Uma mostra a sala de monitoramento, vazia.",
       "Nine cameras. One shows the monitoring room, empty.",
       "Nueve cámaras. Una muestra la sala de monitoreo, vacía.",
       "Em todas as telas, alguém está de costas.",
       "On every screen, someone has their back turned.",
       "En todas las pantallas, alguien está de espaldas."),
     V("Tela que Olha", "Watching Screen", "Pantalla que Mira",
       "A tela do meio mostra um olho. A câmera dela não existe.",
       "The middle screen shows an eye. Its camera doesn't exist.",
       "La pantalla del medio muestra un ojo. Su cámara no existe.",
       "O vigia cobriu a tela com papel. O papel ficou molhado.",
       "The guard covered the screen with paper. The paper got wet.",
       "El vigilante tapó la pantalla con papel. El papel se mojó."))
def cameras(v):
    i = Img(23, 18)
    i.ret(0, 0, 22, 17, "k")
    for row in range(3):
        for col in range(3):
            x, y = 1 + col * 7, 1 + row * 5 + row // 2
            i.ret(x, y, x + 6, y + 4, "s")
            if v == 1 and (row, col) == (1, 1):
                i.ret(x, y, x + 6, y + 4, "w").elipse(x + 3, y + 2, 2.6, 1.4, "w").circ(x + 3, y + 2, 1, "r").px(x + 3, y + 2, "k")
            else:
                i.circ(x + 3, y + 2, 0.8, "k").ret(x + 2, y + 3, x + 4, y + 4, "k")
    return i


@obj("seguranca",
     V("Apito do Vigia", "Guard's Whistle", "Silbato del Vigilante",
       "Quando apita, todos os elevadores param.",
       "When it blows, every elevator stops.",
       "Cuando suena, todos los ascensores se detienen.",
       "Encontrado no chão do 30º andar, ainda morno.",
       "Found on the 30th-floor floor, still warm.",
       "Encontrado en el suelo del piso 30, todavía tibio."),
     V("Apito Sem Cordão", "Whistle Without a Cord", "Silbato Sin Cordón",
       "O cordão foi cortado com tesoura de RH.",
       "The cord was cut with HR scissors.",
       "Cortaron el cordón con las tijeras de RR. HH.",
       "Assoprado, não faz som. Mas os cachorros da rua latem.",
       "Blown, it makes no sound. But the street dogs bark.",
       "Al soplarlo, no suena. Pero los perros de la calle ladran."))
def apito(v):
    i = Img(22, 15)
    i.elipse(13, 9.5, 5.5, 4.5, "w").ret(2, 5, 13, 9, "w").ret(4, 6, 7, 6, "k").circ(13, 9.5, 2, "a")
    if v == 0:
        i.linha(2, 7, 0, 2, "r").linha(0, 2, 4, 0, "r").linha(4, 0, 9, 1, "r")
    else:
        i.ret(0, 6, 1, 7, "r")
    i.ret(17, 12, 18, 13, "a")
    return i


@obj("seguranca",
     V("Quepe do Vigia", "Guard's Cap", "Gorra del Vigilante",
       "Do vigia da noite. O distintivo tem um número que não foi emitido.",
       "The night guard's. The badge number was never issued.",
       "Del vigilante de noche. La placa tiene un número que nunca se emitió.",
       "Fica pendurado no cabide da guarita, mesmo depois da troca de turno.",
       "It hangs in the guardhouse even after the shift change.",
       "Cuelga en la garita aun después del cambio de turno."),
     V("Quepe Preto", "Black Cap", "Gorra Negra",
       "Quepe do turno que não consta na escala.",
       "The cap of a shift that isn't on the schedule.",
       "La gorra de un turno que no figura en el horario.",
       "O distintivo dourado ficou preto.",
       "The gold badge turned black.",
       "La placa dorada se volvió negra."))
def quepe(v):
    i = Img(22, 13)
    c = "b" if v == 0 else "k"
    i.poli([(2, 2), (19, 0), (20, 7), (3, 8)], c).ret(3, 6, 19, 8, "k" if v == 0 else "a")
    i.poli([(3, 9), (20, 8), (16, 12), (6, 12)], "k").circ(11, 3.5, 1.8, "y" if v == 0 else "m")
    return i


@obj("seguranca",
     V("Acesso Restrito", "Restricted Access", "Acceso Restringido",
       "Na porta da escada de incêndio. A escada é a única saída.",
       "On the fire stairs door. The stairs are the only exit.",
       "En la puerta de la escalera de incendios. Es la única salida.",
       "Até a Segurança precisa de autorização para passar.",
       "Even Security needs clearance to pass.",
       "Hasta Seguridad necesita autorización para pasar."),
     V("Placa Arranhada", "Scratched Sign", "Cartel Arañado",
       "Arranhada por dentro da porta, na altura de uma mão.",
       "Scratched from the inside of the door, at hand height.",
       "Arañado desde dentro de la puerta, a la altura de una mano.",
       "Os arranhões aumentam toda segunda-feira.",
       "The scratches multiply every Monday.",
       "Los arañazos aumentan cada lunes."))
def restrito(v):
    i = Img(19, 19)
    i.circ(9, 9, 9, "r").ret(3, 8, 15, 10, "w")
    if v == 1:
        for k in range(4):
            i.linha(2 + k * 2, 13, 4 + k * 2, 17, "k")
        i.linha(12, 1, 15, 5, "k").linha(14, 1, 17, 5, "k")
    return i


@obj("seguranca",
     V("Impressão Digital", "Fingerprint", "Huella Digital",
       "Colhida na porta da sala de servidores. Não bate com ninguém.",
       "Lifted from the server room door. It matches nobody.",
       "Tomada en la puerta de la sala de servidores. No coincide con nadie.",
       "Bate com a sua. Você nunca entrou lá.",
       "It matches yours. You've never been in there.",
       "Coincide con la tuya. Nunca entraste ahí."),
     V("Digital Vermelha", "Red Fingerprint", "Huella Roja",
       "Deixada no vidro do 40º andar, por fora.",
       "Left on the 40th-floor glass. On the outside.",
       "Dejada en el vidrio del piso 40, por fuera.",
       "A tinta vermelha ainda não secou.",
       "The red ink hasn't dried yet.",
       "La tinta roja todavía no se secó."))
def digital(v):
    i = Img(17, 21)
    i.ret(0, 0, 16, 20, "w")
    c = "b" if v == 0 else "r"
    for r in (1.5, 3.2, 4.9, 6.6):
        i.circ(8, 10, r, c, cheio=False, esp=0.6)
    i.apaga(1, 16, 15, 16).ret(1, 16, 15, 16, "w").apaga(3, 13, 6, 13).ret(3, 13, 6, 13, "w").linha(9, 5, 11, 9, "w")
    i.ret(1, 18, 9, 19, "a")
    return i


@obj("seguranca",
     V("Alarme de Incêndio", "Fire Alarm", "Alarma de Incendio",
       "Nunca tocou. O prédio nunca pegou fogo, oficialmente.",
       "It has never rung. The building has never burned, officially.",
       "Nunca sonó. El edificio nunca se incendió, oficialmente.",
       "Puxar a alavanca chama o elevador, não os bombeiros.",
       "Pulling the lever calls the elevator, not the fire department.",
       "Tirar de la palanca llama al ascensor, no a los bomberos."),
     V("Vidro Quebrado", "Broken Glass", "Vidrio Roto",
       "Alguém quebrou o vidro. O alarme ficou em silêncio.",
       "Someone broke the glass. The alarm stayed silent.",
       "Alguien rompió el vidrio. La alarma se quedó en silencio.",
       "Os cacos estão do lado de dentro.",
       "The shards are on the inside.",
       "Los vidrios están del lado de dentro."))
def alarme_incendio(v):
    i = Img(16, 21)
    i.ret(0, 0, 15, 20, "r").ret(2, 2, 13, 12, "w").ret(5, 5, 10, 9, "r").ret(7, 9, 8, 11, "r")
    i.circ(7.5, 16, 2.4, "y")
    if v == 1:
        i.linha(2, 2, 8, 7, "k").linha(13, 3, 9, 7, "k").linha(3, 12, 7, 8, "k").px(4, 14, "w").px(11, 18, "w")
    return i
