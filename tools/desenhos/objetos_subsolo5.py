"""Objetos do subsolo, parte 5: só coisas que não existem nos andares de cima."""
from registro import Img, V, obj, escreve

# ------------------------------------------------------- Casa de Máquinas


@obj("maquinas",
     V("Compressor", "Compressor", "Compresor",
       "Comprime o ar do prédio inteiro. Por isso falta ar no 40º.",
       "It compresses the whole building's air. That's why the 40th is short of breath.",
       "Comprime el aire de todo el edificio. Por eso falta aire en el piso 40.",
       "Às vezes solta um suspiro longo.",
       "Sometimes it lets out a long sigh.",
       "A veces suelta un largo suspiro."),
     V("Compressor Vazando", "Leaking Compressor", "Compresor con Fuga",
       "O vazamento assobia uma música de elevador.",
       "The leak whistles elevator music.",
       "La fuga silba música de ascensor.",
       "Desafinada no mesmo ponto toda vez.",
       "Off-key at the same note every time.",
       "Desafinada en la misma nota cada vez."))
def compressor(v):
    i = Img(22, 16)
    i.elipse(10, 9, 9, 5, "r").ret(1, 14, 20, 15, "k").ret(3, 13, 4, 14, "k").ret(16, 13, 17, 14, "k")
    i.ret(8, 0, 12, 3, "k").circ(10, 2, 2, "w").px(10, 1, "r")
    if v == 1:
        i.px(20, 6, "w").px(21, 5, "w").px(20, 3, "w")
    return i


@obj("maquinas",
     V("Alavanca", "Lever", "Palanca",
       "Duas posições: \"subir\" e \"descer\". Só a segunda funciona.",
       "Two positions: \"up\" and \"down\". Only the second works.",
       "Dos posiciones: \"subir\" y \"bajar\". Solo funciona la segunda.",
       "Puxada para baixo desde 1951.",
       "Pulled down since 1951.",
       "Bajada desde 1951."),
     V("Alavanca Presa", "Stuck Lever", "Palanca Trabada",
       "Presa no meio. O prédio parou entre dois andares.",
       "Stuck halfway. The building stopped between two floors.",
       "Trabada a la mitad. El edificio quedó entre dos pisos.",
       "Ninguém percebeu, menos você.",
       "Nobody noticed but you.",
       "Nadie se dio cuenta, salvo tú."))
def alavanca(v):
    i = Img(16, 22)
    i.ret(2, 8, 13, 21, "k").ret(4, 10, 11, 19, "a").ret(7, 10, 8, 19, "k")
    if v == 0:
        i.linha(7, 17, 3, 2, "y").linha(8, 17, 4, 2, "y").circ(3.5, 1.5, 1.5, "r")
    else:
        i.ret(7, 1, 8, 15, "y").circ(7.5, 1, 1.5, "r")
    return i


@obj("maquinas",
     V("Termostato", "Thermostat", "Termostato",
       "Travado em 23 graus. O prédio decide o resto.",
       "Locked at 23 degrees. The building decides the rest.",
       "Trabado en 23 grados. El edificio decide el resto.",
       "Quem mexe recebe um e-mail da diretoria.",
       "Whoever touches it gets an email from the board.",
       "Quien lo toca recibe un correo de dirección."),
     V("Termostato no Máximo", "Thermostat Maxed", "Termostato al Máximo",
       "Girado até o fim. Do lado de dentro.",
       "Turned all the way up. From the inside.",
       "Girado al máximo. Desde dentro.",
       "No -4, o suor escorre pelas paredes.",
       "On B4, sweat runs down the walls.",
       "En el -4, el sudor corre por las paredes."))
def termostato(v):
    i = Img(18, 22)
    i.ret(0, 0, 17, 21, "w").circ(8.5, 9, 6, "k").circ(8.5, 9, 4.5, "a")
    escreve(i, 5, 7, "23" if v == 0 else "99", "r" if v == 1 else "k")
    i.ret(4, 17, 13, 18, "k")
    return i


@obj("maquinas",
     V("Tampa de Bueiro", "Manhole Cover", "Tapa de Alcantarilla",
       "Com o logo da Vellum. Na rua não há bueiro assim.",
       "With the Vellum logo. There's no such manhole on the street.",
       "Con el logo de Vellum. En la calle no hay ninguna así.",
       "Por baixo, ouve-se teclado.",
       "From underneath, you hear typing.",
       "Por debajo se oye teclear."),
     V("Bueiro Aberto", "Open Manhole", "Alcantarilla Abierta",
       "Aberto. Uma escada de mão desce até onde a luz não vai.",
       "Open. A ladder goes down to where light doesn't reach.",
       "Abierta. Una escalera baja hasta donde no llega la luz.",
       "Do fundo, sobe cheiro de café.",
       "From the bottom rises the smell of coffee.",
       "Del fondo sube olor a café."))
def bueiro(v):
    i = Img(22, 18)
    if v == 0:
        i.elipse(10.5, 8.5, 10, 8, "k").elipse(10.5, 8.5, 8, 6, "a")
        for y in range(4, 14, 3):
            i.ret(4, y, 17, y, "k")
        i.circ(10.5, 8.5, 2, "r")
    else:
        i.elipse(10.5, 8.5, 10, 8, "a").elipse(10.5, 8.5, 8, 6, "k")
        for y in range(4, 16, 3):
            i.ret(8, y, 13, y, "m")
        i.ret(8, 3, 8, 15, "m").ret(13, 3, 13, 15, "m")
    return i


@obj("maquinas",
     V("Corrente com Gancho", "Chain Hoist", "Cadena con Gancho",
       "Pendurada no teto. Balança sozinha às segundas.",
       "Hanging from the ceiling. It swings by itself on Mondays.",
       "Colgada del techo. Se balancea sola los lunes.",
       "Capacidade: uma pessoa.",
       "Capacity: one person.",
       "Capacidad: una persona."),
     V("Gancho Vazio", "Empty Hook", "Gancho Vacío",
       "Ontem tinha algo pendurado. A corrente ainda está esticada.",
       "Yesterday something was hanging. The chain is still taut.",
       "Ayer había algo colgado. La cadena sigue tensa.",
       "O chão embaixo foi lavado.",
       "The floor beneath was washed.",
       "El suelo de abajo fue lavado."))
def corrente(v):
    i = Img(14, 24)
    i.ret(0, 0, 13, 1, "k")
    for y in range(2, 15, 3):
        i.borda(5, y, 8, y + 2, "a")
    i.ret(6, 15, 7, 18, "a").linha(7, 18, 9, 21, "a").linha(9, 21, 6, 23, "a").linha(6, 23, 4, 21, "a")
    if v == 0:
        i.ret(2, 20, 11, 23, "m")
        i.ret(6, 15, 7, 18, "a")
    return i


@obj("maquinas",
     V("Mangueira de Incêndio", "Fire Hose", "Manguera de Incendio",
       "Enrolada com perfeição. Nunca foi testada.",
       "Coiled perfectly. Never tested.",
       "Enrollada a la perfección. Nunca se probó.",
       "Se abrir, sai papel picado.",
       "If opened, shredded paper comes out.",
       "Si se abre, sale papel picado."),
     V("Mangueira Solta", "Loose Hose", "Manguera Suelta",
       "Desenrolada até a porta do -3. Ninguém viu fogo.",
       "Unrolled to the B3 door. Nobody saw any fire.",
       "Desenrollada hasta la puerta del -3. Nadie vio fuego.",
       "A ponta está molhada de algo vermelho.",
       "The nozzle is wet with something red.",
       "La punta está mojada de algo rojo."))
def mangueira(v):
    i = Img(22, 20)
    i.ret(0, 0, 21, 19, "r").ret(1, 1, 20, 18, "k")
    if v == 0:
        for r in (7, 5, 3):
            i.circ(10.5, 9.5, r, "w", cheio=False)
        i.ret(16, 14, 19, 16, "a")
    else:
        i.linha(10, 3, 3, 15, "w").linha(3, 15, 18, 16, "w").ret(17, 15, 20, 17, "a").px(20, 18, "r")
    return i


@obj("maquinas",
     V("Grade do Duto", "Vent Grille", "Rejilla del Ducto",
       "O duto liga o -2 à sala da diretoria.",
       "The duct connects B2 to the boardroom.",
       "El ducto une el -2 con la sala de dirección.",
       "Às vezes passam vozes. Às vezes, passos.",
       "Sometimes voices pass through. Sometimes, footsteps.",
       "A veces pasan voces. A veces, pasos."),
     V("Grade Solta", "Loose Grille", "Rejilla Suelta",
       "Os parafusos foram tirados por dentro.",
       "The screws were removed from inside.",
       "Los tornillos se quitaron desde dentro.",
       "Dentro do duto, um sapato social.",
       "Inside the duct, a dress shoe.",
       "Dentro del ducto, un zapato de vestir."))
def duto(v):
    i = Img(22, 16)
    i.ret(0, 0, 21, 15, "a").ret(2, 2, 19, 13, "k")
    if v == 0:
        for y in range(3, 13, 2):
            i.ret(3, y, 18, y, "w")
    else:
        i.ret(7, 9, 12, 11, "m").ret(10, 8, 12, 9, "m")
        for y in range(3, 7, 2):
            i.ret(3, y, 18, y, "w")
    for x, y in [(1, 1), (20, 1), (1, 14), (20, 14)]:
        i.px(x, y, "k" if v == 0 else "a")
    return i


# --------------------------------------------------------- Arquivo Morto


@obj("arquivo_morto",
     V("Disquete", "Floppy Disk", "Disquete",
       "Etiqueta: \"backup da alma — não formatar\".",
       "Label: \"soul backup — do not format\".",
       "Etiqueta: \"copia del alma — no formatear\".",
       "Ainda tem espaço livre: 1 kB.",
       "It still has free space: 1 KB.",
       "Todavía tiene espacio libre: 1 kB."),
     V("Disquete Partido", "Snapped Floppy", "Disquete Partido",
       "Partido ao meio. Os dados vazaram para a mesa.",
       "Snapped in half. The data leaked onto the desk.",
       "Partido al medio. Los datos se derramaron en la mesa.",
       "A mesa agora lembra de 1989.",
       "The desk now remembers 1989.",
       "La mesa ahora recuerda 1989."))
def disquete(v):
    i = Img(20, 20)
    i.ret(0, 0, 19, 19, "b").ret(19, 0, 19, 1, ".").ret(4, 0, 14, 6, "a").ret(11, 1, 13, 5, "k")
    i.ret(3, 10, 16, 19, "w").ret(5, 12, 14, 12, "k").ret(5, 14, 12, 14, "k")
    if v == 1:
        i.linha(0, 9, 19, 11, ".").linha(0, 10, 19, 12, ".")
    return i


@obj("arquivo_morto",
     V("Mimeógrafo", "Mimeograph", "Mimeógrafo",
       "Imprime circulares de 1963. Com a data de amanhã.",
       "It prints 1963 memos. With tomorrow's date.",
       "Imprime circulares de 1963. Con la fecha de mañana.",
       "O cheiro de álcool dá sono em quem lê.",
       "The alcohol smell puts readers to sleep.",
       "El olor a alcohol da sueño a quien lee."),
     V("Mimeógrafo Roxo", "Purple Mimeograph", "Mimeógrafo Morado",
       "A tinta roxa escorre das cópias como suor.",
       "The purple ink runs off the copies like sweat.",
       "La tinta morada corre por las copias como sudor.",
       "Todas as cópias dizem \"compareça ao -20\".",
       "Every copy says \"report to B20\".",
       "Todas las copias dicen \"preséntese en el -20\"."))
def mimeografo(v):
    i = Img(22, 18)
    i.ret(1, 6, 20, 15, "k").circ(10.5, 9, 4, "a").circ(10.5, 9, 1.5, "k").ret(18, 8, 21, 9, "a")
    i.ret(3, 0, 12, 6, "w").ret(0, 15, 21, 17, "m")
    for y in (2, 4):
        i.ret(4, y, 11, y, "p")
    if v == 1:
        i.ret(3, 6, 12, 7, "p").px(5, 8, "p").px(9, 7, "p")
    return i


@obj("arquivo_morto",
     V("Retroprojetor", "Overhead Projector", "Retroproyector",
       "Projeta a mesma transparência: o organograma de 1951.",
       "It projects the same slide: the 1951 org chart.",
       "Proyecta la misma transparencia: el organigrama de 1951.",
       "No último quadradinho, o seu nome.",
       "In the last little box, your name.",
       "En el último cuadrito, tu nombre."),
     V("Retroprojetor Aceso", "Projector On", "Retroproyector Encendido",
       "Ligado sem tomada. A lâmpada esquenta a sala.",
       "On without a plug. The bulb warms the room.",
       "Encendido sin enchufe. La lámpara calienta la sala.",
       "Projeta sombras de mãos que não estão lá.",
       "It projects shadows of hands that aren't there.",
       "Proyecta sombras de manos que no están."))
def retroprojetor(v):
    i = Img(20, 22)
    i.ret(1, 14, 18, 21, "k").ret(3, 13, 16, 14, "w").ret(9, 3, 10, 13, "k").ret(6, 0, 13, 3, "k")
    if v == 1:
        i.poli([(13, 1), (19, 0), (19, 8)], "y").ret(4, 13, 15, 13, "y")
    return i


@obj("arquivo_morto",
     V("Tira de Negativos", "Film Negatives", "Tira de Negativos",
       "Revelados, mostram o arquivo vazio. No negativo, está cheio de gente.",
       "Developed, they show the empty archive. On the negative, it's full of people.",
       "Reveladas, muestran el archivo vacío. En el negativo, está lleno de gente.",
       "A gente do negativo olha para a câmera.",
       "The people in the negative look at the camera.",
       "La gente del negativo mira a la cámara."),
     V("Negativo Queimado", "Burnt Negative", "Negativo Quemado",
       "Queimado num só quadro. O resto está intacto.",
       "Burnt on one frame only. The rest is intact.",
       "Quemado en un solo cuadro. El resto está intacto.",
       "O quadro queimado era o seu retrato de admissão.",
       "The burnt frame was your hiring photo.",
       "El cuadro quemado era tu foto de ingreso."))
def negativos(v):
    i = Img(24, 12)
    i.ret(0, 0, 23, 11, "m")
    for x in range(1, 24, 3):
        i.px(x, 1, "k").px(x, 10, "k")
    for k, x in enumerate((1, 9, 17)):
        i.ret(x, 3, x + 5, 8, "o").circ(x + 2.5, 5, 1, "k")
        if v == 1 and k == 1:
            i.ret(x, 3, x + 5, 8, "k").px(x + 2, 4, "r").px(x + 4, 7, "y")
    return i


@obj("arquivo_morto",
     V("Pasta AZ", "Lever Arch File", "Bibliorato",
       "Lombada: \"Acidentes de Trabalho — 0\".",
       "Spine: \"Work Accidents — 0\".",
       "Lomo: \"Accidentes de Trabajo — 0\".",
       "Está cheia até não fechar.",
       "It's so full it won't close.",
       "Está tan llena que no cierra."),
     V("Pasta AZ Vazia", "Empty Arch File", "Bibliorato Vacío",
       "Lombada: \"Saídas\". Vazia.",
       "Spine: \"Departures\". Empty.",
       "Lomo: \"Salidas\". Vacío.",
       "As argolas estão apertadas como se segurassem algo.",
       "The rings are clenched as if holding something.",
       "Las argollas aprietan como si sujetaran algo."))
def pasta_az(v):
    i = Img(14, 24)
    i.ret(0, 0, 13, 23, "g" if v == 0 else "k").ret(2, 2, 11, 9, "w").ret(3, 4, 10, 4, "k").ret(3, 6, 8, 6, "k")
    i.circ(6.5, 16, 2.5, "w").circ(6.5, 16, 1, "k")
    if v == 0:
        i.ret(13, 1, 13, 22, "w")
    return i


@obj("arquivo_morto",
     V("Troféu Empoeirado", "Dusty Trophy", "Trofeo Polvoriento",
       "\"Departamento do Ano, 1958\". O departamento não existe.",
       "\"Department of the Year, 1958\". The department doesn't exist.",
       "\"Departamento del Año, 1958\". El departamento no existe.",
       "A poeira tem marcas de dedos recentes.",
       "The dust has fresh fingerprints.",
       "El polvo tiene huellas recientes."),
     V("Troféu Quebrado", "Broken Trophy", "Trofeo Roto",
       "A estatueta de cima sumiu. Ficou só o pé.",
       "The figure on top is gone. Only the foot remains.",
       "La figura de arriba desapareció. Solo quedó el pie.",
       "Foi vista no -17, de pé num canto.",
       "It was seen on B17, standing in a corner.",
       "La vieron en el -17, de pie en un rincón."))
def trofeu(v):
    i = Img(18, 24)
    i.ret(3, 19, 14, 23, "m").ret(5, 17, 12, 18, "y").ret(7, 13, 10, 16, "y")
    i.poli([(2, 3), (15, 3), (12, 12), (5, 12)], "y").ret(0, 4, 2, 8, "y").ret(15, 4, 17, 8, "y")
    if v == 0:
        i.circ(8.5, 1, 1.2, "y").ret(5, 20, 12, 21, "a")
    else:
        i.ret(8, 1, 9, 2, "y").ret(0, 4, 1, 8, ".")
    return i


@obj("arquivo_morto",
     V("Caixa de Sugestões", "Suggestion Box", "Buzón de Sugerencias",
       "Lacrada desde 1971. Ainda recebe papéis.",
       "Sealed since 1971. It still receives papers.",
       "Sellada desde 1971. Todavía recibe papeles.",
       "Todas as sugestões dizem \"socorro\".",
       "Every suggestion says \"help\".",
       "Todas las sugerencias dicen \"auxilio\"."),
     V("Sugestões Respondidas", "Answered Suggestions", "Sugerencias Respondidas",
       "Alguém respondeu cada uma. Com o mesmo carimbo.",
       "Someone answered each one. With the same stamp.",
       "Alguien respondió cada una. Con el mismo sello.",
       "O carimbo diz: \"desça\".",
       "The stamp says: \"go down\".",
       "El sello dice: \"baja\"."))
def sugestoes(v):
    i = Img(18, 22)
    i.ret(1, 6, 16, 21, "b").ret(0, 5, 17, 6, "k").ret(5, 8, 12, 9, "k")
    escreve(i, 7, 12, "?", "w")
    if v == 0:
        i.ret(6, 2, 11, 7, "w")
    else:
        i.ret(2, 0, 7, 4, "w").ret(10, 1, 15, 4, "w").circ(4.5, 2, 1, "r").circ(12.5, 2.5, 1, "r")
    return i


@obj("arquivo_morto",
     V("Placa de Homenagem", "Memorial Plaque", "Placa Conmemorativa",
       "\"Aos que deram tudo à empresa.\" Sem nomes.",
       "\"To those who gave everything to the company.\" No names.",
       "\"A quienes lo dieron todo por la empresa.\" Sin nombres.",
       "O espaço para nomes é enorme.",
       "The space for names is huge.",
       "El espacio para los nombres es enorme."),
     V("Placa Gravada", "Engraved Plaque", "Placa Grabada",
       "Agora tem um nome gravado. Ninguém mandou gravar.",
       "Now it has one name engraved. Nobody ordered it.",
       "Ahora tiene un nombre grabado. Nadie lo encargó.",
       "As letras ainda estão quentes da gravação.",
       "The letters are still warm from engraving.",
       "Las letras todavía están calientes del grabado."))
def homenagem(v):
    i = Img(22, 16)
    i.ret(0, 0, 21, 15, "m").ret(2, 2, 19, 13, "y").ret(4, 4, 17, 4, "m").ret(6, 6, 15, 6, "m")
    for x, y in [(1, 1), (20, 1), (1, 14), (20, 14)]:
        i.px(x, y, "a")
    if v == 1:
        i.ret(5, 10, 16, 11, "k")
    return i


# ------------------------------------------------------------ Laboratório


@obj("laboratorio",
     V("Capacete de Eletrodos", "Electrode Cap", "Gorro de Electrodos",
       "Mede o entusiasmo. A agulha nunca saiu do zero.",
       "It measures enthusiasm. The needle never left zero.",
       "Mide el entusiasmo. La aguja nunca salió del cero.",
       "Os fios vão até a sala da diretoria.",
       "The wires run to the boardroom.",
       "Los cables llegan a la sala de dirección."),
     V("Eletrodos Soltos", "Loose Electrodes", "Electrodos Sueltos",
       "Soltos às pressas. Um ainda tem cabelo preso.",
       "Pulled off in a hurry. One still has hair stuck to it.",
       "Arrancados con prisa. Uno todavía tiene pelo pegado.",
       "O cabelo é da cor do seu.",
       "The hair is the color of yours.",
       "El pelo es del color del tuyo."))
def eletrodos(v):
    i = Img(22, 20)
    i.elipse(10.5, 9, 8, 7, "w").ret(2, 10, 19, 19, ".")
    for x, y in [(5, 5), (10, 2), (16, 5), (4, 9), (17, 9)]:
        i.circ(x, y, 1, "r")
        i.linha(x, y, 10 + (x - 10) * 2, 19, "s" if v == 0 else ".")
    if v == 1:
        i.linha(10, 2, 14, 18, "s").px(15, 19, "m").px(13, 19, "m")
    return i


@obj("laboratorio",
     V("Maca", "Gurney", "Camilla",
       "Lençol branco, travesseiro, cinto de segurança.",
       "White sheet, pillow, safety strap.",
       "Sábana blanca, almohada, cinturón de seguridad.",
       "O cinto fica do lado de fora do lençol.",
       "The strap goes over the sheet.",
       "El cinturón va por fuera de la sábana."),
     V("Maca Ocupada", "Occupied Gurney", "Camilla Ocupada",
       "Coberta da cabeça aos pés. Com crachá por cima.",
       "Covered head to toe. With a badge on top.",
       "Cubierta de la cabeza a los pies. Con gafete encima.",
       "O crachá está virado para baixo.",
       "The badge is face down.",
       "El gafete está boca abajo."))
def maca_hospitalar(v):
    i = Img(24, 14)
    i.ret(0, 6, 23, 7, "a").ret(2, 8, 3, 11, "a").ret(20, 8, 21, 11, "a").circ(2.5, 12, 1.5, "k").circ(20.5, 12, 1.5, "k")
    i.ret(0, 4, 23, 5, "w").ret(1, 2, 5, 4, "w")
    if v == 0:
        i.ret(10, 3, 11, 6, "k")
    else:
        i.poli([(1, 4), (3, 0), (8, 1), (14, 2), (22, 2), (23, 4)], "w").ret(12, 0, 14, 2, "y")
    return i


@obj("laboratorio",
     V("Bisturi", "Scalpel", "Bisturí",
       "Esterilizado. Embalado. Com a data de amanhã.",
       "Sterilized. Packed. Dated tomorrow.",
       "Esterilizado. Envasado. Con fecha de mañana.",
       "Etiqueta: \"corte de custos\".",
       "Label: \"cost cutting\".",
       "Etiqueta: \"recorte de costos\"."),
     V("Bisturi Usado", "Used Scalpel", "Bisturí Usado",
       "Usado num papel. O papel sangrou.",
       "Used on paper. The paper bled.",
       "Usado en un papel. El papel sangró.",
       "Era uma folha de ponto.",
       "It was a timesheet.",
       "Era una hoja de asistencia."))
def bisturi(v):
    i = Img(24, 10)
    i.ret(0, 4, 13, 6, "a").ret(14, 4, 15, 6, "k").poli([(16, 4), (23, 2), (22, 6), (16, 6)], "w")
    if v == 1:
        i.px(20, 5, "r").px(22, 5, "r").px(21, 8, "r").px(18, 9, "r")
    return i


@obj("laboratorio",
     V("Cartela de Pílulas", "Pill Pack", "Blíster de Pastillas",
       "\"Foco\", \"Calma\", \"Sim, senhor\". Uma por dia.",
       "\"Focus\", \"Calm\", \"Yes, sir\". One a day.",
       "\"Foco\", \"Calma\", \"Sí, señor\". Una por día.",
       "Distribuídas no café da manhã do RH.",
       "Handed out at HR's breakfast.",
       "Repartidas en el desayuno de RR. HH."),
     V("Cartela Vazia", "Empty Pill Pack", "Blíster Vacío",
       "Todas tomadas. A cartela é de amanhã.",
       "All taken. The pack is for tomorrow.",
       "Todas tomadas. El blíster es de mañana.",
       "Você não lembra de ter tomado.",
       "You don't remember taking them.",
       "No recuerdas haberlas tomado."))
def pilulas(v):
    i = Img(22, 16)
    i.ret(0, 0, 21, 15, "a")
    for y in (3, 9):
        for x in (3, 8, 13, 18):
            i.elipse(x, y + 2, 1.5, 2, "p" if v == 0 else "k")
    return i


@obj("laboratorio",
     V("Estetoscópio", "Stethoscope", "Estetoscopio",
       "Encostado na parede, ouve um coração.",
       "Pressed to the wall, it hears a heartbeat.",
       "Apoyado en la pared, oye un corazón.",
       "Encostado no chão, ouve dois.",
       "Pressed to the floor, it hears two.",
       "Apoyado en el suelo, oye dos."),
     V("Estetoscópio Mudo", "Silent Stethoscope", "Estetoscopio Mudo",
       "Encostado no seu peito, não ouve nada.",
       "Pressed to your chest, it hears nothing.",
       "Apoyado en tu pecho, no oye nada.",
       "Encostado no seu crachá, ouve batidas.",
       "Pressed to your badge, it hears beats.",
       "Apoyado en tu gafete, oye latidos."))
def estetoscopio(v):
    i = Img(20, 22)
    i.ret(3, 0, 4, 2, "k").ret(14, 0, 15, 2, "k")
    i.linha(4, 2, 4, 9, "k").linha(14, 2, 14, 9, "k").linha(4, 9, 9, 13, "k").linha(14, 9, 9, 13, "k")
    i.linha(9, 13, 9, 17, "k").circ(9.5, 19, 2.5, "a" if v == 0 else "k").circ(9.5, 19, 1, "w" if v == 0 else "a")
    return i


@obj("laboratorio",
     V("Raio-X", "X-Ray", "Radiografía",
       "Um tórax. No lugar do coração, um clipe de papel.",
       "A chest. Where the heart should be, a paper clip.",
       "Un tórax. En lugar del corazón, un clip.",
       "Paciente: \"funcionário padrão\".",
       "Patient: \"standard employee\".",
       "Paciente: \"empleado estándar\"."),
     V("Raio-X do Crânio", "Skull X-Ray", "Radiografía de Cráneo",
       "Dentro do crânio, um organograma.",
       "Inside the skull, an org chart.",
       "Dentro del cráneo, un organigrama.",
       "O topo do organograma é o próprio crânio.",
       "The top of the chart is the skull itself.",
       "La cima del organigrama es el propio cráneo."))
def raio_x(v):
    i = Img(20, 22)
    i.ret(0, 0, 19, 21, "k")
    if v == 0:
        i.ret(9, 2, 10, 19, "w")
        for y in range(4, 16, 3):
            i.linha(9, y, 3, y + 2, "w").linha(10, y, 16, y + 2, "w")
        i.ret(11, 9, 13, 12, "y")
    else:
        i.circ(9.5, 9, 7, "w").circ(9.5, 9, 5.5, "k").ret(5, 15, 14, 19, "w").ret(6, 16, 13, 16, "k")
        i.ret(9, 5, 10, 6, "s").ret(6, 9, 13, 9, "s").ret(9, 7, 10, 9, "s")
    return i


@obj("laboratorio",
     V("Bolsa de Soro", "IV Bag", "Bolsa de Suero",
       "Rótulo: \"café, intravenoso\".",
       "Label: \"coffee, intravenous\".",
       "Etiqueta: \"café, intravenoso\".",
       "Pinga no ritmo do relógio de ponto.",
       "It drips to the time clock's rhythm.",
       "Gotea al ritmo del reloj de fichar."),
     V("Soro Vermelho", "Red IV Bag", "Suero Rojo",
       "Doação voluntária obrigatória.",
       "Mandatory voluntary donation.",
       "Donación voluntaria obligatoria.",
       "A bolsa enche sozinha.",
       "The bag fills by itself.",
       "La bolsa se llena sola."))
def soro(v):
    i = Img(14, 24)
    i.ret(6, 0, 7, 1, "a").ret(2, 2, 11, 13, "w").ret(3, 5 if v == 0 else 3, 10, 12, "m" if v == 0 else "r")
    i.ret(6, 14, 7, 15, "a").ret(6, 16, 7, 23, "s" if v == 0 else "r")
    return i


@obj("laboratorio",
     V("Óculos de Proteção", "Safety Goggles", "Gafas de Protección",
       "Protegem contra respingos. Não contra o que se vê.",
       "They protect against splashes. Not against what you see.",
       "Protegen de salpicaduras. No de lo que se ve.",
       "Com eles, as paredes do -14 têm janelas.",
       "With them on, the B14 walls have windows.",
       "Con ellas, las paredes del -14 tienen ventanas."),
     V("Óculos Trincados", "Cracked Goggles", "Gafas Trizadas",
       "Trincaram por dentro, do lado do olho.",
       "Cracked from inside, on the eye side.",
       "Se trizaron por dentro, del lado del ojo.",
       "Quem usava viu algo de muito perto.",
       "Whoever wore them saw something very close.",
       "Quien las usaba vio algo muy de cerca."))
def oculos(v):
    i = Img(24, 12)
    i.ret(0, 3, 23, 9, "k").ret(2, 4, 10, 8, "s").ret(13, 4, 21, 8, "s").ret(11, 6, 12, 9, ".")
    i.ret(0, 1, 23, 2, "y")
    if v == 1:
        i.linha(14, 4, 18, 8, "w").linha(17, 4, 15, 8, "w")
    return i


@obj("laboratorio",
     V("Incubadora", "Incubator", "Incubadora",
       "Mantém algo aquecido a 37 graus desde 1990.",
       "It has kept something at 37 degrees since 1990.",
       "Mantiene algo a 37 grados desde 1990.",
       "O vidro está embaçado por dentro, em forma de mão.",
       "The glass is fogged from inside, in the shape of a hand.",
       "El vidrio está empañado por dentro, con forma de mano."),
     V("Incubadora Aberta", "Open Incubator", "Incubadora Abierta",
       "Aberta. Vazia. Ainda quente.",
       "Open. Empty. Still warm.",
       "Abierta. Vacía. Todavía tibia.",
       "No registro: \"transferido para o -20\".",
       "In the log: \"transferred to B20\".",
       "En el registro: \"trasladado al -20\"."))
def incubadora(v):
    i = Img(22, 18)
    i.ret(0, 4, 21, 17, "w").ret(2, 6, 19, 14, "k" if v == 1 else "s").ret(0, 16, 21, 17, "a")
    i.ret(14, 1, 19, 3, "k").ret(15, 2, 16, 2, "r")
    if v == 0:
        i.elipse(10.5, 10, 4, 2.5, "h")
    else:
        i.poli([(2, 6), (19, 6), (17, 0), (4, 0)], "s")
    return i


@obj("laboratorio",
     V("Pipeta", "Pipette", "Pipeta",
       "Calibrada para medir uma lágrima.",
       "Calibrated to measure one tear.",
       "Calibrada para medir una lágrima.",
       "As marcações vão até \"chorou o expediente inteiro\".",
       "The markings go up to \"cried the whole shift\".",
       "Las marcas llegan a \"lloró toda la jornada\"."),
     V("Pipeta Cheia", "Full Pipette", "Pipeta Llena",
       "Cheia de uma gota que não cai.",
       "Full with a drop that won't fall.",
       "Llena con una gota que no cae.",
       "Cai quando alguém pede aumento.",
       "It falls when someone asks for a raise.",
       "Cae cuando alguien pide aumento."))
def pipeta(v):
    i = Img(10, 24)
    i.ret(3, 0, 6, 3, "r").ret(4, 4, 5, 20, "w").ret(4, 21, 4, 23, "w")
    for y in range(6, 19, 3):
        i.px(6, y, "k")
    if v == 1:
        i.ret(4, 12, 5, 20, "s").px(4, 23, "s")
    return i


@obj("laboratorio",
     V("Gaiola de Vidro", "Glass Booth", "Cabina de Vidrio",
       "Uma cabine de vidro com uma mesa e uma cadeira.",
       "A glass booth with a desk and a chair.",
       "Una cabina de vidrio con una mesa y una silla.",
       "Rótulo: \"espaço de trabalho do futuro\".",
       "Label: \"workspace of the future\".",
       "Etiqueta: \"espacio de trabajo del futuro\"."),
     V("Cabine Ocupada", "Occupied Booth", "Cabina Ocupada",
       "Alguém trabalha lá dentro. Não há porta.",
       "Someone is working inside. There is no door.",
       "Alguien trabaja adentro. No hay puerta.",
       "Bate a meta todo mês.",
       "Hits the target every month.",
       "Cumple la meta cada mes."))
def cabine_vidro(v):
    i = Img(20, 24)
    i.ret(0, 0, 19, 23, "s").borda(0, 0, 19, 23, "k").ret(1, 1, 18, 22, "w").ret(1, 1, 18, 22, "s")
    i.ret(3, 15, 16, 16, "m").ret(4, 17, 4, 22, "m").ret(15, 17, 15, 22, "m")
    if v == 1:
        i.circ(9.5, 9, 2, "m").ret(7, 11, 12, 15, "k").ret(12, 12, 15, 14, "w")
    else:
        i.ret(7, 9, 12, 14, "k")
    return i


# ---------------------------------------------------------------- O Fundo


@obj("fundo",
     V("Poço", "Well", "Pozo",
       "Um poço no meio do -20. A planta diz que é um bebedouro.",
       "A well in the middle of B20. The plan says it's a water fountain.",
       "Un pozo en medio del -20. El plano dice que es un bebedero.",
       "Lá de baixo, alguém repete o que você diz. Antes de você.",
       "From below, someone repeats what you say. Before you do.",
       "Desde abajo, alguien repite lo que dices. Antes que tú."),
     V("Poço Tampado", "Covered Well", "Pozo Tapado",
       "Tampado com mesas e pastas. As pastas se mexem.",
       "Covered with desks and folders. The folders move.",
       "Tapado con mesas y carpetas. Las carpetas se mueven.",
       "A tampa está mais alta a cada dia.",
       "The cover is higher every day.",
       "La tapa está más alta cada día."))
def poco(v):
    i = Img(22, 20)
    i.ret(1, 8, 20, 19, "a")
    for y in (10, 13, 16):
        i.ret(1, y, 20, y, "k")
    i.elipse(10.5, 8, 10, 3, "a").elipse(10.5, 8, 8, 2, "k")
    if v == 1:
        i.ret(3, 3, 18, 7, "m").ret(5, 0, 11, 3, "o").ret(12, 1, 16, 3, "w")
    return i


@obj("fundo",
     V("Vela Acesa", "Lit Candle", "Vela Encendida",
       "A única luz do -20. Nunca derrete.",
       "The only light on B20. It never melts.",
       "La única luz del -20. Nunca se derrite.",
       "A chama se inclina para quem chega.",
       "The flame leans toward whoever arrives.",
       "La llama se inclina hacia quien llega."),
     V("Vela Apagada", "Snuffed Candle", "Vela Apagada",
       "Apagou no instante em que você entrou no andar.",
       "It went out the moment you stepped onto the floor.",
       "Se apagó en cuanto entraste al piso.",
       "A fumaça desenha uma seta para baixo.",
       "The smoke draws an arrow pointing down.",
       "El humo dibuja una flecha hacia abajo."))
def vela(v):
    i = Img(14, 24)
    i.ret(4, 10, 9, 21, "w").ret(2, 21, 11, 23, "a").ret(6, 8, 7, 9, "k")
    if v == 0:
        i.poli([(6.5, 0), (9, 5), (6.5, 8), (4, 5)], "y").ret(6, 4, 7, 6, "o")
    else:
        i.linha(6, 7, 8, 4, "a").linha(8, 4, 5, 1, "a").poli([(4, 0), (8, 0), (6, 2)], "a")
    return i
