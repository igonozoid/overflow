class_name Fx
extends RefCounted
## Partículas simples (adaptado do fx.gd de IronVeil e Bathroom Mayhem):
## papel picado, faíscas e confete de memorando.

static var _aditivo: CanvasItemMaterial
## Emissores vivos ao mesmo tempo. Com dezenas de funcionários arrancando
## blocos, cada arranque criava três nós de partículas; acima do teto, os
## efeitos pequenos são pulados (o olho não nota a diferença).
static var _vivos := 0
const TETO := 18


## Material que soma luz em vez de cobrir: brilhos, faíscas, cones de luz.
static func material_aditivo() -> CanvasItemMaterial:
	if _aditivo == null:
		_aditivo = CanvasItemMaterial.new()
		_aditivo.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
		_aditivo.light_mode = CanvasItemMaterial.LIGHT_MODE_UNSHADED
	return _aditivo


static func _rampa(c: Color) -> Gradient:
	var g := Gradient.new()
	g.set_color(0, c)
	g.set_color(1, Color(c, 0.0))
	return g


static func explosao(pai: Node, pos: Vector2, cor: Color, qtd: int = 12, vel: float = 120.0,
		vida: float = 0.45, grav: Vector2 = Vector2(0, 300), tam: float = 3.0,
		dir: Vector2 = Vector2(0, -1), abre: float = 180.0, aditivo: bool = false) -> void:
	if pai == null or not Config.efeitos_tela:
		return
	if _vivos >= TETO and qtd <= 8:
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
	if aditivo:
		p.material = material_aditivo()
	pai.add_child(p)
	p.emitting = true
	_vivos += 1
	p.finished.connect(p.queue_free)
	p.tree_exited.connect(func(): _vivos -= 1)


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


## Faíscas que acendem (camada de brilho): o arranque de um bloco.
static func faiscas(pai: Node, pos: Vector2, depto: String, tam: float) -> void:
	explosao(pai, pos, Paleta.clara(depto).lightened(0.3), 7, 110.0, 0.32, Vector2(0, 240), maxf(1.2, tam * 0.09),
			Vector2(0, -1), 180.0, true)


## Pulso de luz de um cubículo concluído (camada de brilho).
static func pulso(pai: Node, pos: Vector2, depto: String) -> void:
	explosao(pai, pos, Paleta.cor(depto).lightened(0.2), 24, 180.0, 0.6, Vector2(0, 60), 2.5, Vector2(0, -1), 180.0, true)


## Poeira no ar, iluminada pelas lâmpadas (camada de brilho), contínua.
static func poeira(pai: Node, area: Rect2) -> CPUParticles2D:
	var p := CPUParticles2D.new()
	p.amount = 46
	p.lifetime = 9.0
	p.preprocess = 9.0
	p.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	p.emission_rect_extents = area.size * 0.5
	p.position = area.get_center()
	p.direction = Vector2(0.3, 1)
	p.spread = 60.0
	p.gravity = Vector2(0, 2)
	p.initial_velocity_min = 2.0
	p.initial_velocity_max = 8.0
	p.scale_amount_min = 1.0
	p.scale_amount_max = 2.2
	var g := Gradient.new()
	g.set_color(0, Color(0.8, 0.9, 0.85, 0.0))
	g.add_point(0.3, Color(0.8, 0.9, 0.85, 0.18))
	g.set_color(g.get_point_count() - 1, Color(0.8, 0.9, 0.85, 0.0))
	p.color_ramp = g
	p.material = material_aditivo()
	pai.add_child(p)
	return p


## Poeira no chão quando alguém cai.
static func poeira_queda(pai: Node, pos: Vector2) -> void:
	explosao(pai, pos, Color(0.75, 0.75, 0.7, 0.6), 12, 70.0, 0.6, Vector2(0, -20), 4.0, Vector2(0, -1), 120.0)


## Neve caindo devagar (tema de Natal).
static func neve(pai: Node, area: Rect2) -> CPUParticles2D:
	var p := CPUParticles2D.new()
	p.amount = 60
	p.lifetime = 12.0
	p.preprocess = 12.0
	p.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	p.emission_rect_extents = area.size * 0.5
	p.position = area.get_center()
	p.direction = Vector2(0.2, 1)
	p.spread = 25.0
	p.gravity = Vector2(4, 18)
	p.initial_velocity_min = 25.0
	p.initial_velocity_max = 55.0
	p.scale_amount_min = 1.5
	p.scale_amount_max = 3.2
	p.color = Color(0.95, 0.97, 1.0, 0.75)
	p.z_index = 25
	pai.add_child(p)
	return p
