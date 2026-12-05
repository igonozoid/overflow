extends Control
## A prova revelada: a imagem da fase presa numa ficha de arquivo.

var fase: Fase
var _t := 0.0


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func _draw() -> void:
	if fase == null:
		return
	var r := Rect2(Vector2.ZERO, size)
	draw_rect(Rect2(r.position + Vector2(6, 8), r.size), Color(0, 0, 0, 0.5))
	draw_rect(r, Color("e8e4d8"))
	var img := Rect2(r.position + Vector2(16, 16), r.size - Vector2(32, 70))
	draw_rect(img, Color("171a21"))
	Desenho.imagem(self, fase, img.grow(-10))
	# Linhas de varredura de monitor antigo por cima da prova.
	var y := img.position.y + fmod(_t * 30.0, 6.0)
	while y < img.end.y:
		draw_rect(Rect2(img.position.x, y, img.size.x, 1), Color(0, 0, 0, 0.18))
		y += 6.0
	Desenho.texto(self, Config.fonte, Vector2(r.size.x * 0.5, r.size.y - 30), "ARQUIVADO · %s" % fase.id.to_upper(), 15, Color("3a3f4a"), false)
	# Carimbo.
	draw_set_transform(Vector2(r.size.x - 70, r.size.y - 82), -0.25)
	draw_rect(Rect2(-56, -18, 112, 36), Color(0.75, 0.15, 0.15, 0.85), false, 3.0)
	Desenho.texto(self, Config.fonte_titulo, Vector2.ZERO, "SIGILOSO", 18, Color(0.75, 0.15, 0.15, 0.85), false)
	draw_set_transform(Vector2.ZERO)
