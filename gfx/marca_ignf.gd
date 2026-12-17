extends Control
## Logo da IGNF Lab sem fundo, com um contorno branco que pulsa devagar.
## Com "luzes piscando" desligado, o contorno fica parado.

const HALO := preload("res://gfx/marca/ignf_lab_halo.png")
const TRACO := preload("res://gfx/marca/ignf_lab_traco.png")
const PERIODO := 2.4

var _t := 0.0


func _init(largura: float = 240.0) -> void:
	custom_minimum_size = Vector2(largura, largura * HALO.get_height() / HALO.get_width())
	size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	mouse_filter = Control.MOUSE_FILTER_IGNORE


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func _draw() -> void:
	var r := Rect2(Vector2.ZERO, size)
	var brilho := 0.85
	if Config.luzes_piscando:
		brilho = 0.3 + 0.7 * (0.5 + 0.5 * sin(_t * TAU / PERIODO))
	draw_texture_rect(HALO, r, false, Color(1, 1, 1, brilho))
	draw_texture_rect(TRACO, r, false)
