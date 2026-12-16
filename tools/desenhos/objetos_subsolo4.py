"""Mais objetos do subsolo: Arquivo Morto, Laboratório e O Fundo."""
from registro import Img, V, obj, escreve

# --------------------------------------------------------- Arquivo Morto


@obj("arquivo_morto",
     V("Grampeador Antigo", "Old Stapler", "Engrapadora Antigua",
       "Pesa três quilos. Grampeia qualquer coisa. Qualquer coisa.",
       "It weighs three kilos. It staples anything. Anything.",
       "Pesa tres kilos. Engrapa cualquier cosa. Cualquier cosa.",
       "Os grampos são feitos à mão, no -20.",
       "The staples are handmade on B20.",
       "Las grapas se hacen a mano en el -20."),
     V("Grampeador Aberto", "Open Stapler", "Engrapadora Abierta",
       "Aberto como uma boca. Dentro, um dente.",
       "Open like a mouth. Inside, a tooth.",
       "Abierta como una boca. Dentro, un diente.",
       "O dente tem uma obturação.",
       "The tooth has a filling.",
       "El diente tiene un empaste."))
def grampeador(v):
    i = Img(22, 14)
    i.ret(0, 10, 21, 13, "k")
    if v == 0:
        i.poli([(1, 4), (20, 6), (20, 9), (1, 9)], "r").ret(1, 4, 4, 9, "k").ret(17, 7, 19, 8, "a")
    else:
        i.poli([(1, 8), (19, 0), (21, 2), (4, 10)], "r").ret(1, 6, 4, 9, "k").ret(12, 8, 13, 9, "w")
    return i


@obj("arquivo_morto",
     V("Arquivo de Cartões", "Rolodex", "Fichero Giratorio",
       "Telefones de gente que já não existe. Todos atendem.",
       "Phone numbers of people who no longer exist. They all answer.",
       "Teléfonos de gente que ya no existe. Todos contestan.",
       "Pedem para você não ligar mais.",
       "They ask you to stop calling.",
       "Te piden que no llames más."),
     V("Cartão Arrancado", "Torn-Out Card", "Tarjeta Arrancada",
       "Falta um cartão. Ficou a marca do dedo de quem puxou.",
       "One card is missing. The puller's fingerprint is left.",
       "Falta una tarjeta. Quedó la huella de quien la sacó.",
       "A digital é a sua.",
       "The fingerprint is yours.",
       "La huella es tuya."))
def rolodex(v):
    i = Img(20, 18)
    i.ret(2, 15, 17, 17, "k").ret(3, 13, 4, 15, "k").ret(15, 13, 16, 15, "k").ret(2, 8, 17, 8, "k")
    for x in range(4, 16, 2):
        if v == 1 and x == 10:
            continue
        i.poli([(x, 2), (x + 3, 2), (x + 3, 13), (x, 13)], "w").ret(x, 2, x, 13, "a")
    if v == 1:
        i.circ(10, 5, 1.5, "r")
    return i


# ------------------------------------------------------------ Laboratório


@obj("laboratorio",
     V("Centrífuga", "Centrifuge", "Centrífuga",
       "Gira desde 1979. O botão de parar foi removido.",
       "It has been spinning since 1979. The stop button was removed.",
       "Gira desde 1979. Quitaron el botón de parar.",
       "Do lado de dentro, alguém tenta se segurar.",
       "Inside, someone is trying to hold on.",
       "Adentro, alguien intenta agarrarse."),
     V("Centrífuga Aberta", "Open Centrifuge", "Centrífuga Abierta",
       "Abriu sozinha. As amostras saíram andando.",
       "It opened by itself. The samples walked out.",
       "Se abrió sola. Las muestras salieron caminando.",
       "Deixaram pegadas pequenas até o elevador.",
       "They left small footprints to the elevator.",
       "Dejaron pequeñas huellas hasta el ascensor."))
def centrifuga(v):
    i = Img(22, 18)
    i.ret(1, 6, 20, 17, "w").ret(1, 15, 20, 17, "k").ret(14, 8, 18, 10, "k").ret(15, 9, 15, 9, "g")
    if v == 0:
        i.elipse(7.5, 6, 6, 3, "k").elipse(7.5, 6, 4, 2, "s")
    else:
        i.poli([(2, 6), (13, 6), (12, 0), (3, 0)], "k").ret(4, 1, 11, 4, "s").px(6, 9, "p").px(9, 11, "p")
    return i


@obj("laboratorio",
     V("Etiqueta de Amostra", "Sample Tag", "Etiqueta de Muestra",
       "Amostra 0001: \"fidelidade\". Amostra 0002: \"medo\".",
       "Sample 0001: \"loyalty\". Sample 0002: \"fear\".",
       "Muestra 0001: \"fidelidad\". Muestra 0002: \"miedo\".",
       "Os frascos são idênticos.",
       "The vials are identical.",
       "Los frascos son idénticos."),
     V("Amostra Sem Nome", "Unnamed Sample", "Muestra sin Nombre",
       "Amostra sem nome. Colhida ontem. De você.",
       "Unnamed sample. Taken yesterday. From you.",
       "Muestra sin nombre. Tomada ayer. De ti.",
       "Você não lembra de ter descido.",
       "You don't remember coming down.",
       "No recuerdas haber bajado."))
def etiqueta_amostra(v):
    i = Img(22, 12)
    i.poli([(0, 6), (5, 0), (21, 0), (21, 11), (5, 11)], "w").circ(4, 6, 1.2, "k").linha(0, 6, 3, 6, "a")
    if v == 0:
        escreve(i, 8, 3, "0001", "p")
    else:
        i.ret(9, 5, 18, 5, "a")
    return i


@obj("laboratorio",
     V("Ficha de Cobaia", "Subject File", "Ficha de Sujeto",
       "Foto, nome, departamento. A foto é a de hoje.",
       "Photo, name, department. The photo is today's.",
       "Foto, nombre, departamento. La foto es de hoy.",
       "Campo \"resultado\": \"descendo\".",
       "\"Result\" field: \"going down\".",
       "Campo \"resultado\": \"bajando\"."),
     V("Ficha Carimbada", "Stamped File", "Ficha Sellada",
       "Carimbo vermelho: \"aprovado\".",
       "Red stamp: \"approved\".",
       "Sello rojo: \"aprobado\".",
       "Aprovado para quê, ninguém diz.",
       "Approved for what, nobody says.",
       "Aprobado para qué, nadie lo dice."))
def ficha_cobaia(v):
    i = Img(18, 22)
    i.ret(0, 0, 17, 21, "w").ret(2, 2, 7, 8, "a").circ(4.5, 4, 1.5, "m").ret(3, 6, 6, 8, "m")
    for y in (3, 5, 7, 11, 13, 15):
        i.ret(9 if y < 9 else 2, y, 15, y, "k")
    if v == 1:
        i.borda(4, 16, 15, 20, "r").ret(6, 18, 13, 18, "r")
    return i


@obj("laboratorio",
     V("Pinça", "Tweezers", "Pinza",
       "Segura uma coisa minúscula que ninguém consegue ver.",
       "It holds something tiny that nobody can see.",
       "Sostiene algo diminuto que nadie puede ver.",
       "A coisa se mexe.",
       "The thing is moving.",
       "La cosa se mueve."),
     V("Pinça Torta", "Bent Tweezers", "Pinza Torcida",
       "Entortou tentando segurar algo forte demais.",
       "It bent trying to hold something too strong.",
       "Se torció al sostener algo demasiado fuerte.",
       "O que quer que fosse, fugiu pelo ralo.",
       "Whatever it was escaped down the drain.",
       "Lo que fuera, escapó por el desagüe."))
def pinca(v):
    i = Img(12, 24)
    i.ret(5, 0, 6, 3, "a").linha(5, 3, 2, 22, "a").linha(6, 3, 9 if v == 0 else 11, 22 if v == 0 else 17, "a")
    if v == 0:
        i.px(4, 23, "p").px(5, 23, "p")
    else:
        i.px(11, 17, "r").px(10, 18, "r")
    return i


@obj("laboratorio",
     V("Destilador", "Still", "Destilador",
       "Destila café até virar outra coisa.",
       "It distills coffee until it becomes something else.",
       "Destila café hasta que se vuelve otra cosa.",
       "Servido na reunião das segundas.",
       "Served at Monday meetings.",
       "Se sirve en la reunión de los lunes."),
     V("Destilador Seco", "Dry Still", "Destilador Seco",
       "Secou. No fundo, um resíduo que parece cinza de cigarro.",
       "Dried up. At the bottom, a residue like cigarette ash.",
       "Se secó. En el fondo, un residuo como ceniza de cigarrillo.",
       "Ninguém fuma aqui há 30 anos.",
       "Nobody has smoked here for 30 years.",
       "Nadie fuma aquí hace 30 años."))
def destilador(v):
    i = Img(22, 20)
    i.circ(5, 13, 4.5, "w").ret(4, 3, 6, 9, "w").linha(6, 3, 16, 8, "a").linha(6, 4, 16, 9, "a")
    i.ret(15, 9, 19, 18, "w").ret(0, 18, 21, 19, "k")
    if v == 0:
        i.circ(5, 14, 3, "m").ret(16, 14, 18, 17, "m")
    else:
        i.px(4, 16, "k").px(6, 17, "k")
    return i


@obj("laboratorio",
     V("Ampulheta", "Hourglass", "Reloj de Arena",
       "A areia cai para cima.",
       "The sand falls upward.",
       "La arena cae hacia arriba.",
       "Marca o tempo até a próxima reestruturação.",
       "It counts down to the next restructuring.",
       "Marca el tiempo hasta la próxima reestructuración."),
     V("Ampulheta Vazia", "Empty Hourglass", "Reloj Vacío",
       "Sem areia. Mesmo assim, faz barulho de areia caindo.",
       "No sand. Still, it sounds like sand falling.",
       "Sin arena. Aun así, suena a arena cayendo.",
       "O barulho vem de dentro das paredes.",
       "The sound comes from inside the walls.",
       "El ruido viene de dentro de las paredes."))
def ampulheta(v):
    i = Img(16, 22)
    i.ret(0, 0, 15, 1, "m").ret(0, 20, 15, 21, "m").ret(1, 2, 1, 19, "m").ret(14, 2, 14, 19, "m")
    i.poli([(3, 2), (12, 2), (8, 11), (7, 11)], "w").poli([(7, 11), (8, 11), (12, 19), (3, 19)], "w")
    if v == 0:
        i.poli([(4, 3), (11, 3), (8, 8), (7, 8)], "y").ret(7, 11, 8, 15, "y").ret(6, 18, 9, 19, "y")
    return i


@obj("laboratorio",
     V("Seringa Gigante", "Giant Syringe", "Jeringa Gigante",
       "Do tamanho de um braço. Rótulo: \"reunião de alinhamento\".",
       "As big as an arm. Label: \"alignment meeting\".",
       "Del tamaño de un brazo. Etiqueta: \"reunión de alineación\".",
       "Tem a marca de uma dose só.",
       "It's marked for a single dose.",
       "Tiene la marca de una sola dosis."),
     V("Agulha Torta", "Bent Needle", "Aguja Torcida",
       "Entortou numa pele dura demais.",
       "It bent on skin that was too hard.",
       "Se torció en una piel demasiado dura.",
       "Pele de executivo, diz o relatório.",
       "Executive skin, the report says.",
       "Piel de ejecutivo, dice el informe."))
def seringa_gigante(v):
    i = Img(12, 24)
    i.ret(2, 0, 9, 1, "k").ret(5, 2, 6, 5, "k").ret(2, 6, 9, 17, "w").ret(2, 6, 2, 17, "k").ret(9, 6, 9, 17, "k")
    i.ret(3, 11, 8, 17, "g")
    if v == 0:
        i.ret(5, 18, 6, 23, "a")
    else:
        i.ret(5, 18, 6, 20, "a").linha(6, 20, 9, 23, "a")
    return i


# ---------------------------------------------------------------- O Fundo


@obj("fundo",
     V("Elevador Parado", "Stalled Elevator", "Ascensor Detenido",
       "Parou entre o -19 e o -20. As portas estão abertas.",
       "It stopped between B19 and B20. The doors are open.",
       "Se detuvo entre el -19 y el -20. Las puertas están abiertas.",
       "Dentro, a música ambiente quase parou.",
       "Inside, the elevator music has almost stopped.",
       "Dentro, la música casi se detuvo."),
     V("Cabine Vazia", "Empty Car", "Cabina Vacía",
       "A cabine chegou sem ninguém. O painel marca \"40\".",
       "The car arrived empty. The panel reads \"40\".",
       "La cabina llegó vacía. El panel marca \"40\".",
       "Alguém subiu. Ninguém sobe.",
       "Someone went up. Nobody goes up.",
       "Alguien subió. Nadie sube."))
def elevador_parado(v):
    i = Img(20, 24)
    i.ret(0, 0, 19, 23, "k").ret(2, 4, 17, 23, "w").ret(3, 1, 16, 2, "a")
    if v == 0:
        i.ret(2, 4, 4, 23, "a").ret(15, 4, 17, 23, "a").ret(5, 4, 14, 23, "k").ret(5, 15, 14, 15, "r")
    else:
        i.ret(9, 4, 10, 23, "a")
        escreve(i, 6, 1, "40", "r")
    return i


@obj("fundo",
     V("Porta Sem Maçaneta", "Handleless Door", "Puerta sin Picaporte",
       "Só abre por dentro. Ninguém lembra de entrar.",
       "It only opens from inside. Nobody remembers going in.",
       "Solo abre desde dentro. Nadie recuerda haber entrado.",
       "Do outro lado, alguém bate o ponto.",
       "On the other side, someone clocks in.",
       "Del otro lado, alguien ficha."),
     V("Porta Entreaberta", "Door Ajar", "Puerta Entreabierta",
       "Entreaberta um dedo. Só se vê escuro.",
       "Ajar by a finger's width. Only darkness shows.",
       "Entreabierta un dedo. Solo se ve oscuridad.",
       "O escuro olha de volta.",
       "The darkness looks back.",
       "La oscuridad te mira."))
def porta_sem(v):
    i = Img(16, 24)
    i.ret(0, 0, 15, 23, "k").ret(2, 2, 13, 23, "m")
    i.borda(4, 4, 11, 11, "a").borda(4, 14, 11, 21, "a")
    if v == 1:
        i.ret(12, 2, 13, 23, "k").px(12, 10, "r").px(13, 10, "r")
    return i


@obj("fundo",
     V("Mancha no Teto", "Ceiling Stain", "Mancha en el Techo",
       "Cresce um pouco a cada demissão.",
       "It grows a little with every firing.",
       "Crece un poco con cada despido.",
       "Já tem o formato de uma pessoa deitada.",
       "It already has the shape of a person lying down.",
       "Ya tiene la forma de una persona acostada."),
     V("Teto Pingando", "Dripping Ceiling", "Techo que Gotea",
       "Pinga do teto do -20. Não existe nada acima, só o -19.",
       "It drips from B20's ceiling. Above is only B19.",
       "Gotea del techo del -20. Arriba solo está el -19.",
       "No -19, o chão está seco.",
       "On B19, the floor is dry.",
       "En el -19, el suelo está seco."))
def mancha_teto(v):
    i = Img(22, 16)
    i.ret(0, 0, 21, 3, "a")
    for x in range(0, 22, 4):
        i.ret(x, 0, x, 3, "k")
    i.elipse(10, 3, 7, 2, "m").elipse(14, 4, 3, 2, "m")
    if v == 0:
        i.elipse(10, 3, 3, 1, "r")
    else:
        i.px(9, 7, "r").px(9, 10, "r").px(13, 9, "r").elipse(10, 14.5, 4, 1, "r")
    return i


@obj("fundo",
     V("Gravata no Chão", "Tie on the Floor", "Corbata en el Suelo",
       "Ainda com o nó feito.",
       "Still knotted.",
       "Todavía con el nudo hecho.",
       "Ninguém sabe de quem é. Todos têm uma igual.",
       "Nobody knows whose it is. Everyone has the same one.",
       "Nadie sabe de quién es. Todos tienen una igual."),
     V("Gravata Amarrada", "Tied Tie", "Corbata Atada",
       "Amarrada num cano do teto.",
       "Tied to a ceiling pipe.",
       "Atada a un caño del techo.",
       "O nó é perfeito. O manual da empresa ensina.",
       "The knot is perfect. The company handbook teaches it.",
       "El nudo es perfecto. El manual de la empresa lo enseña."))
def gravata(v):
    i = Img(16, 24)
    if v == 1:
        i.ret(0, 0, 15, 1, "a").ret(7, 2, 8, 5, "r")
    y = 6 if v == 1 else 1
    i.poli([(5, y), (10, y), (9, y + 3), (6, y + 3)], "r").poli([(6, y + 3), (9, y + 3), (12, y + 15), (7.5, y + 17), (3, y + 15)], "r")
    for k in range(y + 6, y + 16, 3):
        i.linha(5, k + 1, 10, k - 1, "y")
    return i


@obj("fundo",
     V("Relatório Final", "Final Report", "Informe Final",
       "Conclusão: \"o funcionário é o prédio\".",
       "Conclusion: \"the employee is the building\".",
       "Conclusión: \"el empleado es el edificio\".",
       "Assinado por todos os diretores. Inclusive os mortos.",
       "Signed by every director. Including the dead ones.",
       "Firmado por todos los directores. Incluso los muertos."),
     V("Relatório em Branco", "Blank Report", "Informe en Blanco",
       "A última página está em branco. É a sua.",
       "The last page is blank. It's yours.",
       "La última página está en blanco. Es la tuya.",
       "Prazo: hoje.",
       "Deadline: today.",
       "Plazo: hoy."))
def relatorio_final(v):
    i = Img(18, 24)
    i.ret(2, 0, 17, 21, "a").ret(0, 2, 15, 23, "w").ret(0, 2, 15, 5, "r")
    if v == 0:
        for y in range(8, 21, 2):
            i.ret(2, y, 13, y, "k")
        i.ret(2, 21, 6, 21, "b")
    return i


@obj("fundo",
     V("Crachá Derretido", "Melted Badge", "Gafete Derretido",
       "Derreteu perto da caldeira. O rosto escorreu para baixo.",
       "It melted by the boiler. The face ran downward.",
       "Se derritió junto a la caldera. La cara chorreó hacia abajo.",
       "Ainda abre todas as portas.",
       "It still opens every door.",
       "Todavía abre todas las puertas."),
     V("Crachá do Fundador", "Founder's Badge", "Gafete del Fundador",
       "Funcionário nº 0000. Sem foto. Sem nome.",
       "Employee no. 0000. No photo. No name.",
       "Empleado n.º 0000. Sin foto. Sin nombre.",
       "Validade: até o prédio cair.",
       "Expires: when the building falls.",
       "Vence: cuando caiga el edificio."))
def cracha_derretido(v):
    i = Img(16, 24)
    i.ret(6, 0, 9, 3, "k")
    if v == 0:
        i.poli([(0, 3), (15, 3), (15, 14), (12, 19), (9, 16), (6, 23), (3, 17), (0, 15)], "a")
        i.poli([(4, 6), (11, 6), (11, 11), (9, 16), (6, 19), (4, 12)], "m")
    else:
        i.ret(0, 3, 15, 21, "k").ret(4, 6, 11, 13, "w")
        escreve(i, 2, 15, "0000", "r")
    return i


@obj("fundo",
     V("Cubículo Final", "Final Cubicle", "Cubículo Final",
       "O último cubículo. A plaquinha tem o seu nome.",
       "The last cubicle. The nameplate has your name.",
       "El último cubículo. La placa tiene tu nombre.",
       "O computador já está ligado, esperando o login.",
       "The computer is already on, waiting for the login.",
       "La computadora ya está encendida, esperando el login."),
     V("Cubículo Ocupado", "Occupied Cubicle", "Cubículo Ocupado",
       "Alguém está sentado. Não vira para olhar.",
       "Someone is sitting there. They won't turn around.",
       "Alguien está sentado. No se da vuelta.",
       "Está com a sua roupa.",
       "They're wearing your clothes.",
       "Lleva tu ropa."))
def cubiculo_final(v):
    i = Img(22, 22)
    i.ret(0, 0, 21, 21, "k").ret(1, 1, 20, 21, "a").ret(1, 12, 20, 13, "m")
    i.ret(12, 4, 18, 9, "k").ret(13, 5, 17, 8, "s").ret(15, 10, 15, 11, "k")
    i.ret(3, 3, 8, 4, "w")
    if v == 1:
        i.circ(7, 7, 2.5, "m").ret(4, 10, 10, 17, "k").ret(4, 11, 10, 11, "b")
    return i


@obj("fundo",
     V("Elevador para Baixo", "Down Button", "Botón para Bajar",
       "O último botão. Não há andar abaixo deste.",
       "The last button. There is no floor below this one.",
       "El último botón. No hay piso debajo de este.",
       "Ele acende mesmo assim.",
       "It lights up anyway.",
       "Se enciende de todos modos."),
     V("Botão Gasto", "Worn Button", "Botón Gastado",
       "Gasto de tanto ser apertado.",
       "Worn down from all the pressing.",
       "Gastado de tanto apretarlo.",
       "As marcas de dedo vêm do outro lado.",
       "The fingerprints come from the other side.",
       "Las huellas vienen del otro lado."))
def botao_baixo(v):
    i = Img(16, 22)
    i.ret(0, 0, 15, 21, "a").ret(1, 1, 14, 20, "k")
    i.circ(7.5, 7, 4, "w" if v == 0 else "a").poli([(5, 5), (10, 5), (7.5, 9)], "r" if v == 0 else "k")
    i.circ(7.5, 16, 3, "k").circ(7.5, 16, 3, "a", cheio=False)
    if v == 1:
        i.px(6, 6, "w").px(9, 8, "w")
    return i


@obj("fundo",
     V("Sombra na Parede", "Shadow on the Wall", "Sombra en la Pared",
       "Uma sombra de pessoa. Não há ninguém nem luz.",
       "A person's shadow. There is no one, and no light.",
       "La sombra de una persona. No hay nadie ni luz.",
       "Ela segura uma pasta de documentos.",
       "It holds a document folder.",
       "Sostiene una carpeta de documentos."),
     V("Sombra Acenando", "Waving Shadow", "Sombra Saludando",
       "A sombra acena. Ninguém aqui acenou.",
       "The shadow waves. Nobody here waved.",
       "La sombra saluda. Nadie aquí saludó.",
       "Depois, aponta para baixo.",
       "Then it points down.",
       "Después, señala hacia abajo."))
def sombra(v):
    i = Img(20, 24)
    i.ret(0, 0, 19, 23, "a")
    i.circ(9.5, 5, 3, "k").ret(6, 8, 13, 17, "k").ret(6, 18, 8, 23, "k").ret(11, 18, 13, 23, "k")
    if v == 0:
        i.ret(4, 9, 5, 15, "k").ret(14, 9, 15, 15, "k").ret(15, 12, 19, 16, "k")
    else:
        i.ret(4, 9, 5, 15, "k").linha(14, 9, 18, 2, "k").linha(15, 9, 19, 2, "k")
    return i


@obj("fundo",
     V("Coração de Concreto", "Concrete Heart", "Corazón de Concreto",
       "Achado nas fundações. Bate uma vez por expediente.",
       "Found in the foundations. It beats once per workday.",
       "Hallado en los cimientos. Late una vez por jornada.",
       "Dizem que é o do fundador.",
       "They say it's the founder's.",
       "Dicen que es el del fundador."),
     V("Coração Rachado", "Cracked Heart", "Corazón Rajado",
       "Rachou no dia em que você chegou ao fundo.",
       "It cracked the day you reached the bottom.",
       "Se rajó el día que llegaste al fondo.",
       "Pela rachadura, sai luz de escritório.",
       "Office light shines through the crack.",
       "Por la rajadura sale luz de oficina."))
def coracao(v):
    i = Img(20, 18)
    i.circ(5, 5, 4.5, "a").circ(14, 5, 4.5, "a").poli([(0.5, 6), (19.5, 6), (9.5, 17)], "a")
    i.circ(5, 5, 2, "r").circ(14, 5, 2, "r").ret(4, 8, 15, 9, "r").ret(8, 10, 11, 12, "r")
    if v == 1:
        i.linha(9, 1, 11, 6, "w").linha(11, 6, 8, 10, "w").linha(8, 10, 10, 15, "w")
    return i


@obj("fundo",
     V("Mapa de Saída", "Exit Map", "Mapa de Salida",
       "\"Você está aqui.\" A seta aponta para fora do mapa.",
       "\"You are here.\" The arrow points off the map.",
       "\"Usted está aquí.\" La flecha apunta fuera del mapa.",
       "As saídas de emergência foram desenhadas a lápis e apagadas.",
       "The emergency exits were drawn in pencil and erased.",
       "Las salidas de emergencia se dibujaron a lápiz y se borraron."),
     V("Mapa Sem Saída", "Map Without Exit", "Mapa sin Salida",
       "Todas as setas apontam para o centro.",
       "Every arrow points to the center.",
       "Todas las flechas apuntan al centro.",
       "No centro, o desenho de um cubículo.",
       "In the center, a drawing of a cubicle.",
       "En el centro, el dibujo de un cubículo."))
def mapa_saida(v):
    i = Img(22, 18)
    i.ret(0, 0, 21, 17, "w").borda(2, 2, 19, 15, "k").ret(2, 8, 12, 8, "k").ret(12, 2, 12, 12, "k")
    if v == 0:
        i.poli([(15, 8), (21, 8), (21, 6), (23, 9), (21, 12), (21, 10), (15, 10)], "g").circ(5, 5, 1.5, "r")
    else:
        for (x, y) in [(5, 5), (16, 5), (5, 12), (16, 12)]:
            i.linha(x, y, 10, 9, "r")
        i.ret(9, 8, 11, 10, "y")
    return i


@obj("fundo",
     V("Cartaz Motivacional", "Motivational Poster", "Póster Motivacional",
       "Uma montanha e a palavra \"PERSISTÊNCIA\". A montanha é de cabeça para baixo.",
       "A mountain and the word \"PERSISTENCE\". The mountain is upside down.",
       "Una montaña y la palabra \"PERSEVERANCIA\". La montaña está al revés.",
       "Embaixo, alguém escreveu \"desista\".",
       "Below, someone wrote \"give up\".",
       "Debajo, alguien escribió \"ríndete\"."),
     V("Cartaz Rasgado", "Torn Poster", "Póster Roto",
       "Rasgado em tiras. Atrás, o mesmo cartaz, mais antigo.",
       "Torn into strips. Behind it, the same poster, older.",
       "Roto en tiras. Detrás, el mismo póster, más viejo.",
       "E atrás desse, outro. São 40 camadas.",
       "And behind that one, another. There are 40 layers.",
       "Y detrás de ese, otro. Son 40 capas."))
def cartaz(v):
    i = Img(18, 24)
    i.ret(0, 0, 17, 23, "k").ret(1, 1, 16, 17, "b").poli([(2, 2), (16, 2), (9, 13)], "w").poli([(5, 2), (13, 2), (9, 7)], "a")
    i.ret(2, 19, 15, 20, "y")
    if v == 1:
        for x in (3, 8, 13):
            i.ret(x, 1, x + 1, 17, "a")
    return i


@obj("fundo",
     V("Fundação", "Foundation Stone", "Piedra Fundamental",
       "Pedra fundamental de 1951. Data de demolição: em branco.",
       "Foundation stone, 1951. Demolition date: blank.",
       "Piedra fundamental de 1951. Fecha de demolición: en blanco.",
       "Dizem que tem um funcionário dentro. Para dar sorte.",
       "They say there's an employee inside. For luck.",
       "Dicen que hay un empleado adentro. Para la suerte."),
     V("Fundação Rachada", "Cracked Foundation", "Cimiento Rajado",
       "A rachadura sobe em direção ao 40º andar.",
       "The crack climbs toward the 40th floor.",
       "La grieta sube hacia el piso 40.",
       "Ela cresce um andar por fase.",
       "It grows one floor per level.",
       "Crece un piso por fase."))
def fundacao(v):
    i = Img(22, 16)
    i.ret(0, 0, 21, 15, "a").borda(0, 0, 21, 15, "k")
    escreve(i, 3, 3, "1951", "k")
    i.ret(3, 10, 18, 10, "k").ret(3, 12, 10, 12, "k")
    if v == 1:
        i.linha(14, 15, 16, 9, "r").linha(16, 9, 13, 5, "r").linha(13, 5, 17, 0, "r")
    return i
