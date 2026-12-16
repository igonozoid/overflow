extends CanvasLayer
## Sobre: versão do jogo e dados da empresa desenvolvedora, com atalhos de contato.
## Marcas: ícone D, logo do jogo (gfx/logo.gd, sem mudança) e logo da IGNF Lab,
## que é preta e azul e por isso fica num cartão claro.

signal fechou

const Logo := preload("res://gfx/logo.gd")
const ICONE := preload("res://icone.png")
const IGNF := preload("res://gfx/marca/ignf_lab.png")

## Cantos arredondados do ícone, como no launcher.
const CANTOS := """
shader_type canvas_item;
uniform float raio = 0.2;
void fragment() {
	vec2 q = abs(UV - 0.5) - (0.5 - raio);
	float d = length(max(q, 0.0)) - raio;
	COLOR = texture(TEXTURE, UV);
	COLOR.a *= 1.0 - smoothstep(-0.004, 0.004, d);
}
"""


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
	var icone := TextureRect.new()
	icone.texture = ICONE
	icone.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	icone.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	var lado := 130.0 if alto else 104.0
	icone.custom_minimum_size = Vector2(lado, lado)
	icone.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	var m := ShaderMaterial.new()
	var sh := Shader.new()
	sh.code = CANTOS
	m.shader = sh
	icone.material = m
	caixa.add_child(icone)
	var tam := 72 if alto else 58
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
	var cartao := PanelContainer.new()
	var estilo := StyleBoxFlat.new()
	estilo.bg_color = Color("f4f3ee")
	estilo.set_corner_radius_all(10)
	estilo.content_margin_left = 22
	estilo.content_margin_right = 22
	estilo.content_margin_top = 14
	estilo.content_margin_bottom = 14
	cartao.add_theme_stylebox_override("panel", estilo)
	cartao.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	var marca := TextureRect.new()
	marca.texture = IGNF
	marca.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	marca.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	var larg := 230.0 if alto else 190.0
	marca.custom_minimum_size = Vector2(larg, larg * IGNF.get_height() / IGNF.get_width())
	cartao.add_child(marca)
	caixa.add_child(cartao)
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
