extends CanvasLayer
## Sobre: versão do jogo e dados da empresa desenvolvedora, com atalhos de contato.
## Marcas: logo do jogo (gfx/logo.gd, sem mudança) e logo da IGNF Lab, preta e
## azul, com um contorno branco suave (gfx/marca/ignf_lab_glow.png) para ler no escuro.

signal fechou

const Logo := preload("res://gfx/logo.gd")
const IGNF := preload("res://gfx/marca/ignf_lab_glow.png")


func _ready() -> void:
	layer = 10
	process_mode = Node.PROCESS_MODE_ALWAYS
	var tela := get_viewport().get_visible_rect().size
	var alto := tela.y >= 900.0
	var fundo := ColorRect.new()
	fundo.color = Color(0.02, 0.03, 0.05, 0.96)
	fundo.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(fundo)
	var caixa := VBoxContainer.new()
	caixa.set_anchors_preset(Control.PRESET_FULL_RECT)
	caixa.alignment = BoxContainer.ALIGNMENT_CENTER
	caixa.add_theme_constant_override("separation", 10)
	fundo.add_child(caixa)
	var tam := 86 if alto else 66
	var area := Control.new()
	area.name = "LogoJogo"
	area.custom_minimum_size = Vector2(300, tam * 2.0 + tam * 0.22 + 30)
	area.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	area.mouse_filter = Control.MOUSE_FILTER_IGNORE
	caixa.add_child(area)
	var logo := Logo.new()
	logo.tamanho_fonte = tam
	logo.subtitulo = "VELLUM CORP"
	logo.size = Vector2(540, area.custom_minimum_size.y)
	area.add_child(logo)
	area.resized.connect(func(): logo.position.x = (area.size.x - logo.size.x) * 0.5)
	var versao := str(ProjectSettings.get_setting("application/config/version", ""))
	caixa.add_child(Tema.rotulo(tr("versão %s") % versao, 15, Color("8a93a6")))
	var esp := Control.new()
	esp.custom_minimum_size = Vector2(0, 10)
	caixa.add_child(esp)
	caixa.add_child(Tema.rotulo(tr("Desenvolvido por"), 14, Color("8a93a6")))
	var marca := TextureRect.new()
	marca.texture = IGNF
	marca.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	marca.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	var larg := 260.0 if alto else 220.0
	marca.custom_minimum_size = Vector2(larg, larg * IGNF.get_height() / IGNF.get_width())
	marca.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	caixa.add_child(marca)
	caixa.add_child(Tema.rotulo("CNPJ %s" % Empresa.CNPJ, 14, Color("a7aebb")))
	var end := Tema.rotulo(Empresa.CIDADE, 14, Color("8a93a6"))
	end.custom_minimum_size = Vector2(440, 0)
	end.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	caixa.add_child(end)
	var esp2 := Control.new()
	esp2.custom_minimum_size = Vector2(0, 10)
	caixa.add_child(esp2)
	for par in [[tr("SUPORTE E CONTATO"), Empresa.CONTATO]]:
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
