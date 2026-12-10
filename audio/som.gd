extends Node
## Som do jogo (autoload "Som"), todo sintetizado por código, sem arquivos.
##
## Efeitos: timbres suaves (FM, seno com ataque macio, ruído filtrado),
## passando por um reverb de sala. As coletas sobem por uma escala, então
## uma sequência de blocos soa como uma frase, não como um bipe repetido.
##
## Música: ambiente sombrio de escritório (pad em acordes menores com nona,
## baixo grave, piano elétrico esparso e um tique de relógio). É gerada numa
## thread na primeira vez e guardada em user:// para abrir rápido depois.

const RATE := 22050
const CACHE := "user://musica_v2.bin"
const BPM := 72.0

var _sfx := {}
var _players: Array[AudioStreamPlayer] = []
var _musica: AudioStreamPlayer
var _ambiente: AudioStreamPlayer
var _rng := RandomNumberGenerator.new()
var _tarefa := -1
var _pcm := PackedFloat32Array()
var _nota_coleta := 0
var _ultima_coleta := 0
var _filtro: AudioEffectLowPassFilter

## Escala da coleta: lá menor pentatônica, duas oitavas.
const ESCALA := [440.0, 523.25, 587.33, 659.25, 783.99, 880.0, 1046.5, 1174.66, 1318.51, 1567.98]


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	_cria_barramentos()
	for i in 14:
		var p := AudioStreamPlayer.new()
		p.bus = "Efeitos"
		add_child(p)
		_players.append(p)
	_musica = AudioStreamPlayer.new()
	_musica.bus = "Musica"
	add_child(_musica)
	_ambiente = AudioStreamPlayer.new()
	_ambiente.bus = "Musica"
	_ambiente.volume_db = -22.0
	add_child(_ambiente)
	if DisplayServer.get_name() == "headless":
		return
	_rng.seed = 5
	_gera_efeitos()
	_ambiente.stream = _wav(_zumbido(4.0), true)
	_aplica()
	Config.mudou.connect(_aplica)
	var bytes := FileAccess.get_file_as_bytes(CACHE)
	if bytes.size() > 1000:
		_musica.stream = _wav_bytes(bytes, true)
		_toca_musica()
	else:
		_tarefa = WorkerThreadPool.add_task(_gera_musica)


func _process(_delta: float) -> void:
	if _tarefa >= 0 and WorkerThreadPool.is_task_completed(_tarefa):
		WorkerThreadPool.wait_for_task_completion(_tarefa)
		_tarefa = -1
		var w := _wav(_pcm, true)
		_pcm = PackedFloat32Array()
		var f := FileAccess.open(CACHE, FileAccess.WRITE)
		if f:
			f.store_buffer(w.data.slice(0, w.loop_end * 2))
		_musica.stream = w
		_toca_musica()


func _cria_barramentos() -> void:
	for nome in ["Musica", "Efeitos"]:
		if AudioServer.get_bus_index(nome) < 0:
			AudioServer.add_bus()
			var i := AudioServer.bus_count - 1
			AudioServer.set_bus_name(i, nome)
			AudioServer.set_bus_send(i, "Master")
	var limite := AudioEffectHardLimiter.new()
	limite.ceiling_db = -1.0
	AudioServer.add_bus_effect(0, limite)
	var sala := AudioEffectReverb.new()
	sala.room_size = 0.55
	sala.damping = 0.6
	sala.wet = 0.18
	sala.dry = 0.9
	AudioServer.add_bus_effect(AudioServer.get_bus_index("Efeitos"), sala)
	var im := AudioServer.get_bus_index("Musica")
	AudioServer.set_bus_volume_db(im, -7.0)
	_filtro = AudioEffectLowPassFilter.new()
	_filtro.cutoff_hz = 20000.0
	AudioServer.add_bus_effect(im, _filtro)


func _aplica() -> void:
	AudioServer.set_bus_mute(AudioServer.get_bus_index("Efeitos"), not Config.sons)
	AudioServer.set_bus_mute(AudioServer.get_bus_index("Musica"), not Config.musica)
	if Config.musica and _ambiente.stream and not _ambiente.playing:
		_ambiente.play()


func _toca_musica() -> void:
	if _musica.stream and not _musica.playing:
		_musica.play()


## Abafa a música (pausa, telas de fim) ou devolve o brilho.
func abafar(sim: bool) -> void:
	if _filtro == null:
		return
	var t := create_tween()
	t.tween_property(_filtro, "cutoff_hz", 700.0 if sim else 20000.0, 0.6)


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


## Coleta: cada bloco sobe um degrau da escala; uma pausa volta ao começo.
func coleta() -> void:
	var agora := Time.get_ticks_msec()
	if agora - _ultima_coleta > 900:
		_nota_coleta = 0
	_ultima_coleta = agora
	var f: float = ESCALA[_nota_coleta % ESCALA.size()]
	_nota_coleta = mini(_nota_coleta + 1, ESCALA.size() - 1)
	tocar("coleta", -9.0, f / 880.0)


# ------------------------------------------------------------- efeitos

func _gera_efeitos() -> void:
	_sfx["clique"] = _wav(_mix([_fm(2600.0, 1.0, 0.6, 0.035, 0.18), _ruido(0.02, 0.08, 0.3)]))
	_sfx["despacho"] = _wav(_mix([_queda(190.0, 95.0, 0.16, 0.55), _ruido(0.18, 0.12, 0.08)]))
	_sfx["coleta"] = _wav(_fm(880.0, 2.0, 1.2, 0.22, 0.32))
	_sfx["entrega"] = _wav(_queda(420.0, 260.0, 0.06, 0.25))
	_sfx["livre"] = _wav(_mix([_fm(659.25, 3.5, 1.4, 0.7, 0.28), _atrasa(_fm(987.77, 3.5, 1.4, 0.8, 0.22), 0.07)]))
	_sfx["alerta"] = _wav(_mix([_queda(110.0, 70.0, 0.22, 0.75), _atrasa(_queda(110.0, 70.0, 0.22, 0.6), 0.3)]))
	_sfx["negado"] = _wav(_mix([_queda(160.0, 90.0, 0.12, 0.55), _ruido(0.06, 0.15, 0.2)]))
	_sfx["vitoria"] = _wav(_mix([_acorde([220.0, 261.63, 329.63, 493.88], 2.6, 0.16),
			_atrasa(_fm(1318.51, 3.5, 1.0, 1.6, 0.2), 0.35), _atrasa(_fm(1760.0, 3.5, 1.0, 1.4, 0.14), 0.55)]))
	_sfx["overflow"] = _wav(_mix([_queda(90.0, 30.0, 1.6, 0.9), _ruido(1.2, 0.5, 0.25), _acorde([146.83, 155.56, 207.65], 1.8, 0.12)]))
	_sfx["tropeco"] = _wav(_mix([_ruido(0.3, 0.3, 0.45), _queda(150.0, 55.0, 0.35, 0.7), _atrasa(_varre_suave(900.0, 300.0, 0.35, 0.12), 0.05)]))
	_sfx["quique"] = _wav(_queda(320.0, 200.0, 0.09, 0.45))
	_sfx["elevador"] = _wav(_mix([_fm(1046.5, 3.5, 1.0, 1.4, 0.3), _atrasa(_fm(830.61, 3.5, 1.0, 1.6, 0.25), 0.4)]))


## Sino FM: portadora, moduladora em razão `razao`, índice que decai.
func _fm(f: float, razao: float, indice: float, dur: float, vol: float) -> PackedFloat32Array:
	var n := int(dur * RATE)
	var s := PackedFloat32Array()
	s.resize(n)
	for i in n:
		var t := float(i) / RATE
		var env := minf(1.0, t * 300.0) * exp(-t * 5.0 / dur)
		var mod := sin(TAU * f * razao * t) * indice * exp(-t * 8.0 / dur)
		s[i] = sin(TAU * f * t + mod) * env * vol
	return s


## Seno grave com o tom caindo: batidas surdas, "thock".
func _queda(f0: float, f1: float, dur: float, vol: float) -> PackedFloat32Array:
	var n := int(dur * RATE)
	var s := PackedFloat32Array()
	s.resize(n)
	var fase := 0.0
	for i in n:
		var k := float(i) / n
		fase += lerpf(f0, f1, sqrt(k)) / RATE
		var env := minf(1.0, k * 80.0) * pow(1.0 - k, 2.0)
		s[i] = (sin(TAU * fase) + 0.15 * sin(TAU * fase * 2.0)) * env * vol
	return s


## Assobio de algo voando: seno que desce, suave.
func _varre_suave(f0: float, f1: float, dur: float, vol: float) -> PackedFloat32Array:
	var n := int(dur * RATE)
	var s := PackedFloat32Array()
	s.resize(n)
	var fase := 0.0
	for i in n:
		var k := float(i) / n
		fase += lerpf(f0, f1, k) / RATE
		s[i] = sin(TAU * fase) * vol * sin(PI * k)
	return s


## Ruído passado por passa-baixa simples; `brilho` de 0 (abafado) a 1.
func _ruido(dur: float, vol: float, brilho: float) -> PackedFloat32Array:
	var n := int(dur * RATE)
	var s := PackedFloat32Array()
	s.resize(n)
	var y := 0.0
	var a := clampf(brilho, 0.02, 1.0)
	for i in n:
		var k := float(i) / n
		y += a * (_rng.randf_range(-1.0, 1.0) - y)
		s[i] = y * vol * minf(1.0, k * 40.0) * (1.0 - k)
	return s


## Acorde de pad: duas serras levemente desafinadas por nota, filtradas.
func _acorde(notas: Array, dur: float, vol: float) -> PackedFloat32Array:
	var n := int(dur * RATE)
	var s := PackedFloat32Array()
	s.resize(n)
	var fases := []
	for k in notas.size() * 2:
		fases.append(_rng.randf())
	var y := 0.0
	for i in n:
		var k := float(i) / n
		var v := 0.0
		for j in notas.size():
			for d in 2:
				var idx := j * 2 + d
				fases[idx] = fmod(fases[idx] + notas[j] * (1.0 + (d * 2 - 1) * 0.004) / RATE, 1.0)
				v += fases[idx] * 2.0 - 1.0
		y += 0.08 * (v - y)
		s[i] = y * vol * minf(1.0, k * 6.0) * pow(1.0 - k, 1.5)
	return s


func _atrasa(a: PackedFloat32Array, seg: float) -> PackedFloat32Array:
	var pre := PackedFloat32Array()
	pre.resize(int(seg * RATE))
	pre.append_array(a)
	return pre


func _mix(partes: Array) -> PackedFloat32Array:
	var n := 0
	for p in partes:
		n = maxi(n, p.size())
	var s := PackedFloat32Array()
	s.resize(n)
	for p in partes:
		for i in p.size():
			s[i] += p[i]
	return s


func _zumbido(dur: float) -> PackedFloat32Array:
	var n := int(dur * RATE)
	var s := PackedFloat32Array()
	s.resize(n)
	var y := 0.0
	for i in n:
		var t := float(i) / RATE
		var v := sin(TAU * 120.0 * t) * 0.25 + sin(TAU * 240.0 * t) * 0.08
		y += 0.05 * (_rng.randf_range(-1.0, 1.0) - y)
		s[i] = (v + y * 0.6) * 0.5
	return s


# ------------------------------------------------------------- música

## Quatro acordes, quatro compassos cada, em loop perfeito.
func _gera_musica() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = 40
	var batida := 60.0 / BPM
	var compasso := batida * 4.0
	# Lá m9, Fá maj7, Ré m9, Mi 7sus4 (notas do pad e fundamental do baixo).
	var acordes := [
		{"pad": [220.0, 261.63, 329.63, 493.88], "baixo": 55.0},
		{"pad": [174.61, 220.0, 261.63, 329.63], "baixo": 43.65},
		{"pad": [146.83, 174.61, 220.0, 329.63], "baixo": 36.71},
		{"pad": [164.81, 220.0, 246.94, 293.66], "baixo": 41.2},
	]
	var por_acorde := 4
	var dur := compasso * por_acorde * acordes.size()
	var n := int(dur * RATE)
	var s := PackedFloat32Array()
	s.resize(n)
	var por := int(compasso * por_acorde * RATE)
	# Pad e baixo, com cruzamento suave entre acordes.
	var fases := []
	for k in 8:
		fases.append(rng.randf())
	var fb := 0.0
	var y := 0.0
	for i in n:
		var a: int = i / por
		var dentro := float(i % por) / por
		var ac: Dictionary = acordes[a % acordes.size()]
		var prox: Dictionary = acordes[(a + 1) % acordes.size()]
		var mistura := smoothstep(0.92, 1.0, dentro)
		var v := 0.0
		for j in 4:
			var f: float = lerpf(ac["pad"][j], prox["pad"][j], mistura)
			for d in 2:
				var idx := j * 2 + d
				fases[idx] = fmod(fases[idx] + f * (1.0 + (d * 2 - 1) * 0.005) / RATE, 1.0)
				v += fases[idx] * 2.0 - 1.0
		var t := float(i) / RATE
		# Filtro que respira devagar.
		var corte := 0.035 + 0.02 * sin(TAU * t / (compasso * 2.0))
		y += corte * (v - y)
		var fbx: float = lerpf(ac["baixo"], prox["baixo"], mistura)
		fb = fmod(fb + fbx / RATE, 1.0)
		var baixo := sin(TAU * fb) * 0.35 + sin(TAU * fb * 2.0) * 0.08
		s[i] = y * 0.09 + baixo * 0.5
	# Piano elétrico esparso: notas soltas do acorde, nem sempre.
	for a in acordes.size() * por_acorde:
		var ac: Dictionary = acordes[(a / por_acorde) % acordes.size()]
		for b in 4:
			if rng.randf() > 0.38:
				continue
			var f: float = ac["pad"][rng.randi() % 4] * (2.0 if rng.randf() < 0.6 else 1.0)
			var ini := int((a * compasso + b * batida + (batida * 0.5 if rng.randf() < 0.3 else 0.0)) * RATE)
			var nota := _fm(f, 1.0, 1.6, 2.4, 0.11)
			for k in nota.size():
				s[(ini + k) % n] += nota[k]
	# Tique de relógio a cada batida, bem baixo, e um mais grave no tempo forte.
	for b in int(dur / batida):
		var ini := int(b * batida * RATE)
		var tique := _ruido(0.025, 0.05 if b % 4 == 0 else 0.03, 0.6)
		for k in tique.size():
			s[(ini + k) % n] += tique[k]
	_pcm = s


func _wav(amostras: PackedFloat32Array, loop: bool = false) -> AudioStreamWAV:
	var bytes := PackedByteArray()
	bytes.resize(amostras.size() * 2)
	for i in amostras.size():
		bytes.encode_s16(i * 2, int(clampf(amostras[i], -1.0, 1.0) * 32000.0))
	return _wav_bytes(bytes, loop)


## Folga no fim de um som em loop: cópia do começo, depois de loop_end.
const FOLGA := 64


func _wav_bytes(bytes: PackedByteArray, loop: bool) -> AudioStreamWAV:
	var w := AudioStreamWAV.new()
	w.format = AudioStreamWAV.FORMAT_16_BITS
	w.mix_rate = RATE
	if loop:
		# No Android, um loop que termina exatamente no último quadro faz o
		# mixador ler além do fim do áudio e o app cai (SIGSEGV na thread
		# AudioTrack). Por isso o loop termina antes do fim, e a folga
		# repete o começo para a emenda continuar perfeita.
		var quadros := bytes.size() / 2
		var com_folga := bytes.duplicate()
		com_folga.append_array(bytes.slice(0, FOLGA * 2))
		w.data = com_folga
		w.loop_mode = AudioStreamWAV.LOOP_FORWARD
		w.loop_begin = 0
		w.loop_end = quadros
	else:
		w.data = bytes
	return w
