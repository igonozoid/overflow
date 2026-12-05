extends Node2D
## Tela inicial: o letreiro da empresa, funcionários passando no corredor e
## o botão de bater o ponto.

signal jogar

const Fundo := preload("res://gfx/fundo.gd")
const PosProcesso := preload("res://gfx/pos_processo.gd")

var total_fases := 10
var _t := 0.0
var _passantes: Array = []
var _tela := Vector2(540, 960)
var _fundo: Node2D


func _ready() -> void:
	_tela = get_viewport_rect().size
	_fundo = Fundo.new()
	_fundo.tamanho = _tela
	_fundo.piso_y = _tela.y * 0.62
	_fundo.marca = false
	add_child(_fundo)
	add_child(PosProcesso.new())
	var ui := CanvasLayer.new()
	ui.layer = 3
	add_child(ui)
	var caixa := VBoxContainer.new()
	caixa.set_anchors_preset(Control.PRESET_FULL_RECT)
	caixa.alignment = BoxContainer.ALIGNMENT_END
	caixa.add_theme_constant_override("separation", 12)
	caixa.offset_bottom = -70
	ui.add_child(caixa)
	var n := mini(Config.fase, total_fases - 1) + 1
	var info := Tema.rotulo("ANDAR 40 · FASE %d" % n, 18, Color("8a93a6"))
	caixa.add_child(info)
	var b := Tema.botao("BATER O PONTO", 320, 28)
	b.custom_minimum_size.y = 72
	b.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	b.pressed.connect(func(): Som.tocar("elevador", -4.0); jogar.emit())
	caixa.add_child(b)
	caixa.add_child(Tema.rotulo("Provas arquivadas: %d / %d" % [Config.provas.size(), total_fases], 16, Color("5d6678")))
	var rng := RandomNumberGenerator.new()
	rng.randomize()
	var deptos := Paleta.DEPARTAMENTOS.keys()
	for k in 5:
		_passantes.append({"x": rng.randf_range(0, _tela.x), "vel": rng.randf_range(30, 60) * (1 if k % 2 == 0 else -1),
				"depto": deptos[rng.randi() % deptos.size()], "y": _fundo.piso_y + 40 + k * 16, "passo": rng.randf() * TAU})


func _process(delta: float) -> void:
	_t += delta
	for p in _passantes:
		p["x"] += p["vel"] * delta
		p["passo"] += absf(p["vel"]) * delta * 0.45
		if p["x"] > _tela.x + 30:
			p["x"] = -30.0
		elif p["x"] < -30:
			p["x"] = _tela.x + 30.0
	queue_redraw()


func _draw() -> void:
	var c := Vector2(_tela.x * 0.5, _tela.y * 0.26)
	var f := Config.fonte_titulo
	var falha := fmod(_t, 2.3) < 0.1
	var d := 4.0 if falha else 2.0
	for linha in [["OVER", -52.0], ["FLOW", 52.0]]:
		var p := c + Vector2(0, linha[1])
		Desenho.texto(self, f, p + Vector2(-d, 0), linha[0], 104, Color(0.85, 0.2, 0.25, 0.75), false)
		Desenho.texto(self, f, p + Vector2(d, 0), linha[0], 104, Color(0.25, 0.8, 0.85, 0.75), false)
		Desenho.texto(self, f, p, linha[0], 104, Color("ece8df"), false)
	Desenho.texto(self, Config.fonte, c + Vector2(0, 132), "VELLUM CORP · SETOR DE PENDÊNCIAS", 17, Color("8fd9c2"), false)
	# Fila da esteira parada no corredor, como um aviso do que vem.
	var base := _tela.y * 0.62 - 18
	for k in 5:
		var r := Rect2(_tela.x * 0.5 - 150 + k * 62, base - 60, 54, 46)
		Desenho.cubiculo(self, r, Paleta.DEPARTAMENTOS.keys()[(k * 3) % 12], -1, null, 0.0, k > 2)
	_passantes.sort_custom(func(a, b): return a["y"] < b["y"])
	for p in _passantes:
		Desenho.funcionario(self, Vector2(p["x"], p["y"]), 30, p["depto"], p["passo"], signf(p["vel"]), "")
