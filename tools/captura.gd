extends Node
## Joga sozinho e salva capturas em tools/capturas para revisão visual.
## Uso: godot --path . res://tools/captura.tscn -- [fase] [prefixo]

var main: Node


func _ready() -> void:
	var args := OS.get_cmdline_user_args()
	var fase := int(args[0]) if args.size() > 0 else 1
	var pref := args[1] if args.size() > 1 else "cap"
	if args.size() > 3:
		Textos.aplicar(args[3])
	main = load("res://main.tscn").instantiate()
	get_tree().root.add_child.call_deferred(main)
	await _espera(2)
	main.pular_abertura()
	await _espera(40)
	await _foto(pref + "_menu")
	main._mapa()
	await _espera(20)
	await _foto(pref + "_mapa")
	main._loja()
	await _espera(20)
	await _foto(pref + "_loja")
	main._jogar(fase - 1)
	await _espera(30)
	await _foto(pref + "_inicio")
	var j: Node = main._tela
	var rng := RandomNumberGenerator.new()
	rng.seed = 3
	var fotos := 0
	for passo in 400:
		if j.fim:
			break
		# Joga como o robô atento.
		var opcoes: Array[int] = []
		for c in j.r.colunas.size():
			if j.r.pode_despachar(c):
				var cor := int(j.r.colunas[c][0]["cor"])
				if not j.r._borda[cor].is_empty():
					opcoes.append(c)
		if args.size() > 2 and args[2] == "perde":
			opcoes.clear()
			for c in j.r.colunas.size():
				if j.r.pode_despachar(c):
					var cor2 := int(j.r.colunas[c][0]["cor"])
					if j.r._borda[cor2].is_empty():
						opcoes.append(c)
		if opcoes.is_empty() and j.r.vagas_ocupadas() == 0 and j.trabalhadores.is_empty():
			for c in j.r.colunas.size():
				if j.r.pode_despachar(c):
					opcoes.append(c)
		if not opcoes.is_empty() and (j.r.vagas_ocupadas() < 3 or args.size() > 2):
			j._tocar_coluna(opcoes[rng.randi() % opcoes.size()])
		await _espera(12)
		if passo % 9 == 4 and fotos < 4:
			fotos += 1
			await _foto("%s_jogo%d" % [pref, fotos])
	await _espera(150)
	await _foto(pref + "_fim")
	get_tree().quit()


func _espera(n: int) -> void:
	for k in n:
		await get_tree().process_frame


func _foto(nome: String) -> void:
	await get_tree().process_frame
	var img := get_viewport().get_texture().get_image()
	img.save_png(ProjectSettings.globalize_path("res://tools/capturas/%s.png" % nome))
	print("captura: ", nome)
