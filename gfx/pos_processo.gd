extends CanvasLayer
## Pós-processamento (post.gdshader, do HollowVeil): luz fria de escritório,
## grão e vinheta. `tensao` fecha e avermelha as bordas com a esteira cheia;
## `choque` dá o tranco do OVERFLOW.

const SHADER := preload("res://gfx/post.gdshader")

var mat: ShaderMaterial
var tensao := 0.0
var choque := 0.0
var _tensao_vis := 0.0


func _ready() -> void:
	layer = 5
	var rect := ColorRect.new()
	rect.set_anchors_preset(Control.PRESET_FULL_RECT)
	rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
	mat = ShaderMaterial.new()
	mat.shader = SHADER
	mat.set_shader_parameter("shadow_tint", Color(0.42, 0.52, 0.62))
	mat.set_shader_parameter("highlight_tint", Color(0.92, 1.0, 0.94))
	mat.set_shader_parameter("grade_amount", 0.28)
	mat.set_shader_parameter("contrast", 1.1)
	mat.set_shader_parameter("saturation", 1.05)
	mat.set_shader_parameter("bloom_threshold", 0.72)
	mat.set_shader_parameter("bloom_strength", 0.35)
	mat.set_shader_parameter("vignette", 0.42)
	mat.set_shader_parameter("grain", 0.035)
	rect.material = mat
	add_child(rect)


func _process(delta: float) -> void:
	visible = Config.efeitos_tela
	choque = maxf(0.0, choque - delta * 1.4)
	_tensao_vis = move_toward(_tensao_vis, tensao, delta * 1.5)
	mat.set_shader_parameter("shock", choque)
	mat.set_shader_parameter("flash", choque * 0.1)
	mat.set_shader_parameter("madness", _tensao_vis * 0.55 + choque * 0.6)
	mat.set_shader_parameter("heartbeat", _tensao_vis * maxf(0.0, sin(Time.get_ticks_msec() * 0.008)))
