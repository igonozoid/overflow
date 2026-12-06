class_name Gerador
extends RefCounted
## Monta as colunas de cubículos de uma fase a partir do desenho.
##
## Simula a desmontagem da imagem: escolhe uma cor que tem blocos alcançáveis,
## coleta um punhado deles e isso vira um cubículo. A sequência resultante é
## sempre uma solução. Depois os cubículos são distribuídos entre as colunas
## sem quebrar essa ordem dentro de cada coluna, então a fase sempre tem saída;
## a dificuldade vem de o jogador escolher a coluna errada antes da hora.

static func gerar(fase: Fase, semente: int, n_colunas: int, caixa_min: int, caixa_max: int, secretas: float = 0.0) -> Array:
	var rng := RandomNumberGenerator.new()
	rng.seed = semente
	var r := Regras.new(fase.largura, fase.altura, fase.grade, fase.deptos, [], 1)
	var sequencia: Array = []
	var ultima := -1
	while r.restantes > 0:
		var possiveis: Array[int] = []
		for c in r.cores.size():
			if not r._borda[c].is_empty():
				possiveis.append(c)
		if possiveis.is_empty():
			push_error("Gerador: imagem sem blocos alcançáveis em " + fase.id)
			break
		if possiveis.size() > 1 and possiveis.has(ultima):
			possiveis.erase(ultima)
		var cor := possiveis[rng.randi() % possiveis.size()]
		var alvo := rng.randi_range(caixa_min, caixa_max)
		if alvo == 13:
			alvo = 12  # o 13 não aparece no jogo
		var pegou := 0
		while pegou < alvo and not r._borda[cor].is_empty():
			var ks: Array = r._borda[cor].keys()
			r.coletar(int(ks[rng.randi() % ks.size()]))
			pegou += 1
		# Sobras pequenas da mesma cor se juntam ao cubículo anterior.
		if pegou < caixa_min and not sequencia.is_empty() and int(sequencia[-1]["cor"]) == cor:
			sequencia[-1]["qtd"] = int(sequencia[-1]["qtd"]) + pegou
		else:
			sequencia.append({"cor": cor, "qtd": pegou})
		ultima = cor
	var colunas: Array = []
	for k in n_colunas:
		colunas.append([])
	for cx in sequencia:
		# Prefere as colunas mais curtas, com um pouco de sorte no meio.
		var menor := 1 << 30
		for c in colunas:
			menor = mini(menor, c.size())
		var candidatas: Array[int] = []
		for k in n_colunas:
			if colunas[k].size() <= menor + 1:
				candidatas.append(k)
		colunas[candidatas[rng.randi() % candidatas.size()]].append(cx)
	# Volta para as letras do arquivo.
	var saida: Array = []
	for c in colunas:
		var col: Array = []
		for k in c.size():
			var cx: Dictionary = c[k]
			var item := {"cor": fase.letras[int(cx["cor"])], "qtd": int(cx["qtd"])}
			# Ficha sigilosa: a cor fica escondida enquanto o cubículo não chega à frente.
			if k > 0 and rng.randf() < secretas:
				item["secreta"] = true
			col.append(item)
		saida.append(col)
	return saida
