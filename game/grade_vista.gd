extends Node2D
## Desenha o arquivo (a grade de blocos). Só redesenha quando algo muda, e em
## faixas: arrancar um bloco redesenha só a faixa de linhas dele, não a grade
## inteira (com 30 funcionários e desenhos grandes, isso pesava no celular).

const LINHAS_POR_FAIXA := 4

var fase: Fase
var regras: Regras
var origem := Vector2.ZERO
var cel := 20.0
## Moldura fixa da prancheta (definida pelo jogo). Vazia = abraça o desenho.
var quadro := Rect2()
var _faixas: Array[Node2D] = []


## Monta as faixas para a grade atual e desenha tudo.
func tudo() -> void:
	if regras == null:
		return
	var n := ceili(float(regras.altura) / LINHAS_POR_FAIXA)
	while _faixas.size() < n:
		var f := Node2D.new()
		var k := _faixas.size()
		f.draw.connect(func(): _desenha_faixa(f, k))
		add_child(f)
		_faixas.append(f)
	for k in _faixas.size():
		_faixas[k].visible = k < n
		_faixas[k].queue_redraw()
	queue_redraw()


## Redesenha só a faixa da célula i.
func celula(i: int) -> void:
	if regras == null:
		return
	var k := (i / regras.largura) / LINHAS_POR_FAIXA
	if k < _faixas.size():
		_faixas[k].queue_redraw()


func _draw() -> void:
	if regras == null:
		return
	var q := quadro
	if q.size == Vector2.ZERO:
		q = Rect2(origem, Vector2(regras.largura, regras.altura) * cel).grow(10)
	# Prancheta de fundo, com moldura de metal.
	draw_rect(q.grow(4), Color("0b0d12"))
	draw_rect(q, Color("1a1f29"))
	draw_rect(Rect2(q.position, Vector2(q.size.x, 2)), Color("3b4454"))


func _desenha_faixa(ci: Node2D, k: int) -> void:
	if regras == null:
		return
	var simbolos := Config.simbolos
	var vazio := Color(1, 1, 1, 0.05)
	var borda := maxf(0.0, cel * 0.03)
	for y in range(k * LINHAS_POR_FAIXA, mini(regras.altura, (k + 1) * LINHAS_POR_FAIXA)):
		for x in regras.largura:
			var p := origem + Vector2(x, y) * cel
			var c := regras.celulas[y * regras.largura + x]
			if c < 0:
				ci.draw_rect(Rect2(p + Vector2(cel * 0.45, cel * 0.45), Vector2(cel * 0.1, cel * 0.1)).abs(), vazio)
				continue
			Desenho.bloco(ci, Rect2(p, Vector2(cel, cel)).grow(-borda), regras.cores[c], simbolos)
