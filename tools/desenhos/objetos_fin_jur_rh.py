"""Objetos do Financeiro, do Jurídico e do RH."""
from registro import Img, V, obj, escreve

# ------------------------------------------------------------ Financeiro


@obj("financeiro",
     V("Calculadora", "Calculator", "Calculadora",
       "Toda conta dá o mesmo resultado: o seu salário.",
       "Every sum comes out the same: your salary.",
       "Todas las cuentas dan lo mismo: tu sueldo.",
       "Soma sempre um centavo a mais. O centavo vai para algum lugar.",
       "It always adds one extra cent. The cent goes somewhere.",
       "Siempre suma un centavo de más. El centavo va a algún lado."),
     V("Calculadora Travada", "Frozen Calculator", "Calculadora Bloqueada",
       "Travou num número negativo e se recusa a apagar.",
       "It froze on a negative number and refuses to clear.",
       "Se quedó en un número negativo y no se borra.",
       "Arrancaram a tecla de dividir. Agora só multiplica.",
       "The divide key was ripped out. Now it only multiplies.",
       "Le arrancaron la tecla de dividir. Ahora solo multiplica."))
def calculadora(v):
    i = Img(14, 19)
    i.ret(0, 0, 13, 18, "k").ret(2, 2, 11, 7, "g" if v == 0 else "s")
    escreve(i, 6, 2 + 0, "99" if v == 0 else "-9", "k" if v == 0 else "r")
    for linha in range(4):
        for col in range(4):
            x, y = 2 + col * 3, 9 + linha * 2 + linha
            c = "o" if (col == 3 and linha == 3) else ("y" if col == 3 else "w")
            if v == 1 and col == 3 and linha == 1:
                continue
            i.ret(x, y, x + 1, y + 1, c)
    return i


@obj("financeiro",
     V("Cofre do Financeiro", "Finance Safe", "Caja Fuerte de Finanzas",
       "A combinação muda toda vez que alguém a decora.",
       "The combination changes whenever someone memorizes it.",
       "La combinación cambia cada vez que alguien la memoriza.",
       "Dentro, só recibos de coisas que a empresa nunca comprou.",
       "Inside, only receipts for things the company never bought.",
       "Dentro, solo recibos de cosas que la empresa nunca compró."),
     V("Cofre Aberto", "Open Safe", "Caja Fuerte Abierta",
       "Aberto e cheio. O alarme tocou mesmo assim.",
       "Open and full. The alarm went off anyway.",
       "Abierta y llena. La alarma sonó de todas formas.",
       "Ninguém abriu. Ele abriu sozinho na hora do fechamento.",
       "Nobody opened it. It opened itself at closing time.",
       "Nadie la abrió. Se abrió sola a la hora del cierre."))
def cofre(v):
    i = Img(19, 18)
    i.ret(0, 0, 17, 16, "k").ret(1, 17, 3, 17, "k").ret(14, 17, 16, 17, "k")
    if v == 0:
        i.borda(2, 2, 15, 14, "a").circ(8.5, 8, 3.2, "w").circ(8.5, 8, 1.2, "k").px(8, 4, "r").ret(12, 6, 13, 10, "y")
    else:
        i.ret(2, 2, 15, 14, "k").ret(3, 9, 14, 9, "a")
        for x in (3, 7, 11):
            i.ret(x, 7, x + 2, 8, "y").ret(x, 12, x + 2, 13, "g")
        i.poli([(16, 1), (18.9, 3), (18.9, 16), (16, 15)], "a").px(17, 8, "w").px(17, 9, "w")
    return i


@obj("financeiro",
     V("Pilhas de Moedas", "Coin Stacks", "Pilas de Monedas",
       "Contadas três vezes. Cada vez sobra uma moeda.",
       "Counted three times. Each time there's one coin too many.",
       "Contadas tres veces. Cada vez sobra una moneda.",
       "O troco do café de 1983. Ainda está no balanço.",
       "The change from the 1983 coffee. Still on the balance sheet.",
       "El cambio del café de 1983. Sigue en el balance."),
     V("Moeda Comemorativa", "Commemorative Coin", "Moneda Conmemorativa",
       "Cunhada para os 100 anos da empresa. A empresa tem 60.",
       "Minted for the company's 100th year. The company is 60.",
       "Acuñada por los 100 años de la empresa. La empresa tiene 60.",
       "Cara: o fundador. Coroa: o fundador de costas.",
       "Heads: the founder. Tails: the founder's back.",
       "Cara: el fundador. Cruz: el fundador de espaldas."))
def moedas(v):
    if v == 0:
        i = Img(18, 16)
        for x0, alt in [(1, 9), (7, 13), (13, 6)]:
            for k in range(alt):
                y = 15 - k
                i.ret(x0, y, x0 + 4, y, "y" if k % 2 == 0 else "o")
            i.ret(x0 + 1, 15 - alt, x0 + 3, 15 - alt, "y")
        return i
    i = Img(17, 17)
    i.circ(8, 8, 8, "o").circ(8, 8, 6.6, "y")
    escreve(i, 7, 6, "$", "o")
    i.px(4, 4, "w").px(5, 3, "w")
    return i


@obj("financeiro",
     V("Cédula", "Banknote", "Billete",
       "O rosto na nota é do fundador. Ele pisca.",
       "The face on the bill is the founder's. He blinks.",
       "La cara del billete es la del fundador. Parpadea.",
       "Encontrada no cofre. O número de série é a sua matrícula.",
       "Found in the safe. The serial number is your employee ID.",
       "Encontrado en la caja fuerte. El número de serie es tu legajo."),
     V("Cédula Queimada", "Burnt Banknote", "Billete Quemado",
       "Sobrou da fogueira de documentos de 1999.",
       "Left over from the 1999 document bonfire.",
       "Quedó de la hoguera de documentos de 1999.",
       "O canto queimado continua quente.",
       "The burnt corner is still warm.",
       "La esquina quemada sigue caliente."))
def cedula(v):
    i = Img(23, 13)
    i.ret(0, 0, 22, 12, "g").borda(1, 1, 21, 11, "w").elipse(11, 6, 3.4, 4, "a").px(10, 5, "k").px(12, 5, "k")
    i.ret(10, 8, 12, 8, "k")
    escreve(i, 3, 3, "1", "w")
    escreve(i, 17, 5, "1", "w")
    if v == 1:
        i.poli([(15, 13), (23, 4), (23, 13)], ".").linha(15, 12, 22, 5, "k").linha(16, 12, 22, 6, "k").px(19, 10, "o").px(21, 8, "o")
    return i


@obj("financeiro",
     V("Cofrinho", "Piggy Bank", "Alcancía",
       "Fundo de emergência do setor. Nunca houve uma emergência que bastasse.",
       "The department's emergency fund. No emergency was ever enough.",
       "Fondo de emergencia del área. Ninguna emergencia fue suficiente.",
       "Faz barulho de moeda mesmo vazio.",
       "It rattles with coins even when empty.",
       "Suena a monedas aunque esté vacía."),
     V("Cofrinho Quebrado", "Broken Piggy Bank", "Alcancía Rota",
       "Quebrado na reunião de corte de custos.",
       "Smashed during the cost-cutting meeting.",
       "Rota en la reunión de recorte de gastos.",
       "Caíram dele mais moedas do que cabiam.",
       "More coins fell out of it than it could hold.",
       "Salieron de ella más monedas de las que cabían."))
def cofrinho(v):
    i = Img(19, 15)
    i.elipse(8.5, 7.5, 7.5, 5.5, "h").poli([(4, 3), (6, 0), (8, 3)], "h").ret(15, 6, 18, 9, "h")
    i.px(17, 7, "r").px(17, 8, "r").px(12, 5, "k").ret(6, 2, 10, 2, "k")
    i.ret(3, 12, 4, 14, "h").ret(12, 12, 13, 14, "h").px(0, 6, "h").px(0, 5, "h")
    if v == 1:
        i.linha(5, 4, 8, 8, "k").linha(8, 8, 6, 12, "k").linha(8, 8, 11, 10, "k")
        i.ret(1, 13, 2, 14, "y").ret(6, 13, 7, 14, "y").ret(9, 14, 10, 14, "y").ret(15, 13, 16, 14, "y")
    return i


@obj("financeiro",
     V("Recibo", "Receipt", "Recibo",
       "Compra: um minuto do seu tempo. Valor: tudo.",
       "Purchase: one minute of your time. Total: everything.",
       "Compra: un minuto de tu tiempo. Total: todo.",
       "Reembolso negado. Motivo: o funcionário não existe.",
       "Refund denied. Reason: employee does not exist.",
       "Reembolso denegado. Motivo: el empleado no existe."),
     V("Recibo Carimbado", "Stamped Receipt", "Recibo Sellado",
       "Pago. O carimbo é de um banco que faliu em 1930.",
       "Paid. The stamp is from a bank that failed in 1930.",
       "Pagado. El sello es de un banco que quebró en 1930.",
       "O total não cabe no papel. Continua no verso.",
       "The total doesn't fit on the page. It continues on the back.",
       "El total no cabe en el papel. Sigue al dorso."))
def recibo(v):
    i = Img(13, 22)
    i.ret(1, 0, 11, 20, "w")
    for x in range(1, 12, 2):
        i.px(x, 21, "w")
    for y in range(2, 15, 2):
        i.ret(2, y, 2 + (y * 7) % 5 + 2, y, "k").ret(8, y, 10, y, "k")
    i.ret(2, 17, 10, 18, "g")
    if v == 1:
        i.circ(7, 10, 3.4, "r", cheio=False).px(7, 10, "r").px(6, 9, "r").px(8, 11, "r")
    return i


@obj("financeiro",
     V("Cartão Corporativo", "Corporate Card", "Tarjeta Corporativa",
       "Limite ilimitado. Cada compra desconta das suas férias.",
       "No limit. Every purchase comes out of your vacation days.",
       "Sin límite. Cada compra descuenta de tus vacaciones.",
       "O nome impresso é o seu. Você nunca pediu um.",
       "The name printed on it is yours. You never asked for one.",
       "El nombre impreso es el tuyo. Nunca pediste una."),
     V("Cartão Cortado", "Cut-Up Card", "Tarjeta Cortada",
       "Cortado ao meio na demissão. As metades continuam passando.",
       "Cut in half at the dismissal. Both halves still work.",
       "Cortada por la mitad en el despido. Las dos mitades siguen pasando.",
       "A fatura continua chegando no nome de quem saiu.",
       "The bills keep coming in the name of someone who left.",
       "Las facturas siguen llegando a nombre de quien se fue."))
def cartao(v):
    i = Img(21, 14)
    c = "b" if v == 0 else "k"
    i.ret(0, 0, 20, 13, c).px(0, 0, ".").px(20, 0, ".").px(0, 13, ".").px(20, 13, ".")
    i.ret(2, 4, 5, 7, "y").ret(3, 5, 4, 6, "o")
    for x in range(2, 18, 4):
        i.ret(x, 9, x + 2, 9, "w")
    i.ret(2, 11, 9, 11, "a").ret(14, 2, 18, 3, "r" if v == 0 else "y")
    if v == 1:
        i.linha(8, 0, 13, 13, ".").linha(9, 0, 14, 13, ".")
    return i


@obj("financeiro",
     V("Caixa Registradora", "Cash Register", "Caja Registradora",
       "Registra vendas que ainda não aconteceram.",
       "It rings up sales that haven't happened yet.",
       "Registra ventas que todavía no ocurrieron.",
       "A gaveta abre sozinha quando alguém mente sobre as horas extras.",
       "The drawer opens itself when someone lies about overtime.",
       "El cajón se abre solo cuando alguien miente sobre las horas extra."),
     V("Gaveta Aberta", "Open Drawer", "Cajón Abierto",
       "Está cheia. Ninguém vendeu nada.",
       "It's full. Nobody sold anything.",
       "Está lleno. Nadie vendió nada.",
       "Notas de dinheiro de jogo de tabuleiro, todas carimbadas.",
       "Board-game money, every bill stamped.",
       "Billetes de juego de mesa, todos sellados."))
def caixa_registradora(v):
    i = Img(21, 18)
    i.ret(13, 0, 19, 4, "k").ret(14, 1, 18, 3, "g").poli([(1, 5), (19, 5), (20, 13), (0, 13)], "k")
    for y in (7, 9, 11):
        for x in range(3, 18, 3):
            i.ret(x, y, x + 1, y, "w")
    i.ret(0, 14, 20, 17, "a").ret(9, 15, 11, 15, "m")
    if v == 1:
        i.ret(0, 14, 20, 17, "m").ret(2, 14, 5, 16, "g").ret(7, 14, 10, 16, "g").ret(12, 15, 13, 16, "y").ret(15, 15, 16, 16, "y")
        i.ret(18, 14, 19, 16, "w")
    return i


@obj("financeiro",
     V("Planilha de Custos", "Cost Spreadsheet", "Hoja de Costos",
       "A célula vermelha é o seu salário. Está sendo revisada.",
       "The red cell is your salary. It's under review.",
       "La celda roja es tu sueldo. Está en revisión.",
       "Tem 40 abas. A última se chama \"subsolo\".",
       "It has 40 tabs. The last one is called \"basement\".",
       "Tiene 40 pestañas. La última se llama \"sótano\"."),
     V("Planilha com Erro", "Broken Spreadsheet", "Hoja con Error",
       "Erro de referência circular. A planilha refere a você.",
       "Circular reference error. The spreadsheet refers to you.",
       "Error de referencia circular. La hoja hace referencia a ti.",
       "Toda fórmula dá zero, menos a de demissões.",
       "Every formula returns zero except the layoffs one.",
       "Toda fórmula da cero, menos la de despidos."))
def planilha(v):
    i = Img(21, 17)
    i.ret(0, 0, 20, 16, "w").ret(0, 0, 20, 2, "g").ret(0, 0, 2, 16, "a")
    for x in range(2, 21, 5):
        i.ret(x, 0, x, 16, "a")
    for y in range(2, 17, 3):
        i.ret(0, y, 20, y, "a")
    if v == 0:
        i.ret(8, 9, 11, 10, "r").ret(13, 3, 16, 4, "y")
    else:
        for x0, y0 in [(3, 3), (8, 6), (13, 9), (18, 12), (8, 12)]:
            i.ret(x0, y0, x0 + 1, y0 + 1, "r")
    return i


@obj("financeiro",
     V("Saco de Dinheiro", "Money Bag", "Bolsa de Dinero",
       "Bônus anual da diretoria. Pesa o salário de um andar inteiro.",
       "The board's annual bonus. It weighs a whole floor's salary.",
       "El bono anual de la dirección. Pesa el sueldo de un piso entero.",
       "Ninguém assina o recebimento. Ele sempre some na mesma noite.",
       "Nobody signs for it. It always vanishes the same night.",
       "Nadie firma la entrega. Siempre desaparece esa misma noche."),
     V("Saco Furado", "Leaking Money Bag", "Bolsa Agujereada",
       "As moedas que caem do furo levam até a sala do diretor.",
       "The coins falling out lead to the director's office.",
       "Las monedas que caen llevan hasta la oficina del director.",
       "O furo foi feito por dentro.",
       "The hole was made from the inside.",
       "El agujero se hizo desde dentro."))
def saco_dinheiro(v):
    i = Img(17, 19)
    i.elipse(8, 12.5, 7.5, 6, "a").poli([(5, 6), (11, 6), (13, 1), (3, 1)], "a").ret(5, 5, 11, 6, "m")
    i.linha(6, 0, 4, 2, "m").linha(10, 0, 12, 2, "m")
    escreve(i, 7, 10, "$", "g")
    if v == 1:
        i.ret(12, 16, 13, 17, "k").px(14, 18, "y").px(16, 17, "y").ret(15, 18, 16, 18, "y")
    return i


@obj("financeiro",
     V("Barra de Ouro", "Gold Bar", "Lingote de Oro",
       "Peso de papel da sala de reuniões. É de verdade.",
       "The boardroom's paperweight. It's real.",
       "El pisapapeles de la sala de juntas. Es de verdad.",
       "Gravado nela: \"reserva para o fim\".",
       "Engraved on it: \"reserved for the end\".",
       "Tiene grabado: \"reserva para el final\"."),
     V("Barras Empilhadas", "Stacked Gold Bars", "Lingotes Apilados",
       "Encontradas atrás de uma parede falsa do 12º andar.",
       "Found behind a false wall on the 12th floor.",
       "Encontrados detrás de una pared falsa del piso 12.",
       "O inventário diz que são de chumbo.",
       "The inventory says they're lead.",
       "El inventario dice que son de plomo."))
def ouro(v):
    i = Img(21, 14)
    if v == 0:
        i.poli([(0, 13), (4, 6), (16, 6), (20, 13)], "o").poli([(3, 13), (6, 8), (14, 8), (17, 13)], "y")
        i.px(7, 9, "w").px(8, 9, "w")
        return i
    for dx, dy in [(0, 7), (10, 7), (5, 1)]:
        i.poli([(dx, dy + 6), (dx + 2, dy), (dx + 9, dy), (dx + 11, dy + 6)], "o")
        i.poli([(dx + 1.5, dy + 6), (dx + 3, dy + 2), (dx + 8, dy + 2), (dx + 9.5, dy + 6)], "y")
    return i


# ------------------------------------------------------------ Jurídico


@obj("juridico",
     V("Martelo do Comitê", "Committee Gavel", "Mazo del Comité",
       "Bate sozinho quando uma decisão já foi tomada sem você.",
       "It bangs by itself when a decision was made without you.",
       "Golpea solo cuando una decisión ya se tomó sin ti.",
       "Usado em todas as audiências internas. Ninguém foi absolvido.",
       "Used at every internal hearing. Nobody was ever acquitted.",
       "Usado en todas las audiencias internas. Nadie fue absuelto."),
     V("Martelo Rachado", "Cracked Gavel", "Mazo Rajado",
       "Rachou na audiência do caso 0001. O caso continua aberto.",
       "It cracked at the case 0001 hearing. The case is still open.",
       "Se rajó en la audiencia del caso 0001. El caso sigue abierto.",
       "O cabo tem marcas de dentes.",
       "The handle has tooth marks.",
       "El mango tiene marcas de dientes."))
def martelo(v):
    i = Img(21, 15)
    i.poli([(2, 3), (7, 0), (12, 6), (7, 9)], "m").linha(3, 2, 8, 8, "y").linha(6, 1, 11, 7, "y")
    i.linha(9, 6, 17, 12, "m").linha(10, 6, 18, 12, "m").linha(9, 7, 17, 13, "m")
    i.ret(8, 13, 20, 14, "k").ret(10, 12, 18, 12, "m")
    if v == 1:
        i.px(13, 9, ".").px(14, 10, ".").px(13, 10, ".").linha(4, 3, 6, 6, "k")
    return i


@obj("juridico",
     V("Balança da Justiça", "Scales of Justice", "Balanza de la Justicia",
       "Equilibrada. Dos dois lados, contratos do mesmo cliente.",
       "Balanced. Both pans hold contracts from the same client.",
       "Equilibrada. En los dos platos, contratos del mismo cliente.",
       "Pende para o lado de quem tem mais tempo de casa.",
       "It tips toward whoever has more seniority.",
       "Se inclina hacia quien tiene más antigüedad."),
     V("Balança Torta", "Tilted Scales", "Balanza Torcida",
       "Uma moeda de um lado. Um funcionário do outro. A moeda pesa mais.",
       "A coin on one side. An employee on the other. The coin weighs more.",
       "Una moneda de un lado. Un empleado del otro. La moneda pesa más.",
       "Torta desde a fusão. O Jurídico diz que está certa.",
       "Tilted since the merger. Legal says it's correct.",
       "Torcida desde la fusión. Jurídico dice que está bien."))
def balanca(v):
    i = Img(21, 19)
    i.ret(9, 2, 10, 16, "y").ret(5, 17, 14, 18, "y").ret(8, 0, 11, 1, "y")
    if v == 0:
        i.ret(2, 3, 17, 3, "y")
        for cx in (3, 16):
            i.linha(cx, 4, cx - 2, 9, "k").linha(cx, 4, cx + 2, 9, "k").ret(cx - 3, 10, cx + 3, 10, "y").ret(cx - 2, 11, cx + 2, 11, "y")
        i.ret(1, 8, 4, 9, "w").ret(15, 8, 18, 9, "w")
    else:
        i.linha(2, 1, 17, 6, "y")
        i.linha(2, 2, 0, 6, "k").linha(2, 2, 4, 6, "k").ret(-1, 7, 5, 7, "y").ret(0, 8, 4, 8, "y").px(2, 6, "g")
        i.linha(17, 7, 15, 12, "k").linha(17, 7, 19, 12, "k").ret(14, 13, 20, 13, "y").ret(15, 14, 19, 14, "y")
        i.circ(17, 11, 1.3, "g")
    return i


@obj("juridico",
     V("Código Interno", "Internal Code", "Código Interno",
       "Regulamento da empresa, 4.000 páginas. A última foi arrancada.",
       "Company rulebook, 4,000 pages. The last one was torn out.",
       "Reglamento de la empresa, 4.000 páginas. La última fue arrancada.",
       "Artigo 1º: o funcionário pertence ao prédio.",
       "Article 1: the employee belongs to the building.",
       "Artículo 1: el empleado pertenece al edificio."),
     V("Código Rasurado", "Defaced Rulebook", "Código Tachado",
       "Alguém riscou a capa. Por dentro, as regras se reescreveram.",
       "Someone defaced the cover. Inside, the rules rewrote themselves.",
       "Alguien tachó la portada. Dentro, las reglas se reescribieron.",
       "A edição nova proíbe ler a edição antiga.",
       "The new edition forbids reading the old one.",
       "La nueva edición prohíbe leer la anterior."))
def codigo(v):
    i = Img(16, 20)
    i.ret(1, 0, 13, 19, "m").ret(13, 1, 14, 18, "w").ret(3, 0, 3, 19, "k")
    i.ret(5, 3, 11, 4, "y").ret(6, 6, 10, 6, "y").ret(5, 15, 11, 15, "y")
    i.circ(8, 10.5, 2.4, "y", cheio=False)
    if v == 1:
        i.linha(4, 2, 12, 17, "r").linha(5, 2, 13, 17, "r").linha(12, 2, 4, 17, "r").linha(13, 2, 5, 17, "r")
    return i


@obj("juridico",
     V("Contrato de Trabalho", "Employment Contract", "Contrato de Trabajo",
       "Cláusula 7: a saída depende de aprovação do prédio.",
       "Clause 7: leaving requires the building's approval.",
       "Cláusula 7: la salida depende de la aprobación del edificio.",
       "A letra miúda tem letra mais miúda dentro.",
       "The fine print has finer print inside it.",
       "La letra pequeña tiene letra más pequeña dentro."),
     V("Contrato em Vermelho", "Contract in Red", "Contrato en Rojo",
       "Assinado em vermelho. A caneta do RH é azul.",
       "Signed in red. The HR pen is blue.",
       "Firmado en rojo. El bolígrafo de RR. HH. es azul.",
       "Vigência: até o último andar.",
       "Term: until the last floor.",
       "Vigencia: hasta el último piso."))
def contrato(v):
    i = Img(16, 21)
    i.ret(1, 0, 14, 20, "w").ret(3, 2, 12, 3, "k")
    for y in range(5, 14, 2):
        i.ret(3, y, 3 + (y * 5) % 7 + 5, y, "a")
    assin = "b" if v == 0 else "r"
    i.linha(3, 17, 5, 15, assin).linha(5, 15, 6, 18, assin).linha(6, 18, 8, 15, assin).linha(8, 15, 9, 17, assin)
    i.circ(12, 17, 1.8, "r" if v == 0 else "k")
    return i


@obj("juridico",
     V("Tinteiro e Pena", "Inkwell and Quill", "Tintero y Pluma",
       "Para assinaturas que não podem ser desfeitas.",
       "For signatures that can't be undone.",
       "Para firmas que no se pueden deshacer.",
       "A tinta nunca seca. O tinteiro nunca foi reabastecido.",
       "The ink never dries. The inkwell was never refilled.",
       "La tinta nunca se seca. El tintero nunca se rellenó."),
     V("Tinta Vermelha", "Red Ink", "Tinta Roja",
       "Tinta vermelha, usada só em demissões por justa causa.",
       "Red ink, used only for dismissals with cause.",
       "Tinta roja, usada solo en despidos con causa.",
       "A pena é de uma ave que ninguém conseguiu identificar.",
       "The quill is from a bird nobody could identify.",
       "La pluma es de un ave que nadie pudo identificar."))
def tinteiro(v):
    i = Img(17, 19)
    i.ret(1, 13, 9, 18, "k").ret(3, 11, 7, 12, "k").ret(2, 14, 8, 14, "b" if v == 0 else "r")
    i.poli([(5, 12), (7, 9), (15, 0), (16, 2), (9, 10)], "w").linha(6, 11, 15, 1, "a")
    i.px(10, 6, "a").px(12, 4, "a")
    if v == 1:
        i.ret(10, 17, 12, 18, "r").px(13, 18, "r")
    return i


@obj("juridico",
     V("Lacre de Cera", "Wax Seal", "Sello de Lacre",
       "O selo da empresa. O desenho no meio muda a cada lote.",
       "The company seal. The design in the middle changes every batch.",
       "El sello de la empresa. El dibujo del centro cambia en cada lote.",
       "Lacrava o envelope do primeiro contrato da empresa.",
       "It sealed the company's very first contract.",
       "Sellaba el sobre del primer contrato de la empresa."),
     V("Lacre Rompido", "Broken Seal", "Sello Roto",
       "Rompido. O Jurídico diz que ninguém abriu.",
       "Broken. Legal says nobody opened it.",
       "Roto. Jurídico dice que nadie lo abrió.",
       "Quem quebra um lacre é transferido para o subsolo.",
       "Whoever breaks a seal gets transferred to the basement.",
       "Quien rompe un sello es trasladado al sótano."))
def lacre(v):
    i = Img(16, 16)
    i.ret(0, 3, 15, 13, "a").linha(0, 3, 7, 8, "m").linha(15, 3, 8, 8, "m")
    i.circ(7.5, 9, 4.6, "r").px(2, 9, "r").px(13, 10, "r").px(7, 14, "r").circ(7.5, 9, 2.6, "h", cheio=False)
    i.px(7, 9, "h").px(8, 9, "h")
    if v == 1:
        i.linha(5, 5, 9, 13, "a").linha(6, 5, 10, 13, "k")
    return i


@obj("juridico",
     V("Pilha de Processos", "Case Files", "Pila de Expedientes",
       "Cada processo é um funcionário que pediu as contas.",
       "Each case is an employee who tried to resign.",
       "Cada expediente es un empleado que pidió la renuncia.",
       "A pilha cresce um centímetro por noite.",
       "The pile grows a centimeter every night.",
       "La pila crece un centímetro cada noche."),
     V("Processo Mais Antigo", "Oldest Case File", "Expediente Más Antiguo",
       "Aberto em 1952. O réu ainda trabalha aqui.",
       "Opened in 1952. The defendant still works here.",
       "Abierto en 1952. El acusado todavía trabaja aquí.",
       "Amarrado com barbante vermelho. O nó não desata.",
       "Tied with red string. The knot won't come undone.",
       "Atado con cordel rojo. El nudo no se deshace."))
def processos(v):
    i = Img(19, 20)
    cores = ["a", "m", "b", "w", "a", "g"] if v == 0 else ["a", "a", "m", "a", "a", "m"]
    for k in range(6):
        y = 18 - k * 3
        dx = (k * 2) % 3 - 1
        i.ret(2 + dx, y - 2, 15 + dx, y, cores[k]).ret(3 + dx, y - 1, 14 + dx, y - 1, "w" if cores[k] != "w" else "a")
    if v == 1:
        i.ret(8, 2, 8, 18, "r").ret(1, 10, 17, 10, "r").px(7, 1, "r").px(9, 1, "r")
    return i


@obj("juridico",
     V("Lupa da Perícia", "Forensic Magnifier", "Lupa Pericial",
       "Mostra detalhes que não estavam no documento antes.",
       "It reveals details that weren't in the document before.",
       "Muestra detalles que no estaban en el documento antes.",
       "Vista por ela, a sua assinatura é de outra pessoa.",
       "Through it, your signature belongs to someone else.",
       "A través de ella, tu firma es de otra persona."),
     V("Lupa que Olha", "Watching Magnifier", "Lupa que Mira",
       "Do outro lado da lente, alguma coisa olha de volta.",
       "On the other side of the lens, something looks back.",
       "Al otro lado de la lente, algo te devuelve la mirada.",
       "Deixe virada para baixo. É o procedimento.",
       "Keep it face down. That's procedure.",
       "Déjala boca abajo. Es el procedimiento."))
def lupa(v):
    i = Img(18, 18)
    i.circ(6.5, 6.5, 6, "k").circ(6.5, 6.5, 4.4, "s").px(4, 4, "w").px(4, 5, "w").px(5, 3, "w")
    i.linha(11, 11, 16, 16, "m").linha(11, 12, 16, 17, "m").linha(12, 11, 17, 16, "m")
    if v == 1:
        i.elipse(6.5, 6.5, 3.5, 2, "w").circ(6.5, 6.5, 1.2, "r").px(6, 6, "k")
    return i


@obj("juridico",
     V("Algemas", "Handcuffs", "Esposas",
       "Achadas na gaveta do Jurídico, junto com o manual de integração.",
       "Found in Legal's drawer, next to the onboarding manual.",
       "Halladas en el cajón de Jurídico, junto al manual de bienvenida.",
       "Ninguém sabe de onde vieram. Estão mornas.",
       "Nobody knows where they came from. They're warm.",
       "Nadie sabe de dónde vinieron. Están tibias."),
     V("Algema Aberta", "Open Cuff", "Esposa Abierta",
       "Uma está aberta. A outra, presa ao pé de uma mesa vazia.",
       "One is open. The other is locked to an empty desk's leg.",
       "Una está abierta. La otra, sujeta a la pata de una mesa vacía.",
       "A chave está no organograma, dentro de uma caixa apagada.",
       "The key is in the org chart, inside an erased box.",
       "La llave está en el organigrama, dentro de una caja borrada."))
def algemas(v):
    i = Img(21, 12)
    i.circ(4.5, 6.5, 4.2, "w", cheio=False).circ(16, 6.5, 4.2, "w", cheio=False)
    i.ret(8, 6, 9, 7, "k").ret(10, 5, 11, 6, "k").ret(11, 7, 12, 8, "k")
    i.ret(3, 2, 5, 2, "k").ret(15, 2, 17, 2, "k")
    if v == 1:
        i.apaga(17, 2, 20, 6).linha(17, 2, 20, 0, "w").linha(18, 2, 20, 1, "w")
    return i


@obj("juridico",
     V("Estante do Jurídico", "Legal Bookshelf", "Estante de Jurídico",
       "Toda a jurisprudência da empresa. Toda a favor da empresa.",
       "All of the company's case law. All of it in the company's favor.",
       "Toda la jurisprudencia de la empresa. Toda a favor de la empresa.",
       "Os livros estão em ordem alfabética, de trás para frente.",
       "The books are in alphabetical order, backward.",
       "Los libros están en orden alfabético, al revés."),
     V("Livro Puxado", "Pulled Book", "Libro Salido",
       "Puxar o livro vermelho abre uma porta. Ninguém sabe qual.",
       "Pulling the red book opens a door. Nobody knows which one.",
       "Tirar el libro rojo abre una puerta. Nadie sabe cuál.",
       "Atrás do livro, a parede está quente.",
       "Behind the book, the wall is warm.",
       "Detrás del libro, la pared está tibia."))
def estante(v):
    i = Img(19, 20)
    i.ret(0, 0, 18, 19, "m")
    lombadas = ["b", "r", "g", "a", "b", "y", "w", "b"]
    for k, y0 in enumerate((1, 7, 13)):
        i.ret(1, y0, 17, y0 + 5, "k")
        for j, x in enumerate(range(1, 18, 2)):
            alt = 5 - ((j + k) % 3 == 0)
            c = lombadas[(j + k * 3) % len(lombadas)]
            i.ret(x, y0 + 5 - alt + 1, x + 1 - (j % 2 == 1 and x > 15), y0 + 5, c)
    if v == 1:
        i.ret(8, 7, 9, 12, "k").ret(9, 6, 11, 11, "r").px(8, 6, "r")
    return i


# ------------------------------------------------------------ RH


@obj("rh",
     V("Currículo", "Résumé", "Currículum",
       "Experiência: 40 anos nesta empresa. Idade: 22.",
       "Experience: 40 years at this company. Age: 22.",
       "Experiencia: 40 años en esta empresa. Edad: 22.",
       "Chegou antes da vaga ser aberta.",
       "It arrived before the position was opened.",
       "Llegó antes de que se abriera la vacante."),
     V("Currículo Recusado", "Rejected Résumé", "Currículum Rechazado",
       "Recusado. O candidato começa amanhã mesmo assim.",
       "Rejected. The candidate starts tomorrow anyway.",
       "Rechazado. El candidato empieza mañana de todos modos.",
       "A foto foi arrancada. Ficou o contorno.",
       "The photo was ripped off. The outline stayed.",
       "Arrancaron la foto. Quedó el contorno."))
def curriculo(v):
    i = Img(16, 21)
    i.ret(1, 0, 14, 20, "w").ret(1, 0, 14, 1, "h")
    if v == 0:
        i.ret(3, 3, 6, 7, "a").circ(4.5, 4.5, 1, "m").ret(4, 6, 5, 7, "b")
    else:
        i.borda(3, 3, 6, 7, "a")
    for y in (3, 5, 7):
        i.ret(8, y, 8 + (y % 4) + 3, y, "k")
    for y in range(10, 19, 2):
        i.ret(3, y, 3 + (y * 3) % 8 + 3, y, "a")
    if v == 1:
        i.borda(4, 11, 11, 17, "r").linha(5, 12, 10, 16, "r").linha(10, 12, 5, 16, "r")
    return i


@obj("rh",
     V("Bolo de Aniversário", "Birthday Cake", "Torta de Cumpleaños",
       "Aniversário de alguém do setor. Ninguém sabe de quem.",
       "Somebody's birthday in the department. Nobody knows whose.",
       "Cumpleaños de alguien del área. Nadie sabe de quién.",
       "As velas acendem sozinhas e ninguém consegue apagar.",
       "The candles light themselves and nobody can blow them out.",
       "Las velas se encienden solas y nadie puede apagarlas."),
     V("Bolo Sem Convidados", "Cake Without Guests", "Torta Sin Invitados",
       "Uma vela só. A festa foi marcada para as 3h da manhã.",
       "Just one candle. The party was scheduled for 3 a.m.",
       "Una sola vela. La fiesta era a las 3 de la mañana.",
       "Ninguém cortou. Falta uma fatia.",
       "Nobody cut it. A slice is missing.",
       "Nadie la cortó. Falta una porción."))
def bolo(v):
    i = Img(18, 18)
    massa = "h" if v == 0 else "m"
    i.ret(1, 9, 16, 16, massa).ret(1, 9, 16, 10, "w").ret(0, 17, 17, 17, "a")
    for x in (2, 5, 9, 13, 15):
        i.px(x, 11, "w")
    i.ret(1, 13, 16, 13, "w" if v == 0 else "h")
    velas = (4, 8, 12) if v == 0 else (8,)
    for x in velas:
        i.ret(x, 5, x + 1, 8, "s" if v == 0 else "w").px(x, 3, "o").ret(x, 4, x + 1, 4, "y")
    if v == 1:
        i.apaga(12, 9, 16, 16)
        i.ret(12, 9, 12, 16, "h")
    return i


@obj("rh",
     V("Balão da Festa", "Party Balloon", "Globo de la Fiesta",
       "Da festa de fim de ano de 2009. Ainda está cheio.",
       "From the 2009 holiday party. It's still inflated.",
       "De la fiesta de fin de año de 2009. Sigue inflado.",
       "Segue você pelo corredor, sempre a três passos.",
       "It follows you down the hall, always three steps behind.",
       "Te sigue por el pasillo, siempre a tres pasos."),
     V("Balão Murcho", "Deflated Balloon", "Globo Desinflado",
       "Murchou na hora em que anunciaram o corte.",
       "It deflated the moment the cuts were announced.",
       "Se desinfló en cuanto anunciaron el recorte.",
       "Se você soprar, ele diz o seu nome.",
       "If you blow into it, it says your name.",
       "Si lo soplas, dice tu nombre."))
def balao(v):
    i = Img(14, 21)
    if v == 0:
        i.elipse(6.5, 6.5, 5.5, 6.5, "r").px(6, 13, "r").px(7, 13, "r").px(4, 3, "w").px(3, 4, "w").px(4, 4, "w")
        i.linha(7, 14, 5, 17, "k").linha(5, 17, 8, 20, "k")
    else:
        i.poli([(1, 16), (5, 13), (11, 14), (13, 18), (7, 20), (2, 19)], "h").px(8, 16, "r").px(9, 16, "r")
        i.linha(1, 17, 0, 11, "k").linha(0, 11, 3, 8, "k")
    return i


@obj("rh",
     V("Caixa de Pertences", "Box of Belongings", "Caja de Pertenencias",
       "Tudo o que sobrou de 18 anos de casa cabe aqui.",
       "Everything left from 18 years of service fits in here.",
       "Todo lo que quedó de 18 años en la empresa cabe aquí.",
       "Ninguém saiu com ela. Ela sempre volta para a mesma mesa.",
       "Nobody left with it. It always returns to the same desk.",
       "Nadie se fue con ella. Siempre vuelve al mismo escritorio."),
     V("Caixa Sem Dono", "Unclaimed Box", "Caja Sin Dueño",
       "A planta continua crescendo dentro da caixa.",
       "The plant keeps growing inside the box.",
       "La planta sigue creciendo dentro de la caja.",
       "O porta-retrato mostra a mesa vazia, vista de cima.",
       "The picture frame shows the empty desk, seen from above.",
       "El portarretratos muestra el escritorio vacío, visto desde arriba."))
def caixa_pertences(v):
    i = Img(20, 18)
    i.ret(5, 1, 7, 9, "g").ret(3, 3, 4, 6, "g").ret(8, 2, 9, 5, "g")
    if v == 1:
        i.ret(6, 0, 6, 0, "g").ret(9, 0, 10, 2, "g").ret(2, 1, 3, 2, "g")
    i.ret(11, 3, 16, 9, "a").ret(12, 4, 15, 8, "s" if v == 0 else "k").ret(15, 6, 17, 9, "w")
    i.ret(0, 8, 19, 17, "m").ret(0, 8, 19, 9, "o").ret(7, 12, 12, 13, "k")
    return i


@obj("rh",
     V("Avaliação de Desempenho", "Performance Review", "Evaluación de Desempeño",
       "Uma estrela de cinco. Comentário: \"respira alto demais\".",
       "One star out of five. Comment: \"breathes too loudly\".",
       "Una estrella de cinco. Comentario: \"respira muy fuerte\".",
       "A avaliação foi feita antes da sua contratação.",
       "The review was written before you were hired.",
       "La evaluación se hizo antes de tu contratación."),
     V("Nota Máxima", "Top Score", "Nota Máxima",
       "Cinco estrelas. O funcionário foi promovido ao subsolo.",
       "Five stars. The employee was promoted to the basement.",
       "Cinco estrellas. El empleado fue ascendido al sótano.",
       "Nota máxima pelo terceiro ano. Ele não aparece desde 2019.",
       "Top marks for the third year. He hasn't shown up since 2019.",
       "Nota máxima por tercer año. No aparece desde 2019."))
def avaliacao(v):
    i = Img(27, 13)
    i.ret(0, 0, 26, 12, "w").ret(0, 0, 26, 1, "h")
    for k in range(5):
        cx = 2 + k * 5
        c = "y" if (v == 1 or k == 0) else "a"
        i.px(cx + 1, 3, c).ret(cx, 4, cx + 2, 4, c).ret(cx - 1, 5, cx + 3, 5, c).ret(cx, 6, cx + 2, 6, c)
        i.px(cx, 7, c).px(cx + 2, 7, c)
    i.ret(2, 10, 16, 10, "k")
    return i


@obj("rh",
     V("Holerite", "Pay Stub", "Recibo de Sueldo",
       "Descontos: café, cadeira, ar, tempo.",
       "Deductions: coffee, chair, air, time.",
       "Descuentos: café, silla, aire, tiempo.",
       "O valor líquido é exatamente o que você deve à empresa.",
       "The net amount is exactly what you owe the company.",
       "El neto es exactamente lo que le debes a la empresa."),
     V("Holerite Negativo", "Negative Pay Stub", "Recibo en Negativo",
       "Saldo negativo. O funcionário pagou para trabalhar.",
       "Negative balance. The employee paid to work.",
       "Saldo negativo. El empleado pagó por trabajar.",
       "Lançamento: \"hora de sono indevida\".",
       "Line item: \"unauthorized hour of sleep\".",
       "Concepto: \"hora de sueño indebida\"."))
def holerite(v):
    i = Img(17, 20)
    i.ret(1, 0, 15, 19, "w").ret(1, 0, 15, 2, "h")
    for y in range(4, 14, 2):
        i.ret(3, y, 8, y, "a").ret(11, y, 13, y, "k" if y < 10 else "r")
    i.ret(3, 15, 13, 15, "k")
    escreve(i, 7 if v == 0 else 5, 16 - 0, "0" if v == 0 else "-9", "g" if v == 0 else "r")
    i.ret(1, 19, 15, 19, "w")
    return i


@obj("rh",
     V("Etiqueta de Nome", "Name Tag", "Etiqueta de Nombre",
       "Da dinâmica de integração. O nome escrito não é o seu.",
       "From the onboarding icebreaker. The name on it isn't yours.",
       "De la dinámica de bienvenida. El nombre escrito no es el tuyo.",
       "Grudou na camisa e não sai mais.",
       "It stuck to the shirt and won't come off.",
       "Se pegó a la camisa y ya no sale."),
     V("Etiqueta em Branco", "Blank Name Tag", "Etiqueta en Blanco",
       "Em branco. É a de quem vai ser contratado no seu lugar.",
       "Blank. It's for whoever will be hired to replace you.",
       "En blanco. Es la de quien te reemplazará.",
       "Escreveram um nome e ele sumiu antes do almoço.",
       "Someone wrote a name and it faded before lunch.",
       "Alguien escribió un nombre y se borró antes del almuerzo."))
def etiqueta_nome(v):
    i = Img(22, 14)
    i.ret(0, 0, 21, 13, "r").ret(0, 4, 21, 11, "w").px(0, 0, ".").px(21, 0, ".").px(0, 13, ".").px(21, 13, ".")
    i.ret(4, 1, 17, 2, "w")
    if v == 0:
        i.linha(3, 9, 5, 6, "b").linha(5, 6, 6, 9, "b").linha(6, 9, 9, 6, "b").linha(9, 6, 10, 8, "b").linha(10, 8, 14, 7, "b").linha(14, 7, 18, 9, "b")
    else:
        i.ret(3, 9, 18, 9, "a")
    return i


@obj("rh",
     V("Medalha de 10 Anos", "10-Year Medal", "Medalla de 10 Años",
       "Dez anos de casa. Ninguém lembra do primeiro dia dele.",
       "Ten years of service. Nobody remembers his first day.",
       "Diez años en la empresa. Nadie recuerda su primer día.",
       "Vem com um alfinete que não sai mais do paletó.",
       "It comes with a pin that never leaves the jacket.",
       "Trae un alfiler que ya no sale del saco."),
     V("Medalha de 40 Anos", "40-Year Medal", "Medalla de 40 Años",
       "Quarenta anos. O homenageado tem trinta e um.",
       "Forty years. The honoree is thirty-one.",
       "Cuarenta años. El homenajeado tiene treinta y uno.",
       "Só uma foi entregue. Ninguém viu quem recebeu.",
       "Only one was ever given. Nobody saw who received it.",
       "Solo se entregó una. Nadie vio quién la recibió."))
def medalha(v):
    i = Img(15, 21)
    a, b = ("r", "b") if v == 0 else ("k", "r")
    i.poli([(1, 0), (6, 0), (8, 8), (5, 9)], a).poli([(8, 0), (13, 0), (9, 9), (6, 8)], b)
    i.circ(7, 14, 5.6, "o").circ(7, 14, 4.4, "y")
    escreve(i, 4, 12, "10" if v == 0 else "40", "o", passo=4)
    return i


@obj("rh",
     V("Cupcake de Boas-Vindas", "Welcome Cupcake", "Magdalena de Bienvenida",
       "Para o funcionário novo. Ele ainda não foi contratado.",
       "For the new hire. He hasn't been hired yet.",
       "Para el empleado nuevo. Todavía no lo contrataron.",
       "A cereja olha para a porta.",
       "The cherry is facing the door.",
       "La cereza mira hacia la puerta."),
     V("Cupcake de Despedida", "Farewell Cupcake", "Magdalena de Despedida",
       "Para quem sai. Na vela, a data de hoje.",
       "For whoever is leaving. The candle has today's date.",
       "Para quien se va. En la vela, la fecha de hoy.",
       "Ninguém come o de despedida. Dá azar.",
       "Nobody eats the farewell one. It's bad luck.",
       "Nadie come la de despedida. Da mala suerte."))
def cupcake(v):
    i = Img(15, 18)
    i.poli([(2, 10), (13, 10), (11, 17), (4, 17)], "h")
    for x in (4, 7, 10):
        i.linha(x, 10, x + (1 if x > 7 else 0 if x == 7 else -1) * 0, 17, "w")
    cobertura = "w" if v == 0 else "m"
    i.elipse(7.5, 8, 6, 3, cobertura).elipse(7.5, 5.5, 4, 2.3, cobertura).elipse(7.5, 3.5, 2, 1.4, cobertura)
    if v == 0:
        i.circ(7.5, 1.5, 1.3, "r")
    else:
        i.ret(7, 0, 8, 3, "s").px(7, 0, "o").px(8, 0, "y")
    i.px(4, 7, "y").px(10, 6, "s").px(6, 5, "h")
    return i


@obj("rh",
     V("Funcionário do Mês", "Employee of the Month", "Empleado del Mes",
       "O mesmo rosto há 147 meses seguidos.",
       "The same face for 147 months in a row.",
       "La misma cara durante 147 meses seguidos.",
       "Nunca ninguém viu esse funcionário no prédio.",
       "Nobody has ever seen this employee in the building.",
       "Nadie ha visto nunca a este empleado en el edificio."),
     V("Mês Sem Funcionário", "Month Without an Employee", "Mes Sin Empleado",
       "O quadro ficou vazio. A silhueta continua aparecendo.",
       "The frame was left empty. The silhouette keeps showing up.",
       "El cuadro quedó vacío. La silueta sigue apareciendo.",
       "Este mês, o prêmio foi para \"quem estiver olhando\".",
       "This month's award went to \"whoever is looking\".",
       "Este mes, el premio fue para \"quien esté mirando\"."))
def funcionario_mes(v):
    i = Img(16, 21)
    i.ret(0, 0, 15, 20, "y").ret(2, 2, 13, 15, "b").ret(4, 17, 11, 18, "a")
    if v == 0:
        i.circ(7.5, 7, 2.6, "a").poli([(3, 15), (4.5, 10.5), (10.5, 10.5), (12, 15)], "k").px(6, 7, "k").px(9, 7, "k")
    else:
        i.circ(7.5, 7, 2.6, "k").poli([(3, 15), (4.5, 10.5), (10.5, 10.5), (12, 15)], "k")
    i.px(1, 1, "o").px(14, 1, "o").px(1, 19, "o").px(14, 19, "o")
    return i


@obj("rh",
     V("Carta de Demissão", "Pink Slip", "Carta de Despido",
       "Envelope rosa. Chega sempre um dia antes do motivo.",
       "A pink envelope. It always arrives a day before the reason.",
       "Sobre rosa. Siempre llega un día antes del motivo.",
       "Endereçada a \"ocupante da mesa 4B\". Não existe mesa 4B.",
       "Addressed to \"occupant of desk 4B\". There is no desk 4B.",
       "Dirigida al \"ocupante del escritorio 4B\". No existe el 4B."),
     V("Carta Aberta", "Opened Letter", "Carta Abierta",
       "Aberta. Diz só: \"obrigado por tudo\". Assinado: o prédio.",
       "Opened. It only says: \"thank you for everything\". Signed: the building.",
       "Abierta. Solo dice: \"gracias por todo\". Firmado: el edificio.",
       "A data de saída está em branco. Isso é pior.",
       "The departure date is blank. That's worse.",
       "La fecha de salida está en blanco. Eso es peor."))
def carta_demissao(v):
    i = Img(21, 16)
    if v == 0:
        i.ret(0, 3, 20, 15, "h").linha(0, 3, 10, 10, "r").linha(20, 3, 10, 10, "r").circ(10, 10, 1.6, "r")
        i.ret(13, 12, 18, 13, "w")
    else:
        i.ret(3, 0, 17, 11, "w")
        for y in (2, 4, 6):
            i.ret(5, y, 5 + (y * 3) % 7 + 4, y, "k")
        i.ret(0, 6, 20, 15, "h").poli([(0, 6), (10, 12), (20, 6)], "r").poli([(1, 6), (10, 11), (19, 6)], "h")
        i.linha(0, 15, 9, 10, "r").linha(20, 15, 11, 10, "r")
    return i
