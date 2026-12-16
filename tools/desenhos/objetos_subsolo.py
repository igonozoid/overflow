"""Objetos do subsolo da Vellum Corp (fases 1002 a 1501).

Abaixo do térreo há 20 andares que não aparecem na planta. Cada quatro
andares são um setor: Casa de Máquinas (-1 a -4), Arquivo Morto (-5 a -8),
Alojamento (-9 a -20), Laboratório (-13 a -16) e O Fundo (-17 a -20). Esses objetos só aparecem no
subsolo; os objetos dos andares de cima também descem, como provas.
"""
from registro import Img, V, obj, escreve

# ------------------------------------------------------- Casa de Máquinas


@obj("maquinas",
     V("Caldeira", "Boiler", "Caldera",
       "Aquece o prédio inteiro. Ninguém sabe o que ela queima.",
       "It heats the whole building. Nobody knows what it burns.",
       "Calienta todo el edificio. Nadie sabe qué quema.",
       "O manômetro sobe toda vez que alguém é demitido.",
       "The gauge rises every time someone is fired.",
       "El manómetro sube cada vez que despiden a alguien."),
     V("Caldeira Acesa", "Lit Boiler", "Caldera Encendida",
       "A portinhola está quente. Do lado de dentro, alguém bate.",
       "The hatch is hot. From the inside, someone knocks.",
       "La compuerta está caliente. Desde dentro, alguien golpea.",
       "Nunca foi desligada. Nem no apagão de 2009.",
       "It was never turned off. Not even in the 2009 blackout.",
       "Nunca se apagó. Ni en el apagón de 2009."))
def caldeira(v):
    i = Img(18, 22)
    i.ret(7, 0, 9, 4, "k").ret(2, 4, 15, 19, "k").ret(3, 5, 14, 18, "m")
    i.circ(8.5, 8, 2.5, "w").px(8, 7, "r").px(9, 8, "r")
    i.ret(5, 12, 12, 17, "k")
    if v == 0:
        i.ret(6, 13, 11, 16, "a")
    else:
        i.ret(6, 13, 11, 16, "o").ret(7, 14, 10, 16, "y").px(8, 13, "r").px(10, 13, "r")
    i.ret(1, 19, 16, 21, "k").ret(16, 10, 17, 11, "a")
    return i


@obj("maquinas",
     V("Válvula Vermelha", "Red Valve", "Válvula Roja",
       "Placa ao lado: \"NÃO GIRAR\". Está meia volta aberta.",
       "Sign next to it: \"DO NOT TURN\". It is half a turn open.",
       "Cartel al lado: \"NO GIRAR\". Está abierta media vuelta.",
       "Quem gira ouve aplausos vindos dos canos.",
       "Whoever turns it hears applause from the pipes.",
       "Quien la gira oye aplausos en las tuberías."),
     V("Válvula Lacrada", "Sealed Valve", "Válvula Precintada",
       "Lacrada com arame em 1987. O arame é novo.",
       "Sealed with wire in 1987. The wire is new.",
       "Precintada con alambre en 1987. El alambre es nuevo.",
       "Atrás dela passa algo mais grosso que água.",
       "Something thicker than water runs behind it.",
       "Detrás pasa algo más espeso que el agua."))
def valvula(v):
    i = Img(20, 18)
    i.ret(0, 12, 19, 15, "a").ret(8, 8, 11, 15, "a")
    i.circ(9.5, 5, 4.5, "r", cheio=False).ret(9, 1, 10, 9, "r").ret(5, 5, 14, 5, "r")
    i.ret(9, 4, 10, 6, "k")
    if v == 1:
        i.linha(4, 1, 15, 9, "y").linha(4, 9, 15, 1, "y").ret(15, 10, 17, 11, "y")
    i.ret(0, 11, 1, 16, "k").ret(18, 11, 19, 16, "k")
    return i


@obj("maquinas",
     V("Gerador", "Generator", "Generador",
       "Liga sozinho às 3h17. Funciona por exatos 13 minutos.",
       "It starts by itself at 3:17 a.m. It runs exactly 13 minutes.",
       "Arranca solo a las 3:17. Funciona exactamente 13 minutos.",
       "O tanque está vazio desde a inauguração.",
       "The tank has been empty since the opening.",
       "El tanque está vacío desde la inauguración."),
     V("Gerador Queimado", "Burnt Generator", "Generador Quemado",
       "Queimou na noite em que o 20º subsolo foi aberto.",
       "It burned out the night the 20th basement was opened.",
       "Se quemó la noche en que abrieron el sótano 20.",
       "Ainda está quente ao toque.",
       "It is still warm to the touch.",
       "Todavía está caliente al tacto."))
def gerador(v):
    i = Img(22, 16)
    corpo = "y" if v == 0 else "k"
    i.ret(1, 3, 20, 13, corpo).ret(3, 5, 10, 11, "k").ret(13, 5, 18, 7, "w")
    for y in (6, 8, 10):
        i.ret(4, y, 9, y, "a" if v == 0 else "m")
    i.ret(13, 9, 14, 11, "r").ret(16, 9, 17, 11, "g" if v == 0 else "k")
    i.ret(0, 14, 21, 15, "k").ret(3, 1, 5, 2, "k")
    if v == 1:
        i.px(6, 2, "o").px(8, 1, "o").px(7, 0, "a").px(15, 2, "a")
    return i


@obj("maquinas",
     V("Quadro de Força", "Fuse Box", "Cuadro Eléctrico",
       "Um disjuntor não tem etiqueta. Ele desliga o seu andar.",
       "One breaker has no label. It shuts off your floor.",
       "Un interruptor no tiene etiqueta. Apaga tu piso.",
       "As etiquetas são nomes de funcionários.",
       "The labels are employees' names.",
       "Las etiquetas son nombres de empleados."),
     V("Quadro Aberto", "Open Fuse Box", "Cuadro Abierto",
       "Alguém deixou aberto. Um disjuntor está desligado à força.",
       "Someone left it open. One breaker is forced off.",
       "Alguien lo dejó abierto. Un interruptor está forzado.",
       "Cheira a ozônio e a perfume barato.",
       "It smells of ozone and cheap perfume.",
       "Huele a ozono y a perfume barato."))
def quadro_forca(v):
    i = Img(16, 22)
    i.ret(0, 0, 15, 21, "k").ret(1, 1, 14, 20, "w")
    for y in (3, 7, 11, 15):
        for x in (3, 9):
            on = not (v == 1 and x == 9 and y == 11)
            i.ret(x, y, x + 3, y + 2, "k").ret(x + 1, y + (0 if on else 2), x + 2, y + (0 if on else 2), "g" if on else "r")
    i.ret(5, 18, 10, 18, "y")
    if v == 1:
        i.ret(15, 0, 15, 21, "a").px(12, 12, "y").px(13, 13, "o")
    return i


@obj("maquinas",
     V("Cano Pingando", "Dripping Pipe", "Tubo que Gotea",
       "Pinga no mesmo ritmo do relógio de ponto do térreo.",
       "It drips in time with the lobby's time clock.",
       "Gotea al ritmo del reloj de fichar de la planta baja.",
       "A poça embaixo nunca aumenta.",
       "The puddle underneath never grows.",
       "El charco de abajo nunca crece."),
     V("Cano Vermelho", "Red Pipe", "Tubo Rojo",
       "A água que pinga é morna e salgada.",
       "The dripping water is warm and salty.",
       "El agua que gotea es tibia y salada.",
       "Desce direto do 22º andar. Do banheiro da diretoria.",
       "It comes straight down from the 22nd floor. The boardroom restroom.",
       "Baja directo del piso 22. Del baño de dirección."))
def cano(v):
    i = Img(20, 20)
    gota = "s" if v == 0 else "r"
    i.ret(0, 2, 13, 5, "a").ret(10, 2, 13, 14, "a").ret(9, 6, 14, 7, "k").ret(0, 1, 1, 6, "k")
    i.px(11, 15, gota).px(12, 15, gota).px(11, 17, gota)
    i.elipse(12, 18.5, 5, 1, gota)
    if v == 1:
        i.px(13, 9, "r").px(12, 11, "r")
    return i


@obj("maquinas",
     V("Medidor de Pressão", "Pressure Gauge", "Manómetro",
       "O ponteiro passou do vermelho e continuou.",
       "The needle went past red and kept going.",
       "La aguja pasó el rojo y siguió.",
       "Marca a pressão do prédio. Ou de quem está dentro.",
       "It measures the building's pressure. Or the people inside.",
       "Mide la presión del edificio. O de quien está dentro."),
     V("Medidor Rachado", "Cracked Gauge", "Manómetro Rajado",
       "O vidro rachou de dentro para fora.",
       "The glass cracked from the inside out.",
       "El vidrio se rajó de dentro hacia fuera.",
       "O ponteiro aponta para a porta, não para os números.",
       "The needle points at the door, not the numbers.",
       "La aguja apunta a la puerta, no a los números."))
def medidor(v):
    i = Img(18, 20)
    i.circ(8.5, 8.5, 8, "k").circ(8.5, 8.5, 6.5, "w")
    i.ret(3, 9, 4, 10, "g").ret(5, 4, 6, 5, "y").ret(11, 4, 12, 5, "o").ret(12, 9, 13, 10, "r")
    if v == 0:
        i.linha(8, 9, 13, 12, "r")
    else:
        i.linha(8, 9, 4, 13, "r").linha(10, 2, 12, 7, "k").linha(12, 7, 11, 11, "k")
    i.ret(7, 16, 10, 19, "a")
    return i


@obj("maquinas",
     V("Monta-Cargas", "Service Lift", "Montacargas de Servicio",
       "Só tem botão para descer.",
       "It only has a button to go down.",
       "Solo tiene botón para bajar.",
       "Carga máxima: 500 kg. Desce sempre com 501.",
       "Max load: 500 kg. It always goes down with 501.",
       "Carga máxima: 500 kg. Baja siempre con 501."),
     V("Grade do Elevador", "Lift Gate", "Reja del Montacargas",
       "A grade fecha sozinha quando alguém fica do lado de dentro.",
       "The gate closes by itself when someone stays inside.",
       "La reja se cierra sola cuando alguien se queda dentro.",
       "Arranhões na parte de dentro, na altura das mãos.",
       "Scratches on the inside, at hand height.",
       "Arañazos por dentro, a la altura de las manos."))
def carga(v):
    i = Img(18, 22)
    i.ret(0, 0, 17, 21, "k").ret(2, 4, 15, 19, "m")
    i.ret(3, 1, 14, 2, "a").px(8, 1, "r").px(9, 2, "r")
    if v == 0:
        i.poli([(7, 8), (10, 8), (8.5, 11)], "y")
    for x in range(3, 15, 3):
        i.ret(x, 4, x, 19, "a" if v == 1 else "k")
    i.ret(2, 20, 15, 21, "y").ret(2, 21, 15, 21, "k")
    return i


# --------------------------------------------------------- Arquivo Morto


@obj("arquivo_morto",
     V("Arquivo de Aço", "Steel Cabinet", "Archivador de Acero",
       "Quatro gavetas. A quarta abre por dentro.",
       "Four drawers. The fourth opens from the inside.",
       "Cuatro cajones. El cuarto se abre desde dentro.",
       "A chave está com quem morreu em 1994.",
       "The key is with whoever died in 1994.",
       "La llave la tiene quien murió en 1994."),
     V("Gaveta Entreaberta", "Ajar Drawer", "Cajón Entreabierto",
       "Alguém fechou. Alguém abriu de novo. Ninguém desceu.",
       "Someone closed it. Someone opened it again. Nobody came down.",
       "Alguien lo cerró. Alguien lo abrió. Nadie bajó.",
       "Das pastas sai um cheiro de chuva.",
       "The folders smell of rain.",
       "Las carpetas huelen a lluvia."))
def arquivo_aco(v):
    i = Img(14, 24)
    i.ret(0, 0, 13, 23, "k").ret(1, 1, 12, 22, "w")
    for y in (1, 7, 13, 18):
        i.ret(1, y + 4, 12, y + 4, "k").ret(5, y + 2, 8, y + 2, "a")
    if v == 1:
        i.ret(0, 7, 13, 11, "w").ret(0, 7, 0, 11, "k").ret(2, 7, 11, 8, "a").ret(4, 7, 4, 8, "y").ret(9, 7, 9, 8, "h")
    return i


@obj("arquivo_morto",
     V("Livro-Ponto", "Time Book", "Libro de Asistencia",
       "Registra entradas desde 1952. Nenhuma saída.",
       "It records entries since 1952. No exits.",
       "Registra entradas desde 1952. Ninguna salida.",
       "A última assinatura é de hoje, na sua letra.",
       "The last signature is from today, in your handwriting.",
       "La última firma es de hoy, con tu letra."),
     V("Livro Rasgado", "Torn Book", "Libro Rasgado",
       "Faltam as páginas de março. Todos os anos.",
       "The March pages are missing. Every year.",
       "Faltan las páginas de marzo. Todos los años.",
       "As páginas arrancadas foram achadas no -19.",
       "The torn pages were found on B19.",
       "Las páginas arrancadas aparecieron en el -19."))
def livro_ponto(v):
    i = Img(20, 16)
    i.ret(0, 0, 19, 15, "m").ret(1, 1, 9, 14, "w").ret(10, 1, 18, 14, "w").ret(9, 0, 10, 15, "k")
    for y in (3, 5, 7, 9, 11):
        i.ret(2, y, 8, y, "a").ret(11, y, 17, y, "a")
    i.ret(12, 12, 16, 12, "b")
    if v == 1:
        i.poli([(10, 1), (18, 1), (14, 8), (11, 14), (10, 14)], ".").ret(10, 1, 10, 14, "w")
    return i


@obj("arquivo_morto",
     V("Pasta Lacrada", "Sealed Folder", "Carpeta Sellada",
       "Lacre de cera com o selo da Vellum de 1903.",
       "Wax seal with the Vellum stamp from 1903.",
       "Sello de cera de Vellum de 1903.",
       "A empresa foi fundada em 1951.",
       "The company was founded in 1951.",
       "La empresa se fundó en 1951."),
     V("Pasta Violada", "Broken Seal Folder", "Carpeta Violada",
       "O lacre foi quebrado. Por dentro.",
       "The seal was broken. From the inside.",
       "El sello se rompió. Desde dentro.",
       "Dentro, só uma foto do prédio sem janelas.",
       "Inside, only a photo of the building with no windows.",
       "Dentro, solo una foto del edificio sin ventanas."))
def pasta_lacrada(v):
    i = Img(20, 16)
    i.ret(0, 2, 19, 15, "o").ret(0, 0, 8, 2, "o").ret(0, 5, 19, 5, "m")
    if v == 0:
        i.circ(10, 10, 2.5, "r").px(10, 10, "k")
    else:
        i.px(8, 9, "r").px(9, 11, "r").px(12, 8, "r").px(11, 12, "r").ret(9, 6, 11, 14, "k")
    return i


@obj("arquivo_morto",
     V("Crachá Antigo", "Old Badge", "Gafete Antiguo",
       "Funcionário nº 0001. A foto é a sua.",
       "Employee no. 0001. The photo is yours.",
       "Empleado n.º 0001. La foto es la tuya.",
       "Validade: indeterminada.",
       "Expires: never.",
       "Vencimiento: indefinido."),
     V("Crachá Riscado", "Scratched Badge", "Gafete Rayado",
       "Alguém riscou o rosto com uma chave.",
       "Someone scratched out the face with a key.",
       "Alguien rayó la cara con una llave.",
       "Ainda abre as catracas do subsolo.",
       "It still opens the basement turnstiles.",
       "Todavía abre los torniquetes del sótano."))
def cracha_antigo(v):
    i = Img(16, 22)
    i.ret(6, 0, 9, 3, "k").ret(0, 3, 15, 21, "a").ret(1, 4, 14, 6, "m")
    i.ret(4, 8, 11, 15, "w").circ(7.5, 10.5, 2, "m").ret(5, 13, 10, 15, "m")
    escreve(i, 2, 16, "0001", "k")
    if v == 1:
        i.linha(4, 8, 11, 15, "r").linha(11, 8, 4, 15, "r")
    return i


@obj("arquivo_morto",
     V("Fita Cassete", "Cassette Tape", "Casete",
       "Ata da reunião de 1977. Só se ouve respiração.",
       "Minutes of the 1977 meeting. Only breathing is heard.",
       "Acta de la reunión de 1977. Solo se oye respirar.",
       "No lado B, alguém chama o seu nome.",
       "On side B, someone calls your name.",
       "En la cara B, alguien dice tu nombre."),
     V("Fita Enrolada", "Tangled Tape", "Cinta Enredada",
       "A fita saiu sozinha e se enrolou na mão de quem ouvia.",
       "The tape came out by itself and wrapped around the listener's hand.",
       "La cinta salió sola y se enredó en la mano de quien escuchaba.",
       "Ainda toca, mesmo fora do gravador.",
       "It still plays, even outside the recorder.",
       "Todavía suena, incluso fuera de la grabadora."))
def fita(v):
    i = Img(22, 14)
    i.ret(0, 0, 21, 13, "k").ret(2, 2, 19, 7, "w").ret(3, 3, 18, 3, "r")
    i.circ(7, 5.5, 1.5, "k").circ(14, 5.5, 1.5, "k").ret(9, 5, 12, 6, "m")
    i.ret(5, 10, 16, 13, "a")
    if v == 1:
        i.linha(12, 13, 15, 15, "m").linha(15, 13, 20, 11, "m").px(21, 12, "m")
    return i


@obj("arquivo_morto",
     V("Lâmpada Pendurada", "Hanging Bulb", "Foco Colgante",
       "A única luz do -5. Balança sem vento.",
       "The only light on B5. It swings with no wind.",
       "La única luz del -5. Se balancea sin viento.",
       "Quando apaga, as caixas mudam de lugar.",
       "When it goes out, the boxes move.",
       "Cuando se apaga, las cajas cambian de lugar."),
     V("Lâmpada Queimada", "Dead Bulb", "Foco Fundido",
       "Queimou há anos. Ainda acende quando alguém mente.",
       "It burned out years ago. It still lights when someone lies.",
       "Se fundió hace años. Aún se enciende cuando alguien miente.",
       "Dentro do vidro há uma mariposa viva.",
       "Inside the glass there is a living moth.",
       "Dentro del vidrio hay una polilla viva."))
def lampada(v):
    i = Img(14, 22)
    i.ret(6, 0, 7, 8, "k").ret(5, 8, 8, 10, "a")
    luz = "y" if v == 0 else "w"
    i.circ(6.5, 14, 4, luz).ret(6, 12, 7, 15, "o" if v == 0 else "k")
    if v == 0:
        for x, y in [(0, 14), (13, 14), (2, 19), (11, 19), (6, 20)]:
            i.px(x, y, "y")
    else:
        i.px(5, 15, "m").px(8, 15, "m")
    return i


@obj("arquivo_morto",
     V("Carimbo \"Arquivado\"", "\"Filed\" Stamp", "Sello \"Archivado\"",
       "Carimba sozinho. Às vezes, numa pessoa.",
       "It stamps by itself. Sometimes on a person.",
       "Sella solo. A veces, a una persona.",
       "A tinta não seca nem sai.",
       "The ink never dries or washes off.",
       "La tinta no se seca ni se quita."),
     V("Almofada de Tinta", "Ink Pad", "Tampón",
       "A tinta é vermelha e tem cheiro de ferro.",
       "The ink is red and smells of iron.",
       "La tinta es roja y huele a hierro.",
       "Ninguém repõe. Nunca acaba.",
       "Nobody refills it. It never runs out.",
       "Nadie la repone. Nunca se acaba."))
def carimbo(v):
    i = Img(20, 18)
    if v == 0:
        i.circ(9.5, 3, 3, "m").ret(8, 5, 11, 10, "m").ret(3, 10, 16, 13, "k").ret(3, 14, 16, 15, "r")
        i.ret(2, 16, 17, 17, "w").ret(4, 16, 15, 16, "r")
    else:
        i.ret(0, 6, 19, 15, "k").ret(2, 8, 17, 13, "r").ret(0, 4, 19, 5, "a")
        i.px(5, 10, "o").px(12, 11, "o")
    return i


# ------------------------------------------------------------ Laboratório


@obj("laboratorio",
     V("Tanque de Vidro", "Glass Tank", "Tanque de Vidrio",
       "Líquido verde, bolhas e um crachá boiando.",
       "Green liquid, bubbles and a badge floating.",
       "Líquido verde, burbujas y un gafete flotando.",
       "Ninguém sabe a quem pertence o crachá.",
       "Nobody knows whose badge it is.",
       "Nadie sabe de quién es el gafete."),
     V("Tanque Vazio", "Empty Tank", "Tanque Vacío",
       "Estava cheio ontem. A tampa ainda está lacrada.",
       "It was full yesterday. The lid is still sealed.",
       "Ayer estaba lleno. La tapa sigue sellada.",
       "Há marcas de mão por dentro do vidro.",
       "There are handprints on the inside of the glass.",
       "Hay huellas de manos por dentro del vidrio."))
def tanque(v):
    i = Img(16, 24)
    i.ret(0, 0, 15, 2, "k").ret(0, 21, 15, 23, "k").ret(1, 3, 14, 20, "s")
    if v == 0:
        i.ret(2, 6, 13, 20, "g").px(4, 10, "w").px(10, 8, "w").px(7, 14, "w").ret(6, 16, 9, 18, "a")
    else:
        i.ret(2, 3, 13, 20, "k").ret(3, 9, 5, 12, "w").ret(10, 13, 12, 16, "w")
    return i


@obj("laboratorio",
     V("Seringa", "Syringe", "Jeringa",
       "Rótulo: \"Motivação — dose diária\".",
       "Label: \"Motivation — daily dose\".",
       "Etiqueta: \"Motivación — dosis diaria\".",
       "Foi encontrada na copa do 30º andar.",
       "It was found in the 30th floor break room.",
       "Se halló en la cocina del piso 30."),
     V("Seringa Vazia", "Empty Syringe", "Jeringa Vacía",
       "Usada. O registro diz que ninguém a retirou.",
       "Used. The log says nobody checked it out.",
       "Usada. El registro dice que nadie la retiró.",
       "Depois dela, o funcionário bateu a meta. E não voltou.",
       "After it, the employee hit the target. And didn't come back.",
       "Después de ella, el empleado cumplió la meta. Y no volvió."))
def seringa(v):
    i = Img(22, 10)
    i.ret(0, 4, 1, 5, "a").ret(2, 2, 3, 7, "k").ret(4, 4, 5, 5, "a")
    i.ret(6, 2, 16, 7, "w").ret(6, 2, 16, 2, "k").ret(6, 7, 16, 7, "k")
    if v == 0:
        i.ret(10, 3, 16, 6, "p")
    i.ret(17, 4, 17, 5, "k").ret(18, 4, 21, 4, "a")
    return i


@obj("laboratorio",
     V("Prancheta de Testes", "Test Clipboard", "Tablilla de Pruebas",
       "Cobaia: \"funcionário\". Resultado: \"produtivo\".",
       "Subject: \"employee\". Result: \"productive\".",
       "Sujeto: \"empleado\". Resultado: \"productivo\".",
       "Assinado pelo RH e por alguém sem nome.",
       "Signed by HR and by someone with no name.",
       "Firmado por RR. HH. y por alguien sin nombre."),
     V("Prancheta Rasurada", "Erased Clipboard", "Tablilla Borrada",
       "O resultado foi apagado tantas vezes que o papel furou.",
       "The result was erased so many times the paper tore.",
       "El resultado se borró tantas veces que el papel se rompió.",
       "Pelo furo, dá para ver o seu crachá.",
       "Through the hole, you can see your badge.",
       "Por el agujero se ve tu gafete."))
def prancheta_testes(v):
    i = Img(16, 22)
    i.ret(0, 2, 15, 21, "m").ret(1, 4, 14, 20, "w").ret(5, 0, 10, 3, "k")
    for y in (6, 9, 12):
        i.ret(3, y, 4, y + 1, "g" if y != 12 else "r").ret(6, y, 12, y, "a")
    if v == 0:
        i.ret(3, 16, 12, 17, "p")
    else:
        i.ret(4, 15, 11, 18, "a").ret(6, 16, 9, 17, ".")
    return i


@obj("laboratorio",
     V("Bico de Bunsen", "Bunsen Burner", "Mechero Bunsen",
       "A chama é azul por fora e preta no meio.",
       "The flame is blue outside and black in the middle.",
       "La llama es azul por fuera y negra por dentro.",
       "Ninguém ligou o gás. O gás nem existe aqui.",
       "Nobody turned on the gas. There is no gas here.",
       "Nadie abrió el gas. Aquí ni hay gas."),
     V("Bico Apagado", "Burner Off", "Mechero Apagado",
       "Apagou no instante em que você entrou.",
       "It went out the moment you walked in.",
       "Se apagó en cuanto entraste.",
       "O tubo de borracha está mordido.",
       "The rubber hose has bite marks.",
       "La manguera de goma está mordida."))
def bunsen(v):
    i = Img(16, 22)
    i.ret(6, 9, 9, 19, "a").ret(2, 19, 13, 21, "k").ret(9, 15, 15, 16, "y")
    if v == 0:
        i.poli([(7.5, 0), (11, 8), (4, 8)], "b").poli([(7.5, 3), (9, 8), (6, 8)], "k")
    else:
        i.px(7, 7, "a").px(8, 5, "a").px(7, 3, "a").ret(13, 15, 15, 16, "m")
    return i


@obj("laboratorio",
     V("Máscara de Gás", "Gas Mask", "Máscara de Gas",
       "Tamanho único. Cabe em todo mundo. Até demais.",
       "One size. It fits everyone. A little too well.",
       "Talla única. Le queda a todos. Demasiado bien.",
       "O filtro está entupido de purpurina da festa de fim de ano.",
       "The filter is clogged with glitter from the year-end party.",
       "El filtro está tapado de purpurina de la fiesta de fin de año."),
     V("Máscara Embaçada", "Fogged Mask", "Máscara Empañada",
       "Embaça por dentro, sem ninguém usando.",
       "It fogs up inside, with nobody wearing it.",
       "Se empaña por dentro, sin que nadie la use.",
       "Pendurada no gancho, ela respira.",
       "Hanging on its hook, it breathes.",
       "Colgada del gancho, respira."))
def mascara(v):
    i = Img(20, 20)
    i.elipse(9.5, 8, 8, 7, "k").circ(5.5, 7, 2.5, "s" if v == 0 else "w").circ(13.5, 7, 2.5, "s" if v == 0 else "w")
    i.circ(9.5, 15, 3.5, "a").ret(8, 14, 11, 17, "k").ret(9, 15, 10, 16, "a")
    i.ret(0, 6, 1, 8, "m").ret(18, 6, 19, 8, "m")
    return i


@obj("laboratorio",
     V("Cérebro em Gráfico", "Brain Chart", "Gráfico Cerebral",
       "Pico de atividade às 9h. Nenhum depois das 18h.",
       "Activity peaks at 9 a.m. None after 6 p.m.",
       "Pico de actividad a las 9. Ninguno después de las 18.",
       "O paciente é o prédio.",
       "The patient is the building.",
       "El paciente es el edificio."),
     V("Linha Reta", "Flatline", "Línea Plana",
       "O monitor mostra uma linha reta. A pessoa ainda trabalha.",
       "The monitor shows a flatline. The person is still working.",
       "El monitor muestra una línea plana. La persona sigue trabajando.",
       "Bateu a meta do trimestre mesmo assim.",
       "Hit the quarterly target anyway.",
       "Cumplió la meta del trimestre de todos modos."))
def grafico_cerebro(v):
    i = Img(22, 16)
    i.ret(0, 0, 21, 15, "k").ret(1, 1, 20, 12, "b")
    if v == 0:
        pts = [(2, 8), (5, 8), (6, 3), (8, 11), (9, 6), (11, 8), (14, 8), (15, 4), (16, 10), (17, 8), (19, 8)]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            i.linha(x0, y0, x1, y1, "g")
    else:
        i.ret(2, 8, 19, 8, "r")
    i.ret(3, 13, 6, 14, "a").ret(15, 13, 18, 14, "r")
    return i


@obj("laboratorio",
     V("Jaleco", "Lab Coat", "Bata",
       "Bordado no bolso: o seu nome, com a grafia de antes de você nascer.",
       "Embroidered on the pocket: your name, spelled as before you were born.",
       "Bordado en el bolsillo: tu nombre, con la grafía de antes de que nacieras.",
       "Cheira ao perfume da sua mãe.",
       "It smells of your mother's perfume.",
       "Huele al perfume de tu madre."),
     V("Jaleco Manchado", "Stained Coat", "Bata Manchada",
       "A mancha tem o formato do 20º subsolo na planta.",
       "The stain has the shape of the 20th basement on the floor plan.",
       "La mancha tiene la forma del sótano 20 en el plano.",
       "Já foi lavado 300 vezes.",
       "It has been washed 300 times.",
       "Ya lo lavaron 300 veces."))
def jaleco(v):
    i = Img(20, 22)
    i.ret(9, 0, 10, 2, "k").poli([(4, 2), (15, 2), (19, 9), (17, 10), (16, 7), (16, 21), (3, 21), (3, 7), (2, 10), (0, 9)], "w")
    i.poli([(7, 2), (12, 2), (9.5, 8)], "s").ret(9, 8, 10, 21, "a")
    i.ret(4, 12, 7, 13, "a").ret(12, 12, 15, 15, "a").ret(12, 12, 15, 12, "b")
    if v == 1:
        i.ret(4, 16, 7, 19, "r").px(5, 15, "r").px(8, 18, "r").px(6, 20, "r")
    return i


# ---------------------------------------------------------------- O Fundo


@obj("fundo",
     V("Olho na Parede", "Eye in the Wall", "Ojo en la Pared",
       "A parede do -17 pisca quando você não está olhando.",
       "The B17 wall blinks when you are not looking.",
       "La pared del -17 parpadea cuando no miras.",
       "Avaliação de desempenho: contínua.",
       "Performance review: ongoing.",
       "Evaluación de desempeño: continua."),
     V("Olho Fechado", "Closed Eye", "Ojo Cerrado",
       "Está dormindo. Não faça barulho com os cubículos.",
       "It is asleep. Don't make noise with the cubicles.",
       "Está dormido. No hagas ruido con los cubículos.",
       "Fechou quando o último gerente desceu.",
       "It closed when the last manager came down.",
       "Se cerró cuando bajó el último gerente."))
def olho(v):
    i = Img(22, 16)
    i.ret(0, 0, 21, 15, "k")
    if v == 0:
        i.elipse(10.5, 7.5, 9, 5, "w").circ(10.5, 7.5, 3.5, "r").circ(10.5, 7.5, 1.5, "k")
        i.px(12, 6, "w")
    else:
        i.linha(2, 7, 19, 7, "r").linha(2, 7, 10, 10, "r").linha(10, 10, 19, 7, "r")
        for x in (5, 9, 13, 17):
            i.linha(x, 9, x - 1, 12, "r")
    return i


@obj("fundo",
     V("Mesa Vazia", "Empty Desk", "Escritorio Vacío",
       "Uma mesa no fundo do prédio, com o computador ligado.",
       "A desk at the bottom of the building, computer on.",
       "Un escritorio en el fondo del edificio, con la computadora encendida.",
       "A cadeira ainda está girando.",
       "The chair is still spinning.",
       "La silla todavía gira."),
     V("Sua Mesa", "Your Desk", "Tu Escritorio",
       "As suas fotos, a sua caneca, o seu post-it.",
       "Your photos, your mug, your sticky note.",
       "Tus fotos, tu taza, tu pósit.",
       "Você nunca esteve aqui antes.",
       "You have never been here before.",
       "Nunca estuviste aquí antes."))
def mesa_vazia(v):
    i = Img(22, 18)
    i.ret(0, 9, 21, 10, "m").ret(1, 11, 2, 17, "m").ret(19, 11, 20, 17, "m")
    i.ret(7, 1, 16, 7, "k").ret(8, 2, 15, 6, "s").ret(11, 8, 12, 8, "k")
    if v == 1:
        i.ret(2, 5, 4, 8, "w").ret(2, 4, 4, 4, "r").ret(17, 6, 19, 8, "y").ret(9, 3, 11, 4, "g")
    return i


@obj("fundo",
     V("Mãos no Vidro", "Hands on Glass", "Manos en el Vidrio",
       "Do outro lado do vidro do -18 não há sala.",
       "On the other side of the B18 glass there is no room.",
       "Al otro lado del vidrio del -18 no hay sala.",
       "As marcas são de dentro para fora.",
       "The prints are from the inside out.",
       "Las marcas son de dentro hacia fuera."),
     V("Vidro Embaçado", "Fogged Glass", "Vidrio Empañado",
       "Alguém escreveu \"desce\" com o dedo.",
       "Someone wrote \"down\" with a finger.",
       "Alguien escribió \"baja\" con el dedo.",
       "A letra é a do seu chefe.",
       "It's your boss's handwriting.",
       "La letra es la de tu jefe."))
def maos_vidro(v):
    i = Img(22, 20)
    i.ret(0, 0, 21, 19, "k").ret(1, 1, 20, 18, "s" if v == 0 else "w")
    def mao(x, y, c):
        i.ret(x, y + 4, x + 4, y + 8, c)
        for d in range(4):
            i.ret(x + d + (d > 1), y + (1 if d in (0, 3) else 0), x + d + (d > 1), y + 3, c)
        i.px(x - 1, y + 5, c)
    if v == 0:
        mao(4, 4, "w")
        mao(13, 7, "w")
    else:
        mao(9, 4, "a")
        i.linha(4, 15, 17, 15, "a")
    return i


@obj("fundo",
     V("Escada para Baixo", "Stairs Down", "Escalera Abajo",
       "Placa: \"-21\". O subsolo só tem 20.",
       "Sign: \"B21\". The basement only has 20.",
       "Cartel: \"-21\". El sótano solo tiene 20.",
       "Os degraus estão quentes.",
       "The steps are warm.",
       "Los escalones están calientes."),
     V("Escada Bloqueada", "Blocked Stairs", "Escalera Bloqueada",
       "Bloqueada com mesas de escritório. Por baixo.",
       "Blocked with office desks. From below.",
       "Bloqueada con escritorios. Desde abajo.",
       "Alguém empurra as mesas, devagar.",
       "Someone is pushing the desks, slowly.",
       "Alguien empuja los escritorios, despacio."))
def escada_baixo(v):
    i = Img(22, 20)
    i.ret(0, 0, 21, 19, "k")
    for k in range(6):
        i.ret(k * 3, 4 + k * 3, 21, 5 + k * 3, "a")
    if v == 0:
        i.ret(15, 0, 21, 2, "r")
    else:
        i.ret(4, 2, 14, 4, "m").ret(5, 5, 6, 9, "m").ret(12, 5, 13, 9, "m").ret(8, 9, 19, 11, "m")
    return i


@obj("fundo",
     V("Relógio Derretido", "Melted Clock", "Reloj Derretido",
       "No fundo, o expediente não acaba. O relógio desistiu.",
       "At the bottom, the workday never ends. The clock gave up.",
       "En el fondo, la jornada no termina. El reloj se rindió.",
       "Os ponteiros apontam para baixo.",
       "The hands point down.",
       "Las agujas apuntan hacia abajo."),
     V("Relógio Sem Horas", "Clock Without Hours", "Reloj sin Horas",
       "Os ponteiros foram encontrados no seu bolso.",
       "The hands were found in your pocket.",
       "Las agujas aparecieron en tu bolsillo.",
       "Ainda faz tique-taque.",
       "It still ticks.",
       "Todavía hace tictac."))
def relogio_derretido(v):
    i = Img(20, 22)
    i.circ(9.5, 8.5, 8, "w").circ(9.5, 8.5, 8, "k", cheio=False)
    if v == 0:
        i.poli([(3, 13), (16, 13), (13, 20), (11, 17), (9, 21), (7, 16)], "w").ret(9, 9, 10, 18, "k").linha(10, 9, 13, 14, "k")
    else:
        for x, y in [(9, 1), (17, 8), (9, 16), (2, 8)]:
            i.px(x, y, "k").px(x + 1, y, "k")
        i.px(9, 8, "r").px(10, 9, "r")
    i.ret(8, 0, 11, 0, "a")
    return i


@obj("fundo",
     V("Raiz no Concreto", "Root in Concrete", "Raíz en el Concreto",
       "Atravessou o piso do -20. Não há árvore em cima.",
       "It broke through the B20 floor. There is no tree above.",
       "Atravesó el piso del -20. No hay árbol arriba.",
       "Ela cresce na direção da sala da diretoria.",
       "It grows toward the boardroom.",
       "Crece hacia la sala de dirección."),
     V("Raiz Vermelha", "Red Root", "Raíz Roja",
       "Cortaram um pedaço. Sangrou.",
       "They cut off a piece. It bled.",
       "Cortaron un pedazo. Sangró.",
       "No dia seguinte, a raiz tinha um crachá.",
       "The next day, the root had a badge.",
       "Al día siguiente, la raíz tenía un gafete."))
def raiz(v):
    i = Img(20, 22)
    i.ret(0, 16, 19, 21, "a").ret(0, 16, 19, 16, "k")
    cor = "m" if v == 0 else "r"
    i.linha(9, 21, 9, 4, cor).linha(10, 21, 10, 6, cor).linha(9, 10, 4, 3, cor).linha(10, 8, 16, 1, cor)
    i.linha(9, 13, 2, 11, cor).linha(10, 12, 17, 10, cor).linha(16, 1, 18, 0, cor)
    i.linha(7, 16, 11, 19, "k").linha(12, 16, 9, 20, "k")
    return i


@obj("fundo",
     V("Telefone Tocando", "Ringing Phone", "Teléfono Sonando",
       "Ramal 0000. Toca no -20 desde 1951.",
       "Extension 0000. It has been ringing on B20 since 1951.",
       "Extensión 0000. Suena en el -20 desde 1951.",
       "Quem atende ouve a própria voz pedindo ajuda.",
       "Whoever answers hears their own voice asking for help.",
       "Quien contesta oye su propia voz pidiendo ayuda."),
     V("Fone Fora do Gancho", "Phone off the Hook", "Teléfono Descolgado",
       "Alguém atendeu e largou o fone.",
       "Someone answered and dropped the receiver.",
       "Alguien contestó y soltó el auricular.",
       "Do fone ainda sai uma respiração.",
       "Breathing still comes from the receiver.",
       "Del auricular todavía sale una respiración."))
def telefone(v):
    i = Img(20, 18)
    i.ret(1, 8, 18, 17, "r").ret(5, 10, 14, 15, "k")
    for y in (11, 13):
        for x in (6, 9, 12):
            i.px(x, y, "w")
    if v == 0:
        i.ret(0, 4, 19, 6, "k").ret(0, 3, 3, 7, "k").ret(16, 3, 19, 7, "k")
        for x, y in [(1, 1), (18, 1), (4, 0), (15, 0)]:
            i.px(x, y, "y")
    else:
        i.ret(0, 7, 2, 8, "k").ret(14, 0, 19, 2, "k").ret(14, 0, 15, 4, "k").ret(18, 0, 19, 4, "k").linha(2, 7, 14, 3, "a")
    return i


@obj("fundo",
     V("Cadeira do Fundo", "Chair at the Bottom", "Silla del Fondo",
       "A última cadeira do prédio. Está esperando alguém.",
       "The last chair in the building. It's waiting for someone.",
       "La última silla del edificio. Está esperando a alguien.",
       "O encosto tem a marca das suas costas.",
       "The backrest has the shape of your back.",
       "El respaldo tiene la forma de tu espalda."),
     V("Cadeira Acorrentada", "Chained Chair", "Silla Encadenada",
       "Presa ao chão com correntes. Ainda assim, mudou de lugar.",
       "Chained to the floor. It moved anyway.",
       "Encadenada al suelo. Aun así, cambió de lugar.",
       "As correntes foram compradas pelo almoxarifado em 1951.",
       "The chains were bought by the stockroom in 1951.",
       "Las cadenas las compró el almacén en 1951."))
def cadeira_fundo(v):
    i = Img(18, 22)
    i.ret(4, 0, 13, 10, "r").ret(5, 1, 12, 9, "k").ret(2, 11, 15, 13, "r")
    i.ret(8, 14, 9, 17, "a").ret(3, 18, 14, 19, "a").px(3, 20, "k").px(14, 20, "k").px(8, 20, "k")
    if v == 1:
        i.linha(0, 21, 4, 18, "w").linha(17, 21, 13, 18, "w").ret(0, 21, 17, 21, "w")
    return i


@obj("fundo",
     V("Cartão de Ponto Final", "Final Time Card", "Tarjeta de Salida Final",
       "Entrada registrada. Saída: \"—\".",
       "Clock-in recorded. Clock-out: \"—\".",
       "Entrada registrada. Salida: \"—\".",
       "O relógio de ponto do -20 só aceita entrada.",
       "The B20 time clock only accepts clock-ins.",
       "El reloj del -20 solo acepta entradas."),
     V("Cartão Perfurado", "Punched Card", "Tarjeta Perforada",
       "Perfurado tantas vezes que virou renda.",
       "Punched so many times it turned to lace.",
       "Perforada tantas veces que quedó como encaje.",
       "Cada furo é um dia. São 40 anos de furos.",
       "Each hole is a day. That's 40 years of holes.",
       "Cada agujero es un día. Son 40 años de agujeros."))
def cartao_ponto(v):
    i = Img(14, 22)
    i.ret(0, 0, 13, 21, "a").ret(0, 0, 13, 2, "r")
    if v == 0:
        escreve(i, 2, 5, "8:00", "k", 3)
        i.ret(2, 12, 11, 12, "k").ret(4, 16, 9, 16, "k")
    else:
        for y in range(4, 20, 2):
            for x in range(1 + (y // 2) % 2, 13, 2):
                i.px(x, y, ".")
    return i
