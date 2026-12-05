extends SceneTree
## Prévia da fábrica: gera algumas fases, mede o tempo e salva um mosaico.
## Uso: godot --headless --path . -s tools/previa_fabrica.gd


func _init() -> void:
	var indices := [50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 74, 99, 200, 201, 202, 203, 400, 401, 402, 403, 700, 701, 702, 703, 900, 901, 902, 903, 997, 998, 999, 124]
	var cel := 6
	var lado := 32 * cel
	var colunas := 8
	var img := Image.create(colunas * lado, (indices.size() + colunas - 1) / colunas * lado, false, Image.FORMAT_RGB8)
	img.fill(Color("0c0e14"))
	for k in indices.size():
		var t0 := Time.get_ticks_msec()
		var f := Fabrica.criar(indices[k])
		var ms := Time.get_ticks_msec() - t0
		var cx := 0
		for c in f.colunas_indexadas():
			cx += c.size()
		print("%s andar %d %dx%d cores %d cubículos %d vagas %d  %d ms  %s" % [f.id, f.andar, f.largura, f.altura, f.letras.size(), cx, f.n_vagas, ms, f.consistente()])
		var ox := (k % colunas) * lado
		var oy := (k / colunas) * lado
		for y in f.altura:
			for x in f.largura:
				var c := f.grade[y * f.largura + x]
				if c >= 0:
					img.fill_rect(Rect2i(ox + x * cel + 2, oy + y * cel + 2, cel - 1, cel - 1), Paleta.cor(f.deptos[c]))
	img.save_png(ProjectSettings.globalize_path("res://tools/capturas/previa_fabrica.png"))
	quit()
