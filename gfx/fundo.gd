extends Node2D
## Fundo do escritório: parede escura em painéis, lâmpadas fluorescentes que
## às vezes falham, a marca da Vellum gravada na parede e o carpete embaixo.

var tamanho := Vector2(540, 960)
var piso_y := 700.0
var marca := true
## As lâmpadas antigas do fundo; a fase usa as lâmpadas da camada de brilho.
var lampadas := false
var _falha := 0.0
var _proxima := 3.0
var _rng := RandomNumberGenerator.new()


func _ready() -> void:
	_rng.randomize()
	z_index = -10


func _process(delta: float) -> void:
	_proxima -= delta
	if _proxima <= 0.0 and Config.luzes_piscando:
		_falha = _rng.randf_range(0.15, 0.5)
		_proxima = _rng.randf_range(4.0, 11.0)
	if _falha > 0.0:
		_falha -= delta
		queue_redraw()
	elif Engine.get_frames_drawn() % 6 == 0:
		queue_redraw()


func _draw() -> void:
	var w := tamanho.x
	var h := tamanho.y
	var faixas := 48
	for k in faixas:
		var t := float(k) / faixas
		var c := Color("141a24").lerp(Color("07090d"), t)
		draw_rect(Rect2(0, h * t, w, h / faixas + 1.0), c)
	# Painéis da parede.
	var passo := 90.0
	var x := fmod(w * 0.5, passo) - passo
	while x < w:
		draw_rect(Rect2(x, 70, 2, piso_y - 70), Color(1, 1, 1, 0.025))
		draw_rect(Rect2(x + 2, 70, 1, piso_y - 70), Color(0, 0, 0, 0.25))
		x += passo
	# Rodapé e carpete.
	draw_rect(Rect2(0, piso_y, w, 6), Color("2a2f3a"))
	for k in 16:
		var t := float(k) / 16.0
		draw_rect(Rect2(0, piso_y + 6 + (h - piso_y) * t, w, (h - piso_y) / 16.0 + 1.0),
				Color("161a22").lerp(Color("0a0c10"), t))
	# Marca da empresa gravada na parede.
	if marca and Config.fonte_titulo:
		var tam := int(w * 0.2)
		Desenho.texto(self, Config.fonte_titulo, Vector2(w * 0.5, piso_y - 40), "VELLUM", tam, Color(1, 1, 1, 0.025), false)
	if not lampadas:
		return
	# Lâmpadas.
	var ligada := 1.0
	if _falha > 0.0:
		ligada = 0.25 if fmod(_falha * 23.0, 1.0) < 0.5 else 0.9
	for cx in [w * 0.27, w * 0.73]:
		var r := Rect2(cx - 80, 14, 160, 8)
		for g in 6:
			var gr := r.grow(4.0 + g * 7.0)
			draw_rect(gr, Color(0.75, 0.95, 0.85, 0.018 * ligada))
		draw_rect(r.grow(2), Color("2d3440"))
		draw_rect(r, Color(0.86, 1.0, 0.93).lerp(Color("39424f"), 1.0 - ligada))
