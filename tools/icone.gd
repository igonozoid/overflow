extends SceneTree
## Gera os ícones do jogo a partir do mascote da fase 7, pixel a pixel.
## Uso: godot --headless --path . -s tools/icone.gd


func _init() -> void:
	var f := Fase.carregar("f007.json")
	for tam: int in [512, 192]:
		var img := Image.create(tam, tam, false, Image.FORMAT_RGBA8)
		img.fill(Color("0d1016"))
		# Moldura de cubículo.
		var m: int = int(tam * 0.06)
		img.fill_rect(Rect2i(m, m, tam - 2 * m, tam - 2 * m), Color("2a303c"))
		img.fill_rect(Rect2i(m, m, tam - 2 * m, int(tam * 0.02) + 1), Color("566074"))
		var area: int = tam - 4 * m
		var cel: int = area / maxi(f.largura, f.altura)
		var ox: int = (tam - cel * f.largura) / 2
		var oy: int = (tam - cel * f.altura) / 2
		for y in f.altura:
			for x in f.largura:
				var c := f.grade[y * f.largura + x]
				if c < 0:
					continue
				var d := f.deptos[c]
				var r := Rect2i(ox + x * cel, oy + y * cel, cel, cel)
				img.fill_rect(r, Paleta.escura(d))
				img.fill_rect(Rect2i(r.position, Vector2i(cel, cel - maxi(1, cel / 7))), Paleta.cor(d))
				img.fill_rect(Rect2i(r.position, Vector2i(cel, maxi(1, cel / 7))), Paleta.clara(d))
		var nome := "res://icone.png" if tam == 512 else "res://icone_192.png"
		img.save_png(ProjectSettings.globalize_path(nome))
	quit()
