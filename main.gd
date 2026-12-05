extends Node
## Fluxo do jogo: menu, fases em sequência e telas de fim.

const Menu := preload("res://ui/menu.gd")
const Jogo := preload("res://game/jogo.gd")
const Resultado := preload("res://ui/resultado.gd")

var fases: PackedStringArray
var _tela: Node
var _resultado: CanvasLayer


func _ready() -> void:
	fases = Fase.lista()
	_menu()


func _troca(novo: Node) -> void:
	get_tree().paused = false
	if _resultado:
		_resultado.queue_free()
		_resultado = null
	if _tela:
		_tela.queue_free()
	_tela = novo
	add_child(novo)


func _menu() -> void:
	var m := Menu.new()
	m.total_fases = fases.size()
	m.jogar.connect(func(): _jogar(mini(Config.fase, fases.size() - 1)))
	_troca(m)


func _jogar(i: int) -> void:
	var f := Fase.carregar(fases[i])
	var j := Jogo.new()
	j.iniciar(f, i + 1)
	j.terminou.connect(func(venceu): _fim(i, f, venceu))
	j.pediu_menu.connect(_menu)
	j.pediu_reinicio.connect(func(): _jogar(i))
	_troca(j)


func _fim(i: int, f: Fase, venceu: bool) -> void:
	if venceu:
		Config.fase = maxi(Config.fase, i + 1)
		Config.arquiva_prova(f.id)
		Config.salva()
	var r := Resultado.new()
	r.venceu = venceu
	r.fase = f
	r.ultima = i >= fases.size() - 1
	r.seguir.connect(func(): _menu() if r.ultima else _jogar(i + 1))
	r.repetir.connect(func(): _jogar(i))
	r.menu.connect(_menu)
	_resultado = r
	add_child(r)
