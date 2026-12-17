extends CanvasLayer
## Abertura: logo da IGNF Lab e logo do jogo numa tela só, por uns 2,5 s.
## Um toque pula. Vem logo depois do splash do sistema (ícone do app).

signal acabou

const Logo := preload("res://gfx/logo.gd")
const IGNF := preload("res://gfx/marca/ignf_lab_glow.png")
const DURACAO := 2.6

var _saindo := false


func _ready() -> void:
	layer = 20
	process_mode = Node.PROCESS_MODE_ALWAYS
	var tela := get_viewport().get_visible_rect().size
	var fundo := ColorRect.new()
	fundo.color = Color(0.039, 0.047, 0.067, 1)
	fundo.set_anchors_preset(Control.PRESET_FULL_RECT)
	fundo.gui_input.connect(func(ev: InputEvent):
		if (ev is InputEventScreenTouch or ev is InputEventMouseButton) and ev.pressed:
			_sair())
	add_child(fundo)
	var caixa := VBoxContainer.new()
	caixa.set_anchors_preset(Control.PRESET_FULL_RECT)
	caixa.alignment = BoxContainer.ALIGNMENT_CENTER
	caixa.add_theme_constant_override("separation", 56)
	caixa.mouse_filter = Control.MOUSE_FILTER_IGNORE
	caixa.modulate.a = 0.0
	fundo.add_child(caixa)
	var marca := TextureRect.new()
	marca.texture = IGNF
	marca.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	marca.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	var larg := 250.0
	marca.custom_minimum_size = Vector2(larg, larg * IGNF.get_height() / IGNF.get_width())
	marca.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	marca.mouse_filter = Control.MOUSE_FILTER_IGNORE
	caixa.add_child(marca)
	var tam := 86
	var area := Control.new()
	area.custom_minimum_size = Vector2(300, tam * 2.0 + tam * 0.22 + 30)
	area.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	area.mouse_filter = Control.MOUSE_FILTER_IGNORE
	caixa.add_child(area)
	var logo := Logo.new()
	logo.tamanho_fonte = tam
	logo.subtitulo = "VELLUM CORP"
	logo.size = Vector2(540, area.custom_minimum_size.y)
	# Começa fora da janela da falha de cor do letreiro: nada pisca na abertura,
	# que pode vir antes do aviso de fotossensibilidade.
	logo._t = 0.3
	area.add_child(logo)
	area.resized.connect(func(): logo.position.x = (area.size.x - logo.size.x) * 0.5)
	var tw := create_tween()
	tw.tween_property(caixa, "modulate:a", 1.0, 0.4)
	tw.tween_interval(DURACAO - 0.8)
	tw.tween_callback(_sair)
	set_meta("caixa", caixa)


func _unhandled_input(ev: InputEvent) -> void:
	if ev.is_action_pressed("ui_accept") or ev.is_action_pressed("ui_cancel"):
		_sair()


func _sair() -> void:
	if _saindo:
		return
	_saindo = true
	var caixa: Control = get_meta("caixa")
	var tw := create_tween()
	tw.tween_property(caixa, "modulate:a", 0.0, 0.3)
	tw.tween_callback(func():
		acabou.emit()
		queue_free())
