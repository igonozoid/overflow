extends CanvasLayer
## Pausa: continuar, reiniciar, opções e voltar ao menu.

signal reiniciar
signal menu
signal mudou


func _ready() -> void:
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
	for op in [["som", tr("SOM")], ["vibrar", tr("VIBRAÇÃO")], ["simbolos", tr("SÍMBOLOS DAS CORES")], ["efeitos_tela", tr("EFEITOS DE TELA")]]:
		var b := Tema.botao("", 320, 18)
		b.custom_minimum_size.y = 48
		var chave: String = op[0]
		var nome: String = op[1]
		var atualiza := func(): b.text = "%s: %s" % [nome, tr("LIGADO") if Config.get(chave) else tr("DESLIGADO")]
		atualiza.call()
		b.pressed.connect(func():
			Config.set(chave, not Config.get(chave))
			Config.salva()
			atualiza.call()
			mudou.emit())
		caixa.add_child(b)
	var m := Tema.botao("MENU")
	m.pressed.connect(func(): _fecha(); menu.emit())
	caixa.add_child(m)


func _fecha() -> void:
	Som.abafar(false)
	get_tree().paused = false
	queue_free()
