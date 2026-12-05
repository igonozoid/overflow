class_name Regras
extends RefCounted
## Regras puras de uma fase, sem nada de desenho. A cena do jogo e o robô
## validador usam esta mesma classe.
##
## O arquivo é uma grade de blocos coloridos. Um bloco é alcançável quando
## encosta na borda da grade ou num espaço vazio ligado ao lado de fora.
## Os cubículos ficam em colunas; só o da frente pode ser despachado.
## Despachar leva o cubículo para uma vaga livre da esteira. Dali, cada
## funcionário reserva um bloco alcançável da sua cor, coleta e volta.
## Esteira cheia e ninguém com trabalho possível é OVERFLOW.

var largura := 0
var altura := 0
## Cor de cada célula (índice em `cores`), ou -1 quando vazia.
var celulas := PackedInt32Array()
## Nome do departamento de cada índice de cor.
var cores: Array[String] = []
## Colunas de cubículos. Cada cubículo é {"cor": int, "qtd": int}; o índice 0 é a frente.
var colunas: Array = []
## Vagas da esteira. null ou {"cor", "restante", "fora", "total"}.
var vagas: Array = []

var restantes := 0
var _ar := PackedByteArray()
var _reservada := PackedByteArray()
## Para cada cor, as células dessa cor que estão alcançáveis agora (índice -> true).
var _borda: Array[Dictionary] = []


func _init(w: int = 0, h: int = 0, grade: PackedInt32Array = PackedInt32Array(),
		nomes_cores: Array[String] = [], cols: Array = [], n_vagas: int = 5) -> void:
	if w <= 0:
		return
	largura = w
	altura = h
	celulas = grade.duplicate()
	cores = nomes_cores.duplicate()
	colunas = []
	for c in cols:
		var col: Array = []
		for cx in c:
			col.append({"cor": int(cx["cor"]), "qtd": int(cx["qtd"]), "secreta": bool(cx.get("secreta", false))})
		colunas.append(col)
	vagas = []
	vagas.resize(n_vagas)
	_recalcula_tudo()


func copia() -> Regras:
	var r := Regras.new()
	r.largura = largura
	r.altura = altura
	r.celulas = celulas.duplicate()
	r.cores = cores.duplicate()
	r.colunas = colunas.duplicate(true)
	r.vagas = vagas.duplicate(true)
	r.restantes = restantes
	r._ar = _ar.duplicate()
	r._reservada = _reservada.duplicate()
	r._borda = []
	for d in _borda:
		r._borda.append(d.duplicate())
	return r


# ------------------------------------------------------------- consulta

func idx(x: int, y: int) -> int:
	return y * largura + x


func alcancavel(i: int) -> bool:
	var c := celulas[i]
	return c >= 0 and _borda[c].has(i)


func pode_despachar(col: int) -> bool:
	return col >= 0 and col < colunas.size() and not colunas[col].is_empty() and vaga_livre() >= 0


func vaga_livre() -> int:
	for v in vagas.size():
		if vagas[v] == null:
			return v
	return -1


func vagas_ocupadas() -> int:
	var n := 0
	for v in vagas:
		if v != null:
			n += 1
	return n


func em_transito() -> int:
	var n := 0
	for v in vagas:
		if v != null:
			n += int(v["fora"])
	return n


func tem_trabalho(v: int) -> bool:
	var s = vagas[v]
	if s == null or int(s["restante"]) <= 0:
		return false
	for i in _borda[int(s["cor"])]:
		if _reservada[i] == 0:
			return true
	return false


func venceu() -> bool:
	return restantes == 0 and em_transito() == 0


## Nada mais vai acontecer: ninguém tem trabalho, ninguém está fora e não há
## como despachar outro cubículo.
func sem_saida() -> bool:
	if restantes == 0 or em_transito() > 0:
		return false
	for v in vagas.size():
		if tem_trabalho(v):
			return false
	if vaga_livre() >= 0:
		for c in colunas:
			if not c.is_empty():
				return false
	return true


func total_da_cor(c: int) -> int:
	var n := 0
	for x in celulas:
		if x == c:
			n += 1
	return n


# ------------------------------------------------------------- ações

## Leva o cubículo da frente da coluna para uma vaga. Devolve a vaga ou -1.
func despachar(col: int) -> int:
	if not pode_despachar(col):
		return -1
	var v := vaga_livre()
	var cx: Dictionary = colunas[col].pop_front()
	vagas[v] = {"cor": cx["cor"], "restante": cx["qtd"], "fora": 0, "total": cx["qtd"]}
	return v


## Um funcionário da vaga reserva um bloco. `perto_x` escolhe, entre os
## alcançáveis, o mais baixo e mais próximo dessa coluna. Devolve a célula ou -1.
func reservar(v: int, perto_x: float = -1.0) -> int:
	var s = vagas[v]
	if s == null or int(s["restante"]) <= 0:
		return -1
	var melhor := -1
	var nota := INF
	for i in _borda[int(s["cor"])]:
		if _reservada[i] != 0:
			continue
		var y: int = i / largura
		var x: int = i % largura
		var n := float(altura - y) * 4.0
		if perto_x >= 0.0:
			n += absf(float(x) - perto_x)
		if n < nota:
			nota = n
			melhor = i
	if melhor < 0:
		return -1
	_reservada[melhor] = 1
	s["restante"] = int(s["restante"]) - 1
	s["fora"] = int(s["fora"]) + 1
	return melhor


## O funcionário chegou ao bloco e o tirou da grade.
func coletar(i: int) -> void:
	var c := celulas[i]
	if c < 0:
		return
	_borda[c].erase(i)
	celulas[i] = -1
	_reservada[i] = 0
	restantes -= 1
	_abre_ar(i)


## O funcionário voltou à vaga. Devolve true se o cubículo terminou e a vaga ficou livre.
func entregar(v: int) -> bool:
	var s = vagas[v]
	if s == null:
		return false
	s["fora"] = maxi(0, int(s["fora"]) - 1)
	if int(s["restante"]) <= 0 and int(s["fora"]) <= 0:
		vagas[v] = null
		return true
	return false


# ------------------------------------------------------------- vantagens

## Temporário: mais uma vaga na esteira.
func adicionar_vaga() -> int:
	vagas.append(null)
	return vagas.size() - 1


## Arquivo Morto: devolve às colunas os cubículos parados na esteira (sem
## trabalho e sem ninguém fora). Vão para o fim da coluna mais curta.
## Devolve as vagas liberadas.
func arquivar_parados() -> Array[int]:
	var livres: Array[int] = []
	for v in vagas.size():
		var s = vagas[v]
		if s == null or int(s["fora"]) > 0 or tem_trabalho(v):
			continue
		var menor := 0
		for c in colunas.size():
			if colunas[c].size() < colunas[menor].size():
				menor = c
		colunas[menor].append({"cor": int(s["cor"]), "qtd": int(s["restante"]), "secreta": false})
		vagas[v] = null
		livres.append(v)
	return livres


## Reestruturação: embaralha os cubículos das colunas. Tenta várias ordens e
## fica com a primeira em que o robô atento consegue vencer daqui.
func reestruturar(rng: RandomNumberGenerator) -> bool:
	var todos: Array = []
	var tamanhos: Array[int] = []
	for c in colunas:
		tamanhos.append(c.size())
		todos.append_array(c)
	if todos.size() < 2:
		return false
	var original := colunas.duplicate(true)
	for tentativa in 30:
		todos.shuffle()
		var k := 0
		for c in colunas.size():
			colunas[c] = todos.slice(k, k + tamanhos[c])
			k += tamanhos[c]
		# Na simulação, quem está fora volta a contar como trabalho a fazer.
		var teste := copia()
		teste._reservada.fill(0)
		for v in teste.vagas.size():
			if teste.vagas[v] != null:
				teste.vagas[v]["restante"] = int(teste.vagas[v]["restante"]) + int(teste.vagas[v]["fora"])
				teste.vagas[v]["fora"] = 0
		if Robo.jogar(teste, rng, "atento")["venceu"]:
			return true
	colunas = original
	return false


## Resolve na hora todo trabalho possível (robô e testes). Devolve blocos coletados.
func resolver_instantaneo() -> int:
	var total := 0
	var mudou := true
	while mudou:
		mudou = false
		for v in vagas.size():
			while true:
				var i := reservar(v)
				if i < 0:
					break
				coletar(i)
				entregar(v)
				total += 1
				mudou = true
			var s = vagas[v]
			if s != null and int(s["restante"]) <= 0 and int(s["fora"]) <= 0:
				vagas[v] = null
	return total


# ------------------------------------------------------------- ar e borda

func _recalcula_tudo() -> void:
	var n := largura * altura
	_ar = PackedByteArray()
	_ar.resize(n)
	_reservada = PackedByteArray()
	_reservada.resize(n)
	_borda = []
	for c in cores.size():
		_borda.append({})
	restantes = 0
	for i in n:
		if celulas[i] >= 0:
			restantes += 1
	# Vazios ligados à borda viram ar.
	var fila: Array[int] = []
	for i in n:
		if celulas[i] < 0 and _na_borda(i):
			_ar[i] = 1
			fila.append(i)
	_inunda(fila)
	for i in n:
		if celulas[i] >= 0 and (_na_borda(i) or _vizinho_de_ar(i)):
			_borda[celulas[i]][i] = true


func _na_borda(i: int) -> bool:
	var x: int = i % largura
	var y: int = i / largura
	return x == 0 or y == 0 or x == largura - 1 or y == altura - 1


func _vizinhos(i: int) -> Array[int]:
	var x: int = i % largura
	var y: int = i / largura
	var r: Array[int] = []
	if x > 0:
		r.append(i - 1)
	if x < largura - 1:
		r.append(i + 1)
	if y > 0:
		r.append(i - largura)
	if y < altura - 1:
		r.append(i + largura)
	return r


func _vizinho_de_ar(i: int) -> bool:
	for j in _vizinhos(i):
		if _ar[j] == 1:
			return true
	return false


## Espalha o ar a partir das células da fila, por vazios ainda fechados, e
## marca como alcançáveis os blocos que passam a encostar nele.
func _inunda(fila: Array[int]) -> void:
	var k := 0
	while k < fila.size():
		var i := fila[k]
		k += 1
		for j in _vizinhos(i):
			if _ar[j] == 1:
				continue
			if celulas[j] < 0:
				_ar[j] = 1
				fila.append(j)
			elif not _borda.is_empty():
				_borda[celulas[j]][j] = true


func _abre_ar(i: int) -> void:
	if _ar[i] == 1:
		return
	# Uma célula coletada estava sempre alcançável, logo vira ar.
	_ar[i] = 1
	_inunda([i])
