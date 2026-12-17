extends Node
## Captura todas as telas num idioma: godot --path . res://tools/telas.tscn -- es
func _ready():
	var lingua: String = OS.get_cmdline_user_args()[0] if OS.get_cmdline_user_args().size() > 0 else "pt"
	Textos.aplicar(lingua)
	var main = load("res://main.tscn").instantiate()
	get_tree().root.add_child.call_deferred(main)
	await _q(5)
	await _f(lingua + "_0abertura")
	main.pular_abertura(); await _q(10)
	await _f(lingua + "_1menu")
	main._mapa(); await _q(10); await _f(lingua + "_2mapa")
	main._loja(); await _q(10); await _f(lingua + "_3loja")
	main._menu(); await _q(5)
	var c = load("res://ui/configuracoes.gd").new(); main.add_child(c); await _q(5); await _f(lingua + "_4config")
	var s = load("res://ui/sobre.gd").new(); c.add_child(s); await _q(5); await _f(lingua + "_5sobre")
	s.queue_free(); var idi = load("res://ui/idiomas.gd").new(); c.add_child(idi); await _q(5); await _f(lingua + "_6idiomas")
	c.queue_free(); idi.queue_free()
	main._jogar(999); await _q(30); await _f(lingua + "_7fase1000")
	main._tela._pausar(); await _q(5); await _f(lingua + "_8pausa")
	get_tree().paused = false
	for n in main._tela.get_children():
		if n.has_signal("reiniciar"): n.queue_free()
	main._fim(999, main._tela.fase, true); await _q(20); await _f(lingua + "_9vitoria")
	main._jogar(1); await _q(10)
	main._fim(1, main._tela.fase, false); await _q(20); await _f(lingua + "_10derrota")
	get_tree().quit()
func _q(n):
	for k in n: await get_tree().process_frame
func _f(nome):
	await get_tree().process_frame
	get_viewport().get_texture().get_image().save_png(ProjectSettings.globalize_path("res://tools/capturas/tela_%s.png" % nome))
