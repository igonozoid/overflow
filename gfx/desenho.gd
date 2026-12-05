class_name Desenho
extends RefCounted
## Peças desenhadas por código: blocos, símbolos dos departamentos,
## funcionários e cubículos. Nenhum sprite.


## Bloco do arquivo com chanfro: base, sombra embaixo e luz em cima.
static func bloco(ci: CanvasItem, r: Rect2, depto: String, simbolo: bool, alfa: float = 1.0) -> void:
	var c := Paleta.cor(depto)
	var e := maxf(1.0, floorf(r.size.x * 0.14))
	ci.draw_rect(r, Color(Paleta.escura(depto), alfa))
	ci.draw_rect(Rect2(r.position, Vector2(r.size.x, r.size.y - e)), Color(c, alfa))
	ci.draw_rect(Rect2(r.position, Vector2(r.size.x, e)), Color(Paleta.clara(depto), alfa))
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
			ci.draw_circle(c, s * 0.9, cor)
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
			ci.draw_circle(c, s * 0.45, cor)


## Funcionário sem rosto: terno escuro, gravata na cor do departamento,
## passo procedural (pernas em arco e cabeça balançando).
static func funcionario(ci: CanvasItem, p: Vector2, tam: float, depto: String, passo: float, dir: float, carga: String) -> void:
	var h := tam
	var balanco := sin(passo) * h * 0.06
	var perna := sin(passo) * h * 0.16
	var terno := Color("566176")
	var calca := Color("2f3646")
	var pele := Color("ddd6c8")
	var pes := p + Vector2(0, h * 0.5)
	# Sombra no chão.
	ci.draw_circle(pes + Vector2(0, h * 0.02), h * 0.22, Color(0, 0, 0, 0.35))
	# Pernas.
	var lw := maxf(1.0, h * 0.12)
	ci.draw_line(p + Vector2(-h * 0.08, h * 0.15), pes + Vector2(-h * 0.08 + perna, 0), calca, lw)
	ci.draw_line(p + Vector2(h * 0.08, h * 0.15), pes + Vector2(h * 0.08 - perna, 0), calca, lw)
	# Tronco, com contorno escuro para destacar do fundo.
	var tronco := Rect2(p + Vector2(-h * 0.2, -h * 0.22 + balanco), Vector2(h * 0.4, h * 0.42))
	ci.draw_rect(tronco.grow(1.0), Color("0b0d12"))
	ci.draw_rect(tronco, terno)
	ci.draw_rect(Rect2(tronco.position, Vector2(tronco.size.x * 0.3, tronco.size.y)), terno.lightened(0.18))
	# Camisa e gravata.
	var gola := tronco.position + Vector2(h * 0.2, 0)
	ci.draw_colored_polygon(PackedVector2Array([gola + Vector2(-h * 0.08, 0), gola + Vector2(h * 0.08, 0), gola + Vector2(0, h * 0.12)]), Color("d9d6cf"))
	ci.draw_colored_polygon(PackedVector2Array([gola + Vector2(-h * 0.035, h * 0.02), gola + Vector2(h * 0.035, h * 0.02),
			gola + Vector2(h * 0.05, h * 0.3), gola + Vector2(0, h * 0.36), gola + Vector2(-h * 0.05, h * 0.3)]), Paleta.cor(depto))
	# Cabeça lisa, levemente virada para onde anda.
	var cab := p + Vector2(dir * h * 0.03, -h * 0.36 + balanco * 1.3)
	ci.draw_circle(cab, h * 0.15 + 1.0, Color("0b0d12"))
	ci.draw_circle(cab, h * 0.15, pele)
	ci.draw_circle(cab + Vector2(dir * h * 0.05, -h * 0.03), h * 0.05, Color(1, 1, 1, 0.25))
	# Carga: o bloco erguido acima da cabeça.
	if carga != "":
		var b := h * 0.38
		bloco(ci, Rect2(cab + Vector2(-b * 0.5, -h * 0.18 - b), Vector2(b, b)), carga, false)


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
