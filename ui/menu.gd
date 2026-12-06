extends Node2D
## Tela inicial: o letreiro, a torre da Vellum com o andar atual aceso,
## funcionários passando no saguão e os botões.

signal jogar
signal predio
signal loja
signal sair
signal configuracoes

const Fundo := preload("res://gfx/fundo.gd")
const PosProcesso := preload("res://gfx/pos_processo.gd")
const Predio := preload("res://gfx/predio.gd")
const Logo := preload("res://gfx/logo.gd")

var total_fases := 10
var _t := 0.0
var _passantes: Array = []
var _tela := Vector2(540, 960)
var _fundo: Node2D
var _predio: Node2D
var _rect_predio := Rect2()


func _ready() -> void:
	_tela = get_viewport_rect().size
	_fundo = Fundo.new()
	_fundo.tamanho = _tela
	_fundo.piso_y = _tela.y - 300
	_fundo.marca = false
	add_child(_fundo)
	var topo_predio := 330.0 + Config.margens_seguras(get_viewport()).x * 0.6 + Anuncios.reserva()
	_rect_predio = Rect2(_tela.x * 0.5 - 120, topo_predio, 240, _tela.y - topo_predio - 330 - Config.margens_seguras(get_viewport()).y)
	_predio = Predio.new()
	_predio.area = _rect_predio
	_predio.indice_fase = Config.fase
	_predio.compacto = true
	add_child(_predio)
	var logo := Logo.new()
	logo.tamanho_fonte = 96
	logo.subtitulo = "VELLUM CORP"
	var seguro := Config.margens_seguras(get_viewport())
	logo.position = Vector2(0, 40 + seguro.x * 0.6 + Anuncios.reserva())
	logo.size = Vector2(_tela.x, 260)
	add_child(logo)
	if Skins.em_uso("sala").get("neve", false):
		Fx.neve(self, Rect2(0, -20, _tela.x, 40))
	add_child(PosProcesso.new())
	var ui := CanvasLayer.new()
	ui.layer = 3
	add_child(ui)
	var caixa := VBoxContainer.new()
	caixa.set_anchors_preset(Control.PRESET_FULL_RECT)
	caixa.alignment = BoxContainer.ALIGNMENT_END
	caixa.add_theme_constant_override("separation", 10)
	caixa.offset_bottom = -24 - seguro.y
	ui.add_child(caixa)
	var n := mini(Config.fase, total_fases - 1) + 1
	var andar := Config.andar_da_fase(Config.fase)
	caixa.add_child(Tema.rotulo("%s · %s" % [Fase.nome_andar(andar), tr("FASE %d") % Fase.numero_exibido(n - 1)], 18, Color("8a93a6")))
	var b := Tema.botao(tr("BATER O PONTO"), 340, 28)
	b.custom_minimum_size.y = 72
	b.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	b.pressed.connect(func(): Som.tocar("elevador", -4.0); jogar.emit())
	caixa.add_child(b)
	var linha := HBoxContainer.new()
	linha.alignment = BoxContainer.ALIGNMENT_CENTER
	linha.add_theme_constant_override("separation", 10)
	caixa.add_child(linha)
	for par in [[tr("PRÉDIO"), predio], [tr("LOJA"), loja]]:
		var bt := Tema.botao(par[0], 165, 20)
		bt.custom_minimum_size.y = 56
		var sinal: Signal = par[1]
		bt.pressed.connect(func(): sinal.emit())
		linha.add_child(bt)
	var linha2 := HBoxContainer.new()
	linha2.alignment = BoxContainer.ALIGNMENT_CENTER
	linha2.add_theme_constant_override("separation", 10)
	caixa.add_child(linha2)
	var conf := Tema.botao_ambar(tr("CONFIGURAÇÕES"), 220, 16)
	conf.custom_minimum_size.y = 44
	conf.pressed.connect(func(): configuracoes.emit())
	linha2.add_child(conf)
	var sai := Tema.botao_perigo(tr("SAIR"), 110, 16)
	sai.custom_minimum_size.y = 44
	sai.pressed.connect(func(): sair.emit())
	linha2.add_child(sai)
	var rng := RandomNumberGenerator.new()
	rng.randomize()
	var deptos := Paleta.DEPARTAMENTOS.keys()
	for k in 4:
		_passantes.append({"x": rng.randf_range(0, _tela.x), "vel": rng.randf_range(30, 55) * (1 if k % 2 == 0 else -1),
				"depto": deptos[rng.randi() % deptos.size()], "y": _rect_predio.end.y + 2 + k * 6, "passo": rng.randf() * TAU})


func _unhandled_input(e: InputEvent) -> void:
	if e is InputEventScreenTouch and e.pressed and _rect_predio.has_point(e.position):
		predio.emit()


func _process(delta: float) -> void:
	_t += delta
	for p in _passantes:
		p["x"] += p["vel"] * delta
		p["passo"] += absf(p["vel"]) * delta * 0.3
		if p["x"] > _tela.x + 30:
			p["x"] = -30.0
		elif p["x"] < -30:
			p["x"] = _tela.x + 30.0
	queue_redraw()


func _draw() -> void:
	_desenha_clipes(self, Vector2(_tela.x - 20, 30 + Config.margens_seguras(get_viewport()).x + Anuncios.reserva()))
	_passantes.sort_custom(func(a, b): return a["y"] < b["y"])
	for p in _passantes:
		Desenho.funcionario(self, Vector2(p["x"], p["y"]), 26, p["depto"], p["passo"], signf(p["vel"]), "")


## Clipe de papel desenhado e o saldo, alinhados à direita em `p`.
static func _desenha_clipes(ci: CanvasItem, p: Vector2) -> void:
	var txt := str(Config.clipes)
	var w := Config.fonte.get_string_size(txt, HORIZONTAL_ALIGNMENT_LEFT, -1, 22).x
	ci.draw_string(Config.fonte, p + Vector2(-w, 8), txt, HORIZONTAL_ALIGNMENT_LEFT, -1, 22, Color("e9e6df"))
	Desenho.clipe(ci, p + Vector2(-w - 18, 0), 9.0)
