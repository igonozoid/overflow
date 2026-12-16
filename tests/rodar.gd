extends SceneTree
## Testes das regras. Uso: godot --headless --path . -s tests/rodar.gd

var falhas := 0


func _init() -> void:
	_teste_alcance()
	_teste_bolsao_fechado()
	_teste_vitoria()
	_teste_overflow()
	_teste_vantagens()
	_teste_fases()
	_teste_fabrica()
	_teste_traducoes()
	print("FALHAS: %d" % falhas if falhas else "Todos os testes passaram.")
	quit(1 if falhas else 0)


func _confere(ok: bool, msg: String) -> void:
	if not ok:
		falhas += 1
		printerr("FALHOU: " + msg)


func _grade(linhas: Array, letras: String) -> Array:
	var g := PackedInt32Array()
	for l in linhas:
		for ch in l:
			g.append(letras.find(ch))
	return [linhas[0].length(), linhas.size(), g]


func _teste_alcance() -> void:
	var d := _grade(["aaa", "aba", "aaa"], "ab")
	var r := Regras.new(d[0], d[1], d[2], ["rh", "ti"], [], 5)
	_confere(r.alcancavel(0), "canto alcançável")
	_confere(not r.alcancavel(4), "centro coberto não é alcançável")
	r.coletar(1)
	_confere(r.alcancavel(4), "centro fica alcançável depois de abrir em cima")


func _teste_bolsao_fechado() -> void:
	# O vazio do meio está fechado: o bloco b só abre quando o anel abre.
	var d := _grade(["aaaaa", "a...a", "a.b.a", "a...a", "aaaaa"], "ab")
	var r := Regras.new(d[0], d[1], d[2], ["rh", "ti"], [], 5)
	_confere(not r.alcancavel(12), "bloco dentro de bolsão fechado não é alcançável")
	r.coletar(r.idx(2, 0))
	_confere(r.alcancavel(12), "bolsão aberto expõe o bloco")


func _teste_vitoria() -> void:
	var d := _grade(["ab", "ab"], "ab")
	var cols := [[{"cor": 0, "qtd": 2}], [{"cor": 1, "qtd": 2}]]
	var r := Regras.new(d[0], d[1], d[2], ["rh", "ti"], cols, 2)
	r.despachar(0)
	r.despachar(1)
	r.resolver_instantaneo()
	_confere(r.venceu(), "despachar tudo vence")
	_confere(r.vaga_livre() == 0, "vagas liberadas no fim")


func _teste_overflow() -> void:
	# b está coberto por a; com 1 vaga, despachar b primeiro trava.
	var d := _grade(["aaa", "aba", "aaa"], "ab")
	var cols := [[{"cor": 1, "qtd": 1}], [{"cor": 0, "qtd": 8}]]
	var r := Regras.new(d[0], d[1], d[2], ["rh", "ti"], cols, 1)
	r.despachar(0)
	r.resolver_instantaneo()
	_confere(r.sem_saida(), "esteira cheia sem trabalho é overflow")
	var r2 := Regras.new(d[0], d[1], d[2], ["rh", "ti"], cols, 1)
	r2.despachar(1)
	r2.resolver_instantaneo()
	_confere(not r2.sem_saida(), "ordem certa não trava")
	r2.despachar(0)
	r2.resolver_instantaneo()
	_confere(r2.venceu(), "ordem certa vence")


func _teste_vantagens() -> void:
	var d := _grade(["aaa", "aba", "aaa"], "ab")
	var cols := [[{"cor": 1, "qtd": 1}], [{"cor": 0, "qtd": 8}]]
	var r := Regras.new(d[0], d[1], d[2], ["rh", "ti"], cols, 1)
	r.despachar(0)
	r.resolver_instantaneo()
	_confere(r.sem_saida(), "travou antes da vantagem")
	var livres := r.arquivar_parados()
	_confere(livres.size() == 1 and not r.sem_saida(), "Arquivo Morto libera a vaga")
	r.despachar(1)
	r.resolver_instantaneo()
	r.despachar(0)
	r.resolver_instantaneo()
	_confere(r.venceu(), "depois do Arquivo Morto dá para vencer")
	var r2 := Regras.new(d[0], d[1], d[2], ["rh", "ti"], cols, 1)
	r2.despachar(0)
	r2.resolver_instantaneo()
	r2.adicionar_vaga()
	r2.despachar(1)
	r2.resolver_instantaneo()
	_confere(r2.venceu(), "Temporário (+1 vaga) destrava")
	var f := Fase.carregar("f010.json")
	var r3 := f.regras()
	var rng := RandomNumberGenerator.new()
	rng.seed = 1
	_confere(r3.reestruturar(rng), "Reestruturação acha ordem com saída")


func _teste_fases() -> void:
	var lista := Fase.lista()
	_confere(lista.size() >= 10, "há pelo menos 10 fases")
	for arq in lista:
		var f := Fase.carregar(arq)
		_confere(f != null, arq + " carrega")
		if f == null:
			continue
		var e := f.consistente()
		_confere(e == "", e)
		var r := f.regras()
		# A ordem gerada sempre tem saída: o robô atento precisa vencer alguma vez.
		_confere(Robo.taxa(r, 60, 3, "atento") > 0.0, arq + " tem solução")


func _teste_fabrica() -> void:
	for i in [50, 124, 499, 777, 999]:
		var a := Fabrica.criar(i)
		var b := Fabrica.criar(i)
		_confere(a.consistente() == "", "fábrica %d consistente: %s" % [i, a.consistente()])
		_confere(a.grade == b.grade and a.n_vagas == b.n_vagas, "fábrica %d é sempre igual" % i)
		_confere(Robo.taxa(a.regras(), 20, 1, "atento") > 0.0, "fábrica %d tem solução" % i)
	_confere(Fabrica.criar(999).andar == 0, "a fase 1000 fica no térreo")
	_confere(Fabrica.criar(1000).andar == -1, "depois do térreo vem o 1º subsolo")
	_confere(Fabrica.criar(Fabrica.TOTAL - 1).andar == -20, "a última fase fica no 20º subsolo")
	for i in [1000, 1137, 1299, 1499]:
		var s := Fabrica.criar(i)
		_confere(s.consistente() == "", "subsolo %d consistente: %s" % [i, s.consistente()])
		_confere(Robo.taxa(s.regras(), 20, 1, "atento") > 0.0, "subsolo %d tem solução" % i)
	# O 13 não existe: nem fase 13, nem 13º andar.
	for i in Fabrica.TOTAL:
		if Fase.numero_exibido(i) == 13 or Fase.andar_de(i) == 13:
			_confere(false, "o 13 apareceu no índice %d" % i)
			break


func _teste_traducoes() -> void:
	# Todo texto com tr() precisa existir em todos os idiomas (tools/checar_traducoes.py).
	var saida: Array = []
	var codigo := OS.execute("python3", [ProjectSettings.globalize_path("res://tools/checar_traducoes.py")], saida, true)
	_confere(codigo == 0, "traduções completas:\n" + "\n".join(saida))
