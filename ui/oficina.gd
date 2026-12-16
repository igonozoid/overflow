extends CanvasLayer
## Ferramentas de teste.
## Ativação: em Configurações > Sobre, toque 10 vezes no logo do jogo.
## Mostra um botãozinho discreto no canto inferior esquerdo com atalhos de teste.

var _toques := 0
var _ativo := false
var _botao: Button
var _painel: PanelContainer
var _campo: SpinBox


func _ready() -> void:
	layer = 50
	process_mode = Node.PROCESS_MODE_ALWAYS
	get_tree().node_added.connect(_no_adicionado)


func _no_adicionado(n: Node) -> void:
	if _ativo or not (n is CanvasLayer) or n.get_script() == null:
		return
	if str(n.get_script().resource_path).ends_with("ui/sobre.gd"):
		_toques = 0
		var alvo := Button.new()
		alvo.flat = true
		alvo.focus_mode = Control.FOCUS_NONE
		alvo.custom_minimum_size = Vector2(150, 150)
		alvo.modulate = Color(1, 1, 1, 0)
		alvo.pressed.connect(func():
			_toques += 1
			Config.vibra(12 if _toques < 10 else 60)
			_mostra_toque(n, alvo, _toques)
			if _toques >= 10:
				_ativa())
		var ao_abrir := func():
			var tela := n.get_viewport().get_visible_rect().size
			alvo.position = Vector2(tela.x * 0.5 - 75, tela.y * 0.5 - 330)
			n.add_child(alvo)
			# O alvo invisível cobre o logo do jogo, onde quer que o layout o ponha.
			var logo := n.find_child("LogoJogo", true, false) as Control
			if logo:
				logo.item_rect_changed.connect(func():
					var r := logo.get_global_rect()
					alvo.custom_minimum_size = r.size
					alvo.size = r.size
					alvo.position = r.position)
		n.ready.connect(ao_abrir, CONNECT_ONE_SHOT)


func _ativa() -> void:
	if _ativo:
		return
	_ativo = true
	Config.vibra(80)
	_botao = Button.new()
	_botao.text = "•"
	_botao.focus_mode = Control.FOCUS_NONE
	_botao.add_theme_font_size_override("font_size", 22)
	_botao.add_theme_color_override("font_color", Color("8fd9c2"))
	_botao.modulate = Color(1, 1, 1, 0.55)
	_botao.custom_minimum_size = Vector2(36, 36)
	var tela := get_viewport().get_visible_rect().size
	_botao.position = Vector2(4, tela.y * 0.5)
	_botao.pressed.connect(_alterna)
	add_child(_botao)
	_monta_painel()


func _main() -> Node:
	return get_tree().root.get_node_or_null("Main")


func _monta_painel() -> void:
	_painel = PanelContainer.new()
	var st := StyleBoxFlat.new()
	st.bg_color = Color(0.05, 0.06, 0.08, 0.95)
	st.border_color = Color("8fd9c2")
	st.set_border_width_all(1)
	st.set_content_margin_all(10)
	_painel.add_theme_stylebox_override("panel", st)
	_painel.position = Vector2(44, 160)
	_painel.visible = false
	add_child(_painel)
	var v := VBoxContainer.new()
	v.add_theme_constant_override("separation", 6)
	_painel.add_child(v)
	var t := Label.new()
	t.text = "DEV"
	v.add_child(t)
	for par in [
		["Editor de fases", _editor],
		["Vencer esta fase", _vencer],
		["Próxima fase", func(): _ir(_atual() + 1)],
		["Fase anterior", func(): _ir(maxi(0, _atual() - 1))],
		["Concluir andar", _concluir_andar],
		["+100 clipes", func(): Config.clipes += 100; Config.salva()],
		["+5 de cada vantagem", func():
			for k in Config.vantagens:
				Config.vantagens[k] = int(Config.vantagens[k]) + 5
			Config.salva()],
		["Zerar progresso", func(): Config.fase = 0; Config.provas = PackedStringArray(); Config.salva()],
	]:
		var b := Button.new()
		b.text = par[0]
		b.focus_mode = Control.FOCUS_NONE
		b.custom_minimum_size = Vector2(220, 40)
		var f: Callable = par[1]
		b.pressed.connect(f)
		v.add_child(b)
	var linha := HBoxContainer.new()
	v.add_child(linha)
	_campo = SpinBox.new()
	_campo.min_value = 1
	_campo.max_value = Fabrica.TOTAL
	_campo.value = Config.fase + 1
	_campo.custom_minimum_size = Vector2(130, 40)
	linha.add_child(_campo)
	var ir := Button.new()
	ir.text = "Ir para fase"
	ir.focus_mode = Control.FOCUS_NONE
	ir.pressed.connect(func(): _ir(int(_campo.value) - 1))
	linha.add_child(ir)


func _editor() -> void:
	_painel.visible = false
	get_tree().paused = false
	var e = load("res://ui/editor.gd").new()
	e.jogar.connect(func(f):
		var m := _main()
		if m:
			m.jogar_fase(f))
	get_tree().root.add_child(e)


func _alterna() -> void:
	_painel.visible = not _painel.visible
	_campo.value = _atual() + 1


func _atual() -> int:
	var m := _main()
	if m and m._tela and m._tela.get("numero") != null:
		return int(m._tela.numero) - 1
	return Config.fase


func _ir(i: int) -> void:
	var m := _main()
	if m == null:
		return
	i = clampi(i, 0, Fabrica.TOTAL - 1)
	Config.fase = maxi(Config.fase, i)
	Config.salva()
	_painel.visible = false
	get_tree().paused = false
	m._jogar(i)


func _vencer() -> void:
	var m := _main()
	if m and m._tela and m._tela.get("r") != null and not m._tela.fim:
		_painel.visible = false
		get_tree().paused = false
		m._tela.fim = true
		m._tela.terminou.emit(true)


func _concluir_andar() -> void:
	var i := (_atual() / 25 + 1) * 25
	Config.fase = maxi(Config.fase, i)
	Config.salva()
	_ir(i)


## Número discreto que sobe e some a cada toque no selo.
func _mostra_toque(pai: Node, alvo: Control, n: int) -> void:
	var l := Label.new()
	l.text = str(n)
	l.add_theme_font_override("font", Config.fonte_titulo)
	l.add_theme_font_size_override("font_size", 22)
	l.add_theme_color_override("font_color", Color(0.56, 0.85, 0.76, 0.35))
	l.position = alvo.position + Vector2(alvo.size.x * 0.5 - 8, alvo.size.y * 0.5 - 14)
	pai.add_child(l)
	var t := l.create_tween()
	t.set_parallel()
	t.tween_property(l, "position:y", l.position.y - 30, 0.6)
	t.tween_property(l, "modulate:a", 0.0, 0.6)
	t.chain().tween_callback(l.queue_free)
