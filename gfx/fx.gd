class_name Fx
extends RefCounted
## Partículas simples (adaptado do fx.gd de IronVeil e Bathroom Mayhem):
## papel picado, faíscas e confete de memorando.

static func _rampa(c: Color) -> Gradient:
	var g := Gradient.new()
	g.set_color(0, c)
	g.set_color(1, Color(c, 0.0))
	return g


static func explosao(pai: Node, pos: Vector2, cor: Color, qtd: int = 12, vel: float = 120.0,
		vida: float = 0.45, grav: Vector2 = Vector2(0, 300), tam: float = 3.0,
		dir: Vector2 = Vector2(0, -1), abre: float = 180.0) -> void:
	if pai == null or not Config.efeitos_tela:
		return
	var p := CPUParticles2D.new()
	p.one_shot = true
	p.explosiveness = 0.95
	p.amount = maxi(1, qtd)
	p.lifetime = vida
	p.direction = dir
	p.spread = abre
	p.initial_velocity_min = vel * 0.35
	p.initial_velocity_max = vel
	p.gravity = grav
	p.damping_min = 20.0
	p.damping_max = 60.0
	p.angular_velocity_min = -360.0
	p.angular_velocity_max = 360.0
	p.scale_amount_min = tam * 0.6
	p.scale_amount_max = tam
	p.color_ramp = _rampa(cor)
	p.position = pos
	p.z_index = 20
	pai.add_child(p)
	p.emitting = true
	p.finished.connect(p.queue_free)


## Bloco arrancado da grade: farelos da cor e lascas de papel.
static func farelo(pai: Node, pos: Vector2, depto: String, tam: float) -> void:
	explosao(pai, pos, Paleta.clara(depto), 6, 70.0, 0.35, Vector2(0, 220), maxf(1.5, tam * 0.16))
	explosao(pai, pos, Color(0.93, 0.92, 0.88, 0.8), 3, 50.0, 0.4, Vector2(0, 160), maxf(1.0, tam * 0.1))


## Cubículo esvaziado: estalo de papel.
static func carimbo(pai: Node, pos: Vector2, depto: String) -> void:
	explosao(pai, pos, Paleta.cor(depto), 14, 160.0, 0.5, Vector2(0, 260), 3.5)
	explosao(pai, pos, Color(1, 1, 1, 0.9), 6, 90.0, 0.3, Vector2.ZERO, 2.5)


## Fim de fase: chuva de memorandos.
static func memorandos(pai: Node, largura: float) -> void:
	for k in 5:
		explosao(pai, Vector2(largura * (0.1 + 0.2 * k), -10), Color(0.95, 0.94, 0.9, 0.95), 14, 120.0, 2.2,
				Vector2(0, 160), 5.0, Vector2(0, 1), 50.0)
