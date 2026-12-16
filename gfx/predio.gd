extends Node2D
## A torre da Vellum Corp em silhueta: do 40º andar ao térreo (sem 13º,
## como nos elevadores) e 20 andares de subsolo.
## Os andares já vencidos ficam com as janelas acesas; o andar atual pisca
## com o elevador parado nele; o fundo do poço respira em vermelho.

const ANDARES_ACIMA := 40
const ANDARES_ABAIXO := 20
const FASES_POR_ANDAR := 25

## Retângulo onde a cena inteira (céu, cidade e torre) é desenhada.
var area := Rect2(0, 0, 300, 600)
## Índice da próxima fase (0 = primeira): define o andar atual.
var indice_fase := 0
## Versão compacta para o menu: sem textos laterais.
var compacto := false

var _t := 0.0
var _cidade: Array = []
var _estrelas: Array = []
var _janelas := {}


func _ready() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = 1911
	for k in 22:
		_cidade.append(Vector2(rng.randf(), rng.randf_range(0.04, 0.2)))
	for k in 40:
		_estrelas.append(Vector3(rng.randf(), rng.randf() * 0.5, rng.randf()))
	for andar in range(-ANDARES_ABAIXO, ANDARES_ACIMA):
		var j := []
		for c in 7:
			j.append(rng.randf())
		_janelas[andar] = j


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


## Faixa do andar atual na torre: 0 é o topo (40º), 39 é o térreo,
## -1 a -12 são os subsolos.
func faixa_atual() -> int:
	var f := clampi(indice_fase / FASES_POR_ANDAR, 0, ANDARES_ACIMA + ANDARES_ABAIXO - 1)
	return f if f < ANDARES_ACIMA else ANDARES_ACIMA - 1 - f


func _draw() -> void:
	var a := area
	var chao_y := a.position.y + a.size.y * 0.78
	if compacto:
		_desenha_torre(a, chao_y)
		return
	# Céu noturno.
	for k in 24:
		var t := float(k) / 24.0
		draw_rect(Rect2(a.position.x, a.position.y + (chao_y - a.position.y) * t, a.size.x, (chao_y - a.position.y) / 24.0 + 1.0),
				Color("101726").lerp(Color("05070b"), t))
	for e in _estrelas:
		var brilho: float = 0.25 + 0.25 * sin(_t * 1.3 + e.z * 20.0)
		draw_rect(Rect2(a.position + Vector2(e.x * a.size.x, e.y * (chao_y - a.position.y)), Vector2(1.5, 1.5)), Color(0.8, 0.85, 1.0, brilho))
	# Lua fina.
	var lua := a.position + Vector2(a.size.x * 0.13, a.size.y * 0.17)
	draw_circle(lua, a.size.x * 0.05, Color("cfd6e0"))
	draw_circle(lua + Vector2(a.size.x * 0.018, -a.size.x * 0.01), a.size.x * 0.048, Color("0d1320"))
	# Cidade distante.
	for p in _cidade:
		var w := a.size.x * 0.07
		var h: float = p.y * a.size.y
		draw_rect(Rect2(a.position.x + p.x * a.size.x - w * 0.5, chao_y - h, w, h), Color("0b0f17"))
	# Subsolo: terra escura.
	var fundo_y := a.end.y
	draw_rect(Rect2(a.position.x, chao_y, a.size.x, fundo_y - chao_y), Color("0d0a09"))
	for k in 30:
		var x := fmod(k * 37.7, a.size.x)
		var y := chao_y + fmod(k * 23.3, fundo_y - chao_y)
		draw_rect(Rect2(a.position.x + x, y, 3, 2), Color("1c1512"))
	draw_rect(Rect2(a.position.x, chao_y - 2, a.size.x, 3), Color("2a2f3a"))
	_desenha_torre(a, chao_y)


func _desenha_torre(a: Rect2, chao_y: float) -> void:
	var fundo_y := a.end.y
	if compacto:
		# Halo frio atrás da torre, para ela se destacar do fundo do menu.
		var c := Vector2(a.get_center().x, chao_y - a.size.y * 0.3)
		for k in 6:
			draw_circle(c, a.size.x * (0.2 + 0.08 * k), Color(0.4, 0.6, 0.7, 0.025))
		draw_rect(Rect2(a.position.x - 20, chao_y - 2, a.size.x + 40, 2), Color("2a303c"))
	# Torre.
	var tw := a.size.x * (0.34 if compacto else 0.3)
	var tx := a.position.x + a.size.x * 0.5 - tw * 0.5
	var topo_y := a.position.y + a.size.y * 0.1
	var h_acima := (chao_y - topo_y) / ANDARES_ACIMA
	var h_abaixo := (fundo_y - chao_y - 6.0) / ANDARES_ABAIXO
	var atual := faixa_atual()
	# Coroa escalonada e antena com luz vermelha.
	draw_rect(Rect2(tx + tw * 0.15, topo_y - h_acima * 2.0, tw * 0.7, h_acima * 2.0), Color("151a24"))
	draw_rect(Rect2(tx + tw * 0.32, topo_y - h_acima * 4.0, tw * 0.36, h_acima * 2.0), Color("151a24"))
	var antena := Vector2(tx + tw * 0.5, topo_y - h_acima * 4.0)
	draw_line(antena, antena - Vector2(0, a.size.y * 0.05), Color("2a303c"), 2.0)
	var pisca := 0.3 + 0.7 * maxf(0.0, sin(_t * 3.0))
	draw_circle(antena - Vector2(0, a.size.y * 0.05), 3.0, Color(1, 0.15, 0.1, pisca))
	draw_circle(antena - Vector2(0, a.size.y * 0.05), 9.0, Color(1, 0.15, 0.1, pisca * 0.15))
	# Faixas: 0..39 acima da rua (do 40º ao térreo), -1..-12 no subsolo.
	for faixa in range(-ANDARES_ABAIXO, ANDARES_ACIMA):
		var andar := faixa  # chave das janelas
		var y: float
		var fh: float
		var acima := faixa >= 0
		if acima:
			y = topo_y + faixa * h_acima
			fh = h_acima
		else:
			y = chao_y + 3.0 + (-faixa - 1) * h_abaixo
			fh = h_abaixo
		var corpo := Color("141922") if acima else Color("120f10")
		draw_rect(Rect2(tx, y, tw, fh), corpo)
		draw_rect(Rect2(tx, y + fh - 1, tw, 1), Color(0, 0, 0, 0.6))
		# No subsolo, todos os andares de cima já foram vencidos.
		var vencido := (acima and (atual < 0 or faixa < atual)) or (not acima and atual < 0 and faixa > atual)
		var e_atual := faixa == atual
		var jan: Array = _janelas[andar]
		var n := 7
		var jw := tw / (n * 1.6)
		for c in n:
			var jr := Rect2(tx + tw * 0.08 + c * jw * 1.45, y + fh * 0.28, jw, maxf(1.0, fh * 0.45))
			var cor := Color("0a0d12")
			if e_atual:
				var oscila := 0.75 + 0.25 * sin(_t * 4.0 + c)
				cor = Color(0.6, 0.95, 0.82, oscila)
			elif vencido:
				cor = Color(0.95, 0.82, 0.5, 0.55 + 0.3 * float(jan[c]))
			elif acima and float(jan[c]) > 0.8:
				cor = Color(0.5, 0.65, 0.8, 0.18 + 0.12 * sin(_t * 0.7 + c * 2.0))
			elif not acima:
				var fundo := float(-faixa) / ANDARES_ABAIXO
				cor = Color(0.6, 0.05, 0.04, (0.05 + 0.3 * fundo * fundo) * (0.6 + 0.4 * sin(_t * 1.5 + andar)))
			draw_rect(jr, cor)
		if e_atual:
			draw_rect(Rect2(tx - 4, y - 2, tw + 8, fh + 4), Color(0.56, 0.85, 0.76, 0.35 + 0.2 * sin(_t * 4.0)), false, 2.0)
	# Poço do elevador ao lado da torre, com a cabine no andar atual.
	var poco_x := tx + tw + 6.0
	draw_line(Vector2(poco_x, topo_y), Vector2(poco_x, fundo_y - 4), Color("232935"), 3.0)
	var cab_y := topo_y + atual * h_acima if atual >= 0 else chao_y + 3.0 + (-atual - 1) * h_abaixo
	draw_rect(Rect2(poco_x - 5, cab_y, 10, maxf(h_acima if atual >= 0 else h_abaixo, 6.0)), Color("8fd9c2"))
	if not compacto and Config.fonte:
		var txt := Fase.nome_andar(Fase.andar_de(indice_fase))
		var lx := poco_x + 16.0
		draw_line(Vector2(poco_x + 6, cab_y + 3), Vector2(lx - 4, cab_y + 3), Color("8fd9c2"), 1.0)
		draw_string(Config.fonte_titulo, Vector2(lx, cab_y + 8), txt, HORIZONTAL_ALIGNMENT_LEFT, -1, 18, Color("e9e6df"))
		draw_string(Config.fonte, Vector2(lx, cab_y + 28), tr("FASE %d") % Fase.numero_exibido(indice_fase), HORIZONTAL_ALIGNMENT_LEFT, -1, 14, Color("8a93a6"))
		draw_string(Config.fonte, Vector2(a.position.x + 10, chao_y + 20), tr("RUA"), HORIZONTAL_ALIGNMENT_LEFT, -1, 12, Color("5d6678"))
		draw_string(Config.fonte, Vector2(a.position.x + 10, fundo_y - 10), tr("SUBSOLO %d") % -ANDARES_ABAIXO, HORIZONTAL_ALIGNMENT_LEFT, -1, 12, Color(0.7, 0.2, 0.2, 0.8))
