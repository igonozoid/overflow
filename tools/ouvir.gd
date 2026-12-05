extends Node
## Renderiza a música e os efeitos em WAV (tools/capturas/) para ouvir fora do jogo.
## Uso: godot --headless --path . res://tools/ouvir.tscn

func _ready() -> void:
	var som = load("res://audio/som.gd").new()
	som._rng.seed = 5
	var t0 := Time.get_ticks_msec()
	som._gera_musica()
	print("música: %.1f s de áudio em %d ms" % [som._pcm.size() / float(som.RATE), Time.get_ticks_msec() - t0])
	var pico := 0.0
	for v in som._pcm:
		pico = maxf(pico, absf(v))
	print("pico da música: %.2f" % pico)
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path("res://tools/capturas"))
	som._wav(som._pcm).save_to_wav(ProjectSettings.globalize_path("res://tools/capturas/musica.wav"))
	som._gera_efeitos()
	for k in som._sfx:
		som._sfx[k].save_to_wav(ProjectSettings.globalize_path("res://tools/capturas/sfx_%s.wav" % k))
	som.free()
	get_tree().quit()
