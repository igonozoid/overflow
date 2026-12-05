extends Node2D
## Emblema do jogo, desenhado por código: um selo corporativo de aço escuro
## com rebites e o nome da empresa gravado em volta. Dentro, a torre da
## Vellum à noite com o andar atual aceso, um funcionário sem rosto de
## gravata acesa e blocos coloridos transbordando pelo topo do selo.
## Usado no menu, no ícone do app e na arte do itch.io.

@export var raio := 100.0
@export var animado := true
var t := 0.0


func _process(delta: float) -> void:
	if animado:
		t += delta
		queue_redraw()


func _draw() -> void:
	desenha(self, Vector2.ZERO, raio, t)


static func desenha(ci: CanvasItem, c: Vector2, R: float, t: float = 0.0, com_texto: bool = true) -> void:
	# Halo frio atrás do selo.
	for i in 6:
		ci.draw_circle(c, R * (1.05 + i * 0.07), Color(0.45, 0.85, 0.75, 0.035))
	# Aro de aço: sombra, aro, filete claro e anel interno.
	ci.draw_circle(c + Vector2(0, R * 0.04), R * 1.02, Color(0, 0, 0, 0.6))
	ci.draw_circle(c, R, Color("2b313c"))
	ci.draw_arc(c, R * 0.985, PI * 1.05, PI * 1.95, 40, Color("6d7889"), R * 0.025)
	ci.draw_circle(c, R * 0.8, Color("12161d"))
	ci.draw_arc(c, R * 0.8, 0.0, TAU, 64, Color("4b5464"), R * 0.02)
	# Rebites.
	for k in 12:
		var a := TAU * k / 12.0 + PI / 12.0
		# Sem rebites onde o nome está gravado.
		if com_texto and (absf(wrapf(a + PI * 0.5, -PI, PI)) < 0.75 or absf(wrapf(a - PI * 0.5, -PI, PI)) < 0.55):
			continue
		var p := c + Vector2(cos(a), sin(a)) * R * 0.9
		ci.draw_circle(p, R * 0.028, Color("1a1e26"))
		ci.draw_circle(p - Vector2(R * 0.008, R * 0.008), R * 0.02, Color("7c8798"))
	if com_texto and Config.fonte_titulo:
		_texto_em_arco(ci, c, R * 0.9, "VELLUM CORP", -PI * 0.5, R * 0.1, Color("aeb7c4"))
		_texto_em_arco(ci, c, R * 0.9, "· DESDE 1911 ·", PI * 0.5, R * 0.075, Color("6f7a8b"), true)
	# Janela interna: céu noturno.
	var ri := R * 0.78
	for k in 16:
		var y0 := -1.0 + 2.0 * k / 16.0
		_faixa(ci, c, ri, y0, y0 + 2.0 / 16.0 + 0.01, Color("16203a").lerp(Color("06080d"), float(k) / 16.0))
	# Chão e subsolo vermelho.
	_faixa(ci, c, ri, 0.55, 1.0, Color("0d0909"))
	var pulso := 0.55 + 0.45 * sin(t * 1.6)
	_faixa(ci, c, ri, 0.8, 1.0, Color(0.45, 0.04, 0.03, 0.55 * pulso))
	ci.draw_line(c + Vector2(-ri * 0.84, ri * 0.55), c + Vector2(ri * 0.84, ri * 0.55), Color("2d3442"), maxf(1.0, R * 0.012))
	# Torre.
	var tw := ri * 0.42
	var topo := c.y - ri * 0.62
	var base := c.y + ri * 0.92
	var tx := c.x - tw * 0.5
	ci.draw_rect(Rect2(tx + tw * 0.32, topo - ri * 0.14, tw * 0.36, ri * 0.14), Color("10141b"))
	ci.draw_line(Vector2(c.x, topo - ri * 0.14), Vector2(c.x, topo - ri * 0.3), Color("2a303c"), maxf(1.0, R * 0.012))
	var pisca := 0.4 + 0.6 * maxf(0.0, sin(t * 3.0))
	ci.draw_circle(Vector2(c.x, topo - ri * 0.3), R * 0.016, Color(1, 0.15, 0.1, pisca))
	ci.draw_circle(Vector2(c.x, topo - ri * 0.3), R * 0.05, Color(1, 0.15, 0.1, pisca * 0.2))
	ci.draw_rect(Rect2(tx, topo, tw, base - topo), Color("10141b"))
	var andares := 16
	var fh := (c.y + ri * 0.55 - topo) / andares
	for a in andares:
		var y := topo + a * fh
		for j in 4:
			var jr := Rect2(tx + tw * (0.1 + j * 0.215), y + fh * 0.3, tw * 0.13, fh * 0.4)
			var cor := Color("070a0f")
			if a == 3:
				cor = Color(0.6, 0.95, 0.82, 0.9)
			elif (a * 7 + j * 3) % 11 == 0:
				cor = Color(0.95, 0.8, 0.45, 0.6)
			ci.draw_rect(jr, cor)
	# Andar aceso: brilho.
	ci.draw_rect(Rect2(tx - R * 0.02, topo + 3 * fh - R * 0.01, tw + R * 0.04, fh + R * 0.02), Color(0.56, 0.85, 0.76, 0.35), false, maxf(1.0, R * 0.01))
	# Funcionário sem rosto à frente, de costas para a torre.
	Desenho.funcionario(ci, c + Vector2(ri * 0.42, ri * 0.4), ri * 0.42, "diretoria", 0.3, -1.0, "")
	Desenho.funcionario_brilho(ci, c + Vector2(ri * 0.42, ri * 0.4), ri * 0.42, "diretoria", 0.3, -1.0, "")
	# Blocos transbordando: saem do topo do selo e caem por fora do aro.
	var cores := ["financeiro", "juridico", "rh", "operacoes", "ti", "marketing"]
	var b := R * 0.11
	var queda := [Vector2(-0.34, -0.98), Vector2(-0.2, -1.03), Vector2(-0.05, -1.05), Vector2(0.1, -1.04),
			Vector2(0.24, -1.0), Vector2(0.4, -0.93), Vector2(0.62, -0.83), Vector2(0.8, -0.62), Vector2(0.95, -0.38),
			Vector2(1.05, -0.12), Vector2(1.1, 0.16)]
	for k in queda.size():
		var p: Vector2 = c + queda[k] * R
		var dt := 0.0 if k < 6 else (k - 5) * 0.04
		Desenho.bloco(ci, Rect2(p - Vector2(b, b) * 0.5 + Vector2(0, dt * R), Vector2(b, b) * (1.0 - k * 0.035)), cores[k % cores.size()], false)


## Faixa horizontal recortada pelo círculo (y em unidades do raio, -1 a 1).
static func _faixa(ci: CanvasItem, c: Vector2, r: float, y0: float, y1: float, cor: Color) -> void:
	y0 = clampf(y0, -1.0, 1.0)
	y1 = clampf(y1, -1.0, 1.0)
	if y1 <= y0:
		return
	var pts := PackedVector2Array()
	var n := 10
	for i in n + 1:
		var y := lerpf(y0, y1, float(i) / n)
		pts.append(c + Vector2(-sqrt(maxf(0.0, 1.0 - y * y)), y) * r)
	for i in n + 1:
		var y := lerpf(y1, y0, float(i) / n)
		pts.append(c + Vector2(sqrt(maxf(0.0, 1.0 - y * y)), y) * r)
	ci.draw_colored_polygon(pts, cor)


## Texto gravado em arco, centrado no ângulo `centro`. Embaixo, invertido
## para continuar legível.
static func _texto_em_arco(ci: CanvasItem, c: Vector2, raio: float, txt: String, centro: float, tam: float,
		cor: Color, embaixo: bool = false) -> void:
	var f: Font = Config.fonte_titulo
	var ts := int(tam)
	var larguras: Array[float] = []
	var total := 0.0
	for ch in txt:
		var w := f.get_string_size(ch, HORIZONTAL_ALIGNMENT_LEFT, -1, ts).x * 1.15
		larguras.append(w)
		total += w
	var ang_total := total / raio
	var a := centro - ang_total * 0.5 if not embaixo else centro + ang_total * 0.5
	for i in txt.length():
		var meio := larguras[i] * 0.5 / raio
		var ang := a + (meio if not embaixo else -meio)
		var p := c + Vector2(cos(ang), sin(ang)) * raio
		var rot := ang + PI * 0.5 if not embaixo else ang - PI * 0.5
		ci.draw_set_transform(p, rot)
		ci.draw_string(f, Vector2(-larguras[i] / 1.15 * 0.5, ts * 0.35), txt[i], HORIZONTAL_ALIGNMENT_LEFT, -1, ts, cor)
		a += (larguras[i] / raio) * (1.0 if not embaixo else -1.0)
	ci.draw_set_transform(Vector2.ZERO)
