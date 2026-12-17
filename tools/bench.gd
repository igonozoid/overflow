extends Node
## Mede o custo por quadro com muitos funcionários na tela.
## Uso: godot --path . res://tools/bench.tscn -- [fase]

var main: Node


func _ready() -> void:
	var args := OS.get_cmdline_user_args()
	var fase := int(args[0]) if args.size() > 0 else 960
	Engine.max_fps = 0
	main = load("res://main.tscn").instantiate()
	get_tree().root.add_child.call_deferred(main)
	for k in 30:
		await get_tree().process_frame
	main.pular_abertura()
	main._jogar(fase - 1)
	for k in 30:
		await get_tree().process_frame
	var j: Node = main._tela
	DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED)
	var vp := get_viewport().get_viewport_rid()
	RenderingServer.viewport_set_measure_render_time(vp, true)
	var soma := {}
	var n := {}
	var pico := 0
	for quadro in 1500:
		if j.fim:
			break
		for c in j.r.colunas.size():
			if j.r.pode_despachar(c) and j.r.vagas_ocupadas() < j.r.vagas.size() - 1:
				var cor := int(j.r.colunas[c][0]["cor"])
				if not j.r._borda[cor].is_empty():
					j._tocar_coluna(c)
					break
		Engine.max_fps = 0
		await get_tree().process_frame
		var us := int((Performance.get_monitor(Performance.TIME_PROCESS) * 1000.0 + RenderingServer.viewport_get_measured_render_time_cpu(vp) + RenderingServer.get_frame_setup_time_cpu()) * 1000.0)
		var f: int = j.trabalhadores.size() / 10 * 10
		pico = maxi(pico, j.trabalhadores.size())
		soma[f] = soma.get(f, 0) + us
		n[f] = n.get(f, 0) + 1
	var chaves := soma.keys()
	chaves.sort()
	for f in chaves:
		print("%2d+ funcionários: %.2f ms/quadro (%d quadros)" % [f, soma[f] / 1000.0 / n[f], n[f]])
	print("pico de funcionários: ", pico, " | nós: ", get_tree().get_node_count())
	get_tree().quit()
