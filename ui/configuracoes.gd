extends CanvasLayer
## Configurações: idioma, sons, música, vibração, símbolos das cores e efeitos de tela.
## Abre por cima do menu ou da pausa.

signal fechou(mudou_idioma: bool)
signal mudou

const Sobre := preload("res://ui/sobre.gd")
const Idiomas := preload("res://ui/idiomas.gd")
const AvisoLuzes := preload("res://ui/aviso_luzes.gd")

var _mudou_idioma := false
var _caixa: VBoxContainer


func _ready() -> void:
	layer = 9
	process_mode = Node.PROCESS_MODE_ALWAYS
	var fundo := ColorRect.new()
	fundo.color = Color(0.02, 0.03, 0.05, 0.92)
	fundo.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(fundo)
	_caixa = VBoxContainer.new()
	_caixa.set_anchors_preset(Control.PRESET_FULL_RECT)
	_caixa.alignment = BoxContainer.ALIGNMENT_CENTER
	_caixa.add_theme_constant_override("separation", 14)
	fundo.add_child(_caixa)
	_monta()


func _monta() -> void:
	for filho in _caixa.get_children():
		filho.queue_free()
	_caixa.add_child(Tema.rotulo(tr("CONFIGURAÇÕES"), 32, Color("8fd9c2"), Config.fonte_titulo))
	var atual := tr("AUTOMÁTICO (IDIOMA DO CELULAR)") if Config.idioma == "auto" else Textos.nome(Config.idioma)
	var lingua := Tema.botao("%s: %s" % [tr("IDIOMA"), atual], 360, 16)
	lingua.custom_minimum_size.y = 52
	lingua.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	lingua.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
	lingua.pressed.connect(func():
		var lista := Idiomas.new()
		lista.escolheu.connect(func(codigo):
			Config.idioma = codigo
			Textos.aplicar(codigo)
			Config.salva()
			_mudou_idioma = true
			_monta.call_deferred())
		add_child(lista))
	_caixa.add_child(lingua)
	for op in [["sons", "SONS"], ["musica", "MÚSICA"], ["vibrar", "VIBRAÇÃO"], ["simbolos", "SÍMBOLOS DAS CORES"], ["efeitos_tela", "EFEITOS DE TELA"], ["luzes_piscando", "LUZES PISCANDO"], ["tropeco", "TROPEÇO"], ["tela_acesa", "TELA SEMPRE ACESA"]]:
		var b := Tema.botao("", 360, 18)
		b.custom_minimum_size.y = 52
		b.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
		var chave: String = op[0]
		var nome: String = tr(op[1])
		var atualiza := func(): b.text = "%s: %s" % [nome, tr("LIGADO") if Config.get(chave) else tr("DESLIGADO")]
		atualiza.call()
		b.pressed.connect(func():
			Config.set(chave, not Config.get(chave))
			Config.salva()
			atualiza.call()
			if chave == "tela_acesa":
				Config._mexeu(null)
			if chave == "vibrar" and Config.vibrar:
				Config.vibra(60)
			mudou.emit())
		_caixa.add_child(b)
	var aviso := Tema.botao(tr("AVISO DE FOTOSSENSIBILIDADE"), 360, 15)
	aviso.custom_minimum_size.y = 52
	aviso.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	aviso.text_overrun_behavior = TextServer.OVERRUN_TRIM_ELLIPSIS
	aviso.pressed.connect(func():
		var a := AvisoLuzes.new()
		a.de_configuracoes = true
		a.fechou.connect(func():
			mudou.emit()
			_monta.call_deferred())
		add_child(a))
	_caixa.add_child(aviso)
	var sobre := Tema.botao(tr("SOBRE"), 360, 18)
	sobre.custom_minimum_size.y = 52
	sobre.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	sobre.pressed.connect(func(): add_child(Sobre.new()))
	_caixa.add_child(sobre)
	var esp := Control.new()
	esp.custom_minimum_size = Vector2(0, 16)
	_caixa.add_child(esp)
	var volta := Tema.botao(tr("VOLTAR"), 360, 20)
	volta.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	volta.pressed.connect(fechar)
	_caixa.add_child(volta)


func fechar() -> void:
	fechou.emit(_mudou_idioma)
	queue_free()
