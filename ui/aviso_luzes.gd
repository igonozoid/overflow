extends CanvasLayer
## Aviso de fotossensibilidade: o jogo tem luzes que piscam e clarões na tela.
## Aparece antes do menu na primeira vez que o jogo abre e pode ser relido em
## Configurações. Explica onde desligar os efeitos e oferece desligar na hora.
## A própria tela não tem nada piscando.

signal fechou

## true quando aberto pelas Configurações (só mostra o botão de voltar).
var de_configuracoes := false


func _ready() -> void:
	layer = 11
	process_mode = Node.PROCESS_MODE_ALWAYS
	var fundo := ColorRect.new()
	fundo.color = Color(0.02, 0.03, 0.05, 1.0)
	fundo.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(fundo)
	var caixa := VBoxContainer.new()
	caixa.set_anchors_preset(Control.PRESET_FULL_RECT)
	caixa.alignment = BoxContainer.ALIGNMENT_CENTER
	caixa.add_theme_constant_override("separation", 14)
	fundo.add_child(caixa)
	caixa.add_child(Tema.rotulo("⚠", 46, Color("e0a23a")))
	caixa.add_child(_texto(tr("AVISO DE FOTOSSENSIBILIDADE"), 24, Color("e0a23a"), Config.fonte_titulo))
	caixa.add_child(_texto(tr("Este jogo tem luzes que piscam, lâmpadas que falham e clarões na tela. Algumas pessoas podem ter convulsões ou mal-estar com luzes piscando, mesmo sem nunca ter tido epilepsia."), 16, Color("e9e6df")))
	caixa.add_child(_texto(tr("Se você tem epilepsia ou é sensível a luzes, desligue esses efeitos antes de jogar. Se sentir tontura, visão alterada, tremores ou confusão, pare de jogar e procure um médico."), 16, Color("a7aebb")))
	caixa.add_child(_texto(tr("Para desligar a qualquer momento:\nCONFIGURAÇÕES › LUZES PISCANDO e EFEITOS DE TELA"), 16, Color("8fd9c2")))
	var esp := Control.new()
	esp.custom_minimum_size = Vector2(0, 8)
	caixa.add_child(esp)
	var desligados := not Config.luzes_piscando and not Config.efeitos_tela
	if not desligados:
		var desliga := Tema.botao_ambar(tr("DESLIGAR LUZES E EFEITOS"), 400, 17)
		desliga.custom_minimum_size.y = 56
		desliga.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
		desliga.pressed.connect(func():
			Config.luzes_piscando = false
			Config.efeitos_tela = false
			_fechar())
		caixa.add_child(desliga)
	var ok := Tema.botao(tr("VOLTAR") if de_configuracoes else tr("ENTENDI, CONTINUAR"), 400, 18)
	ok.custom_minimum_size.y = 56
	ok.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	ok.pressed.connect(_fechar)
	caixa.add_child(ok)


func _texto(t: String, tam: int, cor: Color, fonte: Font = null) -> Label:
	var l := Tema.rotulo(t, tam, cor, fonte)
	l.custom_minimum_size = Vector2(460, 0)
	l.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	return l


## Fecha marcando o aviso como lido (também pelo botão Voltar do Android).
func _fechar() -> void:
	Config.aviso_luzes = true
	Config.salva()
	fechou.emit()
	queue_free()


func fechar() -> void:
	_fechar()
