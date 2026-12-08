extends Control
## Logo: OVER / FLOW em letras de aço com gradiente frio, contorno escuro e
## uma falha de cor de vez em quando; da última letra escorrem blocos
## coloridos, o arquivo transbordando. Embaixo, VELLUM CORP espaçado.

const SHADER := """
shader_type canvas_item;
uniform float topo = 0.0;
uniform float altura = 80.0;
varying float ly;
void vertex() { ly = VERTEX.y; }
void fragment() {
	float k = clamp((ly - topo) / altura, 0.0, 1.0);
	vec3 a = vec3(0.97, 0.98, 0.96);
	vec3 b = vec3(0.70, 0.86, 0.82);
	vec3 c = vec3(0.30, 0.40, 0.46);
	vec3 g = k < 0.55 ? mix(a, b, k / 0.55) : mix(b, c, (k - 0.55) / 0.45);
	if (k > 0.5 && k < 0.56) g += 0.15;
	COLOR = vec4(g, COLOR.a);
}
"""

var tamanho_fonte := 86
var subtitulo := "VELLUM CORP"
var _t := 0.0
var _linhas: Array[Label] = []
var _fantasmas: Array[Label] = []


func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	var y := 0.0
	for palavra in ["OVER", "FLOW"]:
		for k in 2:
			var g := _rotulo(palavra, y)
			g.add_theme_color_override("font_color", Color(0.9, 0.15, 0.2, 0.55) if k == 0 else Color(0.2, 0.8, 0.9, 0.55))
			g.visible = false
			add_child(g)
			_fantasmas.append(g)
		var l := _rotulo(palavra, y)
		l.add_theme_color_override("font_outline_color", Color("06080c"))
		l.add_theme_constant_override("outline_size", 12)
		l.add_theme_color_override("font_shadow_color", Color(0, 0, 0, 0.7))
		l.add_theme_constant_override("shadow_offset_y", 5)
		var m := ShaderMaterial.new()
		var sh := Shader.new()
		sh.code = SHADER
		m.shader = sh
		m.set_shader_parameter("topo", tamanho_fonte * 0.12)
		m.set_shader_parameter("altura", tamanho_fonte * 0.95)
		l.material = m
		add_child(l)
		_linhas.append(l)
		y += tamanho_fonte * 0.98
	var sub := Label.new()
	sub.text = subtitulo
	sub.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	sub.position = Vector2(0, y + tamanho_fonte * 0.22)
	sub.size = Vector2(size.x, 26)
	sub.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var espaco := FontVariation.new()
	espaco.base_font = Config.fonte_titulo
	espaco.spacing_glyph = 7
	sub.add_theme_font_override("font", espaco)
	sub.add_theme_font_size_override("font_size", 16)
	sub.add_theme_color_override("font_color", Color("8fd9c2"))
	sub.add_theme_color_override("font_outline_color", Color("08201c"))
	sub.add_theme_constant_override("outline_size", 4)
	add_child(sub)


func _rotulo(txt: String, y: float) -> Label:
	var l := Label.new()
	l.text = txt
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	l.position = Vector2(0, y)
	l.size = Vector2(size.x, tamanho_fonte * 1.1)
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	l.add_theme_font_override("font", Config.fonte_titulo)
	l.add_theme_font_size_override("font_size", tamanho_fonte)
	return l


func _process(delta: float) -> void:
	_t += delta
	var falha := Config.luzes_piscando and fmod(_t, 3.1) < 0.12
	for k in _fantasmas.size():
		var g := _fantasmas[k]
		g.visible = falha
		g.position.x = (-6.0 if k % 2 == 0 else 6.0) * (1.0 if falha else 0.0)
	queue_redraw()


func _draw() -> void:
	# Blocos escorrendo do pé do W, em loop.
	var f: Font = Config.fonte_titulo
	var w := f.get_string_size("FLOW", HORIZONTAL_ALIGNMENT_LEFT, -1, tamanho_fonte).x
	var base := Vector2(size.x * 0.5 + w * 0.42, tamanho_fonte * 1.98)
	var cores := ["financeiro", "juridico", "rh", "operacoes", "ti", "marketing"]
	var b := tamanho_fonte * 0.12
	for k in 5:
		var fase := fmod(_t * 0.5 + k * 0.2, 1.0)
		var p := base + Vector2(sin(k * 2.3) * b * 0.6, fase * fase * tamanho_fonte * 1.4)
		var alfa := 1.0 - fase
		Desenho.bloco(self, Rect2(p, Vector2(b, b) * (1.0 - fase * 0.4)), cores[k], false, alfa)
