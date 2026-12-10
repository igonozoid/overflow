class_name Desenho
extends RefCounted
## Peças desenhadas por código: blocos, símbolos dos departamentos,
## funcionários e cubículos. Nenhum sprite.


## Bloco do arquivo com chanfro: base, sombra embaixo e luz em cima.
static func bloco(ci: CanvasItem, r: Rect2, depto: String, simbolo: bool, alfa: float = 1.0) -> void:
	# Pequena variação de tom por posição, para o arquivo não parecer liso.
	var ruido := fmod(absf(sin(r.position.x * 12.9898 + r.position.y * 78.233)) * 43758.5453, 1.0)
	var c := Paleta.cor(depto).darkened(ruido * 0.12)
	var e := maxf(1.0, floorf(r.size.x * 0.14))
	ci.draw_rect(r, Color(Paleta.escura(depto), alfa))
	ci.draw_rect(Rect2(r.position, Vector2(r.size.x, r.size.y - e)), Color(c, alfa))
	ci.draw_rect(Rect2(r.position, Vector2(r.size.x, e)), Color(Paleta.clara(depto), alfa))
	ci.draw_rect(Rect2(r.position + Vector2(r.size.x - e, e), Vector2(e, r.size.y - 2 * e)), Color(0, 0, 0, 0.18 * alfa))
	match Skins.em_uso("bloco")["estilo"]:
		"papel":
			# Folha amassada: vincos claros e o canto dobrado.
			ci.draw_line(r.position + Vector2(r.size.x * 0.2, r.size.y * 0.3), r.position + Vector2(r.size.x * 0.7, r.size.y * 0.6), Color(1, 1, 1, 0.22 * alfa), 1.0)
			var d := r.size.x * 0.3
			ci.draw_colored_polygon(PackedVector2Array([r.position + Vector2(r.size.x - d, 0), r.position + Vector2(r.size.x, 0), r.position + Vector2(r.size.x, d)]), Color(0.05, 0.05, 0.07, alfa))
			ci.draw_colored_polygon(PackedVector2Array([r.position + Vector2(r.size.x - d, 0), r.position + Vector2(r.size.x, d), r.position + Vector2(r.size.x - d, d)]), Color(Paleta.clara(depto), alfa))
		"vidro":
			# Vidro fosco: reflexo na diagonal e borda clara.
			ci.draw_rect(r, Color(1, 1, 1, 0.1 * alfa), false, 1.0)
			ci.draw_colored_polygon(PackedVector2Array([r.position + Vector2(r.size.x * 0.15, r.size.y), r.position + Vector2(r.size.x * 0.4, r.size.y), r.position + Vector2(r.size.x * 0.85, 0), r.position + Vector2(r.size.x * 0.6, 0)]), Color(1, 1, 1, 0.16 * alfa))
		"ferrugem":
			for k in 3:
				var p := r.position + Vector2(fmod(ruido * (k + 3) * 7.0, 1.0), fmod(ruido * (k + 5) * 11.0, 1.0)) * r.size * 0.8 + r.size * 0.1
				disco(ci, p, maxf(1.0, r.size.x * 0.08), Color(0.45, 0.2, 0.08, 0.7 * alfa))
		"presente":
			# Embrulho: fita dourada em cruz e um laço.
			var f := maxf(1.0, r.size.x * 0.14)
			ci.draw_rect(Rect2(r.position + Vector2(r.size.x * 0.5 - f * 0.5, 0), Vector2(f, r.size.y)), Color(0.95, 0.8, 0.35, alfa))
			ci.draw_rect(Rect2(r.position + Vector2(0, r.size.y * 0.5 - f * 0.5), Vector2(r.size.x, f)), Color(0.95, 0.8, 0.35, alfa))
			if r.size.x >= 10.0:
				disco(ci, r.get_center() - Vector2(f * 0.8, 0), f * 0.7, Color(1.0, 0.85, 0.4, alfa))
				disco(ci, r.get_center() + Vector2(f * 0.8, 0), f * 0.7, Color(1.0, 0.85, 0.4, alfa))
			return
	if simbolo and r.size.x >= 13.0:
		marca(ci, Paleta.simbolo(depto), r.get_center() - Vector2(0, e * 0.4), r.size.x * 0.22,
				Color(Paleta.escura(depto), 0.75 * alfa))


## Símbolo do departamento, para jogar sem depender da cor.
static func marca(ci: CanvasItem, tipo: String, c: Vector2, s: float, cor: Color) -> void:
	var w := maxf(1.0, s * 0.38)
	match tipo:
		"losango":
			ci.draw_colored_polygon(PackedVector2Array([c + Vector2(0, -s), c + Vector2(s, 0), c + Vector2(0, s), c + Vector2(-s, 0)]), cor)
		"quadrado":
			ci.draw_rect(Rect2(c - Vector2(s, s) * 0.8, Vector2(s, s) * 1.6), cor)
		"circulo":
			disco(ci, c, s * 0.9, cor)
		"triangulo":
			ci.draw_colored_polygon(PackedVector2Array([c + Vector2(0, -s), c + Vector2(s, s * 0.8), c + Vector2(-s, s * 0.8)]), cor)
		"barra":
			ci.draw_rect(Rect2(c - Vector2(s, s * 0.35), Vector2(s * 2.0, s * 0.7)), cor)
		"cruz":
			ci.draw_rect(Rect2(c - Vector2(s, w * 0.5), Vector2(s * 2.0, w)), cor)
			ci.draw_rect(Rect2(c - Vector2(w * 0.5, s), Vector2(w, s * 2.0)), cor)
		"seta":
			ci.draw_polyline(PackedVector2Array([c + Vector2(-s, -s * 0.5), c + Vector2(0, s * 0.5), c + Vector2(s, -s * 0.5)]), cor, w)
		"anel":
			ci.draw_arc(c, s * 0.75, 0.0, TAU, 16, cor, w)
		"xis":
			ci.draw_line(c + Vector2(-s, -s), c + Vector2(s, s), cor, w)
			ci.draw_line(c + Vector2(s, -s), c + Vector2(-s, s), cor, w)
		"meia_lua":
			ci.draw_arc(c, s * 0.75, 0.0, PI, 12, cor, w)
		"linhas":
			for k in 3:
				ci.draw_rect(Rect2(c + Vector2(-s, -s + k * s * 0.8), Vector2(s * 2.0, s * 0.38)), cor)
		_:
			disco(ci, c, s * 0.45, cor)


## Funcionário sem rosto, em silhueta escura de terno. Esqueleto simples
## (ombro, cotovelo, quadril, joelho) animado por `passo`: pernas com joelho
## que dobra, braços que balançam ao contrário das pernas, corpo inclinado
## para a frente. Carregando, os dois braços sobem e seguram o bloco acima
## da cabeça, e o passo fica mais pesado. `susto` (0..1) achata o corpo no
## instante em que arranca o bloco.
const PELE := Color("cfcac0")
const PELE_SOMBRA := Color(0.6088, 0.5941, 0.5647)
const PELE_MAO := Color(0.69, 0.6733, 0.64)
const PRETO := Color("0b0c10")
const GOLA := Color("c9c5bc")
const REFLEXO := Color(1, 1, 1, 0.35)
const SOMBRA := Color(0, 0, 0, 0.45)
const OLHOS := Color(0.85, 0.95, 1.0, 0.7)
static var _SEM_UV := PackedVector2Array()
static var _disco_tex: ImageTexture = null
static var _skin_func := {}
static var _terno := Color.BLACK
static var _terno_luz := Color.BLACK
static var _terno_escuro := Color.BLACK
static var _terno_sombra := Color.BLACK


## Disco branco suave, desenhado como textura: muito mais barato que
## draw_circle, que monta dezenas de triângulos a cada chamada.
static func _disco_textura() -> ImageTexture:
	if _disco_tex == null:
		var n := 32
		var img := Image.create(n, n, false, Image.FORMAT_RGBA8)
		for y in n:
			for x in n:
				var d := Vector2(x + 0.5 - n * 0.5, y + 0.5 - n * 0.5).length()
				img.set_pixel(x, y, Color(1, 1, 1, clampf(n * 0.5 - d, 0.0, 1.0)))
		_disco_tex = ImageTexture.create_from_image(img)
	return _disco_tex


static func disco(ci: CanvasItem, c: Vector2, r: float, cor: Color) -> void:
	ci.draw_texture_rect(_disco_textura(), Rect2(c.x - r, c.y - r, r * 2.0, r * 2.0), false, cor)


static func _poli(ci: CanvasItem, pts: PackedVector2Array, cor: Color) -> void:
	ci.draw_primitive(pts, PackedColorArray([cor]), _SEM_UV)


static func funcionario(ci: CanvasItem, p: Vector2, tam: float, depto: String, passo: float, dir: float,
		carga: String, susto: float = 0.0) -> void:
	var h := tam
	var carregando := carga != ""
	var fase := passo
	var s := sin(fase)
	var c := cos(fase)
	var pulo := absf(c) * h * (0.035 if carregando else 0.05)
	var achata := 1.0 - susto * 0.18
	var incl := dir * h * (0.03 if carregando else 0.06)
	var skin := Skins.em_uso("funcionario")
	if skin != _skin_func:
		_skin_func = skin
		_terno = Color(skin["terno"])
		_terno_luz = Color(skin["luz"])
		_terno_escuro = _terno.darkened(0.3)
		_terno_sombra = _terno.darkened(0.25)
	var terno := _terno
	var terno_luz := _terno_luz
	var pele := PELE
	var chao := p + Vector2(0, h * 0.5)
	var quadril := p + Vector2(incl * 0.3, h * 0.1 - pulo)
	var ombro := p + Vector2(incl, (-h * 0.2 - pulo) * achata)
	# Sombra no chão, menor quando o corpo sobe.
	var rs := h * (0.26 - pulo / h * 0.6)
	ci.draw_texture_rect(_disco_textura(), Rect2(chao.x - rs, chao.y - rs * 0.35, rs * 2.0, rs * 0.7), false, SOMBRA)
	var lw := maxf(1.5, h * 0.11)
	# Pernas: a de trás primeiro, mais escura.
	for lado: float in [-1.0, 1.0]:
		var avanco: float = s * lado * h * 0.17
		var joelho := quadril + Vector2(avanco * 0.6 + dir * h * 0.02, h * 0.2 - maxf(0.0, -c * lado) * h * 0.04)
		var pe := Vector2(quadril.x + avanco, chao.y - maxf(0.0, c * lado) * h * 0.06)
		var cor := terno if lado > 0 else _terno_escuro
		var raiz_p := quadril + Vector2(lado * h * 0.05, 0)
		ci.draw_line(raiz_p, joelho, cor, lw)
		ci.draw_line(joelho, pe, cor, lw)
		ci.draw_line(pe, pe + Vector2(dir * h * 0.08, 0), PRETO, lw * 0.9)
	# Tronco: trapézio de ombros largos, com luz de borda de um lado.
	var meia_ombro := h * 0.19
	var meia_cintura := h * 0.13
	var tronco := PackedVector2Array([ombro + Vector2(-meia_ombro, 0), ombro + Vector2(meia_ombro, 0),
			quadril + Vector2(meia_cintura, 0), quadril + Vector2(-meia_cintura, 0)])
	_poli(ci, tronco, terno)
	ci.draw_line(ombro + Vector2(-dir * meia_ombro, 0), quadril + Vector2(-dir * meia_cintura, 0), terno_luz, maxf(1.0, h * 0.04))
	# Gola e gravata.
	_poli(ci, PackedVector2Array([ombro + Vector2(-h * 0.06, 0), ombro + Vector2(h * 0.06, 0), ombro + Vector2(0, h * 0.1)]), GOLA)
	var gravata := Paleta.escura(depto)
	_poli(ci, PackedVector2Array([ombro + Vector2(-h * 0.025, h * 0.02), ombro + Vector2(h * 0.025, h * 0.02),
			ombro + Vector2(h * 0.04, h * 0.22), ombro + Vector2(-h * 0.04, h * 0.22)]), gravata)
	_poli(ci, PackedVector2Array([ombro + Vector2(-h * 0.04, h * 0.22), ombro + Vector2(h * 0.04, h * 0.22), ombro + Vector2(0, h * 0.27)]), gravata)
	# Cabeça lisa.
	var cab := ombro + Vector2(dir * h * 0.02, -h * 0.15)
	disco(ci, cab, h * 0.13, PRETO)
	disco(ci, cab, h * 0.12, pele)
	disco(ci, cab + Vector2(-dir * h * 0.035, h * 0.03), h * 0.08, PELE_SOMBRA)
	disco(ci, cab + Vector2(dir * h * 0.04, -h * 0.04), h * 0.035, REFLEXO)
	# Acessório da skin.
	match skin["acessorio"]:
		"gorro":
			var base_g := cab + Vector2(0, -h * 0.06)
			ci.draw_colored_polygon(PackedVector2Array([base_g + Vector2(-h * 0.14, 0), base_g + Vector2(h * 0.14, 0),
					base_g + Vector2(-dir * h * 0.16, -h * 0.26)]), Color("c0262d"))
			ci.draw_rect(Rect2(base_g + Vector2(-h * 0.15, -h * 0.02), Vector2(h * 0.3, h * 0.06)), Color("f1eee8"))
			disco(ci, base_g + Vector2(-dir * h * 0.16, -h * 0.26), h * 0.045, Color("f1eee8"))
		"oculos":
			for k: float in [-1.0, 1.0]:
				ci.draw_arc(cab + Vector2(dir * h * 0.03 + k * h * 0.045, -h * 0.01), h * 0.035, 0.0, TAU, 8, Color("1b1d22"), maxf(1.0, h * 0.015))
		"capacete":
			ci.draw_arc(cab + Vector2(0, -h * 0.02), h * 0.13, PI, TAU, 10, Color("e0a23a"), maxf(1.5, h * 0.06))
			ci.draw_line(cab + Vector2(-h * 0.16, -h * 0.02), cab + Vector2(h * 0.16, -h * 0.02), Color("e0a23a"), maxf(1.0, h * 0.03))
	# Braços.
	var bw := maxf(1.2, h * 0.085)
	for lado: float in [-1.0, 1.0]:
		var raiz := ombro + Vector2(lado * meia_ombro * 0.9, h * 0.02)
		var cot: Vector2
		var mao: Vector2
		if carregando:
			cot = raiz + Vector2(lado * h * 0.1, -h * 0.12)
			mao = cab + Vector2(lado * h * 0.13, -h * 0.2)
		else:
			var ang: float = -s * lado * 0.55
			cot = raiz + Vector2(sin(ang) * h * 0.16, cos(ang) * h * 0.16)
			mao = cot + Vector2(sin(ang * 1.4 + dir * 0.3) * h * 0.15, cos(ang * 1.4) * h * 0.15)
		var cor := terno if lado * dir > 0 else _terno_sombra
		ci.draw_line(raiz, cot, cor, bw)
		ci.draw_line(cot, mao, cor, bw)
		disco(ci, mao, bw * 0.55, PELE_MAO)
	# Carga: o bloco seguro acima da cabeça.
	if carregando:
		var b := h * 0.36
		bloco(ci, Rect2(cab + Vector2(-b * 0.5, -h * 0.2 - b), Vector2(b, b)), carga, false)


## Parte que brilha do funcionário (desenhada na camada de brilho, sem a
## escuridão do escritório): gravata acesa e dois pontos no lugar dos olhos.
static func funcionario_brilho(ci: CanvasItem, p: Vector2, tam: float, depto: String, passo: float, dir: float,
		carga: String, susto: float = 0.0) -> void:
	var h := tam
	var carregando := carga != ""
	var pulo := absf(cos(passo)) * h * (0.035 if carregando else 0.05)
	var incl := dir * h * (0.03 if carregando else 0.06)
	var ombro := p + Vector2(incl, (-h * 0.2 - pulo) * (1.0 - susto * 0.18))
	var cab := ombro + Vector2(dir * h * 0.02, -h * 0.15)
	var cor := Paleta.cor(depto)
	ci.draw_line(ombro + Vector2(0, h * 0.04), ombro + Vector2(0, h * 0.24), Color(cor, 0.55), maxf(1.0, h * 0.05))
	disco(ci, ombro + Vector2(0, h * 0.14), h * 0.1, Color(cor, 0.08))
	for k: float in [-1.0, 1.0]:
		disco(ci, cab + Vector2(dir * h * 0.04 + k * h * 0.035, -h * 0.01), maxf(0.8, h * 0.018), OLHOS)
	if carregando:
		var b := h * 0.36
		var centro := cab + Vector2(0, -h * 0.2 - b * 0.5)
		disco(ci, centro, b * 0.9, Color(cor, 0.1))


## Cubículo: divisória cinza, painel do departamento, símbolo e contador.
static func cubiculo(ci: CanvasItem, r: Rect2, depto: String, n: int, fonte: Font, destaque: float = 0.0, apagado: bool = false) -> void:
	var c := Paleta.cor(depto)
	if apagado:
		c = c.darkened(0.55)
	var parede := Color("2a303c").lerp(Color("3a4252"), destaque)
	ci.draw_rect(Rect2(r.position + Vector2(3, 4), r.size), Color(0, 0, 0, 0.4))
	ci.draw_rect(r, parede)
	ci.draw_rect(Rect2(r.position, Vector2(r.size.x, 3)), Color("566074"))
	var painel := r.grow(-6)
	painel.size.y -= 4
	ci.draw_rect(painel, c.darkened(0.35))
	ci.draw_rect(Rect2(painel.position, Vector2(painel.size.x, painel.size.y * 0.55)), c)
	ci.draw_rect(Rect2(painel.position, Vector2(painel.size.x, 2)), c.lightened(0.35))
	if Config.simbolos:
		marca(ci, Paleta.simbolo(depto), painel.position + Vector2(painel.size.x * 0.22, painel.size.y * 0.3),
				minf(painel.size.y * 0.16, 8.0), c.darkened(0.55))
	if fonte and n >= 0:
		var tam := int(clampf(painel.size.y * 0.42, 12, 30))
		var txt := str(n)
		var largura := fonte.get_string_size(txt, HORIZONTAL_ALIGNMENT_LEFT, -1, tam).x
		var pos := painel.position + Vector2(painel.size.x * 0.62 - largura * 0.5, painel.size.y * 0.5 + tam * 0.36)
		ci.draw_string(fonte, pos + Vector2(1, 2), txt, HORIZONTAL_ALIGNMENT_LEFT, -1, tam, Color(0, 0, 0, 0.5))
		ci.draw_string(fonte, pos, txt, HORIZONTAL_ALIGNMENT_LEFT, -1, tam, Color("f4f1ea"))


## Texto centralizado com sombra.
static func texto(ci: CanvasItem, fonte: Font, centro: Vector2, txt: String, tam: int, cor: Color, sombra: bool = true) -> void:
	var w := fonte.get_string_size(txt, HORIZONTAL_ALIGNMENT_LEFT, -1, tam).x
	var p := centro + Vector2(-w * 0.5, tam * 0.35)
	if sombra:
		ci.draw_string(fonte, p + Vector2(1, 2), txt, HORIZONTAL_ALIGNMENT_LEFT, -1, tam, Color(0, 0, 0, 0.6))
	ci.draw_string(fonte, p, txt, HORIZONTAL_ALIGNMENT_LEFT, -1, tam, cor)


## A imagem da fase inteira, para a prova revelada e miniaturas.
static func imagem(ci: CanvasItem, fase: Fase, r: Rect2, simbolo: bool = false) -> void:
	var cel := floorf(minf(r.size.x / fase.largura, r.size.y / fase.altura))
	var o := r.get_center() - Vector2(fase.largura, fase.altura) * cel * 0.5
	for y in fase.altura:
		for x in fase.largura:
			var c := fase.grade[y * fase.largura + x]
			if c >= 0:
				bloco(ci, Rect2(o + Vector2(x, y) * cel, Vector2(cel, cel)), fase.deptos[c], simbolo)


## Clipe de papel, a moeda da empresa.
static func clipe(ci: CanvasItem, c: Vector2, s: float, cor: Color = Color("b8c2cf")) -> void:
	var w := maxf(1.5, s * 0.22)
	ci.draw_arc(c + Vector2(0, -s * 0.55), s * 0.45, PI, TAU, 10, cor, w)
	ci.draw_arc(c + Vector2(0, s * 0.55), s * 0.45, 0.0, PI, 10, cor, w)
	ci.draw_line(c + Vector2(-s * 0.45, -s * 0.55), c + Vector2(-s * 0.45, s * 0.55), cor, w)
	ci.draw_line(c + Vector2(s * 0.45, -s * 0.55), c + Vector2(s * 0.45, s * 0.3), cor, w)
	ci.draw_arc(c + Vector2(0, -s * 0.25), s * 0.22, PI, TAU, 8, cor, w)
	ci.draw_line(c + Vector2(-s * 0.22, -s * 0.25), c + Vector2(-s * 0.22, s * 0.45), cor, w)
