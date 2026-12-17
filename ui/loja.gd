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
	# Cabeçalho fixo: título, explicação e vídeo. Só os itens rolam.
	var topo := 40.0 + seguro.x + Anuncios.reserva()
	var cabecalho := VBoxContainer.new()
	cabecalho.position = Vector2(30, topo)
	cabecalho.size = Vector2(_tela.x - 60, 0)
	cabecalho.add_theme_constant_override("separation", 10)
	ui.add_child(cabecalho)
	cabecalho.add_child(Tema.rotulo(tr("ALMOXARIFADO"), 32, Color("8fd9c2"), Config.fonte_titulo))
	if Anuncios.ativo():
		cabecalho.add_child(Tema.rotulo(tr("Cada fase nova concluída dá %d clipe. Vídeos dão %d.") % [Config.PREMIO_PRIMEIRA, Config.PREMIO_VIDEO], 15, Color("8a93a6")))
	else:
		cabecalho.add_child(Tema.rotulo(tr("Cada fase nova concluída dá %d clipe.") % Config.PREMIO_PRIMEIRA, 15, Color("8a93a6")))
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
	video.visible = Anuncios.ativo()
	cabecalho.add_child(video)
	var altura_cab := 160.0 if Anuncios.ativo() else 96.0
	var rolagem := ScrollContainer.new()
	rolagem.position = Vector2(30, topo + altura_cab)
	rolagem.size = Vector2(_tela.x - 60, _tela.y - 110 - topo - altura_cab - seguro.y)
	rolagem.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	ui.add_child(rolagem)
	var caixa := VBoxContainer.new()
	caixa.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	caixa.add_theme_constant_override("separation", 14)
	rolagem.add_child(caixa)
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
	# Vestiário: skins e temas.
	var vest := Tema.rotulo(tr("VESTIÁRIO"), 26, Color("8fd9c2"), Config.fonte_titulo)
	vest.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	caixa.add_child(vest)
	for id in Skins.vitrine():
		caixa.add_child(_cartao_skin(id))
	# Compra única: entra de verdade junto com a loja do Google Play.
	var vit := PanelContainer.new()
	var est := StyleBoxFlat.new()
	est.bg_color = Color("1d1810")
	est.border_color = Color("8a6d2e")
	est.set_border_width_all(2)
	est.border_width_left = 6
	est.set_content_margin_all(14)
	vit.add_theme_stylebox_override("panel", est)
	vit.visible = Anuncios.ativo()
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
	# Rolagem pelo toque: os itens deixam o arrasto passar para a rolagem.
	rolagem.scroll_deadzone = 12
	for n in caixa.find_children("*", "Control", true, false):
		if n.mouse_filter == Control.MOUSE_FILTER_STOP:
			n.mouse_filter = Control.MOUSE_FILTER_PASS


func _atualiza() -> void:
	for item in _contadores:
		_contadores[item].text = tr("No estoque: %d") % int(Config.vantagens.get(item, 0))
	queue_redraw()


func _draw() -> void:
	Menu._desenha_clipes(self, Vector2(_tela.x - 30, 60 + Config.margens_seguras(get_viewport()).x + Anuncios.reserva()))



func _cartao_skin(id: String) -> PanelContainer:
	var it: Dictionary = Skins.CATALOGO[id]
	var painel := PanelContainer.new()
	var est := StyleBoxFlat.new()
	est.bg_color = Color("161a22") if it["tipo"] != "tema" else Color("1f1512")
	est.border_color = Color("2d3442") if it["tipo"] != "tema" else Color("b83a3a")
	est.set_border_width_all(2)
	est.border_width_left = 6
	est.set_content_margin_all(12)
	painel.add_theme_stylebox_override("panel", est)
	var h := HBoxContainer.new()
	h.add_theme_constant_override("separation", 12)
	painel.add_child(h)
	# Prévia desenhada com o próprio item.
	var previa := Control.new()
	previa.custom_minimum_size = Vector2(84, 84)
	previa.draw.connect(func():
		Skins.previa = id
		var c := previa.size * 0.5
		match it["tipo"]:
			"funcionario":
				Desenho.funcionario(previa, c + Vector2(0, 4), 64, "diretoria", 0.6, 1.0, "")
			"bloco":
				for k in 3:
					Desenho.bloco(previa, Rect2(Vector2(8 + k * 24, 30), Vector2(22, 22)), ["rh", "ti", "operacoes"][k], false)
			"sala":
				previa.draw_rect(Rect2(Vector2(6, 6), previa.size - Vector2(12, 12)), Skins.cor_lista(it["luz"]).darkened(0.6))
				previa.draw_rect(Rect2(Vector2(20, 14), Vector2(44, 5)), Skins.cor_lista(it["luz"]))
			"tema":
				Desenho.bloco(previa, Rect2(Vector2(8, 46), Vector2(24, 24)), "diretoria", false)
				Desenho.bloco(previa, Rect2(Vector2(34, 52), Vector2(18, 18)), "financeiro", false)
				Desenho.funcionario(previa, c + Vector2(16, 0), 56, "financeiro", 0.6, -1.0, "")
		Skins.previa = "")
	h.add_child(previa)
	var v := VBoxContainer.new()
	v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	h.add_child(v)
	var nome := Tema.rotulo(tr(it["nome"]).to_upper(), 18, Color("e9e6df"), Config.fonte_titulo)
	nome.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	v.add_child(nome)
	if it.has("descricao"):
		var d := Tema.rotulo(tr(it["descricao"]), 13, Color("a7aebb"))
		d.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
		v.add_child(d)
	var b := Tema.botao("", 200, 15)
	b.custom_minimum_size.y = 42
	b.size_flags_horizontal = Control.SIZE_SHRINK_END
	var atualiza := func():
		if Skins.usando(id):
			b.text = tr("EM USO")
		elif Skins.tem(id):
			b.text = tr("USAR")
		else:
			b.text = tr("COMPRAR · %d") % int(it["preco"])
	atualiza.call()
	b.pressed.connect(func():
		if not Skins.tem(id):
			if Skins.comprar(id):
				Som.tocar("livre", -4.0)
			else:
				Som.tocar("negado", -4.0)
				return
		Skins.usar(id)
		_atualiza()
		for n in get_tree().get_nodes_in_group("botao_skin"):
			n.get_meta("atualiza").call())
	b.add_to_group("botao_skin")
	b.set_meta("atualiza", atualiza)
	v.add_child(b)
	return painel
