extends SceneTree
## Confere as fases da fábrica (51 até a última do subsolo): consistentes, com solução, e mede o tempo.
## Uso: godot --headless --path . -s tools/checar_fabrica.gd


func _init() -> void:
	var falhas := 0
	var pior := 0
	var soma := 0
	for i in range(Fabrica.PRIMEIRA, Fabrica.TOTAL):
		var t0 := Time.get_ticks_msec()
		var f := Fabrica.criar(i)
		var ms := Time.get_ticks_msec() - t0
		soma += ms
		pior = maxi(pior, ms)
		var erro := f.consistente()
		var taxa := Robo.taxa(f.regras(), 10, i, "atento")
		if erro != "" or taxa <= 0.0 or f.titulo == "" or f.legenda == "":
			falhas += 1
			print("FALHA %s %s taxa %.2f [%s]" % [f.id, erro, taxa, f.titulo])
	print("%d fases, %d falhas, média %d ms, pior %d ms" % [Fabrica.TOTAL - Fabrica.PRIMEIRA, falhas, soma / (Fabrica.TOTAL - Fabrica.PRIMEIRA), pior])
	quit()
