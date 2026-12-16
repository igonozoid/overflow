"""Mais objetos do subsolo: Casa de Máquinas e Arquivo Morto."""
from registro import Img, V, obj, escreve

# ------------------------------------------------------- Casa de Máquinas


@obj("maquinas",
     V("Extintor", "Fire Extinguisher", "Extintor",
       "Validade: 1974. Ainda pesa como se estivesse cheio.",
       "Expiry: 1974. It still weighs as if it were full.",
       "Vence: 1974. Pesa como si estuviera lleno.",
       "Por dentro, alguém escreveu \"não use em mim\".",
       "Inside, someone wrote \"don't use it on me\".",
       "Por dentro, alguien escribió \"no lo uses en mí\"."),
     V("Extintor Usado", "Used Extinguisher", "Extintor Usado",
       "Foi usado no -3. Não houve incêndio registrado.",
       "It was used on B3. No fire was recorded.",
       "Se usó en el -3. No se registró ningún incendio.",
       "O pó que saiu era cinza de papel.",
       "What came out was paper ash.",
       "Lo que salió fue ceniza de papel."))
def extintor(v):
    i = Img(14, 24)
    i.ret(4, 0, 9, 2, "k").ret(9, 1, 13, 2, "k").ret(12, 3, 13, 9, "k")
    i.ret(3, 3, 10, 22, "r").ret(2, 6, 11, 21, "r").ret(4, 10, 9, 15, "w").ret(5, 12, 8, 12, "k")
    i.ret(2, 22, 11, 23, "k")
    if v == 1:
        i.px(12, 11, "a").px(13, 13, "a").px(11, 14, "a").ret(4, 17, 9, 18, "k")
    return i


@obj("maquinas",
     V("Bomba d'Água", "Water Pump", "Bomba de Agua",
       "Bombeia água para cima. A água volta, mais escura.",
       "It pumps water up. The water comes back darker.",
       "Bombea agua hacia arriba. El agua vuelve más oscura.",
       "Faz o mesmo barulho de uma respiração cansada.",
       "It makes the same sound as tired breathing.",
       "Hace el mismo ruido que una respiración cansada."),
     V("Bomba Afogada", "Flooded Pump", "Bomba Ahogada",
       "Afogou numa poça de dois centímetros.",
       "It drowned in a two-centimeter puddle.",
       "Se ahogó en un charco de dos centímetros.",
       "Na poça, um reflexo que não é de ninguém.",
       "In the puddle, a reflection that belongs to no one.",
       "En el charco, un reflejo que no es de nadie."))
def bomba(v):
    i = Img(22, 16)
    i.circ(7, 8, 6, "b").circ(7, 8, 2.5, "k").ret(12, 5, 19, 11, "s").ret(19, 2, 21, 14, "k")
    i.ret(5, 0, 8, 2, "a").ret(0, 14, 21, 15, "k")
    if v == 1:
        i.ret(0, 12, 21, 15, "s").ret(2, 13, 6, 13, "w")
    return i


@obj("maquinas",
     V("Fusível", "Fuse", "Fusible",
       "Queimado. Etiqueta: \"Sala da Diretoria\".",
       "Burnt. Label: \"Boardroom\".",
       "Quemado. Etiqueta: \"Sala de Dirección\".",
       "A diretoria nunca ficou sem luz.",
       "The boardroom never lost power.",
       "La dirección nunca se quedó sin luz."),
     V("Fusível Novo", "New Fuse", "Fusible Nuevo",
       "Veio numa caixa com o seu nome.",
       "It came in a box with your name on it.",
       "Llegó en una caja con tu nombre.",
       "Quando instalado, alguém em cima apaga.",
       "When installed, someone upstairs goes out.",
       "Al instalarlo, alguien arriba se apaga."))
def fusivel(v):
    i = Img(22, 12)
    i.ret(0, 3, 3, 8, "a").ret(18, 3, 21, 8, "a").ret(4, 2, 17, 9, "w").ret(4, 2, 17, 2, "k").ret(4, 9, 17, 9, "k")
    if v == 0:
        i.linha(4, 6, 8, 5, "k").linha(13, 6, 17, 5, "k").px(10, 4, "o").px(11, 7, "o")
    else:
        i.ret(4, 5, 17, 6, "y")
    return i


@obj("maquinas",
     V("Botão de Emergência", "Emergency Button", "Botón de Emergencia",
       "Apertado mil vezes. Nunca parou nada.",
       "Pressed a thousand times. It never stopped anything.",
       "Pulsado mil veces. Nunca detuvo nada.",
       "Embaixo, uma etiqueta: \"decorativo\".",
       "Underneath, a label: \"decorative\".",
       "Debajo, una etiqueta: \"decorativo\"."),
     V("Botão Coberto", "Covered Button", "Botón Cubierto",
       "Alguém colou fita por cima. Por dentro, ele ainda acende.",
       "Someone taped over it. From inside, it still lights up.",
       "Alguien le pegó cinta. Por dentro, todavía se enciende.",
       "A fita é do almoxarifado do -4.",
       "The tape is from the B4 stockroom.",
       "La cinta es del almacén del -4."))
def botao(v):
    i = Img(20, 20)
    i.ret(0, 0, 19, 19, "y").ret(2, 2, 17, 17, "k")
    i.circ(9.5, 9.5, 5.5, "r").circ(8.5, 8.5, 2, "h")
    if v == 1:
        i.linha(2, 4, 17, 15, "a").linha(2, 5, 17, 16, "a").linha(2, 15, 17, 4, "a").linha(2, 16, 17, 5, "a")
    return i


@obj("maquinas",
     V("Medidor de Luz", "Power Meter", "Medidor de Luz",
       "O consumo dobra toda sexta às 18h, com o prédio vazio.",
       "Usage doubles every Friday at 6 p.m., with the building empty.",
       "El consumo se duplica cada viernes a las 18, con el edificio vacío.",
       "O número mostrado é a sua matrícula.",
       "The number shown is your employee ID.",
       "El número que marca es tu legajo."),
     V("Medidor Zerado", "Zeroed Meter", "Medidor en Cero",
       "Marca zero. As luzes estão acesas.",
       "It reads zero. The lights are on.",
       "Marca cero. Las luces están encendidas.",
       "A energia vem de outro lugar.",
       "The power comes from somewhere else.",
       "La energía viene de otro lado."))
def medidor_luz(v):
    i = Img(18, 22)
    i.ret(0, 0, 17, 21, "k").ret(2, 2, 15, 12, "w").ret(3, 8, 14, 11, "k")
    escreve(i, 3, 3, "4 2" if v == 0 else "0 0", "k", 3)
    escreve(i, 3, 3, "", "k")
    for x in range(4, 14, 3):
        i.px(x, 9, "g" if v == 0 else "a").px(x, 10, "g" if v == 0 else "a")
    i.circ(8.5, 16.5, 3, "a").linha(9, 17, 11, 15, "r")
    return i


@obj("maquinas",
     V("Placa de Perigo", "Danger Sign", "Cartel de Peligro",
       "Um raio e um boneco caindo. O boneco tem gravata.",
       "A lightning bolt and a falling figure. The figure wears a tie.",
       "Un rayo y un muñeco cayendo. El muñeco lleva corbata.",
       "Foi pendurada depois, não antes.",
       "It was put up after, not before.",
       "La colgaron después, no antes."),
     V("Placa Arrancada", "Torn-Off Sign", "Cartel Arrancado",
       "Arrancada da parede. Os parafusos ficaram, dobrados.",
       "Ripped from the wall. The screws stayed, bent.",
       "Arrancado de la pared. Los tornillos quedaron, doblados.",
       "Do lado de trás, a mesma placa, em vermelho.",
       "On the back, the same sign, in red.",
       "Por detrás, el mismo cartel, en rojo."))
def placa_perigo(v):
    i = Img(20, 18)
    cor = "y" if v == 0 else "r"
    i.poli([(10, 0), (20, 17), (0, 17)], cor).poli([(10, 4), (16, 15), (4, 15)], "k")
    i.poli([(11, 6), (8, 11), (10, 11), (9, 14), (12, 9), (10, 9)], cor)
    if v == 1:
        i.px(3, 14, "a").px(16, 14, "a")
    return i


@obj("maquinas",
     V("Cadeado", "Padlock", "Candado",
       "Tranca a sala 0. A chave foi engolida em 1960.",
       "It locks room 0. The key was swallowed in 1960.",
       "Cierra la sala 0. La llave se la tragaron en 1960.",
       "Está quente, como se alguém o segurasse.",
       "It is warm, as if someone were holding it.",
       "Está tibio, como si alguien lo sostuviera."),
     V("Cadeado Aberto", "Open Padlock", "Candado Abierto",
       "Foi aberto por dentro.",
       "It was opened from the inside.",
       "Lo abrieron desde dentro.",
       "A sala 0 está vazia. A cadeira está quente.",
       "Room 0 is empty. The chair is warm.",
       "La sala 0 está vacía. La silla está tibia."))
def cadeado(v):
    i = Img(16, 22)
    if v == 0:
        i.circ(7.5, 6, 5, "a", cheio=False).ret(3, 6, 4, 10, "a").ret(11, 6, 12, 10, "a")
    else:
        i.circ(7.5, 3, 5, "a", cheio=False).ret(0, 0, 7, 8, ".").ret(11, 3, 12, 10, "a")
        i.circ(7.5, 3, 5, "a", cheio=False).ret(0, 3, 6, 10, ".")
    i.ret(1, 10, 14, 21, "y").circ(7.5, 14.5, 1.5, "k").ret(7, 15, 8, 18, "k")
    return i


@obj("maquinas",
     V("Bancada de Ferramentas", "Tool Bench", "Banco de Herramientas",
       "Cada ferramenta tem o contorno desenhado. Falta uma: a faca.",
       "Every tool has its outline drawn. One is missing: the knife.",
       "Cada herramienta tiene su silueta dibujada. Falta una: el cuchillo.",
       "Ninguém da manutenção usa faca.",
       "Nobody in maintenance uses a knife.",
       "Nadie de mantenimiento usa cuchillo."),
     V("Bancada Revirada", "Ransacked Bench", "Banco Revuelto",
       "Alguém procurou algo com pressa e saiu sem achar.",
       "Someone searched in a hurry and left without finding it.",
       "Alguien buscó algo con prisa y se fue sin encontrarlo.",
       "O que procuravam estava no seu bolso.",
       "What they wanted was in your pocket.",
       "Lo que buscaban estaba en tu bolsillo."))
def bancada(v):
    i = Img(22, 18)
    i.ret(0, 0, 21, 10, "m").ret(0, 11, 21, 12, "k").ret(1, 13, 2, 17, "k").ret(19, 13, 20, 17, "k")
    if v == 0:
        i.ret(2, 2, 3, 8, "a").ret(1, 2, 4, 3, "a").ret(7, 2, 7, 8, "a").ret(6, 2, 8, 4, "a")
        i.borda(12, 2, 13, 8, "w").borda(16, 2, 18, 8, "a")
    else:
        i.ret(3, 9, 7, 10, "a").ret(14, 9, 15, 10, "a").ret(9, 2, 10, 8, "a").borda(16, 2, 18, 8, "w")
    return i


@obj("maquinas",
     V("Chaminé", "Smokestack", "Chimenea",
       "Sai fumaça às 18h01, todo dia.",
       "Smoke comes out at 6:01 p.m., every day.",
       "Sale humo a las 18:01, todos los días.",
       "A fumaça forma as palavras \"bom trabalho\".",
       "The smoke forms the words \"good job\".",
       "El humo forma las palabras \"buen trabajo\"."),
     V("Chaminé Fria", "Cold Smokestack", "Chimenea Fría",
       "Apagada há anos. A fuligem ainda é fresca.",
       "Out for years. The soot is still fresh.",
       "Apagada hace años. El hollín sigue fresco.",
       "Dentro, um cartão de ponto chamuscado.",
       "Inside, a singed time card.",
       "Dentro, una tarjeta de fichar chamuscada."))
def chamine(v):
    i = Img(16, 24)
    i.ret(4, 8, 11, 23, "r").ret(3, 7, 12, 8, "k")
    for y in range(10, 23, 3):
        i.ret(4, y, 11, y, "m")
    if v == 0:
        i.circ(7, 4, 2.5, "a").circ(10, 2, 2, "a").circ(5, 1, 1.5, "w")
    else:
        i.ret(5, 5, 6, 6, "k").ret(9, 4, 10, 6, "k")
    return i


@obj("maquinas",
     V("Relógio da Caldeira", "Boiler Timer", "Temporizador de Caldera",
       "Conta regressiva. Ninguém sabe para quê.",
       "A countdown. Nobody knows to what.",
       "Cuenta regresiva. Nadie sabe hacia qué.",
       "Faltam 40 anos. Faltavam 40 anos ontem.",
       "40 years left. There were 40 years left yesterday.",
       "Faltan 40 años. Ayer faltaban 40 años."),
     V("Relógio Zerado", "Zeroed Timer", "Temporizador en Cero",
       "Chegou a zero. Nada aconteceu. Ainda.",
       "It reached zero. Nothing happened. Yet.",
       "Llegó a cero. No pasó nada. Todavía.",
       "No dia seguinte, recomeçou do 40.",
       "The next day, it restarted from 40.",
       "Al día siguiente, empezó de nuevo desde 40."))
def timer(v):
    i = Img(22, 12)
    i.ret(0, 0, 21, 11, "k").ret(1, 2, 20, 9, "w" if v == 0 else "r")
    escreve(i, 3, 3, "40:00" if v == 0 else "00:00", "r" if v == 0 else "k")
    return i


# --------------------------------------------------------- Arquivo Morto


@obj("arquivo_morto",
     V("Prateleira Infinita", "Endless Shelf", "Estante Infinita",
       "O corredor de prateleiras do -6 não tem fim na planta.",
       "The B6 shelf aisle has no end on the floor plan.",
       "El pasillo de estantes del -6 no tiene fin en el plano.",
       "Quem foi até o fim voltou com cabelo branco.",
       "Whoever went to the end came back white-haired.",
       "Quien llegó al final volvió con el pelo blanco."),
     V("Prateleira Vazia", "Empty Shelf", "Estante Vacía",
       "Esvaziada numa noite. As caixas estão no seu andar.",
       "Emptied in one night. The boxes are on your floor.",
       "Vaciada en una noche. Las cajas están en tu piso.",
       "As marcas de poeira formam nomes.",
       "The dust marks form names.",
       "Las marcas de polvo forman nombres."))
def prateleira(v):
    i = Img(20, 22)
    i.ret(0, 0, 1, 21, "k").ret(18, 0, 19, 21, "k")
    for y in (6, 13, 20):
        i.ret(0, y, 19, y + 1, "k")
        if v == 0:
            for x in range(2, 17, 4):
                i.ret(x, y - 4, x + 2, y - 1, "a" if (x + y) % 3 else "m")
    if v == 1:
        i.ret(3, 4, 6, 5, "w").ret(9, 11, 14, 12, "w").ret(4, 18, 8, 19, "w")
    return i


@obj("arquivo_morto",
     V("Planta Original", "Original Floor Plan", "Plano Original",
       "A planta original. Mostra 60 andares.",
       "The original floor plan. It shows 60 floors.",
       "El plano original. Muestra 60 pisos.",
       "Os 20 de baixo estão desenhados à mão.",
       "The 20 at the bottom are drawn by hand.",
       "Los 20 de abajo están dibujados a mano."),
     V("Mapa Rasgado", "Torn Map", "Plano Rasgado",
       "Rasgaram a parte de baixo. Ela foi achada na sua gaveta.",
       "The bottom part was torn off. It was found in your drawer.",
       "Arrancaron la parte de abajo. Apareció en tu cajón.",
       "Tem um X marcado no -20.",
       "There is an X marked on B20.",
       "Tiene una X marcada en el -20."))
def mapa_predio(v):
    i = Img(18, 24)
    i.ret(0, 0, 17, 23, "a").ret(6, 2, 11, 13, "b").ret(4, 14, 13, 14, "k").ret(6, 15, 11, 22, "r")
    for y in range(3, 13, 2):
        i.ret(7, y, 10, y, "w")
    if v == 1:
        i.poli([(0, 17), (5, 15), (9, 19), (13, 16), (17, 18), (17, 23), (0, 23)], ".")
        i.px(8, 15, "y").px(10, 17, "y").px(9, 16, "y").px(7, 17, "y")
    return i


@obj("arquivo_morto",
     V("Gaveteiro de Fichas", "Index Drawer", "Cajonera de Fichas",
       "Uma gaveta para cada letra. A sua está trancada.",
       "One drawer per letter. Yours is locked.",
       "Un cajón por letra. El tuyo está cerrado con llave.",
       "Dá para ouvir papel sendo escrito lá dentro.",
       "You can hear paper being written on inside.",
       "Se oye papel escribiéndose adentro."),
     V("Gaveta no Chão", "Drawer on the Floor", "Cajón en el Suelo",
       "Caiu sozinha. Espalhou fichas de gente que não existe.",
       "It fell by itself. It spilled cards of people who don't exist.",
       "Se cayó sola. Desparramó fichas de gente que no existe.",
       "Ainda.",
       "Yet.",
       "Todavía."))
def gaveteiro(v):
    i = Img(20, 20)
    i.ret(0, 0, 19, 19, "m")
    for y in (1, 7, 13):
        for x in (1, 10):
            i.ret(x, y, x + 8, y + 5, "a").ret(x + 3, y + 2, x + 5, y + 2, "k")
    if v == 0:
        i.ret(13, 8, 15, 10, "r")
    else:
        i.ret(10, 13, 18, 18, "k").ret(11, 19, 18, 19, "w").ret(5, 19, 8, 19, "w")
    return i


@obj("arquivo_morto",
     V("Rolo de Plantas", "Blueprint Roll", "Rollo de Planos",
       "Plantas de uma reforma que ainda não começou.",
       "Plans for a renovation that hasn't started yet.",
       "Planos de una reforma que todavía no empezó.",
       "A reforma acrescenta um andar embaixo de tudo.",
       "The renovation adds a floor beneath everything.",
       "La reforma agrega un piso debajo de todo."),
     V("Planta Aberta", "Open Blueprint", "Plano Abierto",
       "Mostra o seu cubículo. Com uma porta que não existe.",
       "It shows your cubicle. With a door that doesn't exist.",
       "Muestra tu cubículo. Con una puerta que no existe.",
       "A porta abre para baixo.",
       "The door opens downward.",
       "La puerta se abre hacia abajo."))
def rolo_plantas(v):
    if v == 0:
        i = Img(22, 14)
        i.ret(2, 3, 19, 10, "b").circ(2, 6.5, 3.5, "b").circ(2, 6.5, 1.5, "w").ret(19, 3, 21, 10, "s")
        i.ret(8, 3, 9, 10, "r")
    else:
        i = Img(22, 18)
        i.ret(0, 0, 21, 17, "b").borda(2, 2, 19, 15, "w").ret(10, 2, 10, 10, "w").ret(2, 10, 14, 10, "w")
        i.ret(5, 13, 8, 15, "y").ret(15, 4, 17, 6, "w")
    return i


@obj("arquivo_morto",
     V("Foto de Turma", "Staff Photo", "Foto del Personal",
       "Funcionários de 1951. Um deles tem o seu rosto.",
       "Staff of 1951. One of them has your face.",
       "Personal de 1951. Uno tiene tu cara.",
       "Ele é o único sorrindo.",
       "He is the only one smiling.",
       "Es el único que sonríe."),
     V("Turma Riscada", "Scratched Staff", "Personal Rayado",
       "Os rostos foram riscados um a um. Falta um.",
       "The faces were scratched out one by one. One is left.",
       "Las caras fueron rayadas una a una. Falta una.",
       "O que falta é o seu.",
       "The one left is yours.",
       "La que falta es la tuya."))
def foto_turma(v):
    i = Img(22, 16)
    i.ret(0, 0, 21, 15, "w").ret(1, 1, 20, 12, "a")
    for x in (3, 8, 13, 18):
        i.circ(x, 5, 1.5, "m").ret(x - 2, 8, x + 2, 12, "k")
        if v == 1 and x != 13:
            i.linha(x - 2, 3, x + 2, 7, "r")
    i.ret(3, 14, 10, 14, "k")
    return i


@obj("arquivo_morto",
     V("Picotadora", "Paper Shredder", "Trituradora",
       "Picota sozinha. O cesto nunca enche.",
       "It shreds by itself. The bin never fills.",
       "Tritura sola. La papelera nunca se llena.",
       "Do outro lado das lâminas, papel inteiro de novo.",
       "On the other side of the blades, whole paper again.",
       "Del otro lado de las cuchillas, papel entero otra vez."),
     V("Picotadora Engasgada", "Jammed Shredder", "Trituradora Atascada",
       "Engasgou com uma gravata. Ainda puxa.",
       "It choked on a necktie. It's still pulling.",
       "Se atascó con una corbata. Todavía tira.",
       "A gravata é do 40º andar.",
       "The tie is from the 40th floor.",
       "La corbata es del piso 40."))
def picotadora(v):
    i = Img(18, 22)
    i.ret(0, 2, 17, 6, "k").ret(2, 7, 15, 21, "s").ret(3, 8, 14, 20, "k")
    for x in range(4, 14, 2):
        i.ret(x, 9, x, 14 + (x % 3), "w")
    if v == 0:
        i.ret(4, 0, 13, 2, "w")
    else:
        i.ret(7, 0, 10, 2, "r").ret(8, 0, 9, 0, "b")
    i.px(15, 4, "g")
    return i


@obj("arquivo_morto",
     V("Etiqueta de Caixa", "Box Label", "Etiqueta de Caja",
       "\"Destruir em 1999\". Não destruíram.",
       "\"Destroy in 1999\". It wasn't destroyed.",
       "\"Destruir en 1999\". No lo destruyeron.",
       "A caixa ficou mais pesada desde então.",
       "The box has gotten heavier since then.",
       "La caja pesa más desde entonces."),
     V("Etiqueta Trocada", "Swapped Label", "Etiqueta Cambiada",
       "Alguém trocou \"arquivo\" por \"pessoal\".",
       "Someone swapped \"files\" for \"staff\".",
       "Alguien cambió \"archivo\" por \"personal\".",
       "A caixa tem furos de ventilação.",
       "The box has air holes.",
       "La caja tiene agujeros de ventilación."))
def etiqueta(v):
    i = Img(22, 14)
    i.ret(0, 0, 21, 13, "a").borda(0, 0, 21, 13, "k")
    escreve(i, 3, 2, "1999" if v == 0 else "0000", "k")
    i.ret(3, 9, 18, 9, "k").ret(3, 11, 12, 11, "k")
    if v == 1:
        i.linha(2, 1, 19, 7, "r")
        for x in (17, 19):
            i.px(x, 11, ".")
    return i
