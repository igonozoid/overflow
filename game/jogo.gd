extends Node2D
## Uma fase em andamento: o arquivo em cima, a esteira de pendências no meio
## e as colunas de cubículos embaixo. As regras ficam em Regras; aqui só
## ficam o tempo, o toque, os funcionários andando e o desenho.

signal terminou(venceu: bool)
signal pediu_menu
signal pediu_reinicio

const INTERVALO_SAIDA := 0.07
const TEMPO_VOO := 0.2
## Zoom máximo do desenho (px por bloco). Desenhos simples ficam grandes, até aqui.
const CEL_MAX := 60.0
## Faixas fixas do topo: botões de vantagem terminam em y=154, a faixa do
## "ACELERADO" fica logo abaixo e a prancheta (com as lâmpadas) começa depois.
const Y_ACELERADO := 173.0
const TOPO_PRANCHETA := 190.0
const GradeVista := preload("res://game/grade_vista.gd")
const Fundo := preload("res://gfx/fundo.gd")
const PosProcesso := preload("res://gfx/pos_processo.gd")
const Pausa := preload("res://ui/pausa.gd")
const Luz := preload("res://gfx/luz.gd")
const Menu := preload("res://ui/menu.gd")
const ESCURO := Color(0.13, 0.14, 0.18)

var fase: Fase
var numero := 1
var r: Regras

var tela := Vector2(540, 960)
var origem := Vector2.ZERO
var cel := 20.0
## Área fixa da prancheta: não depende do desenho. As lâmpadas e a moldura
## ficam sempre no mesmo lugar; só o zoom do desenho muda dentro dela.
var area_desenho := Rect2()
var tam_func := 20.0
var est_y := 660.0
var col_y := 764.0
var rect_vagas: Array[Rect2] = []
var rect_colunas: Array[Rect2] = []

var trabalhadores: Array = []
var _espera_vaga: Array[float] = []
var _pousou: Array[bool] = []
var _voos: Array = []
var _brilho_vaga: Array[float] = []
var velocidade := 1.0
var _segurando := false
var _tempo_segurando := 0.0
var _tempo := 0.0
var _esteira := 0.0
var _tremor := 0.0
var _som_coleta := 0.0
var _alertou := false
var _despachou := false
var _dica_alfa := 1.0
var fim := false

var _grade: Node2D
var _fundo: Node2D
var _pos: CanvasLayer
var _hud: CanvasLayer
var _particulas: Node2D
## Funcionários e cubículos em voo ficam numa camada própria, acima de tudo.
var _atores: Node2D
## Camada de brilho: soma luz, sem a escuridão do escritório.
var _brilho: Node2D
var _topo: Node2D
var _luz_arquivo: PointLight2D
var _luz_esteira: PointLight2D
var _luz_colunas: PointLight2D
var _luz_alerta: PointLight2D
var _poeira: CPUParticles2D
## Último bloco da fase: voa da mão do funcionário que tropeçou.
var _bloco_voando: Dictionary = {}
var _botoes := {}
var _rng := RandomNumberGenerator.new()


func iniciar(f: Fase, n: int) -> void:
	fase = f
	numero = n


func _ready() -> void:
	r = fase.regras()
	tela = get_viewport_rect().size
	_espera_vaga.resize(r.vagas.size())
	_pousou.resize(r.vagas.size())
	_brilho_vaga.resize(r.vagas.size())
	_fundo = Fundo.new()
	add_child(_fundo)
	_grade = GradeVista.new()
	_grade.z_index = -1
	add_child(_grade)
	_atores = Node2D.new()
	_atores.z_index = 10
	_atores.draw.connect(_desenha_atores)
	add_child(_atores)
	_particulas = Node2D.new()
	_particulas.z_index = 20
	add_child(_particulas)
	var escuro := CanvasModulate.new()
	escuro.color = ESCURO
	add_child(escuro)
	var sala := Skins.em_uso("sala")
	_luz_arquivo = Luz.criar(self, Vector2.ZERO, Skins.cor_lista(sala["luz"]), 400, 1.6, 0.06)
	_luz_esteira = Luz.criar(self, Vector2.ZERO, Skins.cor_lista(sala["esteira"]), 260, 0.9, 0.02)
	_luz_colunas = Luz.criar(self, Vector2.ZERO, Color(0.55, 0.65, 0.85), 300, 0.85)
	_luz_alerta = Luz.criar(self, Vector2.ZERO, Color(1.0, 0.12, 0.1), 360, 0.0)
	var camada := CanvasLayer.new()
	camada.layer = 1
	add_child(camada)
	_brilho = Node2D.new()
	_brilho.material = Fx.material_aditivo()
	_brilho.draw.connect(_desenha_brilho)
	camada.add_child(_brilho)
	_rng.randomize()
	_pos = PosProcesso.new()
	add_child(_pos)
	_monta_hud()
	_layout()
	get_viewport().size_changed.connect(_layout)


func _layout() -> void:
	tela = get_viewport_rect().size
	var w := tela.x
	var h := tela.y
	var seguro := Config.margens_seguras(get_viewport())
	if _hud:
		_hud.offset.y = seguro.x
	col_y = h - 196.0 - seguro.y
	est_y = col_y - 108.0
	_fundo.tamanho = tela
	_fundo.piso_y = est_y - 22.0
	# Moldura fixa (com espaço em cima para as lâmpadas); o desenho é ampliado
	# ou reduzido para caber dentro dela, conforme o tamanho dele.
	area_desenho = Rect2(20, TOPO_PRANCHETA + seguro.x, w - 40, est_y - TOPO_PRANCHETA - seguro.x - 36)
	var area := area_desenho.grow_individual(-12, -26, -12, -12)
	cel = floorf(minf(minf(area.size.x / r.largura, area.size.y / r.altura), CEL_MAX))
	tam_func = clampf(cel * 1.3, 20.0, 40.0)
	origem = area.get_center() - Vector2(r.largura, r.altura) * cel * 0.5
	origem = origem.floor()
	_grade.fase = fase
	_grade.regras = r
	_grade.origem = origem
	_grade.cel = cel
	_grade.quadro = area_desenho
	_grade.tudo()
	var n := r.vagas.size()
	var sw := minf(94.0, (w - 40.0) / n - 8.0)
	var total := n * sw + (n - 1) * 8.0
	rect_vagas.clear()
	for k in n:
		rect_vagas.append(Rect2(w * 0.5 - total * 0.5 + k * (sw + 8.0), est_y + 6.0, sw, 72.0))
	var nc := r.colunas.size()
	var cw := minf(112.0, (w - 40.0) / nc - 14.0)
	var totc := nc * cw + (nc - 1) * 14.0
	rect_colunas.clear()
	for k in nc:
		rect_colunas.append(Rect2(w * 0.5 - totc * 0.5 + k * (cw + 14.0), col_y, cw, 84.0))
	_luz_arquivo.position = area_desenho.get_center() + Vector2(0, -20)
	_luz_arquivo.texture_scale = maxf(area_desenho.size.x, area_desenho.size.y) * 1.4 / 64.0
	_luz_esteira.position = Vector2(w * 0.5, est_y + 40)
	_luz_colunas.position = Vector2(w * 0.5, col_y + 70)
	_luz_alerta.position = Vector2(w * 0.5, est_y + 40)
	if _poeira:
		_poeira.queue_free()
	_poeira = Fx.poeira(_brilho, Rect2(0, 100, w, h - 100))
	if Skins.em_uso("sala").get("neve", false) and not _particulas.has_node("Neve"):
		var neve := Fx.neve(_particulas, Rect2(0, -20, w, 40))
		neve.name = "Neve"


func _monta_hud() -> void:
	_hud = CanvasLayer.new()
	_hud.layer = 3
	add_child(_hud)
	_topo = Node2D.new()
	_topo.draw.connect(_desenha_hud)
	_hud.add_child(_topo)
	var largura := get_viewport_rect().size.x
	var b := Tema.botao("II", 64, 24)
	b.custom_minimum_size = Vector2(64, 56)
	b.position = Vector2(largura - 78, 18)
	b.pressed.connect(_pausar)
	_hud.add_child(b)
	# Barra de vantagens, logo abaixo do topo.
	var itens := ["temporario", "arquivo", "reestruturacao"]
	var bw := (largura - 40.0 - 2 * 8.0) / 3.0
	for k in itens.size():
		var item: String = itens[k]
		var bt := Tema.botao("", bw, 13)
		bt.custom_minimum_size = Vector2(bw, 52)
		bt.size = Vector2(bw, 52)
		bt.clip_text = true
		bt.position = Vector2(20 + k * (bw + 8.0), 102)
		bt.pressed.connect(func(): _usar(item))
		_hud.add_child(bt)
		_botoes[item] = bt
	_atualiza_botoes()


# ------------------------------------------------------------- tempo

func _process(delta: float) -> void:
	_tempo += delta
	if _segurando:
		_tempo_segurando += delta
	# Acelera segurando o dedo, ou sozinho quando não há mais cubículos para despachar.
	var sem_fila := true
	for c in r.colunas:
		if not c.is_empty():
			sem_fila = false
			break
	var alvo := 2.6 if ((_segurando and _tempo_segurando > 0.22) or sem_fila) and not fim else 1.0
	# O tropeço do último bloco passa em câmera lenta, mesmo acelerado.
	if not _bloco_voando.is_empty():
		alvo = 0.6
	for t in trabalhadores:
		if t.get("estado", "") != "":
			alvo = 0.6
	velocidade = move_toward(velocidade, alvo, delta * 6.0)
	var dt := delta * velocidade
	_esteira = fmod(_esteira + dt * 30.0, 24.0)
	_tremor = maxf(0.0, _tremor - delta * 2.5)
	_som_coleta = maxf(0.0, _som_coleta - delta)
	if _despachou:
		_dica_alfa = maxf(0.0, _dica_alfa - delta * 0.6)
	for v in _brilho_vaga.size():
		_brilho_vaga[v] = maxf(0.0, _brilho_vaga[v] - delta * 3.0)
	_atualiza_voos(dt)
	_despacha_funcionarios(dt)
	_anda(dt)
	_confere_fim()
	_atualiza_tensao()
	queue_redraw()
	_atores.queue_redraw()
	_brilho.queue_redraw()
	_topo.queue_redraw()
	for t in trabalhadores:
		t["susto"] = maxf(0.0, float(t["susto"]) - delta * 5.0)
	_luz_alerta.energy = _pos.tensao * (1.1 + 0.6 * sin(_tempo * 7.0))


func _atualiza_voos(dt: float) -> void:
	for voo in _voos.duplicate():
		voo["t"] += dt / TEMPO_VOO
		if voo["t"] >= 1.0:
			_voos.erase(voo)
			_pousou[voo["vaga"]] = true
			_brilho_vaga[voo["vaga"]] = 1.0
			Som.tocar("entrega", -6.0, 0.7)


func _despacha_funcionarios(dt: float) -> void:
	for v in r.vagas.size():
		if r.vagas[v] == null or not _pousou[v]:
			continue
		_espera_vaga[v] -= dt
		if _espera_vaga[v] > 0.0:
			continue
		var vr := rect_vagas[v]
		var perto := (vr.get_center().x - origem.x) / cel
		var i := r.reservar(v, perto)
		if i < 0:
			continue
		_espera_vaga[v] = INTERVALO_SAIDA
		var pts := _caminho(i, v)
		trabalhadores.append({
			"vaga": v, "alvo": i, "depto": r.cores[r.celulas[i]], "pts": pts, "seg": 0, "f": 0.0,
			"volta": false, "carga": "", "passo": randf() * TAU, "pos": pts[0], "dir": 1.0, "susto": 0.0,
		})


func _anda(dt: float) -> void:
	var rapidez := maxf(150.0, cel * 8.0) * dt
	_atualiza_bloco_voando(dt)
	for t in trabalhadores.duplicate():
		if _cuida_tropeco(t, dt):
			continue
		var pts: PackedVector2Array = t["pts"]
		var d := rapidez
		while d > 0.0 and t["seg"] < pts.size() - 1:
			var a: Vector2 = pts[t["seg"]]
			var b: Vector2 = pts[t["seg"] + 1]
			var resto: float = a.distance_to(b) - float(t["f"])
			if d < resto:
				t["f"] += d
				d = 0.0
			else:
				d -= resto
				t["seg"] += 1
				t["f"] = 0.0
		var s: int = t["seg"]
		var novo: Vector2
		if s >= pts.size() - 1:
			novo = pts[pts.size() - 1]
		else:
			var a2: Vector2 = pts[s]
			var b2: Vector2 = pts[s + 1]
			novo = a2.lerp(b2, t["f"] / maxf(0.001, a2.distance_to(b2)))
		var mov: Vector2 = novo - t["pos"]
		if absf(mov.x) > 0.01:
			t["dir"] = signf(mov.x)
		t["passo"] += mov.length() * 0.45
		t["pos"] = novo
		if s >= pts.size() - 1:
			_chegou(t)


## O tropeço do último bloco. Devolve true enquanto o funcionário está no chão.
func _cuida_tropeco(t: Dictionary, dt: float) -> bool:
	var estado: String = t.get("estado", "")
	if t.get("tropeca", false) and t["volta"] and estado == "":
		var pts: PackedVector2Array = t["pts"]
		if t["seg"] >= int(pts.size() * 0.45) and pts.size() > 3:
			t["estado"] = "caido"
			t["timer"] = 1.1
			t["tropeca"] = false
			var dir: float = t["dir"]
			_bloco_voando = {"pos": t["pos"] + Vector2(0, -tam_func * 0.7), "vel": Vector2(dir * randf_range(150, 220), -260),
				"chao": t["pos"].y + randf_range(-10, 16), "depto": t["carga"], "giro": 0.0, "parado": false}
			t["carga"] = ""
			Som.tocar("tropeco", -2.0)
			Config.vibra(60)
			_tremor = 0.3
			Fx.poeira_queda(_particulas, t["pos"] + Vector2(0, tam_func * 0.5))
			# Uma luz sobre a queda, para o tombo não sumir no escuro.
			Luz.criar(self, t["pos"], Color(1.0, 0.85, 0.6), 170, 1.8, 0.0, 2.2)
	if estado == "caido":
		t["timer"] = float(t["timer"]) - dt
		var alvo_ang: float = PI * 0.45 * float(t["dir"]) if t["timer"] > 0.35 else 0.0
		t["angulo"] = lerpf(float(t.get("angulo", 0.0)), alvo_ang, minf(1.0, dt * 14.0))
		if t["timer"] <= 0.0 and _bloco_voando.get("parado", false):
			t["estado"] = "busca"
			t["angulo"] = 0.0
			t["pts"] = PackedVector2Array([t["pos"], _bloco_voando["pos"] + Vector2(0, tam_func * 0.35)])
			t["seg"] = 0
			t["f"] = 0.0
		return true
	return false


func _atualiza_bloco_voando(dt: float) -> void:
	if _bloco_voando.is_empty() or _bloco_voando["parado"]:
		return
	var b := _bloco_voando
	b["vel"] += Vector2(0, 900) * dt
	b["pos"] += b["vel"] * dt
	b["giro"] += b["vel"].x * dt * 0.05
	if b["pos"].y >= b["chao"] and b["vel"].y > 0.0:
		b["pos"].y = b["chao"]
		if absf(b["vel"].y) > 120.0:
			b["vel"] = Vector2(b["vel"].x * 0.5, -b["vel"].y * 0.35)
			Som.tocar("quique", -4.0)
		else:
			b["parado"] = true
			b["giro"] = 0.0
			Som.tocar("quique", -6.0, 0.8)


func _chegou(t: Dictionary) -> void:
	if t.get("estado", "") == "busca":
		# Pegou o bloco de novo; agora volta direto para a vaga.
		t["estado"] = "voltando"
		t["carga"] = t["depto"]
		t["susto"] = 1.0
		Som.coleta()
		_bloco_voando = {}
		t["pts"] = PackedVector2Array([t["pos"], rect_vagas[t["vaga"]].get_center() + Vector2(0, -26)])
		t["seg"] = 0
		t["f"] = 0.0
		return
	if not t["volta"]:
		var i: int = t["alvo"]
		r.coletar(i)
		_grade.celula(i)
		var centro := origem + Vector2(i % r.largura + 0.5, i / r.largura + 0.5) * cel
		Fx.farelo(_particulas, centro, t["depto"], cel)
		Fx.faiscas(_brilho, centro, t["depto"], cel)
		t["susto"] = 1.0
		if _som_coleta <= 0.0:
			Som.coleta()
			_som_coleta = 0.06
		t["carga"] = t["depto"]
		# O último bloco da fase: quem o leva vai tropeçar no caminho de volta.
		if r.restantes == 0 and Config.tropeco:
			t["tropeca"] = true
		t["volta"] = true
		var pts: PackedVector2Array = t["pts"]
		pts.reverse()
		t["pts"] = pts
		t["seg"] = 0
		t["f"] = 0.0
	else:
		trabalhadores.erase(t)
		var v: int = t["vaga"]
		var depto: String = t["depto"]
		_brilho_vaga[v] = 0.6
		if r.entregar(v):
			_pousou[v] = false
			Fx.carimbo(_particulas, rect_vagas[v].get_center(), depto)
			Fx.pulso(_brilho, rect_vagas[v].get_center(), depto)
			Luz.criar(self, rect_vagas[v].get_center(), Paleta.clara(depto), 150, 1.6, 0.0, 0.45)
			_pos.choque = maxf(_pos.choque, 0.18)
			Som.tocar("livre", -3.0)
			Config.vibra(18)


## Caminho do funcionário: sai da vaga, desce até o corredor sob o arquivo,
## entra pelos vazios até o bloco. Busca em largura numa grade com uma borda
## extra de corredor em volta.
func _caminho(alvo: int, v: int) -> PackedVector2Array:
	var lw := r.largura
	var w := lw + 2
	var h := r.altura + 2
	var ax: int = alvo % lw
	var ay: int = alvo / lw
	var ini := (ay + 1) * w + (ax + 1)
	var veio := PackedInt32Array()
	veio.resize(w * h)
	veio.fill(-2)
	veio[ini] = -1
	var fila: Array[int] = [ini]
	var k := 0
	var achou := -1
	var dirs := [Vector2i(0, 1), Vector2i(-1, 0), Vector2i(1, 0), Vector2i(0, -1)]
	while k < fila.size():
		var p := fila[k]
		k += 1
		var px: int = p % w
		var py: int = p / w
		if py == h - 1:
			achou = p
			break
		for d in dirs:
			var nx: int = px + d.x
			var ny: int = py + d.y
			if nx < 0 or ny < 0 or nx >= w or ny >= h:
				continue
			var q := ny * w + nx
			if veio[q] != -2:
				continue
			var gx := nx - 1
			var gy := ny - 1
			if gx >= 0 and gy >= 0 and gx < lw and gy < r.altura and r.celulas[gy * lw + gx] >= 0:
				continue
			veio[q] = p
			fila.append(q)
	var celulas_caminho: Array[int] = []
	var c := achou
	while c >= 0:
		celulas_caminho.append(c)
		c = veio[c]
	var pts := PackedVector2Array()
	var saida := rect_vagas[v].get_center() + Vector2(randf_range(-14, 14), -26)
	pts.append(saida)
	if achou >= 0:
		var primeira := _centro_pad(celulas_caminho[0], w)
		var meio := (saida.y + primeira.y) * 0.5
		pts.append(Vector2(saida.x, meio))
		pts.append(Vector2(primeira.x, meio))
		for q in celulas_caminho:
			pts.append(_centro_pad(q, w))
	else:
		pts.append(origem + Vector2(ax + 0.5, ay + 0.5) * cel)
	return pts


func _centro_pad(q: int, w: int) -> Vector2:
	return origem + Vector2(q % w - 1 + 0.5, q / w - 1 + 0.5) * cel


func _confere_fim() -> void:
	if fim or not _voos.is_empty():
		return
	if r.venceu() and trabalhadores.is_empty():
		_fim(true)
	elif trabalhadores.is_empty() and r.sem_saida():
		_fim(false)


func _atualiza_tensao() -> void:
	var paradas := 0
	for v in r.vagas.size():
		if r.vagas[v] != null and _pousou[v] and not r.tem_trabalho(v) and int(r.vagas[v]["fora"]) == 0:
			paradas += 1
	var n := r.vagas.size()
	var t := 0.0
	if paradas >= n - 1:
		t = 0.75
	elif paradas >= n - 2 and n > 2:
		t = 0.3
	if fim:
		t = 0.0
	_pos.tensao = t
	if paradas >= n - 1 and not _alertou and not fim:
		_alertou = true
		Som.tocar("alerta", -4.0)
		Config.vibra(40)
	elif paradas < n - 1:
		_alertou = false


func _fim(venceu: bool) -> void:
	fim = true
	_segurando = false
	if venceu:
		Som.tocar("vitoria")
		Fx.memorandos(_particulas, tela.x)
		Luz.criar(self, _luz_arquivo.position, Color(0.85, 1.0, 0.95), 520, 2.2, 0.0, 1.4)
		Config.vibra(30)
	else:
		Som.tocar("overflow")
		Luz.criar(self, Vector2(tela.x * 0.5, est_y + 40), Color(1.0, 0.1, 0.08), 700, 3.0, 0.0, 1.2)
		_pos.choque = 1.0
		_tremor = 1.0
		Config.vibra(120)
	get_tree().create_timer(1.1 if venceu else 0.9).timeout.connect(func(): terminou.emit(venceu))


# ------------------------------------------------------------- toque

func _unhandled_input(e: InputEvent) -> void:
	if fim:
		return
	if e is InputEventScreenTouch:
		if e.pressed:
			var c := _coluna_em(e.position)
			if c >= 0:
				_tocar_coluna(c)
			elif e.position.y < col_y - 10.0:
				# Segurar o dedo acelera, mas só fora da área dos cubículos:
				# a fila embaixo dos botões não responde a toque.
				_segurando = true
				_tempo_segurando = 0.0
		else:
			_segurando = false


func _coluna_em(p: Vector2) -> int:
	for c in rect_colunas.size():
		var rc := rect_colunas[c]
		# Só o próprio botão (com uma folga pequena), não a fila abaixo dele.
		if rc.grow(6).has_point(p):
			return c
	return -1


func _tocar_coluna(c: int) -> void:
	if r.colunas[c].is_empty():
		return
	if not r.pode_despachar(c):
		Som.tocar("negado", -4.0)
		_tremor = 0.35
		Config.vibra(25)
		return
	var cx: Dictionary = r.colunas[c][0]
	var v := r.despachar(c)
	_despachou = true
	_pousou[v] = false
	_espera_vaga[v] = 0.0
	_voos.append({"de": rect_colunas[c], "vaga": v, "t": 0.0, "depto": r.cores[cx["cor"]], "n": cx["qtd"]})
	Som.tocar("despacho", -2.0)
	Config.vibra(12)


## Troca de idioma no meio da fase: títulos, dica e botões de extras.
func atualiza_idioma() -> void:
	if numero > 0 and numero <= Fase.lista().size():
		var nova := Fase.carregar(Fase.lista()[numero - 1])
		fase.titulo = nova.titulo
		fase.legenda = nova.legenda
		fase.dica = nova.dica
	elif numero > 0:
		var nova := Fabrica.criar(numero - 1)
		fase.titulo = nova.titulo
		fase.legenda = nova.legenda
		fase.dica = nova.dica
	_atualiza_botoes()
	_grade.tudo()
	queue_redraw()


func _pausar() -> void:
	if fim:
		return
	var p := Pausa.new()
	p.reiniciar.connect(func(): pediu_reinicio.emit())
	p.menu.connect(func(): pediu_menu.emit())
	p.mudou.connect(_grade.tudo)
	p.idioma_mudou.connect(atualiza_idioma)
	add_child(p)


# ------------------------------------------------------------- desenho

func _draw() -> void:
	draw_set_transform(_sacode())
	_desenha_esteira()
	_desenha_colunas()
	draw_set_transform(Vector2.ZERO)


func _sacode() -> Vector2:
	if _tremor <= 0.0:
		return Vector2.ZERO
	return Vector2(randf_range(-1, 1), randf_range(-1, 1)) * 7.0 * _tremor


func _desenha_atores() -> void:
	var a := _atores
	a.draw_set_transform(_sacode())
	# Funcionários, de trás para a frente.
	trabalhadores.sort_custom(func(x, y): return x["pos"].y < y["pos"].y)
	for t in trabalhadores:
		var ang: float = t.get("angulo", 0.0)
		if absf(ang) > 0.01:
			# Caído: gira o corpo em torno dos pés.
			var pes: Vector2 = t["pos"] + Vector2(0, tam_func * 0.5)
			a.draw_set_transform(pes + _sacode(), ang)
			Desenho.funcionario(a, Vector2(0, -tam_func * 0.5), tam_func, t["depto"], 0.0, t["dir"], "", 0.0)
			a.draw_set_transform(_sacode())
			continue
		Desenho.funcionario(a, t["pos"], tam_func, t["depto"], t["passo"], t["dir"], t["carga"], t["susto"])
	if not _bloco_voando.is_empty():
		var b := _bloco_voando
		var lado := tam_func * 0.36
		a.draw_set_transform(b["pos"] + _sacode(), b["giro"])
		Desenho.bloco(a, Rect2(Vector2(-lado, -lado) * 0.5, Vector2(lado, lado)), b["depto"], false)
		a.draw_set_transform(_sacode())
	for voo in _voos:
		var de: Rect2 = voo["de"]
		var para: Rect2 = rect_vagas[voo["vaga"]]
		var k := ease(clampf(voo["t"], 0.0, 1.0), -2.0)
		var rr := Rect2(de.position.lerp(para.position, k) + Vector2(0, -sin(k * PI) * 40.0), de.size.lerp(para.size, k))
		Desenho.cubiculo(a, rr, voo["depto"], voo["n"], Config.fonte, 0.5)
	a.draw_set_transform(Vector2.ZERO)


func _desenha_hud() -> void:
	_desenha_topo(_topo)
	Menu._desenha_clipes(_topo, Vector2(tela.x - 92, 30))
	_desenha_dica(_topo)
	if not _despachou and numero == 1 and not rect_colunas.is_empty():
		var rc := rect_colunas[0]
		_desenha_mao(_topo, rc.position + Vector2(rc.size.x + 6, 70 + sin(_tempo * 5.0) * 8.0))


## Camada de brilho: lâmpadas e cones de luz sobre o arquivo, a luz das
## gravatas e dos olhos, o vermelho da esteira quando aperta.
func _desenha_brilho() -> void:
	var b := _brilho
	b.draw_set_transform(_sacode())
	# Lâmpadas presas no teto da prancheta: lugar fixo, seja qual for o desenho.
	var topo_grade := area_desenho.position.y + 10.0
	var largura_grade := area_desenho.size.x
	var luz := clampf(_luz_arquivo.energy / 1.6, 0.1, 1.2)
	for k in 2:
		var cx := area_desenho.position.x + largura_grade * (0.27 + 0.46 * k)
		var tubo := Rect2(cx - 46, topo_grade - 6, 92, 5)
		b.draw_rect(tubo, Color(0.75, 0.95, 0.88, 0.9 * luz))
		for g in 4:
			b.draw_rect(tubo.grow(3.0 + g * 4.0), Color(0.6, 0.9, 0.8, 0.05 * luz))
		var base := area_desenho.end.y + 30.0
		var abre := largura_grade * 0.42
		var cone := PackedVector2Array([Vector2(cx - 44, topo_grade), Vector2(cx + 44, topo_grade),
				Vector2(cx + abre, base), Vector2(cx - abre, base)])
		var cores := PackedColorArray([Color(0.6, 0.9, 0.8, 0.10 * luz), Color(0.6, 0.9, 0.8, 0.10 * luz),
				Color(0.6, 0.9, 0.8, 0.0), Color(0.6, 0.9, 0.8, 0.0)])
		b.draw_polygon(cone, cores)
	# Luminária âmbar sobre a esteira.
	var le := Vector2(tela.x * 0.5, est_y - 14)
	b.draw_rect(Rect2(le - Vector2(60, 2), Vector2(120, 3)), Color(1.0, 0.7, 0.4, 0.5))
	b.draw_polygon(PackedVector2Array([le + Vector2(-60, 0), le + Vector2(60, 0), le + Vector2(tela.x * 0.48, 92), le + Vector2(-tela.x * 0.48, 92)]),
			PackedColorArray([Color(1, 0.65, 0.35, 0.07), Color(1, 0.65, 0.35, 0.07), Color(1, 0.65, 0.35, 0), Color(1, 0.65, 0.35, 0)]))
	# Pisca-pisca de Natal: lâmpadas coloridas ao longo da prancheta e da esteira.
	if Skins.em_uso("sala").get("pisca", false):
		var cores := [Color(1, 0.25, 0.2), Color(0.3, 1, 0.4), Color(1, 0.85, 0.3), Color(0.35, 0.6, 1)]
		var y_fio := area_desenho.position.y + 2.0
		var x0 := area_desenho.position.x + 4.0
		var x1 := area_desenho.end.x - 4.0
		var n_luz := int((x1 - x0) / 18.0)
		for k2 in n_luz + 1:
			var x := lerpf(x0, x1, float(k2) / maxf(1, n_luz))
			var y := y_fio + sin(float(k2) * 1.3) * 3.0
			var ligada := fmod(_tempo * 1.6 + k2 * 0.37, 1.0) < 0.6
			var cor: Color = cores[k2 % cores.size()]
			b.draw_circle(Vector2(x, y), 2.5, Color(cor, 0.95 if ligada else 0.25))
			if ligada:
				b.draw_circle(Vector2(x, y), 7.0, Color(cor, 0.12))
		for k2 in 12:
			var x := lerpf(14.0, tela.x - 14.0, float(k2) / 11.0)
			var ligada := fmod(_tempo * 1.3 + k2 * 0.53, 1.0) < 0.55
			var cor: Color = cores[(k2 + 1) % cores.size()]
			b.draw_circle(Vector2(x, est_y - 3.0), 2.5, Color(cor, 0.95 if ligada else 0.25))
			if ligada:
				b.draw_circle(Vector2(x, est_y - 3.0), 7.0, Color(cor, 0.12))
	# Esteira apertada: as vagas sangram vermelho.
	if _pos.tensao > 0.0:
		var a: float = _pos.tensao * (0.25 + 0.15 * sin(_tempo * 7.0))
		for vr in rect_vagas:
			b.draw_rect(vr.grow(4), Color(1, 0.1, 0.08, a * 0.5))
	# Números dos cubículos na esteira acendem quando trabalham.
	for v in rect_vagas.size():
		if _brilho_vaga[v] > 0.0:
			b.draw_rect(rect_vagas[v].grow(2), Color(0.8, 1.0, 0.9, 0.18 * _brilho_vaga[v]))
	for t in trabalhadores:
		if absf(float(t.get("angulo", 0.0))) > 0.01:
			continue
		Desenho.funcionario_brilho(b, t["pos"], tam_func, t["depto"], t["passo"], t["dir"], t["carga"], t["susto"])
	b.draw_set_transform(Vector2.ZERO)


# ------------------------------------------------------------- vantagens

func _atualiza_botoes() -> void:
	var nomes := {"temporario": tr("+1 VAGA"), "arquivo": tr("ARQUIVAR"), "reestruturacao": tr("REORGANIZAR")}
	for item in _botoes:
		var n := int(Config.vantagens.get(item, 0))
		var preco: int = Config.LOJA[item]["preco"]
		_botoes[item].text = "%s\n×%d" % [nomes[item], n] if n > 0 else "%s\n%s" % [nomes[item], tr("%d clipes") % preco]


func _usar(item: String) -> void:
	if fim:
		return
	var ok := false
	match item:
		"temporario":
			ok = r.vagas.size() < 8 and Config.gastar(item)
			if ok:
				_mais_vaga()
		"arquivo":
			var teste := r.copia().arquivar_parados()
			if teste.is_empty():
				Anuncios._aviso(tr("Arquivar devolve às colunas os cubículos parados (luz vermelha) e libera as vagas. Agora não há nenhum parado."))
			ok = not teste.is_empty() and Config.gastar(item)
			if ok:
				for v in r.arquivar_parados():
					_pousou[v] = false
					Fx.pulso(_brilho, rect_vagas[v].get_center(), "arquivo")
		"reestruturacao":
			var antes := r.colunas.duplicate(true)
			ok = r.reestruturar(_rng)
			if ok and not Config.gastar(item):
				r.colunas = antes
				ok = false
			if ok:
				for rc in rect_colunas:
					Fx.pulso(_brilho, rc.get_center(), "ti")
	if ok:
		Som.tocar("elevador", -6.0, 1.5)
		Config.vibra(20)
		_pos.choque = maxf(_pos.choque, 0.3)
	else:
		Som.tocar("negado", -4.0)
	_atualiza_botoes()


func _mais_vaga() -> void:
	var v := r.adicionar_vaga()
	_espera_vaga.append(0.0)
	_pousou.append(false)
	_brilho_vaga.append(1.0)
	_layout()
	Fx.pulso(_brilho, rect_vagas[v].get_center(), "limpeza")


## Depois do OVERFLOW: o Temporário abre mais uma vaga e o expediente continua.
func continuar() -> void:
	fim = false
	_alertou = false
	_mais_vaga()
	_atualiza_botoes()


func _desenha_topo(ci: Node2D) -> void:
	var f := Config.fonte
	ci.draw_rect(Rect2(0, -120, tela.x, 212), Color(0.03, 0.035, 0.05, 0.88))
	ci.draw_rect(Rect2(0, 92, tela.x, 2), Color("2d3442"))
	ci.draw_string(f, Vector2(20, 38), Fase.nome_andar(fase.andar, "ANDAR %d"), HORIZONTAL_ALIGNMENT_LEFT, -1, 18, Color("8fd9c2"))
	var rotulo_fase := tr("FASE %d") % Fase.numero_exibido(numero - 1)
	ci.draw_string(Config.fonte_titulo, Vector2(20, 70), rotulo_fase, HORIZONTAL_ALIGNMENT_LEFT, -1, 26, Color("e9e6df"))
	# O título começa depois do número da fase e diminui até caber antes do saldo de clipes.
	var x_titulo := 20.0 + Config.fonte_titulo.get_string_size(rotulo_fase, HORIZONTAL_ALIGNMENT_LEFT, -1, 26).x + 14.0
	var cabe := tela.x - 150.0 - x_titulo
	var titulo_txt := fase.titulo.to_upper()
	var tam_titulo := 16
	while tam_titulo > 10 and f.get_string_size(titulo_txt, HORIZONTAL_ALIGNMENT_LEFT, -1, tam_titulo).x > cabe:
		tam_titulo -= 1
	ci.draw_string(f, Vector2(x_titulo, 70), titulo_txt, HORIZONTAL_ALIGNMENT_LEFT, cabe, tam_titulo, Color("8a93a6"))
	# Barra de progresso do arquivo.
	var total := 0
	for g in fase.grade:
		if g >= 0:
			total += 1
	var feito := 1.0 - float(r.restantes) / float(maxi(1, total))
	var barra := Rect2(150, 34, tela.x - 320, 10)
	ci.draw_rect(barra, Color("1d222c"))
	ci.draw_rect(Rect2(barra.position, Vector2(barra.size.x * feito, barra.size.y)), Color("8fd9c2"))
	if velocidade > 1.2:
		# Texto com brilho pulsando, abaixo da barra de extras.
		var p_acel := Vector2(tela.x * 0.5, Y_ACELERADO)
		var pulso_acel := 0.6 + 0.4 * sin(_tempo * 6.0)
		for off in [Vector2(-2, 0), Vector2(2, 0), Vector2(0, -2), Vector2(0, 2), Vector2(-1, -1), Vector2(1, 1)]:
			Desenho.texto(ci, f, p_acel + off, tr(">> ACELERADO"), 15, Color(0.56, 0.95, 0.8, 0.18 * pulso_acel), false)
		Desenho.texto(ci, f, p_acel, tr(">> ACELERADO"), 15, Color(0.75, 1.0, 0.9, 0.75 + 0.25 * pulso_acel), false)


func _desenha_esteira() -> void:
	var w := tela.x
	var faixa := Rect2(10, est_y - 4, w - 20, 88)
	draw_rect(faixa, Color("0d1016"))
	draw_rect(Rect2(faixa.position, Vector2(faixa.size.x, 3)), Color("3b4454"))
	draw_rect(Rect2(faixa.position + Vector2(0, faixa.size.y - 4), Vector2(faixa.size.x, 4)), Color("3b4454"))
	# Listras da esteira correndo.
	var x := faixa.position.x - 24.0 + _esteira
	while x < faixa.end.x:
		draw_line(Vector2(x, faixa.end.y - 10), Vector2(x + 10, faixa.end.y - 4), Color(1, 1, 1, 0.06), 3.0)
		x += 24.0
	for v in rect_vagas.size():
		var vr := rect_vagas[v]
		draw_rect(vr, Color("151922"))
		draw_rect(vr, Color("2d3442"), false, 2.0)
		var s = r.vagas[v]
		if s == null or not _pousou[v]:
			Desenho.texto(self, Config.fonte, vr.get_center(), tr("VAGA"), 13, Color(1, 1, 1, 0.12), false)
			continue
		var parado := not r.tem_trabalho(v) and int(s["fora"]) == 0
		var n := int(s["restante"]) + int(s["fora"])
		Desenho.cubiculo(self, vr, r.cores[int(s["cor"])], n, Config.fonte, _brilho_vaga[v], parado)
		if parado:
			# Luz vermelha de espera.
			var a := 0.5 + 0.5 * sin(_tempo * 6.0)
			draw_circle(vr.position + Vector2(vr.size.x - 10, 10), 4.0, Color(0.95, 0.2, 0.2, a))


func _desenha_colunas() -> void:
	for c in rect_colunas.size():
		var rc := rect_colunas[c]
		var col: Array = r.colunas[c]
		# Trilho da coluna.
		draw_rect(Rect2(rc.position.x + rc.size.x * 0.5 - 2, rc.position.y + 30, 4, tela.y - rc.position.y), Color(1, 1, 1, 0.04))
		if col.is_empty():
			draw_rect(rc, Color(1, 1, 1, 0.04), false, 2.0)
			Desenho.texto(self, Config.fonte, rc.get_center(), tr("VAZIO"), 13, Color(1, 1, 1, 0.15), false)
			continue
		# Os próximos cubículos aparecem atrás, como fichas empilhadas.
		var atras := mini(col.size() - 1, 3)
		for k in range(atras, 0, -1):
			var cx: Dictionary = col[k]
			var rr := Rect2(rc.position + Vector2(k * 5.0, rc.size.y - 10.0 + k * 22.0), Vector2(rc.size.x - k * 10.0, 26.0))
			draw_rect(rr, Color("232833"))
			if cx.get("secreta", false):
				# Ficha sigilosa: pasta parda com tarja, sem cor nem símbolo.
				draw_rect(rr.grow(-4), Color("3a3530").darkened(0.12 * k))
				draw_rect(Rect2(rr.position + Vector2(6, rr.size.y * 0.5 - 2), Vector2(rr.size.x - 12, 4)), Color(0.55, 0.12, 0.12, 0.9))
				Desenho.texto(self, Config.fonte_titulo, rr.get_center() + Vector2(0, -1), "?", 14, Color("c9c4b8"), false)
				continue
			var cor := Paleta.cor(r.cores[cx["cor"]]).darkened(0.25 + 0.12 * k)
			draw_rect(rr.grow(-4), cor)
			if Config.simbolos:
				Desenho.marca(self, Paleta.simbolo(r.cores[cx["cor"]]), rr.get_center() + Vector2(0, 2), 5.0, cor.darkened(0.5))
		if col.size() > 4:
			Desenho.texto(self, Config.fonte, Vector2(rc.get_center().x, rc.end.y + 92), "+%d" % (col.size() - 4), 14, Color(1, 1, 1, 0.4), false)
		var frente: Dictionary = col[0]
		var pulso := 0.0
		if not _despachou and c == 0 and numero == 1:
			pulso = 0.5 + 0.5 * sin(_tempo * 5.0)
		Desenho.cubiculo(self, rc, r.cores[frente["cor"]], frente["qtd"], Config.fonte, pulso)



func _desenha_mao(ci: Node2D, p: Vector2) -> void:
	ci.draw_circle(p + Vector2(0, -26), 16 + sin(_tempo * 5.0) * 4.0, Color(1, 1, 1, 0.25), false, 2.0)
	ci.draw_rect(Rect2(p + Vector2(-5, -24), Vector2(10, 26)), Color("e9e6df"))
	ci.draw_rect(Rect2(p + Vector2(-9, -2), Vector2(22, 22)), Color("e9e6df"))
	ci.draw_rect(Rect2(p + Vector2(-9, 16), Vector2(22, 6)), Color("1b1f2a"))


func _desenha_dica(ci: Node2D) -> void:
	if fase.dica == "" or _dica_alfa <= 0.0:
		return
	var f := Config.fonte
	var largura := tela.x - 60
	var linhas := _quebra(fase.dica, f, 16, largura - 30)
	var alt := 16 + linhas.size() * 22
	var caixa := Rect2(30, est_y - 30 - alt, largura, alt)
	ci.draw_rect(caixa, Color(0.93, 0.92, 0.86, 0.92 * _dica_alfa))
	ci.draw_rect(Rect2(caixa.position, Vector2(6, caixa.size.y)), Color(0.82, 0.24, 0.24, _dica_alfa))
	for k in linhas.size():
		ci.draw_string(f, caixa.position + Vector2(18, 26 + k * 22), linhas[k], HORIZONTAL_ALIGNMENT_LEFT, -1, 16, Color(0.1, 0.1, 0.12, _dica_alfa))


func _quebra(txt: String, f: Font, tam: int, largura: float) -> PackedStringArray:
	var linhas := PackedStringArray()
	var atual := ""
	for palavra in txt.split(" "):
		var teste := palavra if atual == "" else atual + " " + palavra
		if f.get_string_size(teste, HORIZONTAL_ALIGNMENT_LEFT, -1, tam).x > largura and atual != "":
			linhas.append(atual)
			atual = palavra
		else:
			atual = teste
	if atual != "":
		linhas.append(atual)
	return linhas
