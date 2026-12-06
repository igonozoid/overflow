extends CanvasLayer
## Pausa: continuar, reiniciar, opções e voltar ao menu.

signal reiniciar
signal menu
signal mudou
## O idioma mudou: quem abriu a pausa atualiza os próprios textos.
signal idioma_mudou

const Configuracoes := preload("res://ui/configuracoes.gd")


func _ready() -> void:
	_monta()


## Refaz a pausa no idioma novo, sem sair dela.
func _reconstroi() -> void:
	for filho in get_children():
		if not (filho is CanvasLayer):
			filho.queue_free()
	_monta.call_deferred()


func _monta() -> void:
	layer = 8
	process_mode = Node.PROCESS_MODE_ALWAYS
	get_tree().paused = true
	Som.abafar(true)
	var fundo := ColorRect.new()
	fundo.color = Color(0.02, 0.03, 0.05, 0.82)
	fundo.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(fundo)
	var caixa := VBoxContainer.new()
	caixa.set_anchors_preset(Control.PRESET_CENTER)
	caixa.alignment = BoxContainer.ALIGNMENT_CENTER
	caixa.add_theme_constant_override("separation", 14)
	caixa.custom_minimum_size = Vector2(320, 0)
	caixa.position = Vector2(-160, -260)
	fundo.add_child(caixa)
	caixa.add_child(Tema.rotulo(tr("INTERVALO"), 34, Color("8fd9c2"), Config.fonte_titulo))
	var continuar := Tema.botao(tr("CONTINUAR"))
	continuar.pressed.connect(_fecha)
	caixa.add_child(continuar)
	var rein := Tema.botao(tr("REINICIAR FASE"))
	rein.pressed.connect(func(): _fecha(); reiniciar.emit())
	caixa.add_child(rein)
	var conf := Tema.botao(tr("CONFIGURAÇÕES"))
	conf.pressed.connect(func():
		var c := Configuracoes.new()
		c.mudou.connect(func(): mudou.emit())
		c.fechou.connect(func(mudou_idioma):
			mudou.emit()
			if mudou_idioma:
				idioma_mudou.emit()
				_reconstroi())
		add_child(c))
	caixa.add_child(conf)
	var m := Tema.botao(tr("MENU"))
	m.pressed.connect(func(): _fecha(); menu.emit())
	caixa.add_child(m)


func _fecha() -> void:
	Som.abafar(false)
	get_tree().paused = false
	queue_free()
