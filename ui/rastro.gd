extends CanvasLayer
## Rastro do toque: um anel de luz ao tocar e faíscas finas ao arrastar o dedo.
## Fica por cima de tudo e não consome o toque.

var _camada: Node2D
var _ultimo := Vector2.INF


func _ready() -> void:
	layer = 40
	process_mode = Node.PROCESS_MODE_ALWAYS
	_camada = Node2D.new()
	_camada.material = Fx.material_aditivo()
	add_child(_camada)


func _input(e: InputEvent) -> void:
	if not Config.efeitos_tela:
		return
	if e is InputEventScreenTouch and e.pressed:
		_ultimo = e.position
		Fx.explosao(_camada, e.position, Color(0.56, 0.85, 0.76, 0.9), 10, 90.0, 0.35, Vector2.ZERO, 2.2, Vector2(0, -1), 180.0, true)
		_anel(e.position)
	elif e is InputEventScreenDrag:
		if _ultimo == Vector2.INF or e.position.distance_to(_ultimo) > 14.0:
			_ultimo = e.position
			Fx.explosao(_camada, e.position, Color(0.56, 0.85, 0.76, 0.7), 3, 25.0, 0.45, Vector2(0, 30), 1.6, Vector2(0, -1), 180.0, true)


func _anel(p: Vector2) -> void:
	var anel := Node2D.new()
	anel.position = p
	var raio := [6.0]
	anel.draw.connect(func(): anel.draw_arc(Vector2.ZERO, raio[0], 0.0, TAU, 24, Color(0.56, 0.85, 0.76, 1.0 - raio[0] / 40.0), 2.0))
	_camada.add_child(anel)
	var t := anel.create_tween()
	t.tween_method(func(v): raio[0] = v; anel.queue_redraw(), 6.0, 38.0, 0.3)
	t.tween_callback(anel.queue_free)
