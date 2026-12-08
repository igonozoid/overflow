extends PointLight2D
## Luz 2D macia com textura radial gerada (adaptada de IronVeil e Bathroom
## Mayhem): tremulação de lâmpada velha, falhas e clarões de vida curta.

const SELF := preload("res://gfx/luz.gd")

static var _tex: GradientTexture2D = null

var flicker := 0.0
var base_energy := 1.0
var vida := -1.0
var vida_total := 1.0
var falha := 0.0
var t := 0.0
var _rng := RandomNumberGenerator.new()


static func textura() -> GradientTexture2D:
	if _tex == null:
		var g := Gradient.new()
		g.set_color(0, Color(1, 1, 1, 1))
		g.add_point(0.35, Color(1, 1, 1, 0.5))
		g.set_color(g.get_point_count() - 1, Color(1, 1, 1, 0))
		_tex = GradientTexture2D.new()
		_tex.gradient = g
		_tex.fill = GradientTexture2D.FILL_RADIAL
		_tex.fill_from = Vector2(0.5, 0.5)
		_tex.fill_to = Vector2(1.0, 0.5)
		_tex.width = 128
		_tex.height = 128
	return _tex


## `raio` em px. `dur` > 0 faz um clarão que apaga sozinho.
static func criar(pai: Node, pos: Vector2, cor: Color, raio: float, energia: float = 1.0,
		tremor: float = 0.0, dur: float = -1.0):
	if pai == null:
		return null
	var l = SELF.new()
	l.texture = textura()
	l.texture_scale = raio / 64.0
	l.color = cor
	l.energy = energia
	l.base_energy = energia
	l.flicker = tremor
	l.position = pos
	l.t = randf() * 10.0
	l._rng.randomize()
	if dur > 0.0:
		l.vida = dur
		l.vida_total = dur
	pai.add_child(l)
	return l


func _process(delta: float) -> void:
	t += delta
	if vida > 0.0:
		vida -= delta
		energy = base_energy * clampf(vida / vida_total, 0.0, 1.0)
		if vida <= 0.0:
			queue_free()
		return
	var e := base_energy
	if flicker > 0.0 and Config.luzes_piscando:
		e *= 1.0 - flicker * (0.5 + 0.5 * sin(t * 13.0) * sin(t * 7.3 + 1.0))
		# De vez em quando a lâmpada falha de verdade.
		if falha <= 0.0 and _rng.randf() < delta * 0.12:
			falha = _rng.randf_range(0.12, 0.45)
	if not Config.luzes_piscando:
		falha = 0.0
	if falha > 0.0:
		falha -= delta
		e *= 0.15 if fmod(falha * 25.0, 1.0) < 0.5 else 0.8
	energy = e
