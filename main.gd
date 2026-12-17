extends Node
## Fluxo do jogo: menu, prédio, loja, fases em sequência e telas de fim.
## O botão Voltar do Android pausa a fase, volta ao menu ou fecha o app.

const Menu := preload("res://ui/menu.gd")
const Jogo := preload("res://game/jogo.gd")
const Resultado := preload("res://ui/resultado.gd")
const Mapa := preload("res://ui/mapa.gd")
const Loja := preload("res://ui/loja.gd")
const Oficina := preload("res://ui/oficina.gd")
const Rastro := preload("res://ui/rastro.gd")
const Configuracoes := preload("res://ui/configuracoes.gd")
const AvisoLuzes := preload("res://ui/aviso_luzes.gd")
const Abertura := preload("res://ui/abertura.gd")

var fases: PackedStringArray
var _tela: Node
var _resultado: CanvasLayer
var _sem_abertura := false


func _ready() -> void:
	add_child(Oficina.new())
	add_child(Rastro.new())
	get_tree().set_auto_accept_quit(false)
	get_tree().set_quit_on_go_back(false)
	fases = PackedStringArray()
	# Só entram fases já calibradas (com cubículos gerados).
	for arq in Fase.lista():
		var f := Fase.carregar(arq)
		if f and not f.colunas_indexadas().is_empty():
			fases.append(arq)
	_fps(FPS_MENU)
	# Na primeira vez, o aviso de fotossensibilidade vem antes de tudo (o letreiro
	# da abertura e do menu tem falha de cor e lâmpadas piscando).
	if not Config.aviso_luzes:
		var aviso := AvisoLuzes.new()
		aviso.fechou.connect(_abrir)
		add_child(aviso)
		return
	_abrir()


## Abertura: IGNF Lab + logo do jogo; depois, o menu.
func _abrir() -> void:
	if _sem_abertura:
		_depois_da_abertura()
		return
	var abertura := Abertura.new()
	abertura.acabou.connect(_depois_da_abertura)
	add_child(abertura)


## Para as ferramentas de captura e teste: tira a abertura e vai ao menu.
func pular_abertura() -> void:
	_sem_abertura = true
	for filho in get_children():
		if filho.get_script() == Abertura:
			remove_child(filho)
			filho.queue_free()
	if _tela == null:
		_menu()


func _depois_da_abertura() -> void:
	if _tela == null:
		_menu()


func _notification(what: int) -> void:
	if what == NOTIFICATION_WM_GO_BACK_REQUEST:
		_voltar()
	elif what == NOTIFICATION_WM_CLOSE_REQUEST:
		_sair()


func _voltar() -> void:
	for filho in get_children():
		if filho.get_script() == Abertura:
			filho._sair()
			return
		if filho.get_script() == AvisoLuzes or filho.get_script() == Configuracoes:
			filho.fechar()
			return
	if _tela is Menu:
		_sair()
		return
	if _tela.get_script() == Jogo and _resultado == null:
		for filho in _tela.get_children():
			if filho.has_signal("reiniciar"):
				filho._fecha()
				return
		_tela._pausar()
		return
	_menu()


## Limita os quadros por segundo: telas de celular de 120 Hz faziam o jogo
## desenhar o dobro do necessário e esquentar. Fase a 60, menus a 30.
const FPS_FASE := 60
const FPS_MENU := 30


func _fps(n: int) -> void:
	Engine.max_fps = n


func _total() -> int:
	return maxi(fases.size(), Fabrica.TOTAL)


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
	_fps(FPS_MENU)
	Anuncios.banner(true)
	var m := Menu.new()
	m.total_fases = _total()
	m.jogar.connect(func(): _jogar(mini(Config.fase, _total() - 1)))
	m.predio.connect(_mapa)
	m.loja.connect(_loja)
	m.sair.connect(func(): _sair())
	m.configuracoes.connect(func():
		var c := Configuracoes.new()
		c.fechou.connect(func(mudou_idioma): if mudou_idioma: _menu())
		add_child(c))
	_troca(m)


func _mapa() -> void:
	_fps(FPS_MENU)
	Anuncios.banner(true)
	var m := Mapa.new()
	m.voltar.connect(_menu)
	_troca(m)


func _loja() -> void:
	_fps(FPS_MENU)
	Anuncios.banner(true)
	var l := Loja.new()
	l.voltar.connect(_menu)
	_troca(l)


func _jogar(i: int) -> void:
	_fps(FPS_FASE)
	Anuncios.banner(false)
	# Fases desenhadas à mão vêm dos arquivos; depois delas, da fábrica.
	var f := Fase.carregar(fases[i]) if i < fases.size() else Fabrica.criar(i)
	var j := Jogo.new()
	j.iniciar(f, i + 1)
	j.terminou.connect(func(venceu): _fim(i, f, venceu))
	j.pediu_menu.connect(_menu)
	j.pediu_reinicio.connect(func(): _jogar(i))
	_troca(j)


## Joga uma fase avulsa (do editor), sem mexer no progresso.
func jogar_fase(f: Fase) -> void:
	_fps(FPS_FASE)
	Anuncios.banner(false)
	var j := Jogo.new()
	j.iniciar(f, 0)
	j.terminou.connect(func(_venceu): _menu())
	j.pediu_menu.connect(_menu)
	j.pediu_reinicio.connect(func(): jogar_fase(f))
	_troca(j)


func _fim(i: int, f: Fase, venceu: bool) -> void:
	var premio := 0
	if venceu:
		premio = Config.PREMIO_REPETIDA if Config.provas.has(f.id) else Config.PREMIO_PRIMEIRA
		Config.clipes += premio
		Config.fase = maxi(Config.fase, i + 1)
		Config.arquiva_prova(f.id)
		Config.salva()
	var r := Resultado.new()
	r.venceu = venceu
	r.fase = f
	r.premio = premio
	r.ultima = i >= _total() - 1
	r.seguir.connect(func(): _menu() if r.ultima else _jogar(i + 1))
	r.repetir.connect(func(): _jogar(i))
	r.menu.connect(_menu)
	r.continuar.connect(func():
		if Config.gastar("temporario"):
			_resultado.queue_free()
			_resultado = null
			_fps(FPS_FASE)
			Anuncios.banner(false)
			_tela.continuar())
	_resultado = r
	_fps(FPS_MENU)
	Anuncios.banner(true)
	add_child(r)



## Fecha o app soltando antes o que é nativo (anúncios, vibrador).
func _sair() -> void:
	Config.salva()
	Anuncios.encerrar()
	Config.encerrar()
	if OS.get_name() == "Android":
		# No Android, o desligamento normal do Godot com os plugins de anúncio
		# ainda ativos abortava o processo (mutex destruído). Como tudo já
		# está salvo, o app vai para o fundo e o processo é encerrado direto.
		if Engine.has_singleton("AndroidRuntime"):
			var atividade = Engine.get_singleton("AndroidRuntime").getActivity()
			if atividade:
				atividade.moveTaskToBack(true)
		await get_tree().create_timer(0.2).timeout
		OS.kill(OS.get_process_id())
		return
	await get_tree().process_frame
	get_tree().quit()
