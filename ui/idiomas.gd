extends CanvasLayer
## Escolha de idioma: lista rolável com cada idioma escrito no próprio idioma,
## mais a opção automática. Cabe quantos idiomas houver em idiomas/.

signal escolheu(codigo: String)


func _ready() -> void:
	layer = 11
	process_mode = Node.PROCESS_MODE_ALWAYS
	var tela := get_viewport().get_visible_rect().size
	var seguro := Config.margens_seguras(get_viewport())
	seguro.x += Anuncios.reserva()
	var fundo := ColorRect.new()
	fundo.color = Color(0.02, 0.03, 0.05, 0.96)
	fundo.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(fundo)
	var titulo := Tema.rotulo(tr("IDIOMA"), 30, Color("8fd9c2"), Config.fonte_titulo)
	titulo.position = Vector2(0, 40 + seguro.x)
	titulo.size = Vector2(tela.x, 44)
	fundo.add_child(titulo)
	var rolagem := ScrollContainer.new()
	rolagem.position = Vector2(60, 100 + seguro.x)
	rolagem.size = Vector2(tela.x - 120, tela.y - 260 - seguro.x - seguro.y)
	rolagem.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	fundo.add_child(rolagem)
	var caixa := VBoxContainer.new()
	caixa.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	caixa.add_theme_constant_override("separation", 10)
	rolagem.add_child(caixa)
	var opcoes: Array = [["auto", tr("AUTOMÁTICO (IDIOMA DO CELULAR)")]]
	for codigo in Textos.lista():
		opcoes.append([codigo, Textos.nome(codigo)])
	for op in opcoes:
		var codigo: String = op[0]
		var marcado := Config.idioma == codigo
		var b := Tema.botao(("●  " if marcado else "") + str(op[1]), tela.x - 120, 18)
		b.custom_minimum_size.y = 54
		if marcado:
			b.add_theme_color_override("font_color", Color("8fd9c2"))
		b.pressed.connect(func():
			escolheu.emit(codigo)
			queue_free())
		caixa.add_child(b)
	rolagem.scroll_deadzone = 12
	for n in caixa.find_children("*", "Control", true, false):
		if n.mouse_filter == Control.MOUSE_FILTER_STOP:
			n.mouse_filter = Control.MOUSE_FILTER_PASS
	var nota := Tema.rotulo(tr("Quer ver o jogo no seu idioma? Veja como traduzir no GitHub do jogo."), 14, Color("8a93a6"))
	nota.position = Vector2(30, tela.y - 150 - seguro.y)
	nota.size = Vector2(tela.x - 60, 40)
	fundo.add_child(nota)
	var volta := Tema.botao(tr("VOLTAR"), 300, 20)
	volta.position = Vector2(tela.x * 0.5 - 150, tela.y - 96 - seguro.y)
	volta.pressed.connect(queue_free)
	fundo.add_child(volta)
