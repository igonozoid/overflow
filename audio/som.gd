extends Node
## Som do jogo (autoload "Som"), todo sintetizado por código na inicialização,
## sem arquivos de áudio, como nos outros jogos do estúdio.
## Efeitos curtos para cada ação e um zumbido de lâmpada fluorescente em loop.

const RATE := 22050

var _sfx := {}
var _players: Array[AudioStreamPlayer] = []
var _ambiente: AudioStreamPlayer
var _rng := RandomNumberGenerator.new()


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	var limite := AudioEffectHardLimiter.new()
	limite.ceiling_db = -1.0
	AudioServer.add_bus_effect(0, limite)
	for i in 12:
		var p := AudioStreamPlayer.new()
		add_child(p)
		_players.append(p)
	_ambiente = AudioStreamPlayer.new()
	_ambiente.volume_db = -16.0
	add_child(_ambiente)
	if DisplayServer.get_name() == "headless":
		return
	_rng.seed = 5
	_sfx["clique"] = _wav(_tom(880.0, 0.05, 0.5, "quadrada", 0.0))
	_sfx["despacho"] = _wav(_varre(320.0, 620.0, 0.11, 0.5))
	_sfx["coleta"] = _wav(_papel(0.06, 0.35))
	_sfx["entrega"] = _wav(_tom(1320.0, 0.04, 0.22, "seno", 0.0))
	_sfx["livre"] = _wav(_mistura([_tom(660.0, 0.12, 0.35, "seno", 0.0), _tom(990.0, 0.12, 0.25, "seno", 0.05)]))
	_sfx["alerta"] = _wav(_mistura([_tom(220.0, 0.16, 0.45, "quadrada", 0.0), _tom(220.0, 0.16, 0.45, "quadrada", 0.22)]))
	_sfx["negado"] = _wav(_tom(140.0, 0.12, 0.5, "quadrada", 0.0))
	_sfx["vitoria"] = _wav(_mistura([_tom(784.0, 1.2, 0.5, "sino", 0.0), _tom(1046.5, 1.4, 0.45, "sino", 0.28)]))
	_sfx["overflow"] = _wav(_mistura([_varre(180.0, 55.0, 1.1, 0.6), _papel(0.9, 0.25)]))
	_sfx["elevador"] = _wav(_tom(1046.5, 1.6, 0.45, "sino", 0.0))
	_ambiente.stream = _wav(_zumbido(4.0), true)
	_aplica()
	Config.mudou.connect(_aplica)


func _aplica() -> void:
	AudioServer.set_bus_mute(0, not Config.som)
	if Config.som and _ambiente.stream and not _ambiente.playing:
		_ambiente.play()


func tocar(nome: String, volume_db: float = 0.0, tom: float = 1.0) -> void:
	if not _sfx.has(nome):
		return
	var livre: AudioStreamPlayer = null
	for p in _players:
		if not p.playing:
			livre = p
			break
	if livre == null:
		livre = _players[_rng.randi() % _players.size()]
	livre.stream = _sfx[nome]
	livre.volume_db = volume_db
	livre.pitch_scale = tom
	livre.play()


# ------------------------------------------------------------- síntese

func _tom(freq: float, dur: float, vol: float, forma: String, atraso: float) -> PackedFloat32Array:
	var n := int((dur + atraso) * RATE)
	var s := PackedFloat32Array()
	s.resize(n)
	var ini := int(atraso * RATE)
	for i in range(ini, n):
		var t := float(i - ini) / RATE
		var fase := t * freq
		var v := 0.0
		match forma:
			"quadrada":
				v = 0.6 if fmod(fase, 1.0) < 0.5 else -0.6
			"sino":
				v = sin(TAU * fase) + 0.35 * sin(TAU * fase * 2.76) * exp(-t * 6.0)
			_:
				v = sin(TAU * fase)
		var env := minf(1.0, t * 400.0) * exp(-t * (3.0 / maxf(dur, 0.01)))
		s[i] = v * env * vol
	return s


func _varre(f0: float, f1: float, dur: float, vol: float) -> PackedFloat32Array:
	var n := int(dur * RATE)
	var s := PackedFloat32Array()
	s.resize(n)
	var fase := 0.0
	for i in n:
		var t := float(i) / n
		fase += lerpf(f0, f1, t) / RATE
		var v := 0.7 if fmod(fase, 1.0) < 0.5 else -0.7
		s[i] = v * vol * (1.0 - t) * minf(1.0, t * 50.0)
	return s


func _papel(dur: float, vol: float) -> PackedFloat32Array:
	var n := int(dur * RATE)
	var s := PackedFloat32Array()
	s.resize(n)
	var ant := 0.0
	for i in n:
		var t := float(i) / n
		var r := _rng.randf_range(-1.0, 1.0)
		# Ruído com passa-alta leve: som de papel rasgando.
		var v := r - ant * 0.6
		ant = r
		s[i] = v * vol * (1.0 - t) * (0.6 + 0.4 * sin(t * 90.0))
	return s


func _zumbido(dur: float) -> PackedFloat32Array:
	var n := int(dur * RATE)
	var s := PackedFloat32Array()
	s.resize(n)
	for i in n:
		var t := float(i) / RATE
		var v := sin(TAU * 120.0 * t) * 0.35 + sin(TAU * 240.0 * t) * 0.18 + sin(TAU * 360.0 * t) * 0.07
		v += sin(TAU * 55.0 * t) * 0.25 * (0.5 + 0.5 * sin(TAU * 0.25 * t))
		v += _rng.randf_range(-1.0, 1.0) * 0.03
		s[i] = v * 0.5
	return s


func _mistura(partes: Array) -> PackedFloat32Array:
	var n := 0
	for p in partes:
		n = maxi(n, p.size())
	var s := PackedFloat32Array()
	s.resize(n)
	for p in partes:
		for i in p.size():
			s[i] += p[i]
	return s


func _wav(amostras: PackedFloat32Array, loop: bool = false) -> AudioStreamWAV:
	var bytes := PackedByteArray()
	bytes.resize(amostras.size() * 2)
	for i in amostras.size():
		bytes.encode_s16(i * 2, int(clampf(amostras[i], -1.0, 1.0) * 32000.0))
	var w := AudioStreamWAV.new()
	w.format = AudioStreamWAV.FORMAT_16_BITS
	w.mix_rate = RATE
	w.data = bytes
	if loop:
		w.loop_mode = AudioStreamWAV.LOOP_FORWARD
		w.loop_end = amostras.size()
	return w
