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
	var seguro := Config.margens_seguras(get_viewport())
	# Conteúdo rolável: cabe em telas baixas e não esconde o VOLTAR.
	var rolagem := ScrollContainer.new()
	rolagem.position = Vector2(30, 40 + seguro.x + Anuncios.reserva())
	rolagem.size = Vector2(_tela.x - 60, _tela.y - 130 - seguro.x - seguro.y - Anuncios.reserva())
	rolagem.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	ui.add_child(rolagem)
	var caixa := VBoxContainer.new()
	caixa.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	caixa.add_theme_constant_override("separation", 14)
	rolagem.add_child(caixa)
	caixa.add_child(Tema.rotulo(tr("ALMOXARIFADO"), 32, Color("8fd9c2"), Config.fonte_titulo))
	caixa.add_child(Tema.rotulo(tr("Clipes se ganham concluindo fases (%d na primeira vez, %d nas repetidas) e assistindo vídeos.") % [Config.PREMIO_PRIMEIRA, Config.PREMIO_REPETIDA], 15, Color("8a93a6")))
	var video := Tema.botao(tr("ASSISTIR VÍDEO · +%d CLIPES") % Config.PREMIO_VIDEO, 380, 17)
	video.custom_minimum_size.y = 52
	video.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	video.add_theme_color_override("font_color", Color("e8c76a"))
	video.pressed.connect(func(): Anuncios.video(func(ok):
		if ok:
			Config.clipes += Config.PREMIO_VIDEO
			Config.salva()
			Som.tocar("livre", -4.0)
		_atualiza()))
	caixa.add_child(video)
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
	# Compra única: entra de verdade junto com a loja do Google Play.
	var vit := PanelContainer.new()
	var est := StyleBoxFlat.new()
	est.bg_color = Color("1d1810")
	est.border_color = Color("8a6d2e")
	est.set_border_width_all(2)
	est.border_width_left = 6
	est.set_content_margin_all(14)
	vit.add_theme_stylebox_override("panel", est)
	caixa.add_child(vit)
	var vv := VBoxContainer.new()
	vit.add_child(vv)
	var vn := Tema.rotulo(tr("CONTRATO VITALÍCIO"), 22, Color("e8c76a"), Config.fonte_titulo)
	vn.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	vv.add_child(vn)
	var vd := Tema.rotulo(tr("Tira o banner de propaganda para sempre. Compra única."), 15, Color("a7aebb"))
	vd.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	vv.add_child(vd)
	var vb := Tema.botao(tr("EM BREVE"), 200, 16)
	vb.custom_minimum_size.y = 44
	vb.disabled = true
	vb.size_flags_horizontal = Control.SIZE_SHRINK_END
	vv.add_child(vb)
	var volta := Tema.botao(tr("VOLTAR"), 300, 20)
	volta.position = Vector2(_tela.x * 0.5 - 150, _tela.y - 80 - seguro.y)
	volta.pressed.connect(func(): voltar.emit())
	ui.add_child(volta)
	_atualiza()


func _atualiza() -> void:
	for item in _contadores:
		_contadores[item].text = tr("No estoque: %d") % int(Config.vantagens.get(item, 0))
	queue_redraw()


func _draw() -> void:
	Menu._desenha_clipes(self, Vector2(_tela.x - 30, 60 + Config.margens_seguras(get_viewport()).x + Anuncios.reserva()))
