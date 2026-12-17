extends CanvasLayer
## Tela de fim de fase. Vitória mostra a prova arquivada; derrota é o OVERFLOW.

signal seguir
signal repetir
signal menu
signal continuar

const Foto := preload("res://ui/foto.gd")
const Menu := preload("res://ui/menu.gd")

var venceu := true
var fase: Fase
var ultima := false
var premio := 0
var _titulo: Label
var _t := 0.0


func _ready() -> void:
	layer = 7
	Som.abafar(true)
	tree_exiting.connect(func(): Som.abafar(false))
	var fundo := ColorRect.new()
	fundo.color = Color(0.02, 0.03, 0.05, 0.0)
	fundo.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(fundo)
	create_tween().tween_property(fundo, "color:a", 0.86, 0.35)
	var caixa := VBoxContainer.new()
	caixa.set_anchors_preset(Control.PRESET_FULL_RECT)
	caixa.offset_top = Anuncios.reserva() * 2.0
	caixa.alignment = BoxContainer.ALIGNMENT_CENTER
	caixa.add_theme_constant_override("separation", 16)
	fundo.add_child(caixa)
	if venceu:
		caixa.add_child(Tema.rotulo(tr("EXPEDIENTE CONCLUÍDO"), 30, Color("8fd9c2"), Config.fonte_titulo))
		var foto := Foto.new()
		foto.fase = fase
		foto.custom_minimum_size = Vector2(300, 340)
		foto.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
		caixa.add_child(foto)
		var leg := Tema.rotulo(fase.legenda, 17, Color("c9c4b8"))
		leg.custom_minimum_size = Vector2(440, 0)
		leg.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
		caixa.add_child(leg)
		if premio > 0:
			caixa.add_child(Tema.rotulo(tr("+%d clipes") % premio, 20, Color("e8c76a"), Config.fonte_titulo))
		var video := Tema.botao(tr("ASSISTIR VÍDEO · +%d CLIPES") % Config.PREMIO_VIDEO, 380, 16)
		video.custom_minimum_size.y = 48
		video.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
		video.add_theme_color_override("font_color", Color("e8c76a"))
		video.pressed.connect(func(): Anuncios.video(func(ok):
			if ok:
				Config.clipes += Config.PREMIO_VIDEO
				Config.salva()
				Som.tocar("livre", -4.0)
				video.disabled = true
			queue_redraw_clipes()))
		video.visible = Anuncios.ativo()
		caixa.add_child(video)
		_saldo_txt = Tema.rotulo("", 14, Color("8a93a6"))
		caixa.add_child(_saldo_txt)
		queue_redraw_clipes()
		var b := Tema.botao_avanco(tr("FIM DO TURNO") if ultima else tr("PRÓXIMA FASE"))
		b.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
		b.pressed.connect(func(): seguir.emit())
		caixa.add_child(b)
	else:
		_titulo = Tema.rotulo("OVERFLOW", 64, Color("e04848"), Config.fonte_titulo)
		caixa.add_child(_titulo)
		caixa.add_child(Tema.rotulo(tr("A esteira de pendências transbordou.\nO RH foi notificado."), 18, Color("c9c4b8")))
		var esp := Control.new()
		esp.custom_minimum_size = Vector2(0, 20)
		caixa.add_child(esp)
		var tem := int(Config.vantagens.get("temporario", 0))
		var preco: int = Config.LOJA["temporario"]["preco"]
		if tem > 0 or Config.clipes >= preco:
			var txt := tr("CONTRATAR TEMPORÁRIO (×%d)") % tem if tem > 0 else tr("CONTRATAR TEMPORÁRIO · %d clipes") % preco
			var cont := Tema.botao(txt, 420, 18)
			cont.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
			cont.add_theme_color_override("font_color", Color("8fd9c2"))
			cont.pressed.connect(func(): continuar.emit())
			caixa.add_child(cont)
			caixa.add_child(Tema.rotulo(tr("Mais uma vaga na esteira, e o expediente continua."), 14, Color("8a93a6")))
		var b := Tema.botao(tr("TENTAR DE NOVO"))
		b.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
		b.pressed.connect(func(): repetir.emit())
		caixa.add_child(b)
	var m := Tema.botao(tr("MENU"), 300, 18)
	m.custom_minimum_size.y = 48
	m.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	m.pressed.connect(func(): menu.emit())
	caixa.add_child(m)


func _process(delta: float) -> void:
	_t += delta
	if _titulo:
		# Letreiro com falha: treme e troca de cor por instantes.
		var falha := Config.luzes_piscando and fmod(_t, 1.7) < 0.12
		_titulo.position.x = randf_range(-6, 6) if falha else 0.0
		_titulo.add_theme_color_override("font_color", Color("4fd6e0") if falha else Color("e04848"))



func queue_redraw_clipes() -> void:
	if _saldo_txt:
		_saldo_txt.text = tr("Saldo: %d clipes") % Config.clipes


var _saldo_txt: Label
