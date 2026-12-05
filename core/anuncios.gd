extends CanvasLayer
## Anúncios (autoload "Anuncios"). Por enquanto tudo é simulado: o banner é
## uma faixa reservada embaixo e o vídeo é uma contagem regressiva. Quando o
## SDK de anúncios (AdMob) entrar no projeto, só este arquivo muda.
##
## Regras combinadas: banner só embaixo, só no menu, na loja, no prédio e
## entre fases (nunca durante a jogada), e some com o Contrato Vitalício.
## O vídeo é sempre opcional e dá clipes.

const ALTURA := 56.0

var _faixa: Control
var _quer_banner := false


func _ready() -> void:
	layer = 20
	process_mode = Node.PROCESS_MODE_ALWAYS
	_faixa = Control.new()
	_faixa.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_faixa.draw.connect(_desenha_faixa)
	_faixa.visible = false
	add_child(_faixa)
	get_viewport().size_changed.connect(_posiciona)
	_posiciona()


## Espaço que as telas com banner devem reservar embaixo.
func reserva() -> float:
	return ALTURA if _quer_banner and not Config.sem_anuncios else 0.0


func banner(mostrar: bool) -> void:
	_quer_banner = mostrar
	_faixa.visible = mostrar and not Config.sem_anuncios
	_faixa.queue_redraw()


func _posiciona() -> void:
	var tela := get_viewport().get_visible_rect().size
	var baixo := Config.margens_seguras(get_viewport()).y
	_faixa.position = Vector2(0, tela.y - baixo - ALTURA)
	_faixa.size = Vector2(tela.x, ALTURA)


func _desenha_faixa() -> void:
	var r := Rect2(Vector2.ZERO, _faixa.size)
	_faixa.draw_rect(r, Color("0d0f14"))
	_faixa.draw_rect(Rect2(0, 0, r.size.x, 1), Color("2d3442"))
	Desenho.texto(_faixa, Config.fonte, r.get_center(), tr("ESPAÇO PUBLICITÁRIO"), 13, Color(1, 1, 1, 0.25), false)


## Vídeo de patrocinador opcional. `ao_fim` recebe true se foi até o fim.
func video(ao_fim: Callable) -> void:
	var tela := CanvasLayer.new()
	tela.layer = 30
	tela.process_mode = Node.PROCESS_MODE_ALWAYS
	add_child(tela)
	var fundo := ColorRect.new()
	fundo.color = Color(0, 0, 0, 0.97)
	fundo.set_anchors_preset(Control.PRESET_FULL_RECT)
	tela.add_child(fundo)
	var caixa := VBoxContainer.new()
	caixa.set_anchors_preset(Control.PRESET_FULL_RECT)
	caixa.alignment = BoxContainer.ALIGNMENT_CENTER
	caixa.add_theme_constant_override("separation", 14)
	fundo.add_child(caixa)
	caixa.add_child(Tema.rotulo(tr("VÍDEO DO PATROCINADOR"), 26, Color("8fd9c2"), Config.fonte_titulo))
	caixa.add_child(Tema.rotulo(tr("(simulação: o anúncio de verdade entra com o SDK)"), 14, Color("8a93a6")))
	var conta := Tema.rotulo("5", 64, Color("e9e6df"), Config.fonte_titulo)
	caixa.add_child(conta)
	var pular := Tema.botao(tr("FECHAR SEM PRÊMIO"), 320, 16)
	pular.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	caixa.add_child(pular)
	var resto := 5.0
	var terminou := false
	pular.pressed.connect(func():
		if not terminou:
			terminou = true
			tela.queue_free()
			ao_fim.call(false))
	while resto > 0.0 and not terminou:
		await get_tree().create_timer(0.25, true).timeout
		resto -= 0.25
		conta.text = str(ceili(resto))
	if terminou:
		return
	terminou = true
	tela.queue_free()
	ao_fim.call(true)
