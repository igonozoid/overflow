extends Node
## Configurações e progresso do jogador (autoload "Config"), em user://overflow.cfg.

const ARQUIVO := "user://overflow.cfg"

signal mudou

var som := true
var vibrar := true
var simbolos := true
var efeitos_tela := true
## Índice da próxima fase a jogar (0 = primeira).
var fase := 0
var provas: PackedStringArray = []

var fonte_titulo: FontFile
var fonte: FontFile


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	fonte_titulo = load("res://fontes/NotoSansMono-SemiCondensedBlack.ttf")
	fonte = load("res://fontes/NotoSansMono-SemiCondensedBold.ttf")
	var cfg := ConfigFile.new()
	if cfg.load(ARQUIVO) == OK:
		som = bool(cfg.get_value("config", "som", som))
		vibrar = bool(cfg.get_value("config", "vibrar", vibrar))
		simbolos = bool(cfg.get_value("config", "simbolos", simbolos))
		efeitos_tela = bool(cfg.get_value("config", "efeitos_tela", efeitos_tela))
		fase = int(cfg.get_value("progresso", "fase", 0))
		provas = PackedStringArray(cfg.get_value("progresso", "provas", []))


func salva() -> void:
	var cfg := ConfigFile.new()
	for k in ["som", "vibrar", "simbolos", "efeitos_tela"]:
		cfg.set_value("config", k, get(k))
	cfg.set_value("progresso", "fase", fase)
	cfg.set_value("progresso", "provas", Array(provas))
	cfg.save(ARQUIVO)
	mudou.emit()


func vibra(ms: int) -> void:
	if vibrar:
		Input.vibrate_handheld(ms)


func arquiva_prova(id: String) -> void:
	if not provas.has(id):
		provas.append(id)
