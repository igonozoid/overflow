extends CanvasLayer
## Sobre: versão do jogo e dados da empresa desenvolvedora, com atalhos de contato.

signal fechou

const Emblema := preload("res://gfx/emblema.gd")


func _ready() -> void:
	layer = 10
	process_mode = Node.PROCESS_MODE_ALWAYS
	var fundo := ColorRect.new()
	fundo.color = Color(0.02, 0.03, 0.05, 0.96)
	fundo.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(fundo)
	var caixa := VBoxContainer.new()
	caixa.set_anchors_preset(Control.PRESET_FULL_RECT)
	caixa.alignment = BoxContainer.ALIGNMENT_CENTER
	caixa.add_theme_constant_override("separation", 10)
	fundo.add_child(caixa)
	var selo := Control.new()
	selo.custom_minimum_size = Vector2(0, 150)
	caixa.add_child(selo)
	var e := Emblema.new()
	e.raio = 62.0
	selo.add_child(e)
	selo.resized.connect(func(): e.position = Vector2(selo.size.x * 0.5, 75))
	caixa.add_child(Tema.rotulo("OVERFLOW", 30, Color("e9e6df"), Config.fonte_titulo))
	var versao := str(ProjectSettings.get_setting("application/config/version", ""))
	caixa.add_child(Tema.rotulo(tr("versão %s") % versao, 15, Color("8a93a6")))
	var esp := Control.new()
	esp.custom_minimum_size = Vector2(0, 10)
	caixa.add_child(esp)
	caixa.add_child(Tema.rotulo(tr("Desenvolvido por"), 14, Color("8a93a6")))
	var nome := Tema.rotulo(Empresa.NOME, 17, Color("8fd9c2"))
	nome.custom_minimum_size = Vector2(460, 0)
	nome.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	caixa.add_child(nome)
	caixa.add_child(Tema.rotulo("CNPJ %s" % Empresa.CNPJ, 14, Color("a7aebb")))
	var end := Tema.rotulo(Empresa.ENDERECO, 13, Color("8a93a6"))
	end.custom_minimum_size = Vector2(440, 0)
	end.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	caixa.add_child(end)
	var esp2 := Control.new()
	esp2.custom_minimum_size = Vector2(0, 10)
	caixa.add_child(esp2)
	for par in [[Empresa.EMAIL, "mailto:" + Empresa.EMAIL], ["WhatsApp %s" % Empresa.TELEFONE, Empresa.WHATSAPP],
			[tr("SUPORTE E CONTATO"), Empresa.CONTATO], ["IGNF LAB · ignf.com.br", Empresa.LAB]]:
		var b := Tema.botao(par[0], 380, 15)
		b.custom_minimum_size.y = 46
		b.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
		var url: String = par[1]
		b.pressed.connect(func(): OS.shell_open(url))
		caixa.add_child(b)
	var esp3 := Control.new()
	esp3.custom_minimum_size = Vector2(0, 10)
	caixa.add_child(esp3)
	var volta := Tema.botao(tr("VOLTAR"), 380, 20)
	volta.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	volta.pressed.connect(fechar)
	caixa.add_child(volta)


func fechar() -> void:
	fechou.emit()
	queue_free()
