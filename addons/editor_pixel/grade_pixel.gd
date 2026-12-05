class_name GradePixel
extends Control
## Grade de pintura de pixel art, reutilizável em qualquer projeto Godot 4.
## Não depende de nada do jogo: recebe a paleta (cores), pinta com toque ou
## mouse e exporta como linhas de letras (formato de fase em texto) ou PNG.
##
## Uso básico:
##   var g := GradePixel.new()
##   g.paleta = [Color.RED, Color.BLUE]
##   g.nova(16, 16)
##   add_child(g)
##   g.ferramenta = "balde"; g.cor_atual = 1
##   var linhas := g.para_linhas("rb")     # ["..rr..", ...]
##   g.para_imagem(8).save_png("user://x.png")
## Para desenhar cada célula do seu jeito, passe `desenha_celula`:
##   func(ci: CanvasItem, r: Rect2, indice_cor: int) -> void

signal mudou

var paleta: Array = [Color.WHITE]
var largura := 16
var altura := 16
var celulas := PackedInt32Array()   # índice na paleta, ou -1 para vazio
var cor_atual := 0
## "pincel", "borracha", "balde" ou "conta_gotas".
var ferramenta := "pincel"
var desenha_celula: Callable
var cor_fundo := Color("1a1f29")
var guia_a_cada := 4

var _desfazer: Array = []
var _pintando := false


func _ready() -> void:
	if celulas.is_empty():
		nova(largura, altura)
	mouse_filter = Control.MOUSE_FILTER_STOP


func nova(w: int, h: int) -> void:
	largura = w
	altura = h
	celulas = PackedInt32Array()
	celulas.resize(w * h)
	celulas.fill(-1)
	_muda()


func redimensiona(w: int, h: int) -> void:
	guarda()
	var velha := celulas.duplicate()
	var vw := largura
	var vh := altura
	largura = w
	altura = h
	celulas = PackedInt32Array()
	celulas.resize(w * h)
	celulas.fill(-1)
	for y in mini(h, vh):
		for x in mini(w, vw):
			celulas[y * w + x] = velha[y * vw + x]
	_muda()


func limpar() -> void:
	guarda()
	celulas.fill(-1)
	_muda()


## Copia a metade esquerda para a direita.
func espelhar() -> void:
	guarda()
	for y in altura:
		for x in largura / 2:
			celulas[y * largura + largura - 1 - x] = celulas[y * largura + x]
	_muda()


func guarda() -> void:
	_desfazer.append([largura, altura, celulas.duplicate()])
	if _desfazer.size() > 50:
		_desfazer.pop_front()


func desfazer() -> void:
	if _desfazer.is_empty():
		return
	var e: Array = _desfazer.pop_back()
	largura = e[0]
	altura = e[1]
	celulas = e[2]
	_muda()


## Linhas de texto: "." para vazio e a letra `letras[i]` para a cor i.
func para_linhas(letras: String) -> Array:
	var r: Array = []
	for y in altura:
		var l := ""
		for x in largura:
			var c := celulas[y * largura + x]
			l += "." if c < 0 else letras[c]
		r.append(l)
	return r


func de_linhas(linhas: Array, letras: String) -> void:
	guarda()
	altura = linhas.size()
	largura = 0
	for l in linhas:
		largura = maxi(largura, str(l).length())
	celulas = PackedInt32Array()
	celulas.resize(largura * altura)
	celulas.fill(-1)
	for y in altura:
		var l := str(linhas[y])
		for x in l.length():
			celulas[y * largura + x] = letras.find(l[x])
	_muda()


func para_imagem(escala: int = 1) -> Image:
	var img := Image.create(largura * escala, altura * escala, false, Image.FORMAT_RGBA8)
	img.fill(Color(0, 0, 0, 0))
	for y in altura:
		for x in largura:
			var c := celulas[y * largura + x]
			if c >= 0:
				img.fill_rect(Rect2i(x * escala, y * escala, escala, escala), paleta[c])
	return img


func contagem() -> Dictionary:
	var r := {}
	for c in celulas:
		if c >= 0:
			r[c] = int(r.get(c, 0)) + 1
	return r


# ------------------------------------------------------------- desenho e toque

func area() -> Rect2:
	var lado := minf(size.x / largura, size.y / altura)
	var tam := Vector2(largura, altura) * lado
	return Rect2((size - tam) * 0.5, tam)


func celula_em(p: Vector2) -> int:
	var a := area()
	if not a.has_point(p):
		return -1
	var lado := a.size.x / largura
	return int((p.y - a.position.y) / lado) * largura + int((p.x - a.position.x) / lado)


func _gui_input(e: InputEvent) -> void:
	var pos: Vector2
	var apertou := false
	if e is InputEventScreenTouch:
		pos = e.position
		apertou = e.pressed
		if not e.pressed:
			_pintando = false
			return
	elif e is InputEventScreenDrag:
		pos = e.position
	else:
		return
	accept_event()
	var i := celula_em(pos)
	if i < 0:
		return
	if apertou:
		if ferramenta == "conta_gotas":
			if celulas[i] >= 0:
				cor_atual = celulas[i]
				ferramenta = "pincel"
				_muda()
			return
		guarda()
		_pintando = true
		if ferramenta == "balde":
			_balde(i)
			_muda()
			return
	if not _pintando or ferramenta == "balde":
		return
	var nova_cor := -1 if ferramenta == "borracha" else cor_atual
	if celulas[i] != nova_cor:
		celulas[i] = nova_cor
		_muda()


func _balde(i: int) -> void:
	var alvo := celulas[i]
	var nova_cor := -1 if ferramenta == "borracha" else cor_atual
	if alvo == nova_cor:
		return
	var fila: Array[int] = [i]
	while not fila.is_empty():
		var c: int = fila.pop_back()
		if celulas[c] != alvo:
			continue
		celulas[c] = nova_cor
		var x := c % largura
		var y := c / largura
		if x > 0: fila.append(c - 1)
		if x < largura - 1: fila.append(c + 1)
		if y > 0: fila.append(c - largura)
		if y < altura - 1: fila.append(c + largura)


func _draw() -> void:
	var a := area()
	var lado := a.size.x / largura
	draw_rect(a.grow(4), cor_fundo)
	for y in altura:
		for x in largura:
			var r := Rect2(a.position + Vector2(x, y) * lado, Vector2(lado, lado))
			var c := celulas[y * largura + x]
			if c < 0:
				draw_rect(r.grow(-lado * 0.45), Color(1, 1, 1, 0.08))
			elif desenha_celula.is_valid():
				desenha_celula.call(self, r.grow(-0.5), c)
			else:
				draw_rect(r.grow(-0.5), paleta[c])
	if guia_a_cada > 0:
		for x in range(0, largura + 1, guia_a_cada):
			draw_line(a.position + Vector2(x * lado, 0), a.position + Vector2(x * lado, a.size.y), Color(1, 1, 1, 0.06), 1.0)
		for y in range(0, altura + 1, guia_a_cada):
			draw_line(a.position + Vector2(0, y * lado), a.position + Vector2(a.size.x, y * lado), Color(1, 1, 1, 0.06), 1.0)


func _muda() -> void:
	queue_redraw()
	mudou.emit()
