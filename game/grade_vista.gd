extends Node2D
## Desenha o arquivo (a grade de blocos). Só redesenha quando algo muda.

var fase: Fase
var regras: Regras
var origem := Vector2.ZERO
var cel := 20.0


func _draw() -> void:
	if regras == null:
		return
	var tam := Vector2(regras.largura, regras.altura) * cel
	var quadro := Rect2(origem, tam).grow(10)
	# Prancheta de fundo, com moldura de metal.
	draw_rect(quadro.grow(4), Color("0b0d12"))
	draw_rect(quadro, Color("1a1f29"))
	draw_rect(Rect2(quadro.position, Vector2(quadro.size.x, 2)), Color("3b4454"))
	for y in regras.altura:
		for x in regras.largura:
			var p := origem + Vector2(x, y) * cel
			var c := regras.celulas[y * regras.largura + x]
			if c < 0:
				draw_rect(Rect2(p + Vector2(cel * 0.45, cel * 0.45), Vector2(cel * 0.1, cel * 0.1)).abs(), Color(1, 1, 1, 0.05))
				continue
			Desenho.bloco(self, Rect2(p, Vector2(cel, cel)).grow(-maxf(0.0, cel * 0.03)), regras.cores[c], Config.simbolos)
