extends CanvasLayer
## Anúncios (autoload "Anuncios"). No Android usa o AdMob (plugin da Poing
## Studios); no computador, ou se o AdMob falhar, simula: o banner vira uma
## faixa reservada e o vídeo, uma contagem regressiva.
##
## Regras combinadas: banner no topo (os botões ficam todos embaixo), só no menu, na loja, no prédio e
## entre fases (nunca durante a jogada), e some com o Contrato Vitalício.
## O vídeo é sempre opcional e dá clipes.

## Unidades da conta AdMob do jogo (o ID do app fica em Projeto > AdMob).
## Builds de teste (debug) usam as unidades de teste do Google, para nunca
## gerar impressão falsa na conta.
const ID_BANNER_REAL := "ca-app-pub-2652444478148644/3512914062"
const ID_VIDEO_REAL := "ca-app-pub-2652444478148644/9886750727"
const ID_BANNER_TESTE := "ca-app-pub-3940256099942544/6300978111"
const ID_VIDEO_TESTE := "ca-app-pub-3940256099942544/5224354917"
var ID_BANNER := ID_BANNER_TESTE if OS.is_debug_build() else ID_BANNER_REAL
var ID_VIDEO := ID_VIDEO_TESTE if OS.is_debug_build() else ID_VIDEO_REAL

var ALTURA := 56.0
var _faixa: Control
var _quer_banner := false
var _real := false
var _banner_real = null
var _video_real = null
var _carregando_video := false
## O SDK só aceita anúncios depois de iniciado; antes disso, só guarda o pedido.
var _iniciado := false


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
	_real = OS.get_name() == "Android" and Engine.has_singleton("PoingGodotAdMob")
	if _real:
		# Banner adaptativo tem ~50-60 dp; reserva com folga em unidades da tela.
		ALTURA = 72.0
		var ao_iniciar := OnInitializationCompleteListener.new()
		ao_iniciar.on_initialization_complete = func(_status):
			_iniciado = true
			_carrega_video()
			if _quer_banner and not Config.sem_anuncios:
				_mostra_banner_real()
		MobileAds.initialize(ao_iniciar)


## Antes de fechar o app: solta os anúncios nativos, para o Godot não
## encerrar com eles ainda presos (no Android isso derrubava o app ao sair).
func encerrar() -> void:
	if _banner_real:
		_banner_real.destroy()
		_banner_real = null
	if _video_real:
		_video_real.destroy()
		_video_real = null
	_real = false


## Há anúncios nesta plataforma? Só no celular (no editor também, para testar).
## No computador não há banner nem vídeo de patrocinador.
func ativo() -> bool:
	return _real or OS.has_feature("mobile") or OS.has_feature("editor")


## Espaço que as telas com banner devem reservar no topo, abaixo da margem da câmera.
func reserva() -> float:
	return ALTURA if _quer_banner and ativo() and not Config.sem_anuncios else 0.0


func banner(mostrar: bool) -> void:
	_quer_banner = mostrar
	if _real:
		_faixa.visible = false
		if mostrar and not Config.sem_anuncios:
			if _iniciado:
				_mostra_banner_real()
		elif _banner_real:
			_banner_real.hide()
		return
	_faixa.visible = mostrar and ativo() and not Config.sem_anuncios
	_faixa.queue_redraw()


func _mostra_banner_real() -> void:
	if _banner_real == null:
		var tamanho := AdSize.get_current_orientation_anchored_adaptive_banner_ad_size(AdSize.FULL_WIDTH)
		_banner_real = AdView.new(ID_BANNER, tamanho, AdPosition.TOP)
		_banner_real.load_ad(AdRequest.new())
	_banner_real.show()


func _carrega_video() -> void:
	if not _iniciado or _carregando_video or _video_real != null:
		return
	_carregando_video = true
	var cb := RewardedAdLoadCallback.new()
	cb.on_ad_loaded = func(ad):
		_video_real = ad
		_carregando_video = false
	cb.on_ad_failed_to_load = func(_erro):
		_carregando_video = false
	RewardedAdLoader.new().load(ID_VIDEO, AdRequest.new(), cb)


func _posiciona() -> void:
	var tela := get_viewport().get_visible_rect().size
	var topo := Config.margens_seguras(get_viewport()).x
	_faixa.position = Vector2(0, topo)
	_faixa.size = Vector2(tela.x, ALTURA)


func _desenha_faixa() -> void:
	var r := Rect2(Vector2.ZERO, _faixa.size)
	_faixa.draw_rect(r, Color("0d0f14"))
	_faixa.draw_rect(Rect2(0, r.size.y - 1, r.size.x, 1), Color("2d3442"))
	Desenho.texto(_faixa, Config.fonte, r.get_center(), tr("ESPAÇO PUBLICITÁRIO"), 13, Color(1, 1, 1, 0.25), false)


## Vídeo de patrocinador opcional. `ao_fim` recebe true se foi até o fim.
func video(ao_fim: Callable) -> void:
	if _real and _video_real != null:
		var anuncio = _video_real
		_video_real = null
		var ganhou := [false]
		var tela_cb := FullScreenContentCallback.new()
		tela_cb.on_ad_dismissed_full_screen_content = func():
			anuncio.destroy()
			_carrega_video()
			ao_fim.call(ganhou[0])
		tela_cb.on_ad_failed_to_show_full_screen_content = func(_erro):
			anuncio.destroy()
			_carrega_video()
			ao_fim.call(false)
		anuncio.full_screen_content_callback = tela_cb
		var premio := OnUserEarnedRewardListener.new()
		premio.on_user_earned_reward = func(_item): ganhou[0] = true
		anuncio.show(premio)
		return
	if _real:
		# Nenhum vídeo pronto: avisa, tenta carregar de novo e não dá prêmio.
		_carrega_video()
		_aviso(tr("Nenhum vídeo disponível agora. Tente de novo em instantes."))
		ao_fim.call(false)
		return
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


func _aviso(txt: String) -> void:
	var r := Tema.rotulo(txt, 16, Color("e9e6df"))
	var painel := PanelContainer.new()
	var st := StyleBoxFlat.new()
	st.bg_color = Color(0.05, 0.06, 0.08, 0.95)
	st.border_color = Color("8fd9c2")
	st.set_border_width_all(1)
	st.set_content_margin_all(14)
	painel.add_theme_stylebox_override("panel", st)
	painel.add_child(r)
	var tela := get_viewport().get_visible_rect().size
	painel.position = Vector2(30, tela.y * 0.45)
	painel.custom_minimum_size = Vector2(tela.x - 60, 0)
	add_child(painel)
	await get_tree().create_timer(2.5, true).timeout
	painel.queue_free()
