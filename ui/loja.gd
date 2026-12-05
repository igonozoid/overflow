extends Node2D
## Almoxarifado: troca clipes por vantagens para usar quando travar.

signal voltar

const Fundo := preload("res://gfx/fundo.gd")
const PosProcesso := preload("res://gfx/pos_processo.gd")
const Menu := preload("res://ui/menu.gd")

var _contadores := {}
var _tela := Vector2(540, 960)


func _ready() -> void:
	_tela = get_viewport_rect().size
	var fundo := Fundo.new()
	fundo.tamanho = _tela
	fundo.piso_y = _tela.y - 120
	add_child(fundo)
	add_child(PosProcesso.new())
	var ui := CanvasLayer.new()
	ui.layer = 3
	add_child(ui)
	var caixa := VBoxContainer.new()
	var seguro := Config.margens_seguras(get_viewport())
	caixa.position = Vector2(30, 40 + seguro.x)
	caixa.size = Vector2(_tela.x - 60, _tela.y - 80 - seguro.x - seguro.y)
	caixa.add_theme_constant_override("separation", 14)
	ui.add_child(caixa)
	caixa.add_child(Tema.rotulo(tr("ALMOXARIFADO"), 32, Color("8fd9c2"), Config.fonte_titulo))
	caixa.add_child(Tema.rotulo(tr("Clipes se ganham concluindo fases: %d na primeira vez, %d nas repetidas.") % [Config.PREMIO_PRIMEIRA, Config.PREMIO_REPETIDA], 15, Color("8a93a6")))
	var esp := Control.new()
	esp.custom_minimum_size = Vector2(0, 30)
	caixa.add_child(esp)
	for item in Config.LOJA:
		var dados: Dictionary = Config.LOJA[item]
		var painel := PanelContainer.new()
		var estilo := StyleBoxFlat.new()
		estilo.bg_color = Color("161a22")
		estilo.border_color = Color("2d3442")
		estilo.set_border_width_all(2)
		estilo.border_width_left = 6
		estilo.set_content_margin_all(14)
		painel.add_theme_stylebox_override("panel", estilo)
		caixa.add_child(painel)
		var v := VBoxContainer.new()
		v.add_theme_constant_override("separation", 6)
		painel.add_child(v)
		var nome := Tema.rotulo(tr(dados["nome"]).to_upper(), 22, Color("e9e6df"), Config.fonte_titulo)
		nome.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
		v.add_child(nome)
		var desc := Tema.rotulo(tr(dados["descricao"]), 15, Color("a7aebb"))
		desc.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
		v.add_child(desc)
		var linha := HBoxContainer.new()
		v.add_child(linha)
		var cont := Tema.rotulo("", 16, Color("8fd9c2"))
		cont.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
		cont.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		linha.add_child(cont)
		_contadores[item] = cont
		var b := Tema.botao(tr("COMPRAR · %d") % dados["preco"], 200, 16)
		b.custom_minimum_size.y = 46
		b.pressed.connect(func():
			if Config.comprar(item):
				Som.tocar("livre", -4.0)
			else:
				Som.tocar("negado", -4.0)
			_atualiza())
		linha.add_child(b)
	var esp2 := Control.new()
	esp2.size_flags_vertical = Control.SIZE_EXPAND_FILL
	caixa.add_child(esp2)
	var volta := Tema.botao(tr("VOLTAR"), 300, 20)
	volta.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	volta.pressed.connect(func(): voltar.emit())
	caixa.add_child(volta)
	_atualiza()


func _atualiza() -> void:
	for item in _contadores:
		_contadores[item].text = tr("No estoque: %d") % int(Config.vantagens.get(item, 0))
	queue_redraw()


func _draw() -> void:
	Menu._desenha_clipes(self, Vector2(_tela.x - 30, 60 + Config.margens_seguras(get_viewport()).x))
