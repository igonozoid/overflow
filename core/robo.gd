class_name Robo
extends RefCounted
## Robô que joga uma fase sozinho para medir a dificuldade.
## "aleatorio" escolhe qualquer coluna; "atento" prefere cubículos que já
## têm trabalho, como um jogador prestando atenção.

static func jogar(base: Regras, rng: RandomNumberGenerator, estrategia: String = "aleatorio") -> Dictionary:
	var r := base.copia()
	var jogadas := 0
	while true:
		r.resolver_instantaneo()
		if r.venceu():
			return {"venceu": true, "jogadas": jogadas}
		if r.sem_saida():
			return {"venceu": false, "jogadas": jogadas}
		var opcoes: Array[int] = []
		for c in r.colunas.size():
			if r.pode_despachar(c):
				opcoes.append(c)
		if opcoes.is_empty():
			return {"venceu": false, "jogadas": jogadas}
		var escolha := opcoes[rng.randi() % opcoes.size()]
		if estrategia == "atento":
			var boas: Array[int] = []
			for c in opcoes:
				var cor := int(r.colunas[c][0]["cor"])
				if not r._borda[cor].is_empty():
					boas.append(c)
			if not boas.is_empty():
				escolha = boas[rng.randi() % boas.size()]
		r.despachar(escolha)
		jogadas += 1
	return {}


## Taxa de vitória (0 a 1) em `n` partidas.
static func taxa(base: Regras, n: int, semente: int, estrategia: String) -> float:
	var rng := RandomNumberGenerator.new()
	rng.seed = semente
	var v := 0
	for k in n:
		if jogar(base, rng, estrategia)["venceu"]:
			v += 1
	return float(v) / float(maxi(1, n))
