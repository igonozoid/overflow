extends Node
## Gera as capturas de divulgação (docs/itch/imagens/quadros) jogando sozinho.
## Uso: godot --path . res://tools/divulgacao.tscn
## O jogo roda dentro de um SubViewport de 1080×1920 (coordenadas 540×960),
## então as capturas saem em retrato e em alta resolução, sem banner de anúncio.
var main
var vp: SubViewport
var pasta := "res://docs/itch/imagens/quadros"

func _ready():
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(pasta))
	Textos.aplicar("pt")
	vp = SubViewport.new()
	vp.size = Vector2i(1080, 1920)
	vp.size_2d_override = Vector2i(540, 960)
	vp.size_2d_override_stretch = true
	vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	add_child(vp)
	Anuncios.banner(false)
	main = load("res://main.tscn").instantiate()
	vp.add_child(main)
	await _q(2)
	main.pular_abertura()
	await _q(20)
	await _f("menu")
	main._mapa(); await _q(15); await _f("torre")
	main._loja(); await _q(15); await _f("loja")
	# Fase normal, com funcionários trabalhando; quadros para o GIF.
	await _joga(6, "fase", true)
	# Tema de Natal.
	Config.skins.append("tema_natal")
	Skins.usar("tema_natal")
	main._menu(); await _q(15); await _f("natal_menu")
	await _joga(2, "natal", false)
	Skins.usar("tema_natal")
	Config.skins.erase("tema_natal")
	Config.salva()
	get_tree().quit()

func _joga(i: int, nome: String, gif: bool) -> void:
	main._jogar(i)
	await _q(15)
	var j = main._tela
	var quadro := 0
	for passo in 4000:
		await get_tree().process_frame
		if j.fim:
			break
		if j.r.vagas_ocupadas() < 3 and j._voos.is_empty():
			for c in j.r.colunas.size():
				if j.r.pode_despachar(c) and not j.r._borda[int(j.r.colunas[c][0]["cor"])].is_empty():
					j._tocar_coluna(c)
					break
		if passo == 260:
			await _f(nome)
		if gif and passo > 120 and passo % 3 == 0 and quadro < 90:
			vp.get_texture().get_image().save_png(ProjectSettings.globalize_path(pasta + "/gif_%03d.png" % quadro))
			quadro += 1
	await _q(90)
	await _f(nome + "_fim")

func _q(n):
	for k in n: await get_tree().process_frame

func _f(nome):
	await get_tree().process_frame
	vp.get_texture().get_image().save_png(ProjectSettings.globalize_path(pasta + "/%s.png" % nome))
