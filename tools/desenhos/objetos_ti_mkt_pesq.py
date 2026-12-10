"""Objetos da TI, do Marketing e da Pesquisa."""
import math

from registro import Img, V, obj, escreve

# ------------------------------------------------------------------ TI


@obj("ti",
     V("Servidor Central", "Main Server", "Servidor Central",
       "Guarda o backup de todos os funcionários. De todos mesmo.",
       "It holds the backup of every employee. Every single one.",
       "Guarda la copia de seguridad de todos los empleados. De todos.",
       "As luzes piscam em código. O código diz \"socorro\".",
       "The lights blink in code. The code says \"help\".",
       "Las luces parpadean en código. El código dice \"auxilio\"."),
     V("Servidor Superaquecido", "Overheating Server", "Servidor Sobrecalentado",
       "Esquenta toda vez que alguém pesquisa o nome do fundador.",
       "It heats up whenever someone searches the founder's name.",
       "Se calienta cada vez que alguien busca el nombre del fundador.",
       "A ventoinha parou em 2016. O servidor continua respirando.",
       "The fan stopped in 2016. The server keeps breathing.",
       "El ventilador se detuvo en 2016. El servidor sigue respirando."))
def servidor(v):
    i = Img(14, 22)
    i.ret(0, 3, 13, 21, "w")
    for k, y in enumerate(range(4, 20, 3)):
        i.ret(1, y, 12, y + 1, "k")
        i.px(2, y, "g" if v == 0 else "r").px(4, y, "s" if (k + v) % 2 == 0 else "g" if v == 0 else "o")
        i.ret(7, y + 1, 11, y + 1, "a")
    if v == 1:
        for x, y in [(3, 1), (4, 0), (6, 2), (7, 0), (9, 1), (10, 2), (11, 0)]:
            i.px(x, y, "o" if (x + y) % 2 else "y")
    return i


@obj("ti",
     V("Teclado", "Keyboard", "Teclado",
       "A tecla Delete não funciona desde a auditoria.",
       "The Delete key hasn't worked since the audit.",
       "La tecla Suprimir no funciona desde la auditoría.",
       "Digita sozinho quando o computador está desligado.",
       "It types by itself when the computer is off.",
       "Escribe solo cuando la computadora está apagada."),
     V("Teclado Faltando Teclas", "Keyboard Missing Keys", "Teclado Sin Teclas",
       "Arrancaram as teclas de uma senha. Ninguém sabe de quem.",
       "Someone pulled out the keys of a password. Nobody knows whose.",
       "Arrancaron las teclas de una contraseña. Nadie sabe de quién.",
       "A tecla vermelha não estava ali na compra.",
       "The red key wasn't there when it was bought.",
       "La tecla roja no estaba cuando lo compraron."))
def teclado(v):
    i = Img(24, 10)
    i.ret(0, 1, 23, 9, "k")
    for linha, y in enumerate((2, 4, 6)):
        for x in range(1 + linha % 2, 22, 2):
            if v == 1 and (x * 7 + y * 3) % 11 == 0:
                continue
            i.px(x, y, "w")
    i.ret(6, 8, 17, 8, "w").px(1, 8, "a").px(22, 8, "a")
    if v == 1:
        i.px(12, 4, "r")
    return i


@obj("ti",
     V("Cabo de Rede", "Network Cable", "Cable de Red",
       "Não está ligado a nada. A internet cai quando alguém tira.",
       "It isn't connected to anything. The internet drops if it's pulled.",
       "No está conectado a nada. Internet se cae si lo desconectan.",
       "Desce pelo poço do elevador até um andar que não existe.",
       "It runs down the elevator shaft to a floor that doesn't exist.",
       "Baja por el hueco del ascensor hasta un piso que no existe."),
     V("Cabo Cortado", "Cut Cable", "Cable Cortado",
       "Cortado com os dentes. A TI culpa os ratos. Não há ratos.",
       "Bitten through. IT blames rats. There are no rats.",
       "Cortado a mordiscos. TI culpa a las ratas. No hay ratas.",
       "Mesmo cortado, ainda tem sinal.",
       "Even cut, it still has a signal.",
       "Aun cortado, sigue teniendo señal."))
def cabo_rede(v):
    i = Img(15, 21)
    pts = [(2, 0), (2, 5), (4, 8), (9, 8), (11, 10), (11, 11)]
    for a, b in zip(pts, pts[1:]):
        i.linha(a[0], a[1], b[0], b[1], "b").linha(a[0] + 1, a[1], b[0] + 1, b[1], "b")
    if v == 0:
        i.ret(8, 12, 13, 19, "w").ret(9, 19, 12, 20, "w").ret(10, 11, 11, 11, "w")
        for x in range(9, 13):
            i.px(x, 13, "y")
        i.ret(9, 16, 12, 17, "a")
    else:
        i.apaga(5, 7, 7, 9)
        for x, y in [(6, 6), (7, 10), (5, 11), (8, 5)]:
            i.px(x, y, "y")
        i.px(4, 7, "o").px(8, 8, "o").ret(8, 12, 13, 19, "w").ret(9, 13, 12, 13, "y")
    return i


@obj("ti",
     V("Roteador", "Router", "Router",
       "A rede se chama VELLUM_FUNCIONARIOS. Tem uma escondida: VELLUM_DEPOIS.",
       "The network is VELLUM_STAFF. There's a hidden one: VELLUM_AFTER.",
       "La red se llama VELLUM_EMPLEADOS. Hay una oculta: VELLUM_DESPUES.",
       "Reiniciar não adianta. Ele reinicia você.",
       "Restarting doesn't help. It restarts you.",
       "Reiniciarlo no sirve. Te reinicia a ti."),
     V("Roteador Torto", "Bent Router", "Router Torcido",
       "As antenas apontam sempre para o subsolo.",
       "The antennas always point at the basement.",
       "Las antenas siempre apuntan al sótano.",
       "Todas as luzes vermelhas. A internet nunca foi tão rápida.",
       "All the lights are red. The internet has never been faster.",
       "Todas las luces en rojo. Internet nunca fue tan rápido."))
def roteador(v):
    i = Img(21, 14)
    i.ret(1, 8, 19, 12, "k").ret(2, 13, 3, 13, "k").ret(17, 13, 18, 13, "k")
    for x in range(4, 17, 3):
        i.px(x, 10, "g" if v == 0 else "r")
    i.ret(3, 9, 17, 9, "a")
    if v == 0:
        i.ret(4, 0, 4, 7, "k").ret(16, 0, 16, 7, "k").ret(10, 2, 10, 7, "k")
    else:
        i.linha(4, 7, 4, 4, "k").linha(4, 4, 1, 1, "k").linha(16, 7, 19, 2, "k").linha(10, 7, 12, 3, "k").linha(12, 3, 11, 1, "k")
    return i


@obj("ti",
     V("Pen Drive", "USB Drive", "Memoria USB",
       "Achado no estacionamento. Contém uma pasta com o seu nome.",
       "Found in the parking lot. It holds a folder with your name.",
       "Hallado en el estacionamiento. Tiene una carpeta con tu nombre.",
       "Tem 0 bytes livres e nenhum arquivo.",
       "It has 0 bytes free and no files.",
       "Tiene 0 bytes libres y ningún archivo."),
     V("Pen Drive Sem Etiqueta", "Unlabeled USB Drive", "Memoria Sin Etiqueta",
       "Só uma interrogação na etiqueta. A TI proibiu abrir.",
       "Just a question mark on the label. IT banned opening it.",
       "Solo un signo de interrogación. TI prohibió abrirla.",
       "Quem abriu foi transferido no mesmo dia.",
       "Whoever opened it was transferred that same day.",
       "Quien la abrió fue trasladado ese mismo día."))
def pendrive(v):
    i = Img(19, 10)
    c = "r" if v == 0 else "k"
    i.ret(0, 2, 12, 8, c).ret(13, 3, 18, 7, "w").ret(14, 4, 15, 4, "k").ret(16, 6, 17, 6, "k").ret(14, 6, 15, 6, "k").ret(16, 4, 17, 4, "k")
    i.circ(2, 5, 1, ".").px(0, 2, ".").px(0, 8, ".")
    if v == 0:
        i.ret(5, 4, 10, 6, "w")
    else:
        i.ret(4, 3, 11, 7, "y")
        escreve(i, 6, 3, "?", "k")
    return i


@obj("ti",
     V("CD de Instalação", "Install CD", "CD de Instalación",
       "Instala o sistema da empresa. O sistema instala o resto.",
       "It installs the company system. The system installs the rest.",
       "Instala el sistema de la empresa. El sistema instala el resto.",
       "Tocado no rádio, é só alguém respirando.",
       "Played on a stereo, it's just someone breathing.",
       "Si lo pones en un equipo de música, solo se oye a alguien respirar."),
     V("CD Riscado", "Scratched CD", "CD Rayado",
       "Riscaram de propósito. O risco forma um mapa do andar.",
       "Scratched on purpose. The scratch is a map of the floor.",
       "Lo rayaron a propósito. El rayón es un mapa del piso.",
       "Pula sempre na mesma faixa: a última, que não está na capa.",
       "It always skips on the same track: the last one, not listed on the cover.",
       "Siempre salta en la misma pista: la última, que no figura en la portada."))
def cd(v):
    i = Img(17, 17)
    i.circ(8, 8, 8, "w").circ(8, 8, 6.3, "a", cheio=False, esp=0.8).circ(8, 8, 4.6, "s", cheio=False, esp=0.8)
    i.circ(8, 8, 2.3, "k").circ(8, 8, 1, ".")
    i.px(4, 3, "h").px(5, 3, "h").px(3, 4, "h")
    if v == 1:
        i.linha(2, 12, 7, 7, "k").linha(9, 6, 14, 3, "k").linha(10, 11, 13, 14, "r")
    return i


@obj("ti",
     V("Notebook da Empresa", "Company Laptop", "Portátil de la Empresa",
       "A câmera liga sozinha às 9h para a chamada diária.",
       "The camera turns itself on at 9 a.m. for the daily call.",
       "La cámara se enciende sola a las 9 para la llamada diaria.",
       "O papel de parede é uma foto da sua mesa, tirada de cima.",
       "The wallpaper is a photo of your desk, taken from above.",
       "El fondo de pantalla es una foto de tu escritorio desde arriba."),
     V("Tela Azul", "Blue Screen", "Pantalla Azul",
       "Erro fatal. Código de erro: o seu ramal.",
       "Fatal error. Error code: your extension number.",
       "Error fatal. Código de error: tu extensión.",
       "A tela azul aparece em todos os notebooks do andar ao mesmo tempo.",
       "The blue screen hits every laptop on the floor at once.",
       "La pantalla azul aparece en todos los portátiles del piso a la vez."))
def notebook(v):
    i = Img(23, 16)
    i.ret(3, 0, 19, 11, "k").ret(4, 1, 18, 10, "s" if v == 0 else "b")
    if v == 0:
        i.ret(5, 2, 9, 2, "w").ret(5, 4, 12, 4, "w").ret(5, 6, 8, 6, "w").ret(14, 6, 17, 9, "y")
    else:
        i.px(7, 3, "w").px(7, 5, "w").linha(9, 2, 8, 4, "w").linha(8, 4, 9, 6, "w")
        i.ret(6, 8, 16, 8, "w").ret(12, 3, 16, 3, "w").ret(12, 5, 14, 5, "w")
    i.poli([(0, 15), (3, 12), (19, 12), (22, 15)], "w")
    for x in range(4, 19, 2):
        i.px(x, 13, "a")
    i.ret(9, 14, 13, 14, "a")
    return i


@obj("ti",
     V("Processador", "Processor", "Procesador",
       "Da primeira máquina da empresa. Ainda está calculando algo.",
       "From the company's first machine. It's still computing something.",
       "De la primera máquina de la empresa. Todavía calcula algo.",
       "Tem um número de série a mais do que deveria.",
       "It has one more serial number than it should.",
       "Tiene un número de serie más de lo que debería."),
     V("Processador Queimado", "Burnt Processor", "Procesador Quemado",
       "Queimou tentando calcular as horas extras do setor.",
       "It burned out calculating the department's overtime.",
       "Se quemó calculando las horas extra del área.",
       "Cheira a cabelo queimado.",
       "It smells like burnt hair.",
       "Huele a pelo quemado."))
def chip(v):
    i = Img(18, 18)
    for k in range(3, 15, 2):
        i.ret(k, 0, k, 2, "y").ret(k, 15, k, 17, "y").ret(0, k, 2, k, "y").ret(15, k, 17, k, "y")
    i.ret(3, 3, 14, 14, "k").ret(6, 6, 11, 11, "w" if v == 0 else "m").px(4, 4, "a")
    if v == 1:
        i.px(7, 8, "k").px(9, 7, "k").px(10, 10, "k").ret(4, 12, 6, 13, "m").px(13, 4, "o")
    return i


@obj("ti",
     V("Headset do Suporte", "Support Headset", "Auriculares de Soporte",
       "Da central de suporte. Nos fones, a fila de espera ainda toca.",
       "From the help desk. The hold music still plays in it.",
       "De la mesa de ayuda. En los auriculares sigue sonando la espera.",
       "Todo chamado aberto por ele vem do ramal 0000.",
       "Every ticket opened through it comes from extension 0000.",
       "Todo ticket abierto con él viene de la extensión 0000."),
     V("Headset Quebrado", "Broken Headset", "Auriculares Rotos",
       "Quebrou no meio de uma ligação que nunca terminou.",
       "It broke in the middle of a call that never ended.",
       "Se rompió en medio de una llamada que nunca terminó.",
       "Mesmo sem um lado, dá para ouvir alguém chamando.",
       "Even with one side missing, you can hear someone calling.",
       "Aun sin un lado, se oye a alguien llamando."))
def headset(v):
    i = Img(19, 18)
    i.circ(9, 8, 7.5, "k", cheio=False).apaga(0, 9, 18, 17)
    i.ret(0, 8, 3, 14, "k").ret(1, 9, 2, 13, "r")
    if v == 0:
        i.ret(15, 8, 18, 14, "k").ret(16, 9, 17, 13, "r")
    else:
        i.linha(16, 6, 18, 9, "k").px(18, 11, "r").px(17, 13, "r")
    i.linha(3, 14, 8, 16, "k").ret(8, 16, 10, 17, "r")
    return i


@obj("ti",
     V("Webcam", "Webcam", "Cámara Web",
       "A luz verde acende quando você pensa em pedir demissão.",
       "The green light comes on when you think about quitting.",
       "La luz verde se enciende cuando piensas en renunciar.",
       "Instalada em todos os monitores. Inclusive nos desligados.",
       "Installed on every monitor. Even the switched-off ones.",
       "Instalada en todos los monitores. Incluso en los apagados."),
     V("Webcam Tapada", "Taped Webcam", "Cámara Tapada",
       "Alguém tapou com fita. A luz continua acesa por baixo.",
       "Someone taped over it. The light stays on underneath.",
       "Alguien la tapó con cinta. La luz sigue encendida debajo.",
       "A TI mandou tirar a fita. Duas vezes.",
       "IT ordered the tape removed. Twice.",
       "TI ordenó quitar la cinta. Dos veces."))
def webcam(v):
    i = Img(17, 15)
    i.circ(8, 6, 6, "k").circ(8, 6, 3.4, "w").circ(8, 6, 2, "b").px(7, 5, "w")
    i.px(13, 2, "g" if v == 0 else "r").ret(6, 12, 10, 12, "k").ret(3, 13, 13, 14, "k")
    if v == 1:
        i.ret(3, 3, 13, 8, "y").px(3, 3, ".").px(13, 8, ".")
    return i


@obj("ti",
     V("Fita de Backup", "Backup Tape", "Cinta de Respaldo",
       "Backup de 1989. A etiqueta diz: \"de antes\".",
       "A 1989 backup. The label says: \"from before\".",
       "Respaldo de 1989. La etiqueta dice: \"de antes\".",
       "A TI não tem mais o leitor. A fita toca sozinha.",
       "IT no longer has the reader. The tape plays by itself.",
       "TI ya no tiene el lector. La cinta suena sola."),
     V("Fita Desenrolada", "Unspooled Tape", "Cinta Desenrollada",
       "Alguém puxou toda a fita. Ela forma uma assinatura.",
       "Someone pulled out all the tape. It forms a signature.",
       "Alguien sacó toda la cinta. Forma una firma.",
       "Desenrolada, mede exatamente a altura do prédio.",
       "Unspooled, it's exactly as long as the building is tall.",
       "Desenrollada, mide exactamente la altura del edificio."))
def fita_backup(v):
    i = Img(20, 15)
    i.ret(0, 0, 18, 10, "k").circ(5, 5, 2.6, "w").circ(13, 5, 2.6, "w").circ(5, 5, 1, "k").circ(13, 5, 1, "k")
    i.ret(3, 8, 15, 9, "a").ret(8, 4, 10, 6, "m")
    if v == 1:
        pts = [(9, 10), (8, 12), (4, 13), (2, 11), (6, 11), (11, 14), (15, 12), (19, 14)]
        for a, b in zip(pts, pts[1:]):
            i.linha(a[0], a[1], b[0], b[1], "m")
    return i


# ------------------------------------------------------------ Marketing


@obj("marketing",
     V("Megafone", "Megaphone", "Megáfono",
       "Para anunciar as metas. Os anúncios ecoam por horas.",
       "For announcing targets. The announcements echo for hours.",
       "Para anunciar las metas. Los anuncios resuenan durante horas.",
       "Só repete o slogan, não importa o que digam nele.",
       "It only repeats the slogan, whatever you say into it.",
       "Solo repite el eslogan, digas lo que digas."),
     V("Megafone Ligado", "Megaphone On", "Megáfono Encendido",
       "Ligado sozinho às 7h55. Chama os funcionários pelo número.",
       "It switches on by itself at 7:55 and calls staff by number.",
       "Se enciende solo a las 7:55 y llama a la gente por número.",
       "A pilha acabou em março. Ele continua chamando.",
       "The battery died in March. It keeps calling.",
       "La pila se acabó en marzo. Sigue llamando."))
def megafone(v):
    i = Img(21, 14)
    i.poli([(2, 5), (11, 1), (11, 12), (2, 8)], "o").ret(0, 5, 2, 8, "k").ret(11, 0, 12, 13, "w")
    i.ret(4, 8, 6, 12, "k").ret(5, 6, 9, 6, "w")
    if v == 1:
        i.linha(15, 3, 16, 5, "y").linha(16, 8, 15, 10, "y").linha(18, 1, 20, 5, "y").linha(20, 8, 18, 12, "y").ret(16, 6, 16, 7, "y")
    return i


@obj("marketing",
     V("Outdoor da Empresa", "Company Billboard", "Cartel de la Empresa",
       "\"Vellum Corp. Sempre com você.\" O outdoor fica dentro do prédio.",
       "\"Vellum Corp. Always with you.\" The billboard is inside the building.",
       "\"Vellum Corp. Siempre contigo.\" El cartel está dentro del edificio.",
       "O sorriso do mascote aumenta a cada trimestre.",
       "The mascot's smile grows every quarter.",
       "La sonrisa de la mascota crece cada trimestre."),
     V("Outdoor Rasgado", "Torn Billboard", "Cartel Rasgado",
       "Por baixo do cartaz novo aparece um cartaz mais velho, de 1950.",
       "Under the new poster there's an older one, from 1950.",
       "Debajo del cartel nuevo asoma uno más viejo, de 1950.",
       "Arrancam e ele volta inteiro no dia seguinte.",
       "They tear it down and it's whole again the next day.",
       "Lo arrancan y al día siguiente vuelve entero."))
def outdoor(v):
    i = Img(23, 18)
    i.ret(0, 0, 22, 11, "k").ret(1, 1, 21, 10, "w").ret(4, 12, 5, 17, "k").ret(17, 12, 18, 17, "k")
    i.circ(6, 5.5, 3.6, "y").px(5, 4, "k").px(7, 4, "k").ret(5, 7, 7, 7, "k").px(4, 6, "k").px(8, 6, "k")
    i.ret(12, 3, 19, 4, "o").ret(12, 6, 17, 6, "b").ret(12, 8, 18, 8, "b")
    if v == 1:
        i.poli([(9, 1), (21, 1), (21, 10), (14, 10), (16, 6)], "r").linha(9, 1, 16, 6, "w").linha(16, 6, 14, 10, "w")
        i.ret(17, 3, 19, 5, "a").px(18, 7, "a")
    return i


@obj("marketing",
     V("Alvo da Campanha", "Campaign Target", "Diana de la Campaña",
       "O público-alvo da campanha: os próprios funcionários.",
       "The campaign's target audience: the employees themselves.",
       "El público objetivo de la campaña: los propios empleados.",
       "Acertaram o centro. O centro era a sua mesa.",
       "They hit the bullseye. The bullseye was your desk.",
       "Dieron en el centro. El centro era tu escritorio."),
     V("Flecha Perdida", "Missed Arrow", "Flecha Perdida",
       "Errou o alvo. A meta foi mudada para onde a flecha caiu.",
       "It missed. The target was moved to where the arrow landed.",
       "Falló. La meta se movió adonde cayó la flecha.",
       "A flecha ainda está quente.",
       "The arrow is still warm.",
       "La flecha todavía está caliente."))
def alvo(v):
    i = Img(19, 19)
    i.circ(8, 9, 8, "r").circ(8, 9, 6, "w").circ(8, 9, 4, "r").circ(8, 9, 2, "w").circ(8, 9, 0.6, "r")
    if v == 0:
        i.linha(8, 9, 17, 1, "m").linha(9, 9, 18, 1, "m").ret(16, 0, 18, 0, "y").ret(18, 0, 18, 2, "y").px(17, 1, "y")
    else:
        i.linha(1, 2, 7, 0, "m").linha(1, 3, 7, 1, "m").ret(6, 0, 8, 1, "y").px(0, 2, "k")
    return i


@obj("marketing",
     V("Câmera Fotográfica", "Photo Camera", "Cámara de Fotos",
       "Das fotos do site. Em todas, há alguém a mais no fundo.",
       "Used for the website photos. Every one has an extra person in the back.",
       "De las fotos del sitio. En todas hay alguien de más al fondo.",
       "O flash dispara sozinho no corredor vazio.",
       "The flash goes off by itself in the empty hallway.",
       "El flash se dispara solo en el pasillo vacío."),
     V("Foto Revelando", "Developing Photo", "Foto Revelándose",
       "A foto sai antes de alguém apertar o botão.",
       "The photo comes out before anyone presses the button.",
       "La foto sale antes de que alguien pulse el botón.",
       "Revela devagar. Ainda não dá para ver quem é.",
       "It develops slowly. You can't tell who it is yet.",
       "Se revela despacio. Todavía no se ve quién es."))
def camera(v):
    i = Img(21, 19)
    off = 0 if v == 0 else 0
    i.ret(0, 3 + off, 20, 13 + off, "k").ret(3, 1, 7, 3, "k").ret(15, 1, 18, 2, "y")
    i.circ(10.5, 8.5, 4.4, "w").circ(10.5, 8.5, 3, "b").circ(10.5, 8.5, 1.2, "k").px(9, 7, "w")
    i.ret(1, 5, 3, 6, "a").px(18, 5, "r")
    if v == 1:
        i.ret(4, 13, 16, 18, "w").ret(6, 14, 14, 16, "a").circ(10, 15, 1, "k")
    return i


@obj("marketing",
     V("Microfone da Convenção", "Convention Microphone", "Micrófono de la Convención",
       "Da convenção anual. A plateia aplaude no mesmo segundo, sempre.",
       "From the annual convention. The audience always claps on the same second.",
       "De la convención anual. El público aplaude en el mismo segundo, siempre.",
       "Amplifica sussurros. Só os sussurros.",
       "It amplifies whispers. Only whispers.",
       "Amplifica susurros. Solo susurros."),
     V("Ao Vivo", "On Air", "En Vivo",
       "A luz vermelha diz que está no ar. Ninguém sabe para quem.",
       "The red light says it's on air. Nobody knows to whom.",
       "La luz roja dice que está al aire. Nadie sabe para quién.",
       "Transmitindo desde 1994, sem intervalo.",
       "Broadcasting since 1994, without a break.",
       "Transmitiendo desde 1994, sin pausa."))
def microfone(v):
    i = Img(13, 22)
    i.elipse(6, 4, 4, 4, "w")
    for y in range(1, 8, 2):
        i.ret(3, y, 9, y, "a")
    i.ret(4, 8, 8, 8, "k").ret(5, 9, 7, 14, "k").ret(6, 15, 6, 19, "k").ret(2, 20, 10, 21, "k")
    if v == 1:
        i.ret(5, 11, 7, 12, "r").px(1, 1, "r").px(11, 1, "r").px(0, 3, "r").px(12, 3, "r")
    return i


@obj("marketing",
     V("Paleta de Cores", "Color Palette", "Paleta de Colores",
       "As cores oficiais da marca. Nenhuma delas é alegre.",
       "The brand's official colors. None of them is cheerful.",
       "Los colores oficiales de la marca. Ninguno es alegre.",
       "Uma cor nova aparece na paleta todo mês. Ninguém sabe o nome.",
       "A new color appears on the palette every month. Nobody knows its name.",
       "Cada mes aparece un color nuevo en la paleta. Nadie sabe cuál es."),
     V("Paleta Cinza", "Gray Palette", "Paleta Gris",
       "Depois do rebranding, todas as cores viraram cinza.",
       "After the rebrand, every color turned gray.",
       "Tras el cambio de marca, todos los colores se volvieron grises.",
       "O pincel ainda está molhado de vermelho.",
       "The brush is still wet with red.",
       "El pincel sigue mojado de rojo."))
def paleta(v):
    i = Img(21, 16)
    i.elipse(9, 8, 9, 7, "a").circ(13, 11, 1.6, ".")
    tintas = ["r", "y", "b", "g", "h"] if v == 0 else ["k", "w", "k", "w", "k"]
    for c, (x, y) in zip(tintas, [(4, 5), (8, 3), (13, 4), (4, 10), (8, 12)]):
        i.circ(x, y, 1.4, c)
    i.linha(12, 15, 20, 6, "m").ret(18, 5, 20, 7, "k").px(20, 4, "r" if v == 1 else "b")
    return i


@obj("marketing",
     V("Lançamento do Produto", "Product Launch", "Lanzamiento del Producto",
       "O produto novo vai \"decolar\". Ninguém sabe qual é o produto.",
       "The new product will \"take off\". Nobody knows what it is.",
       "El nuevo producto va a \"despegar\". Nadie sabe cuál es.",
       "Foi lançado no mesmo dia em que o setor de testes foi fechado.",
       "It launched the same day the testing team was shut down.",
       "Se lanzó el mismo día que cerraron el área de pruebas."),
     V("Lançamento Adiado", "Launch Postponed", "Lanzamiento Aplazado",
       "Adiado pela 40ª vez. O cronograma diz \"em breve\".",
       "Postponed for the 40th time. The schedule says \"soon\".",
       "Aplazado por 40.ª vez. El cronograma dice \"pronto\".",
       "Ainda está na plataforma, apontado para baixo.",
       "It's still on the launch pad, pointed down.",
       "Sigue en la plataforma, apuntando hacia abajo."))
def foguete(v):
    i = Img(15, 22)
    i.poli([(7.5, 0), (11, 5), (11, 14), (4, 14), (4, 5)], "w").circ(7.5, 7, 1.7, "s")
    i.poli([(4, 10), (1, 15), (4, 15)], "r").poli([(11, 10), (14, 15), (11, 15)], "r").ret(5, 14, 10, 15, "k")
    i.ret(6, 2, 9, 3, "r")
    if v == 0:
        i.poli([(5, 16), (10, 16), (7.5, 21)], "o").poli([(6.5, 16), (8.5, 16), (7.5, 19)], "y")
    else:
        i.ret(0, 18, 14, 21, "k").ret(2, 16, 3, 17, "k").ret(12, 16, 13, 17, "k")
    return i


@obj("marketing",
     V("Curtida", "Like", "Me Gusta",
       "A publicação sobre \"clima feliz\" teve 4 mil curtidas. A empresa tem 300.",
       "The \"happy workplace\" post got 4,000 likes. The company has 300 staff.",
       "La publicación sobre el \"buen clima\" tuvo 4 mil me gusta. La empresa tiene 300.",
       "Todas as curtidas vêm da mesma conta: a do fundador.",
       "Every like comes from the same account: the founder's.",
       "Todos los me gusta vienen de la misma cuenta: la del fundador."),
     V("Coração Partido", "Broken Heart", "Corazón Roto",
       "Comentário mais curtido: \"me tirem daqui\".",
       "Top comment: \"get me out of here\".",
       "Comentario más votado: \"sáquenme de aquí\".",
       "O Marketing apagou e ele voltou com mais curtidas.",
       "Marketing deleted it and it came back with more likes.",
       "Marketing lo borró y volvió con más me gusta."))
def curtida(v):
    i = Img(17, 15)
    i.circ(4.5, 4.5, 4, "r").circ(11.5, 4.5, 4, "r").poli([(0.6, 6), (16.4, 6), (8, 14.5)], "r")
    i.px(3, 2, "w").px(2, 3, "w")
    if v == 1:
        i.linha(8, 2, 6, 6, ".").linha(6, 6, 9, 9, ".").linha(9, 9, 7, 13, ".")
    return i


@obj("marketing",
     V("Celular da Empresa", "Company Phone", "Celular de la Empresa",
       "Recebe notificações de reuniões marcadas para depois da sua saída.",
       "It gets notifications for meetings set after you've left.",
       "Recibe avisos de reuniones fijadas para después de tu salida.",
       "Bateria em 100% há cinco anos.",
       "Battery at 100% for five years.",
       "Batería al 100 % desde hace cinco años."),
     V("Tela Trincada", "Cracked Screen", "Pantalla Rota",
       "Trincou quando caiu no poço do elevador. Ainda toca.",
       "It cracked falling down the elevator shaft. It still rings.",
       "Se rajó al caer por el hueco del ascensor. Sigue sonando.",
       "199 mensagens não lidas, todas de um número interno.",
       "199 unread messages, all from an internal number.",
       "199 mensajes sin leer, todos de un número interno."))
def celular(v):
    i = Img(13, 22)
    i.ret(0, 0, 12, 21, "k").ret(1, 3, 11, 17, "s").ret(5, 1, 7, 1, "a").circ(6, 19.5, 1, "a")
    for x, y, c in [(2, 5, "y"), (5, 5, "g"), (8, 5, "o"), (2, 8, "r"), (5, 8, "b"), (8, 8, "h")]:
        i.ret(x, y, x + 1, y + 1, c)
    if v == 1:
        i.linha(3, 12, 9, 4, "w").linha(6, 8, 2, 16, "w").linha(6, 8, 11, 13, "w").ret(9, 2, 11, 3, "r")
    return i


@obj("marketing",
     V("Selo de Promoção", "Sale Sticker", "Sello de Oferta",
       "50% de desconto em horas de descanso.",
       "50% off rest hours.",
       "50 % de descuento en horas de descanso.",
       "A promoção acaba quando o último funcionário desistir.",
       "The offer ends when the last employee gives up.",
       "La oferta termina cuando el último empleado se rinda."),
     V("Selo de 99%", "99% Sticker", "Sello de 99 %",
       "\"99% dos funcionários recomendam.\" O 1% não foi encontrado.",
       "\"99% of employees recommend us.\" The 1% couldn't be found.",
       "\"El 99 % de los empleados nos recomienda.\" El 1 % no aparece.",
       "Colado em todos os espelhos do prédio.",
       "Stuck on every mirror in the building.",
       "Pegado en todos los espejos del edificio."))
def selo_promo(v):
    i = Img(19, 19)
    pts = []
    for k in range(24):
        a = k * math.pi / 12
        r = 9.2 if k % 2 == 0 else 7.2
        pts.append((9.5 + r * math.cos(a), 9.5 + r * math.sin(a)))
    i.poli(pts, "r" if v == 0 else "y").circ(9.5, 9.5, 6, "y" if v == 0 else "o", cheio=False, esp=0.7)
    escreve(i, 3, 7, "50%" if v == 0 else "99%", "w" if v == 0 else "k")
    return i


# ------------------------------------------------------------- Pesquisa


@obj("pesquisa",
     V("Tubos de Ensaio", "Test Tubes", "Tubos de Ensayo",
       "Amostras rotuladas com nomes de funcionários.",
       "Samples labeled with employee names.",
       "Muestras rotuladas con nombres de empleados.",
       "O tubo do meio esquenta quando alguém do RH passa.",
       "The middle tube warms up when someone from HR walks by.",
       "El tubo del medio se calienta cuando pasa alguien de RR. HH."),
     V("Amostra Fervendo", "Boiling Sample", "Muestra Hirviendo",
       "Ferve sem fogo. A Pesquisa chama de \"resultado esperado\".",
       "It boils without heat. Research calls it \"expected results\".",
       "Hierve sin fuego. Investigación lo llama \"resultado esperado\".",
       "A espuma sobe na direção da diretoria.",
       "The foam rises toward the boardroom.",
       "La espuma sube hacia la dirección."))
def tubos(v):
    i = Img(19, 20)
    liquidos = ["g", "r", "s"] if v == 0 else ["g", "p", "s"]
    for k, x in enumerate((3, 8, 13)):
        nivel = [10, 7, 12][k]
        i.ret(x, 3, x + 2, 15, "w").ret(x, nivel, x + 2, 15, liquidos[k]).px(x + 1, 16, liquidos[k])
    i.ret(0, 9, 18, 10, "m").ret(0, 17, 18, 18, "m").ret(1, 11, 1, 16, "m").ret(17, 11, 17, 16, "m")
    if v == 1:
        for x, y in [(8, 2), (10, 1), (9, 0), (7, 4), (11, 3), (8, 5)]:
            i.px(x, y, "p")
        i.px(9, 9, "w").px(8, 11, "w")
    return i


@obj("pesquisa",
     V("Frasco de Reagente", "Reagent Flask", "Matraz de Reactivo",
       "Reagente experimental. A etiqueta diz \"não devolver\".",
       "Experimental reagent. The label says \"do not return\".",
       "Reactivo experimental. La etiqueta dice \"no devolver\".",
       "Muda de cor quando alguém mente no laboratório.",
       "It changes color when someone lies in the lab.",
       "Cambia de color cuando alguien miente en el laboratorio."),
     V("Frasco Roxo", "Purple Flask", "Matraz Morado",
       "Ficou roxo na noite em que o vigia sumiu.",
       "It turned purple the night the guard disappeared.",
       "Se volvió morado la noche en que desapareció el vigilante.",
       "As bolhas sobem no ritmo de uma respiração.",
       "The bubbles rise to the rhythm of breathing.",
       "Las burbujas suben al ritmo de una respiración."))
def frasco(v):
    i = Img(17, 20)
    liq = "g" if v == 0 else "p"
    i.ret(6, 0, 10, 1, "w").ret(7, 2, 9, 7, "w").poli([(7, 7), (10, 7), (16, 19), (0, 19)], "w")
    i.poli([(4.2, 12), (12.8, 12), (15.4, 18.9), (1.6, 18.9)], liq)
    for x, y in ([(6, 14), (10, 16), (8, 10)] if v == 0 else [(5, 15), (9, 13), (11, 17), (8, 9), (8, 5)]):
        i.px(x, y, "w" if y >= 12 else liq)
    if v == 0:
        i.ret(5, 15, 11, 17, "a")
    return i


@obj("pesquisa",
     V("Microscópio", "Microscope", "Microscopio",
       "Na lâmina, uma célula com o logotipo da empresa.",
       "On the slide, a cell with the company logo.",
       "En el portaobjetos, una célula con el logo de la empresa.",
       "Quem olha muito tempo começa a ver o próprio crachá.",
       "Look too long and you start seeing your own badge.",
       "Quien mira mucho tiempo empieza a ver su propia credencial."),
     V("Microscópio Aceso", "Lit Microscope", "Microscopio Encendido",
       "A luz de baixo é vermelha. O manual diz que é branca.",
       "The light underneath is red. The manual says white.",
       "La luz de abajo es roja. El manual dice que es blanca.",
       "Ficou ligado a noite toda, apontado para uma lâmina vazia.",
       "It stayed on all night, aimed at an empty slide.",
       "Quedó encendido toda la noche, apuntando a un portaobjetos vacío."))
def microscopio(v):
    i = Img(16, 21)
    i.ret(5, 0, 8, 1, "k").linha(6, 2, 8, 10, "w").linha(7, 2, 9, 10, "w").linha(8, 2, 10, 10, "w")
    i.ret(8, 11, 10, 12, "k").ret(3, 13, 13, 13, "k").ret(12, 6, 13, 17, "k").ret(10, 6, 12, 7, "k")
    i.ret(6, 14, 8, 15, "y" if v == 0 else "r").ret(2, 18, 15, 20, "k").ret(6, 12, 9, 12, "s")
    if v == 1:
        i.px(4, 15, "r").px(10, 15, "r").px(7, 16, "r")
    return i


@obj("pesquisa",
     V("Modelo de Átomo", "Atom Model", "Modelo de Átomo",
       "O núcleo é o fundador. Os elétrons são os funcionários.",
       "The nucleus is the founder. The electrons are the staff.",
       "El núcleo es el fundador. Los electrones, los empleados.",
       "Gira sozinho na estante, cada vez mais rápido.",
       "It spins by itself on the shelf, faster and faster.",
       "Gira solo en la estantería, cada vez más rápido."),
     V("Átomo Instável", "Unstable Atom", "Átomo Inestable",
       "Um elétron escapou da órbita. Foi visto no 12º andar.",
       "An electron escaped its orbit. It was seen on the 12th floor.",
       "Un electrón escapó de su órbita. Lo vieron en el piso 12.",
       "A Pesquisa jura que é só um modelo de plástico.",
       "Research swears it's just a plastic model.",
       "Investigación jura que es solo un modelo de plástico."))
def atomo(v):
    i = Img(21, 21)
    for ang in (0, math.pi / 3, 2 * math.pi / 3):
        for k in range(120):
            t = k * 2 * math.pi / 120
            x, y = 9.5 * math.cos(t), 3.6 * math.sin(t)
            xr, yr = x * math.cos(ang) - y * math.sin(ang), x * math.sin(ang) + y * math.cos(ang)
            i.px(int(round(10 + xr)), int(round(10 + yr)), "b")
    i.circ(10, 10, 2.4, "r").px(9, 9, "h")
    eletrons = [(19, 10), (5, 2), (5, 18)] if v == 0 else [(19, 10), (5, 18), (18, 1)]
    for x, y in eletrons:
        i.ret(x - 1, y - 1, x, y, "y")
    if v == 1:
        i.px(16, 3, "y").px(14, 5, "y")
    return i


@obj("pesquisa",
     V("Fita de DNA", "DNA Strand", "Cadena de ADN",
       "Amostra coletada no exame admissional. Sem consentimento.",
       "A sample taken at the pre-hire checkup. Without consent.",
       "Muestra tomada en el examen de ingreso. Sin consentimiento.",
       "Dois funcionários diferentes. O mesmo DNA.",
       "Two different employees. The same DNA.",
       "Dos empleados distintos. El mismo ADN."),
     V("DNA Alterado", "Altered DNA", "ADN Alterado",
       "Um degrau está fora do lugar. A Pesquisa diz que é melhoria.",
       "One rung is out of place. Research calls it an improvement.",
       "Un peldaño está fuera de lugar. Investigación dice que es una mejora.",
       "Pertence a alguém que ainda não foi contratado.",
       "It belongs to someone who hasn't been hired yet.",
       "Pertenece a alguien que todavía no fue contratado."))
def dna(v):
    i = Img(13, 22)
    for y in range(22):
        a = y * 2 * math.pi / 11
        x1 = 6 + 5 * math.sin(a)
        x2 = 6 - 5 * math.sin(a)
        if y % 2 == 0:
            c = "w" if not (v == 1 and y == 10) else "r"
            i.linha(int(round(min(x1, x2))) + 1, y, int(round(max(x1, x2))) - 1, y, c)
        i.px(int(round(x1)), y, "b").px(int(round(x2)), y, "h")
    return i


@obj("pesquisa",
     V("Ímã de Laboratório", "Lab Magnet", "Imán de Laboratorio",
       "Atrai clipes, grampos e, às vezes, estagiários.",
       "It attracts paper clips, staples and, sometimes, interns.",
       "Atrae clips, grapas y, a veces, becarios.",
       "Os relógios do andar atrasam perto dele.",
       "The floor's clocks run slow near it.",
       "Los relojes del piso se atrasan cerca de él."),
     V("Ímã Carregado", "Loaded Magnet", "Imán Cargado",
       "Grudou tudo o que havia de metal na gaveta. E uma aliança.",
       "It grabbed every metal thing in the drawer. And a wedding ring.",
       "Atrapó todo el metal del cajón. Y una alianza.",
       "Ninguém consegue soltar os clipes. Já tentaram com alicate.",
       "Nobody can pull the clips off. They tried pliers.",
       "Nadie puede soltar los clips. Lo intentaron con alicate."))
def ima(v):
    i = Img(19, 19)
    i.circ(9, 8, 8, "r").circ(9, 8, 4, ".").apaga(5, 8, 13, 18).ret(1, 8, 4, 13, "r").ret(14, 8, 17, 13, "r")
    i.ret(1, 14, 4, 16, "w").ret(14, 14, 17, 16, "w")
    if v == 1:
        i.borda(1, 17, 3, 18, "k").borda(14, 17, 16, 18, "k").circ(9, 17, 1.4, "y", cheio=False).px(6, 18, "k").px(12, 17, "k")
    else:
        for x, y in [(6, 15), (7, 13), (11, 13), (12, 15)]:
            i.px(x, y, "b")
    return i


@obj("pesquisa",
     V("Cobaia", "Lab Rat", "Cobaya",
       "Cobaia 0041. Responde pelo nome de um ex-diretor.",
       "Test subject 0041. It answers to a former director's name.",
       "Cobaya 0041. Responde al nombre de un exdirector.",
       "Encontra a saída do labirinto mais rápido que os funcionários.",
       "It finds the maze exit faster than the staff do.",
       "Encuentra la salida del laberinto más rápido que el personal."),
     V("Gaiola Aberta", "Open Cage", "Jaula Abierta",
       "A gaiola foi aberta por dentro.",
       "The cage was opened from the inside.",
       "La jaula se abrió desde dentro.",
       "O rato fugiu. O relatório dele continua chegando toda sexta.",
       "The rat escaped. Its report still arrives every Friday.",
       "La rata escapó. Su informe sigue llegando cada viernes."))
def cobaia(v):
    i = Img(21, 16)
    if v == 0:
        i.elipse(9, 10, 6, 4, "w").poli([(14, 8), (19, 10.5), (14, 13)], "w").circ(5, 6, 1.6, "h").circ(9, 6, 1.6, "h")
        i.px(17, 9, "r").px(19, 11, "h").linha(3, 12, 0, 15, "h").linha(0, 15, 2, 15, "h").ret(6, 14, 7, 15, "h").ret(12, 14, 13, 15, "h")
        return i
    i.ret(1, 1, 19, 1, "k").ret(1, 15, 19, 15, "k")
    for x in range(1, 20, 3):
        i.ret(x, 1, x, 15, "k")
    i.apaga(10, 2, 12, 14).ret(13, 2, 15, 14, "k").ret(16, 4, 16, 12, "w").ret(3, 13, 7, 14, "a")
    return i


@obj("pesquisa",
     V("Cérebro no Pote", "Brain in a Jar", "Cerebro en un Frasco",
       "Doação de um ex-funcionário. Ele ainda está na folha de pagamento.",
       "Donated by a former employee. He's still on the payroll.",
       "Donación de un exempleado. Sigue en la nómina.",
       "Etiqueta: \"mente brilhante, 1961\".",
       "Label: \"brilliant mind, 1961\".",
       "Etiqueta: \"mente brillante, 1961\"."),
     V("Pote Rachado", "Cracked Jar", "Frasco Rajado",
       "O pote rachou durante a reunião de metas.",
       "The jar cracked during the targets meeting.",
       "El frasco se rajó durante la reunión de metas.",
       "Pinga um líquido verde que cheira a café.",
       "It drips a green liquid that smells of coffee.",
       "Gotea un líquido verde que huele a café."))
def cerebro(v):
    i = Img(16, 21)
    i.ret(3, 0, 12, 2, "k").ret(1, 3, 14, 20, "w").ret(2, 4, 13, 19, "g")
    i.elipse(7.5, 11, 4.5, 3.6, "h").linha(5, 9, 6, 12, "r").linha(9, 8, 8, 11, "r").linha(10, 12, 7, 13, "r").ret(7, 14, 8, 16, "h")
    i.px(3, 6, "w").px(4, 5, "w")
    if v == 1:
        i.linha(13, 5, 11, 9, "k").linha(11, 9, 13, 12, "k").ret(13, 20, 15, 20, "g").px(15, 19, "g")
    return i


@obj("pesquisa",
     V("Placa de Petri", "Petri Dish", "Placa de Petri",
       "Cultura do bebedouro do 22º andar. Ainda cresce.",
       "A culture from the 22nd-floor water cooler. Still growing.",
       "Cultivo del dispensador de agua del piso 22. Sigue creciendo.",
       "As colônias se afastam de quem chega perto.",
       "The colonies shrink away from anyone who comes near.",
       "Las colonias se apartan de quien se acerca."),
     V("Colônia que Olha", "Watching Colony", "Colonia que Mira",
       "As colônias formaram um olho. Ele pisca.",
       "The colonies formed an eye. It blinks.",
       "Las colonias formaron un ojo. Parpadea.",
       "O olho acompanha o crachá de quem entra no laboratório.",
       "The eye follows the badge of whoever enters the lab.",
       "El ojo sigue la credencial de quien entra al laboratorio."))
def petri(v):
    i = Img(19, 19)
    i.circ(9, 9, 9, "w").circ(9, 9, 7.6, "a")
    if v == 0:
        for x, y, c, r in [(5, 6, "g", 1.6), (12, 5, "y", 1.2), (10, 11, "p", 2), (5, 12, "g", 1), (13, 13, "y", 1)]:
            i.circ(x, y, r, c)
    else:
        i.elipse(9, 9, 6, 3.2, "g").elipse(9, 9, 4.6, 2.2, "a").circ(9, 9, 1.8, "p").px(9, 9, "k")
        i.px(3, 4, "y").px(15, 14, "y")
    return i


@obj("pesquisa",
     V("Termômetro", "Thermometer", "Termómetro",
       "Marca a temperatura do clima organizacional.",
       "It measures the organizational climate.",
       "Mide la temperatura del clima laboral.",
       "Sobe dois graus quando o diretor entra.",
       "It rises two degrees when the director walks in.",
       "Sube dos grados cuando entra el director."),
     V("Termômetro Congelado", "Frozen Thermometer", "Termómetro Congelado",
       "Marca abaixo de zero numa sala sem janelas e sem ar.",
       "It reads below zero in a room with no windows and no air.",
       "Marca bajo cero en una sala sin ventanas ni aire.",
       "O gelo se forma de dentro para fora.",
       "The ice forms from the inside out.",
       "El hielo se forma de dentro hacia fuera."))
def termometro(v):
    i = Img(11, 22)
    i.ret(3, 0, 7, 16, "w").circ(5, 18, 3.2, "w")
    for y in range(2, 15, 3):
        i.ret(8, y, 9, y, "k")
    if v == 0:
        i.ret(4, 4, 6, 17, "r").circ(5, 18, 2.2, "r")
    else:
        i.ret(4, 13, 6, 17, "b").circ(5, 18, 2.2, "b")
        for x, y in [(1, 3), (2, 7), (1, 11), (9, 1), (10, 16), (0, 18)]:
            i.px(x, y, "s")
    return i
