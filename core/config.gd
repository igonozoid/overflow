extends Node
## Configurações e progresso do jogador (autoload "Config"), em user://overflow.cfg.

const ARQUIVO := "user://overflow.cfg"

signal mudou

## Efeitos sonoros e música ligam e desligam separados.
var sons := true
var musica := true
var vibrar := true
var simbolos := true
var efeitos_tela := true
## Lâmpadas que tremem e falham, letreiros com falha (pode ser desligado:
## incomoda algumas pessoas).
var luzes_piscando := true
## Animação do funcionário tropeçando no último bloco da fase.
var tropeco := true
## Tela sempre acesa, mesmo sem ninguém mexer. Desligado, a tela apaga no tempo
## do celular depois de TELA_ACESA_SEG segundos sem toque.
var tela_acesa := false
## O aviso de fotossensibilidade já foi mostrado (aparece na primeira abertura).
var aviso_luzes := false
## "auto" segue o idioma do celular; senão o código de um arquivo em idiomas/
var idioma := "auto"
## Índice da próxima fase a jogar (0 = primeira).
var fase := 0
var provas: PackedStringArray = []
## Moeda do jogo, ganha ao concluir fases.
var clipes := 10
## Vantagens guardadas, usáveis durante a fase.
var vantagens := {"temporario": 0, "arquivo": 0, "reestruturacao": 0}
## Compra única "Contrato Vitalício": tira o banner (a loja de verdade entra com o SDK).
var sem_anuncios := false
## Skins compradas e o que está em uso (ver core/skins.gd).
var skins: Array = []
var skin_em_uso := {"funcionario": "func_padrao", "bloco": "bloco_padrao", "sala": "sala_padrao", "tema": ""}

const LOJA := {
	"temporario": {"nome": "Temporário", "descricao": "Mais uma vaga na esteira nesta fase. Também salva um OVERFLOW.", "preco": 30},
	"arquivo": {"nome": "Arquivo Morto", "descricao": "Devolve às colunas os cubículos parados na esteira.", "preco": 25},
	"reestruturacao": {"nome": "Reestruturação", "descricao": "Reorganiza as colunas numa ordem que ainda tem saída.", "preco": 20},
}
const PREMIO_PRIMEIRA := 1
const PREMIO_REPETIDA := 0
## Clipes por vídeo de patrocinador assistido até o fim.
const PREMIO_VIDEO := 10

var fonte_titulo: FontFile
var fonte: FontFile


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	fonte_titulo = load("res://fontes/NotoSansMono-SemiCondensedBlack.ttf")
	fonte = load("res://fontes/NotoSansMono-SemiCondensedBold.ttf")
	var cfg := ConfigFile.new()
	if cfg.load(ARQUIVO) == OK:
		# Versões antigas tinham uma chave só, "som": vale para as duas.
		var som_antigo := bool(cfg.get_value("config", "som", true))
		sons = bool(cfg.get_value("config", "sons", som_antigo))
		musica = bool(cfg.get_value("config", "musica", som_antigo))
		vibrar = bool(cfg.get_value("config", "vibrar", vibrar))
		simbolos = bool(cfg.get_value("config", "simbolos", simbolos))
		efeitos_tela = bool(cfg.get_value("config", "efeitos_tela", efeitos_tela))
		luzes_piscando = bool(cfg.get_value("config", "luzes_piscando", luzes_piscando))
		tropeco = bool(cfg.get_value("config", "tropeco", tropeco))
		tela_acesa = bool(cfg.get_value("config", "tela_acesa", tela_acesa))
		aviso_luzes = bool(cfg.get_value("config", "aviso_luzes", aviso_luzes))
		idioma = str(cfg.get_value("config", "idioma", idioma))
		fase = int(cfg.get_value("progresso", "fase", 0))
		provas = PackedStringArray(cfg.get_value("progresso", "provas", []))
		clipes = int(cfg.get_value("progresso", "clipes", clipes))
		sem_anuncios = bool(cfg.get_value("progresso", "sem_anuncios", sem_anuncios))
		skins = Array(cfg.get_value("progresso", "skins", []))
		var uso: Dictionary = cfg.get_value("progresso", "skin_em_uso", {})
		for k in uso:
			skin_em_uso[k] = str(uso[k])
		var v: Dictionary = cfg.get_value("progresso", "vantagens", vantagens)
		for k in vantagens:
			vantagens[k] = int(v.get(k, vantagens[k]))
	Textos.aplicar(idioma)
	get_tree().root.window_input.connect(_mexeu)
	_mexeu(null)


## Tela acesa: o jogo segura a tela ligada só enquanto alguém mexe nele. Depois de
## TELA_ACESA_SEG segundos sem nenhum toque, solta, e o celular apaga a tela no
## tempo das configurações dele: quem dorme jogando não gasta a bateria.
## Com a opção "Tela sempre acesa" ligada, segura sempre.
const TELA_ACESA_SEG := 120.0
var _ultimo_toque := 0.0
var _tela_presa := false


func _mexeu(_evento: InputEvent) -> void:
	_ultimo_toque = Time.get_ticks_msec() / 1000.0
	if not _tela_presa:
		_segura_tela(true)


func _process(_delta: float) -> void:
	if tela_acesa:
		if not _tela_presa:
			_segura_tela(true)
	elif _tela_presa and Time.get_ticks_msec() / 1000.0 - _ultimo_toque > TELA_ACESA_SEG:
		_segura_tela(false)


func _segura_tela(sim: bool) -> void:
	_tela_presa = sim
	DisplayServer.screen_set_keep_on(sim)


func _notification(what: int) -> void:
	# Voltou do fundo ou a tela foi religada: conta de novo do zero.
	if what == NOTIFICATION_APPLICATION_RESUMED or what == NOTIFICATION_APPLICATION_FOCUS_IN:
		_mexeu(null)


func salva() -> void:
	var cfg := ConfigFile.new()
	for k in ["sons", "musica", "vibrar", "simbolos", "efeitos_tela", "luzes_piscando", "tropeco", "tela_acesa", "aviso_luzes", "idioma"]:
		cfg.set_value("config", k, get(k))
	cfg.set_value("progresso", "fase", fase)
	cfg.set_value("progresso", "provas", Array(provas))
	cfg.set_value("progresso", "clipes", clipes)
	cfg.set_value("progresso", "sem_anuncios", sem_anuncios)
	cfg.set_value("progresso", "skins", skins)
	cfg.set_value("progresso", "skin_em_uso", skin_em_uso)
	cfg.set_value("progresso", "vantagens", vantagens)
	cfg.save(ARQUIVO)
	mudou.emit()


## Vibra. No Android, pede a vibração com uso "mídia" (como jogos e vídeos):
## o Input.vibrate_handheld do Godot usa o uso "toque", que muitos celulares
## descartam quando a vibração ao toque está desligada nas configurações.
func vibra(ms: int) -> void:
	if not vibrar:
		return
	ms = maxi(ms, 25)
	if _vibrador == null and not _vibrador_falhou and OS.get_name() == "Android":
		_prepara_vibrador()
	if _vibrador != null:
		var efeito = _efeito_classe.createOneShot(ms, 255)
		var atributos = _atributos_classe.createForUsage(19)  # VibrationAttributes.USAGE_MEDIA
		if efeito != null and atributos != null:
			_vibrador.vibrate(efeito, atributos)
			return
	Input.vibrate_handheld(ms)


var _vibrador = null
var _vibrador_falhou := false
var _efeito_classe = null
var _atributos_classe = null


## Solta os objetos Java do vibrador antes de fechar o app.
func encerrar() -> void:
	_vibrador = null
	_efeito_classe = null
	_atributos_classe = null
	_vibrador_falhou = true


func _prepara_vibrador() -> void:
	_vibrador_falhou = true
	if not Engine.has_singleton("AndroidRuntime"):
		return
	var atividade = Engine.get_singleton("AndroidRuntime").getActivity()
	if atividade == null:
		return
	_efeito_classe = JavaClassWrapper.wrap("android.os.VibrationEffect")
	_atributos_classe = JavaClassWrapper.wrap("android.os.VibrationAttributes")
	_vibrador = atividade.getSystemService("vibrator")
	if _vibrador == null or _efeito_classe == null or _atributos_classe == null:
		_vibrador = null
		return
	_vibrador_falhou = false


func arquiva_prova(id: String) -> void:
	if not provas.has(id):
		provas.append(id)


## Compra uma vantagem com clipes. Devolve true se deu.
func comprar(item: String) -> bool:
	var preco: int = LOJA[item]["preco"]
	if clipes < preco:
		return false
	clipes -= preco
	vantagens[item] = int(vantagens.get(item, 0)) + 1
	salva()
	return true


## Gasta uma vantagem guardada; sem nenhuma, compra na hora se houver clipes.
func gastar(item: String) -> bool:
	if int(vantagens.get(item, 0)) <= 0 and not comprar(item):
		return false
	vantagens[item] = int(vantagens[item]) - 1
	salva()
	return true


## Andar atual no prédio: cada andar tem 25 fases, a partir do 40º.
static func andar_da_fase(indice: int) -> int:
	return Fase.andar_de(indice)


## Margens da área segura (entalhe da câmera em cima, barra de gestos
## embaixo) em unidades da tela lógica. Zero no computador.
const MARGEM_TOPO := 34.0
const MARGEM_BAIXO := 24.0


static func margens_seguras(vp: Viewport) -> Vector2:
	var tela := DisplayServer.screen_get_size()
	if tela.y <= 0 or OS.has_feature("pc"):
		return Vector2(MARGEM_TOPO, MARGEM_BAIXO) if OS.has_feature("mobile") else Vector2.ZERO
	var segura := DisplayServer.get_display_safe_area()
	var escala := vp.get_visible_rect().size.y / float(tela.y)
	var topo := maxf(0.0, segura.position.y) * escala
	var baixo := maxf(0.0, float(tela.y - segura.end.y)) * escala
	# Margem mínima mesmo quando o aparelho não informa: câmera em cima,
	# barra de gestos embaixo.
	return Vector2(clampf(topo, MARGEM_TOPO, 90.0), clampf(baixo, MARGEM_BAIXO, 70.0))
