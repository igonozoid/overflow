extends Node2D
## Uma fase em andamento: o arquivo em cima, a esteira de pendências no meio
## e as colunas de cubículos embaixo. As regras ficam em Regras; aqui só
## ficam o tempo, o toque, os funcionários andando e o desenho.

signal terminou(venceu: bool)
signal pediu_menu
signal pediu_reinicio

const INTERVALO_SAIDA := 0.07
const TEMPO_VOO := 0.2
const GradeVista := preload("res://game/grade_vista.gd")
const Fundo := preload("res://gfx/fundo.gd")
const PosProcesso := preload("res://gfx/pos_processo.gd")
const Pausa := preload("res://ui/pausa.gd")

var fase: Fase
var numero := 1
var r: Regras

var tela := Vector2(540, 960)
var origem := Vector2.ZERO
var cel := 20.0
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
	_pos = PosProcesso.new()
	add_child(_pos)
	_monta_hud()
	_layout()
	get_viewport().size_changed.connect(_layout)


func _layout() -> void:
	tela = get_viewport_rect().size
	var w := tela.x
	var h := tela.y
	col_y = h - 196.0
	est_y = col_y - 108.0
	_fundo.tamanho = tela
	_fundo.piso_y = est_y - 22.0
	var area := Rect2(20, 104, w - 40, est_y - 104 - 46)
	cel = floorf(minf(minf(area.size.x / r.largura, area.size.y / r.altura), 40.0))
	tam_func = clampf(cel * 1.1, 16.0, 34.0)
	origem = area.get_center() - Vector2(r.largura, r.altura) * cel * 0.5
	origem = origem.floor()
	_grade.fase = fase
	_grade.regras = r
	_grade.origem = origem
	_grade.cel = cel
	_grade.queue_redraw()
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


func _monta_hud() -> void:
	_hud = CanvasLayer.new()
	_hud.layer = 3
	add_child(_hud)
	var b := Tema.botao("II", 64, 24)
	b.custom_minimum_size = Vector2(64, 56)
	b.position = Vector2(get_viewport_rect().size.x - 78, 18)
	b.pressed.connect(_pausar)
	_hud.add_child(b)


# ------------------------------------------------------------- tempo

func _process(delta: float) -> void:
	_tempo += delta
	if _segurando:
		_tempo_segurando += delta
	var alvo := 2.6 if (_segurando and _tempo_segurando > 0.22 and not fim) else 1.0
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
			"volta": false, "carga": "", "passo": randf() * TAU, "pos": pts[0], "dir": 1.0,
		})


func _anda(dt: float) -> void:
	var rapidez := maxf(150.0, cel * 8.0) * dt
	for t in trabalhadores.duplicate():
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


func _chegou(t: Dictionary) -> void:
	if not t["volta"]:
		var i: int = t["alvo"]
		r.coletar(i)
		_grade.queue_redraw()
		var centro := origem + Vector2(i % r.largura + 0.5, i / r.largura + 0.5) * cel
		Fx.farelo(_particulas, centro, t["depto"], cel)
		if _som_coleta <= 0.0:
			Som.tocar("coleta", -4.0, randf_range(0.85, 1.25))
			_som_coleta = 0.045
		t["carga"] = t["depto"]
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
		Config.vibra(30)
	else:
		Som.tocar("overflow")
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
			else:
				_segurando = true
				_tempo_segurando = 0.0
		else:
			_segurando = false


func _coluna_em(p: Vector2) -> int:
	for c in rect_colunas.size():
		var rc := rect_colunas[c]
		var area := Rect2(rc.position - Vector2(7, 10), Vector2(rc.size.x + 14, tela.y - rc.position.y + 10))
		if area.has_point(p):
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


func _pausar() -> void:
	if fim:
		return
	var p := Pausa.new()
	p.reiniciar.connect(func(): pediu_reinicio.emit())
	p.menu.connect(func(): pediu_menu.emit())
	p.mudou.connect(_grade.queue_redraw)
	add_child(p)


# ------------------------------------------------------------- desenho

func _draw() -> void:
	draw_set_transform(_sacode())
	_desenha_topo()
	_desenha_esteira()
	_desenha_colunas()
	_desenha_dica()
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
		Desenho.funcionario(a, t["pos"], tam_func, t["depto"], t["passo"], t["dir"], t["carga"])
	for voo in _voos:
		var de: Rect2 = voo["de"]
		var para: Rect2 = rect_vagas[voo["vaga"]]
		var k := ease(clampf(voo["t"], 0.0, 1.0), -2.0)
		var rr := Rect2(de.position.lerp(para.position, k) + Vector2(0, -sin(k * PI) * 40.0), de.size.lerp(para.size, k))
		Desenho.cubiculo(a, rr, voo["depto"], voo["n"], Config.fonte, 0.5)
	a.draw_set_transform(Vector2.ZERO)


func _desenha_topo() -> void:
	var f := Config.fonte
	draw_rect(Rect2(0, 0, tela.x, 92), Color(0.03, 0.035, 0.05, 0.88))
	draw_rect(Rect2(0, 92, tela.x, 2), Color("2d3442"))
	draw_string(f, Vector2(20, 38), "ANDAR %d" % fase.andar, HORIZONTAL_ALIGNMENT_LEFT, -1, 18, Color("8fd9c2"))
	draw_string(Config.fonte_titulo, Vector2(20, 70), "FASE %d" % numero, HORIZONTAL_ALIGNMENT_LEFT, -1, 26, Color("e9e6df"))
	draw_string(f, Vector2(150, 70), fase.titulo.to_upper(), HORIZONTAL_ALIGNMENT_LEFT, tela.x - 250, 16, Color("8a93a6"))
	# Barra de progresso do arquivo.
	var total := 0
	for g in fase.grade:
		if g >= 0:
			total += 1
	var feito := 1.0 - float(r.restantes) / float(maxi(1, total))
	var barra := Rect2(150, 34, tela.x - 250, 10)
	draw_rect(barra, Color("1d222c"))
	draw_rect(Rect2(barra.position, Vector2(barra.size.x * feito, barra.size.y)), Color("8fd9c2"))
	if velocidade > 1.2:
		Desenho.texto(self, f, Vector2(tela.x * 0.5, est_y - 30), ">> ACELERADO", 16, Color("8fd9c2", 0.8))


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
			Desenho.texto(self, Config.fonte, vr.get_center(), "VAGA", 13, Color(1, 1, 1, 0.12), false)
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
			Desenho.texto(self, Config.fonte, rc.get_center(), "VAZIO", 13, Color(1, 1, 1, 0.15), false)
			continue
		# Os próximos cubículos aparecem atrás, como fichas empilhadas.
		var atras := mini(col.size() - 1, 3)
		for k in range(atras, 0, -1):
			var cx: Dictionary = col[k]
			var rr := Rect2(rc.position + Vector2(k * 5.0, rc.size.y - 10.0 + k * 22.0), Vector2(rc.size.x - k * 10.0, 26.0))
			var cor := Paleta.cor(r.cores[cx["cor"]]).darkened(0.25 + 0.12 * k)
			draw_rect(rr, Color("232833"))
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
		if not _despachou and c == 0 and numero == 1:
			_desenha_mao(rc.position + Vector2(rc.size.x + 6, 70 + sin(_tempo * 5.0) * 8.0))


func _desenha_mao(p: Vector2) -> void:
	draw_circle(p + Vector2(0, -26), 16 + sin(_tempo * 5.0) * 4.0, Color(1, 1, 1, 0.15), false, 2.0)
	draw_rect(Rect2(p + Vector2(-5, -24), Vector2(10, 26)), Color("e9e6df"))
	draw_rect(Rect2(p + Vector2(-9, -2), Vector2(22, 22)), Color("e9e6df"))
	draw_rect(Rect2(p + Vector2(-9, 16), Vector2(22, 6)), Color("1b1f2a"))


func _desenha_dica() -> void:
	if fase.dica == "" or _dica_alfa <= 0.0:
		return
	var f := Config.fonte
	var largura := tela.x - 60
	var linhas := _quebra(fase.dica, f, 16, largura - 30)
	var alt := 16 + linhas.size() * 22
	var caixa := Rect2(30, est_y - 40 - alt, largura, alt)
	draw_rect(caixa, Color(0.93, 0.92, 0.86, 0.92 * _dica_alfa))
	draw_rect(Rect2(caixa.position, Vector2(6, caixa.size.y)), Color(0.82, 0.24, 0.24, _dica_alfa))
	for k in linhas.size():
		draw_string(f, caixa.position + Vector2(18, 26 + k * 22), linhas[k], HORIZONTAL_ALIGNMENT_LEFT, -1, 16, Color(0.1, 0.1, 0.12, _dica_alfa))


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
