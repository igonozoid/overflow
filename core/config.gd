extends Node
## Configurações e progresso do jogador (autoload "Config"), em user://overflow.cfg.

const ARQUIVO := "user://overflow.cfg"

signal mudou

var som := true
var vibrar := true
var simbolos := true
var efeitos_tela := true
## "auto" segue o idioma do celular; senão um código de Textos.IDIOMAS.
var idioma := "auto"
## Índice da próxima fase a jogar (0 = primeira).
var fase := 0
var provas: PackedStringArray = []
## Moeda do jogo, ganha ao concluir fases.
var clipes := 40
## Vantagens guardadas, usáveis durante a fase.
var vantagens := {"temporario": 1, "arquivo": 1, "reestruturacao": 1}

const LOJA := {
	"temporario": {"nome": "Temporário", "descricao": "Mais uma vaga na esteira nesta fase. Também salva um OVERFLOW.", "preco": 30},
	"arquivo": {"nome": "Arquivo Morto", "descricao": "Devolve às colunas os cubículos parados na esteira.", "preco": 25},
	"reestruturacao": {"nome": "Reestruturação", "descricao": "Reorganiza as colunas numa ordem que ainda tem saída.", "preco": 20},
}
const PREMIO_PRIMEIRA := 15
const PREMIO_REPETIDA := 5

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
		idioma = str(cfg.get_value("config", "idioma", idioma))
		fase = int(cfg.get_value("progresso", "fase", 0))
		provas = PackedStringArray(cfg.get_value("progresso", "provas", []))
		clipes = int(cfg.get_value("progresso", "clipes", clipes))
		var v: Dictionary = cfg.get_value("progresso", "vantagens", vantagens)
		for k in vantagens:
			vantagens[k] = int(v.get(k, vantagens[k]))
	Textos.aplicar(idioma)


func salva() -> void:
	var cfg := ConfigFile.new()
	for k in ["som", "vibrar", "simbolos", "efeitos_tela", "idioma"]:
		cfg.set_value("config", k, get(k))
	cfg.set_value("progresso", "fase", fase)
	cfg.set_value("progresso", "provas", Array(provas))
	cfg.set_value("progresso", "clipes", clipes)
	cfg.set_value("progresso", "vantagens", vantagens)
	cfg.save(ARQUIVO)
	mudou.emit()


func vibra(ms: int) -> void:
	if vibrar:
		Input.vibrate_handheld(ms)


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
	var a := 40 - indice / 25
	return a if a > 0 else a - 1
