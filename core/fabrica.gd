class_name Fabrica
extends RefCounted
## Fábrica de fases: a partir da fase 51, cada fase é criada pelo número dela,
## sempre igual para o mesmo número. A imagem sai de um entre vários
## desenhistas (crachá de funcionário, objeto de escritório, mandala,
## padrão, número do andar), com o tema de cores do andar. A dificuldade
## segue uma fórmula que continua a curva das fases desenhadas à mão.
## O gerador de cubículos garante que toda fase tem saída.

const FASES_POR_ANDAR := 25
const TOTAL := 1000

## Paletas por andar: grupos de departamentos que dão o clima de cada faixa.
const TEMAS := [
	["seguranca", "limpeza", "juridico", "operacoes", "diretoria", "ti", "arquivo", "rh", "pesquisa"],
	["almoxarifado", "arquivo", "marketing", "operacoes", "diretoria", "seguranca", "limpeza", "financeiro", "rh"],
	["financeiro", "ti", "juridico", "limpeza", "seguranca", "pesquisa", "operacoes", "arquivo", "marketing"],
	["diretoria", "rh", "pesquisa", "seguranca", "limpeza", "almoxarifado", "juridico", "operacoes", "ti"],
]

const LETRAS := "abcdefghijk"

const TITULOS := [
	["Crachá %s", "Badge %s"], ["Arquivo %s", "File %s"], ["Relatório %s", "Report %s"],
	["Anexo %s", "Attachment %s"], ["Memorando %s", "Memo %s"], ["Protocolo %s", "Protocol %s"],
	["Ficha %s", "Record %s"], ["Ordem de Serviço %s", "Work Order %s"], ["Inventário %s", "Inventory %s"],
	["Auditoria %s", "Audit %s"],
]

const LEGENDAS := [
	["Ninguém assinou este documento. Mesmo assim, ele foi aprovado.", "Nobody signed this document. It was approved anyway."],
	["Encontrado numa gaveta que não tinha fundo.", "Found in a drawer that had no bottom."],
	["A cópia saiu antes de alguém apertar o botão.", "The copy came out before anyone pressed the button."],
	["O RH pede que este item não seja comentado.", "HR asks that this item not be discussed."],
	["Estava na mesa de alguém que nunca foi contratado.", "It was on the desk of someone who was never hired."],
	["O carimbo de recebido é de amanhã.", "The received stamp is dated tomorrow."],
	["As luzes do andar piscaram três vezes quando foi arquivado.", "The floor lights flickered three times when it was filed."],
	["Consta no inventário desde antes da fundação do prédio.", "Listed in the inventory since before the building was founded."],
	["O elevador parou neste andar sem ninguém chamar.", "The elevator stopped on this floor without anyone calling it."],
	["Tem a sua letra. Você não lembra de ter escrito.", "It's in your handwriting. You don't remember writing it."],
	["O ar-condicionado deste setor sopra um pouco morno, como respiração.", "The air conditioning here blows a little warm, like breath."],
	["Alguém riscou o nome do departamento com força.", "Someone scratched out the department's name, hard."],
	["A planta do andar mostra uma sala a mais.", "The floor plan shows one extra room."],
	["Foi achado no subsolo. Ainda estava quente.", "It was found in the basement. It was still warm."],
	["A impressora imprimiu isto sozinha às 3h33.", "The printer printed this by itself at 3:33 a.m."],
	["O funcionário responsável pediu demissão no meio da frase.", "The employee in charge resigned mid-sentence."],
]


static func criar(indice: int) -> Fase:
	var rng := RandomNumberGenerator.new()
	rng.seed = 104729 * (indice + 1)
	var n := indice + 1
	var andar := Fase.andar_de(indice)
	var k := clampf(float(indice - 50) / float(TOTAL - 50), 0.0, 1.0)
	# Tamanho e cores crescem devagar ao descer.
	var lado := int(lerpf(16.0, 28.0, k)) + rng.randi_range(-1, 2)
	var n_cores := clampi(int(lerpf(4.0, 8.0, k)) + rng.randi_range(0, 1), 3, 9)
	var tema: Array = TEMAS[(indice / FASES_POR_ANDAR) % TEMAS.size()]
	var desenhista := rng.randi() % 5
	if n % FASES_POR_ANDAR == 0:
		desenhista = 5  # última fase do andar: o número do andar na porta
	var g := _Grade.new(lado, lado)
	match desenhista:
		0:
			_cracha(g, rng, n_cores)
		1:
			_objeto(g, rng, n_cores)
		2:
			_mandala(g, rng, n_cores)
		3:
			_padrao(g, rng, n_cores)
		4:
			_criatura(g, rng, n_cores)
		5:
			_porta_do_andar(g, rng, andar)
	var usadas := g.cores_usadas()
	var cores := {}
	for c in usadas:
		cores[c] = tema[LETRAS.find(c) % tema.size()]
	var titulo: Array = TITULOS[rng.randi() % TITULOS.size()]
	var codigo := "%s-%03d" % ["T" if andar == 0 else str(andar), Fase.numero_exibido(indice)]
	var legenda: Array = LEGENDAS[rng.randi() % LEGENDAS.size()]
	# Textos no idioma atual (listas dos arquivos de idioma), senão em português.
	var it := TITULOS.find(titulo)
	var il := LEGENDAS.find(legenda)
	var titulos_lingua := Textos.fabrica("titulos")
	var legendas_lingua := Textos.fabrica("legendas")
	var t_txt: String = titulos_lingua[it] if it < titulos_lingua.size() else titulo[0]
	var l_txt: String = legendas_lingua[il] if il < legendas_lingua.size() else legenda[0]
	var dados := {
		"id": "f%04d" % n,
		"titulo": t_txt % codigo,
		"andar": andar,
		"legenda": "%s %03d — %s" % [Textos.palavra_prova(), Fase.numero_exibido(indice), l_txt],
		"cores": cores,
		"pixels": g.linhas(),
	}
	var f := Fase.new()
	f._ler(dados)
	# Dificuldade por fórmula: dente de serra de 5 em 5 fases.
	var pico := n % 5 == 0
	var respiro := n % 5 == 1
	var colunas := 4 if andar > 30 else 5
	var celulas := 0
	for c in f.grade:
		if c >= 0:
			celulas += 1
	var media := clampf(float(celulas) / (12.0 + 10.0 * k), 5.0, 40.0)
	# Dente de serra: no pico, cubículos menores (mais escolhas erradas); no respiro, maiores.
	var ajuste := 0.7 if pico and k > 0.1 else (1.4 if respiro else 1.0)
	var caixa_min := maxi(1, int(media * 0.5 * ajuste))
	var caixa_max := maxi(2, int(media * 1.3 * ajuste))
	var secretas := lerpf(0.3, 0.6, k)
	# Vagas fixas; a justiça é ajustada com a semente e o tamanho dos cubículos:
	# se quem joga com atenção perde demais, tenta outra ordem e cubículos maiores.
	f.n_vagas = Fase.VAGAS
	var semente := rng.randi()
	for tentativa in 4:
		var escala := 1.0 + tentativa * 0.35
		f.dados["colunas"] = Gerador.gerar(f, semente + tentativa, colunas, int(caixa_min * escala), int(caixa_max * escala), secretas)
		if Robo.taxa(f.regras(), 10, n, "atento") >= 0.8:
			break
	f.dados["vagas"] = f.n_vagas
	return f


# ------------------------------------------------------------- desenhistas

## Crachá: moldura, foto com rosto sem traços, faixas de texto e código de barras.
static func _cracha(g: _Grade, rng: RandomNumberGenerator, nc: int) -> void:
	var w := g.w
	var h := g.h
	var m := 1
	g.ret(m, 2, w - 1 - m, h - 1, "a")
	g.borda(m, 2, w - 1 - m, h - 1, "b")
	g.ret(w / 2 - 2, 0, w / 2 + 1, 2, "c")
	var fx := m + 2
	var fw := w / 2 - 1
	g.ret(fx, 4, fx + fw, 4 + fw + 1, "d")
	g.circ(fx + fw / 2.0, 4 + fw * 0.45, fw * 0.28, "e")
	g.ret(fx + 1, 4 + int(fw * 0.8), fx + fw - 1, 4 + fw + 1, "e")
	for k in mini(3, nc - 2):
		var y := 5 + k * 3
		g.ret(fx + fw + 2, y, w - 3 - rng.randi_range(0, 3), y, LETRAS[(k + 5) % nc])
	var by := h - 4
	for x in range(m + 2, w - m - 2):
		if rng.randf() < 0.6:
			g.ret(x, by - 2, x, by, "b")


## Objeto de escritório parametrizado: monitor, pasta, caixa de arquivo ou caneca.
static func _objeto(g: _Grade, rng: RandomNumberGenerator, nc: int) -> void:
	var w := g.w
	var h := g.h
	match rng.randi() % 4:
		0:  # monitor
			g.ret(1, 1, w - 2, h - 6, "a")
			g.ret(3, 3, w - 4, h - 8, "b")
			for k in mini(4, nc - 2):
				var y := 4 + k * 2
				if y < h - 8:
					g.ret(4, y, 4 + rng.randi_range(3, w - 10), y, LETRAS[(k + 2) % nc])
			g.ret(w / 2 - 1, h - 5, w / 2, h - 3, "a")
			g.ret(w / 2 - 5, h - 2, w / 2 + 4, h - 1, "a")
		1:  # pasta
			g.ret(1, 2, w / 2 - 2, 3, "c")
			g.ret(1, 3, w - 2, h - 2, "c")
			g.ret(3, 6, w - 4, h - 4, "a")
			for k in mini(4, nc - 2):
				g.ret(4, 7 + k * 2, w - 6 - rng.randi_range(0, 4), 7 + k * 2, LETRAS[(k + 3) % nc])
			g.ret(1, 5, w - 2, 5, "d")
		2:  # caixa de arquivo morto
			g.ret(1, 2, w - 2, h - 2, "e")
			g.ret(0, 1, w - 1, 4, "a")
			g.ret(w / 2 - 3, 8, w / 2 + 2, 12, "a")
			g.ret(w / 2 - 2, 9, w / 2 + 1, 11, "b")
			g.ret(3, h - 5, w - 4, h - 5, "c")
		3:  # caneca com o logo
			g.ret(2, 3, w - 6, h - 2, "a")
			g.ret(w - 5, 6, w - 3, h - 6, "a")
			g.apaga(w - 5, 8, w - 5, h - 8)
			g.circ((w - 4) / 2.0, h / 2.0, minf(w, h) * 0.18, "b")
			g.circ((w - 4) / 2.0, h / 2.0, minf(w, h) * 0.08, "c")
			for x in [4, 6, 8]:
				if rng.randf() < 0.7:
					g.ret(x, 0, x, 1, "d")


## Mandala: anéis e raios, simetria radial.
static func _mandala(g: _Grade, rng: RandomNumberGenerator, nc: int) -> void:
	var c := Vector2((g.w - 1) / 2.0, (g.h - 1) / 2.0)
	var raio := minf(g.w, g.h) / 2.0 - 0.5
	var raios := rng.randi_range(4, 8)
	var aneis := []
	for k in 5:
		aneis.append(LETRAS[rng.randi() % nc])
	var raio_cor := LETRAS[rng.randi() % nc]
	for y in g.h:
		for x in g.w:
			var d := Vector2(x, y).distance_to(c)
			if d > raio:
				continue
			var a := atan2(y - c.y, x - c.x)
			var setor := fmod(a * raios / TAU + 10.0, 1.0)
			var anel := int(d / raio * aneis.size())
			var cor: String = aneis[mini(anel, aneis.size() - 1)]
			if setor < 0.18 and d > raio * 0.25:
				cor = raio_cor
			g.px(x, y, cor)


## Padrão de colcha: quadrados com motivos geométricos repetidos.
static func _padrao(g: _Grade, rng: RandomNumberGenerator, nc: int) -> void:
	var bloco := rng.randi_range(4, 6)
	for by in range(0, g.h, bloco):
		for bx in range(0, g.w, bloco):
			var fundo := LETRAS[rng.randi() % nc]
			var motivo := LETRAS[rng.randi() % nc]
			var tipo := rng.randi() % 4
			for y in range(by, mini(by + bloco, g.h)):
				for x in range(bx, mini(bx + bloco, g.w)):
					var lx := x - bx
					var ly := y - by
					var meio := (bloco - 1) / 2.0
					var dentro := false
					match tipo:
						0:
							dentro = absf(lx - meio) + absf(ly - meio) <= meio * 0.8
						1:
							dentro = lx == ly or lx == bloco - 1 - ly
						2:
							dentro = (lx + ly) % 2 == 0
						3:
							dentro = lx == 0 or ly == 0
					g.px(x, y, motivo if dentro else fundo)


## Criatura simétrica, como um ícone de crachá: metade sorteada e espelhada.
static func _criatura(g: _Grade, rng: RandomNumberGenerator, nc: int) -> void:
	var w := g.w
	var h := g.h
	var corpo := LETRAS[rng.randi() % nc]
	var detalhe := LETRAS[(LETRAS.find(corpo) + 1 + rng.randi() % (nc - 1)) % nc]
	var olho := LETRAS[(LETRAS.find(corpo) + 2) % nc]
	# Metade sorteada, suavizada por maioria de vizinhos e espelhada.
	var meia := (w + 1) / 2
	var cheio: Array = []
	for y in h:
		var linha: Array = []
		for x in meia:
			var borda_y := absf(float(y) / (h - 1) - 0.5) * 2.0
			var borda_x := 1.0 - float(x) / meia
			linha.append(y > 0 and y < h - 1 and x > 0 and rng.randf() < 0.78 - borda_x * 0.45 - borda_y * 0.35)
		cheio.append(linha)
	for passo in 2:
		var novo: Array = []
		for y in h:
			var linha: Array = []
			for x in meia:
				var viz := 0
				for dy in [-1, 0, 1]:
					for dx in [-1, 0, 1]:
						var yy: int = y + dy
						var xx: int = x + dx
						if xx >= meia:
							xx = meia - 1 - (xx - meia) - (w % 2)
						if yy >= 0 and yy < h and xx >= 0 and xx < meia and cheio[yy][xx]:
							viz += 1
				linha.append(viz >= 5 or (cheio[y][x] and viz >= 4))
			novo.append(linha)
		cheio = novo
	for y in h:
		for x in meia:
			if cheio[y][x]:
				var cor := corpo if rng.randf() < 0.85 else detalhe
				g.px(x, y, cor)
				g.px(w - 1 - x, y, cor)
	var oy := h / 3
	var ox := w / 2 - maxi(2, w / 6)
	g.ret(ox, oy, ox + 1, oy + 1, olho)
	g.ret(w - 1 - ox - 1, oy, w - 1 - ox, oy + 1, olho)


## Última fase do andar: a porta do elevador com o número do andar.
static func _porta_do_andar(g: _Grade, rng: RandomNumberGenerator, andar: int) -> void:
	var w := g.w
	var h := g.h
	g.ret(0, 0, w - 1, h - 1, "a")
	g.ret(2, 2, w - 3, h - 1, "b")
	g.ret(w / 2 - 1, 7, w / 2, h - 1, "a")
	g.ret(3, 1, w - 4, 6, "c")
	if andar == 0:
		# Térreo: um T no lugar do número.
		g.ret(w / 2 - 2, 2, w / 2 + 2, 2, "d")
		g.ret(w / 2, 3, w / 2, 6, "d")
	else:
		var txt := str(andar)
		var x := w / 2 - txt.length() * 2
		for ch in txt:
			_digito(g, x, 2, int(ch), "d")
			x += 4
	g.ret(w / 2 - 3, h - 4, w / 2 + 2, h - 4, "e")


const DIGITOS := ["111101101101111", "010110010010111", "111001111100111", "111001111001111", "101101111001001",
		"111100111001111", "111100111101111", "111001001001001", "111101111101111", "111101111001111"]


static func _digito(g: _Grade, x0: int, y0: int, d: int, cor: String) -> void:
	var mapa: String = DIGITOS[d]
	for i in 15:
		if mapa[i] == "1":
			g.px(x0 + i % 3, y0 + i / 3, cor)


## Grade de letras com pincéis simples (versão em GDScript do pincel.py).
class _Grade:
	var w := 0
	var h := 0
	var g: Array = []

	func _init(largura: int, altura: int) -> void:
		w = largura
		h = altura
		for y in h:
			var linha: Array = []
			linha.resize(w)
			linha.fill(".")
			g.append(linha)

	func px(x: int, y: int, c: String) -> void:
		if x >= 0 and y >= 0 and x < w and y < h:
			g[y][x] = c

	func ret(x0: int, y0: int, x1: int, y1: int, c: String) -> void:
		for y in range(mini(y0, y1), maxi(y0, y1) + 1):
			for x in range(mini(x0, x1), maxi(x0, x1) + 1):
				px(x, y, c)

	func apaga(x0: int, y0: int, x1: int, y1: int) -> void:
		ret(x0, y0, x1, y1, ".")

	func borda(x0: int, y0: int, x1: int, y1: int, c: String) -> void:
		for x in range(x0, x1 + 1):
			px(x, y0, c)
			px(x, y1, c)
		for y in range(y0, y1 + 1):
			px(x0, y, c)
			px(x1, y, c)

	func circ(cx: float, cy: float, r: float, c: String) -> void:
		for y in h:
			for x in w:
				if Vector2(x, y).distance_to(Vector2(cx, cy)) <= r + 0.3:
					px(x, y, c)

	func linhas() -> Array:
		var r: Array = []
		for linha in g:
			r.append("".join(PackedStringArray(linha)))
		return r

	func cores_usadas() -> Array:
		var s := {}
		for linha in g:
			for c in linha:
				if c != ".":
					s[c] = true
		var r := s.keys()
		r.sort()
		return r
