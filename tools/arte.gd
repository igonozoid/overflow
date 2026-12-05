extends Node
## Gera ícones e arte de divulgação a partir do emblema e do logo.
## Uso: godot --path . res://tools/arte.tscn

const Emblema := preload("res://gfx/emblema.gd")
const Logo := preload("res://gfx/logo.gd")


func _ready() -> void:
	print("arte: início")
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path("res://docs/itch"))
	for tam in [1024, 512, 192]:
		var img := await _render(Vector2i(tam, tam), func(raiz: Node2D):
			var fundo := ColorRect.new()
			fundo.color = Color("0a0d13")
			fundo.size = Vector2(tam, tam)
			raiz.add_child(fundo)
			var e := Emblema.new()
			e.raio = tam * 0.4
			e.position = Vector2(tam, tam) * 0.5 + Vector2(0, tam * 0.02)
			e.animado = false
			e.t = 0.6
			raiz.add_child(e))
		var nome: String = {1024: "res://docs/itch/icone_1024.png", 512: "res://icone.png", 192: "res://icone_192.png"}[tam]
		img.save_png(ProjectSettings.globalize_path(nome))
		print("arte: ", nome)
	# Logo com transparência.
	var logo := await _render(Vector2i(640, 300), func(raiz: Node2D):
		var l := Logo.new()
		l.size = Vector2(640, 300)
		l.position = Vector2(0, 10)
		raiz.add_child(l), true)
	logo.save_png(ProjectSettings.globalize_path("res://docs/itch/logo.png"))
	print("arte gerada")
	get_tree().quit()


func _render(tam: Vector2i, monta: Callable, transparente: bool = false) -> Image:
	var vp := SubViewport.new()
	vp.size = tam
	vp.transparent_bg = transparente
	vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	add_child(vp)
	var raiz := Node2D.new()
	vp.add_child(raiz)
	monta.call(raiz)
	for k in 8:
		await get_tree().process_frame
	var img := vp.get_texture().get_image()
	vp.queue_free()
	return img
