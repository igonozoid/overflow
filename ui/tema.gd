class_name Tema
extends RefCounted
## Tema da interface: botões de painel de escritório, cantos retos, texto claro.

static var _tema: Theme


static func get_tema() -> Theme:
	if _tema:
		return _tema
	var t := Theme.new()
	t.default_font = Config.fonte
	t.default_font_size = 22
	var base := _caixa(Color("2a303c"), Color("566074"))
	var foco := _caixa(Color("343c4b"), Color("8fd9c2"))
	var aperto := _caixa(Color("1c2029"), Color("8fd9c2"))
	for estilo in ["normal", "hover", "pressed", "focus", "disabled"]:
		var s: StyleBox = base
		if estilo == "hover" or estilo == "focus":
			s = foco
		elif estilo == "pressed":
			s = aperto
		t.set_stylebox(estilo, "Button", s)
	t.set_color("font_color", "Button", Color("e9e6df"))
	t.set_color("font_hover_color", "Button", Color.WHITE)
	t.set_color("font_pressed_color", "Button", Color("8fd9c2"))
	t.set_color("font_color", "Label", Color("e9e6df"))
	_tema = t
	return t


static func _caixa(fundo: Color, borda: Color) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = fundo
	s.border_color = borda
	s.set_border_width_all(2)
	s.border_width_bottom = 4
	s.set_content_margin_all(12)
	s.shadow_color = Color(0, 0, 0, 0.45)
	s.shadow_size = 4
	s.shadow_offset = Vector2(0, 3)
	return s


static func botao(texto: String, largura: float = 300.0, tam: int = 24) -> Button:
	var b := Button.new()
	b.text = texto
	b.theme = get_tema()
	b.custom_minimum_size = Vector2(largura, 60)
	b.add_theme_font_size_override("font_size", tam)
	b.focus_mode = Control.FOCUS_NONE
	b.pressed.connect(func(): Som.tocar("clique"); Config.vibra(10))
	return b


## Botão de seguir em frente: verde, com um brilho que pulsa.
static func botao_avanco(texto: String, largura: float = 300.0, tam: int = 24) -> Button:
	var b := botao(texto, largura, tam)
	b.add_theme_stylebox_override("normal", _caixa(Color("1d4a33"), Color("4fcf8a")))
	b.add_theme_stylebox_override("hover", _caixa(Color("24593e"), Color("7ff0b0")))
	b.add_theme_stylebox_override("pressed", _caixa(Color("143523"), Color("7ff0b0")))
	b.add_theme_color_override("font_color", Color("e8fff1"))
	var brilho := func():
		if not b.is_inside_tree():
			return
		var t := b.create_tween().set_loops()
		t.tween_property(b, "modulate", Color(1.25, 1.4, 1.3), 0.7).set_trans(Tween.TRANS_SINE)
		t.tween_property(b, "modulate", Color(1, 1, 1), 0.7).set_trans(Tween.TRANS_SINE)
	b.tree_entered.connect(brilho, CONNECT_ONE_SHOT)
	return b


## Botão de ajustes: âmbar.
static func botao_ambar(texto: String, largura: float = 300.0, tam: int = 24) -> Button:
	var b := botao(texto, largura, tam)
	b.add_theme_stylebox_override("normal", _caixa(Color("4a3510"), Color("e0a23a")))
	b.add_theme_stylebox_override("hover", _caixa(Color("5c4214"), Color("f5c060")))
	b.add_theme_stylebox_override("pressed", _caixa(Color("33250b"), Color("f5c060")))
	b.add_theme_color_override("font_color", Color("fff0d6"))
	return b


## Botão de ação destrutiva ou de saída: vermelho.
static func botao_perigo(texto: String, largura: float = 300.0, tam: int = 24) -> Button:
	var b := botao(texto, largura, tam)
	b.add_theme_stylebox_override("normal", _caixa(Color("5a1a1c"), Color("b83a3a")))
	b.add_theme_stylebox_override("hover", _caixa(Color("6e2023"), Color("e04848")))
	b.add_theme_stylebox_override("pressed", _caixa(Color("3a1012"), Color("e04848")))
	b.add_theme_color_override("font_color", Color("f2d6d6"))
	b.add_theme_color_override("font_pressed_color", Color("ffb3b3"))
	return b


static func rotulo(texto: String, tam: int = 22, cor: Color = Color("e9e6df"), fonte: Font = null) -> Label:
	var l := Label.new()
	l.text = texto
	l.theme = get_tema()
	l.add_theme_font_size_override("font_size", tam)
	l.add_theme_color_override("font_color", cor)
	if fonte:
		l.add_theme_font_override("font", fonte)
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	return l
