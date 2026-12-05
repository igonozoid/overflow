extends Node2D
## O prédio inteiro, com o andar atual e o caminho até o subsolo.

signal voltar

const Predio := preload("res://gfx/predio.gd")
const PosProcesso := preload("res://gfx/pos_processo.gd")
const Menu := preload("res://ui/menu.gd")


func _ready() -> void:
	var tela := get_viewport_rect().size
	var p := Predio.new()
	p.area = Rect2(0, 90, tela.x, tela.y - 90 - 100)
	p.indice_fase = Config.fase
	add_child(p)
	add_child(PosProcesso.new())
	var ui := CanvasLayer.new()
	ui.layer = 3
	add_child(ui)
	var titulo := Tema.rotulo(tr("TORRE CENTRAL"), 30, Color("8fd9c2"), Config.fonte_titulo)
	var seguro := Config.margens_seguras(get_viewport())
	titulo.position = Vector2(0, 18 + seguro.x)
	titulo.size = Vector2(tela.x, 40)
	ui.add_child(titulo)
	var sub := Tema.rotulo(tr("40 andares acima da rua. 13 abaixo. Você desce."), 15, Color("8a93a6"))
	sub.position = Vector2(20, 56 + seguro.x)
	sub.size = Vector2(tela.x - 40, 30)
	ui.add_child(sub)
	var saldo := Node2D.new()
	saldo.draw.connect(func(): Menu._desenha_clipes(saldo, Vector2(tela.x - 24, 34 + Config.margens_seguras(get_viewport()).x)))
	ui.add_child(saldo)
	var b := Tema.botao(tr("VOLTAR"), 300, 20)
	b.position = Vector2(tela.x * 0.5 - 150, tela.y - 86 - Config.margens_seguras(get_viewport()).y - Anuncios.reserva())
	b.pressed.connect(func(): voltar.emit())
	ui.add_child(b)
