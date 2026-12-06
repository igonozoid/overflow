class_name Skins
extends RefCounted
## Skins e temas da loja. Cada item muda uma parte do visual: o uniforme dos
## funcionários, o estilo dos blocos ou a sala (luz, enfeites, neve). Um tema
## é um pacote que escolhe os três de uma vez e ainda decora o menu.
## O que está comprado e em uso fica em Config (skins, skin_em_uso).

const CATALOGO := {
	# Funcionários.
	"func_padrao": {"tipo": "funcionario", "nome": "Terno Cinza", "preco": 0, "terno": "1a1d25", "luz": "323846", "acessorio": ""},
	"func_vinho": {"tipo": "funcionario", "nome": "Terno Vinho", "preco": 150, "terno": "3a1218", "luz": "5c2430", "acessorio": ""},
	"func_jaleco": {"tipo": "funcionario", "nome": "Jaleco da Pesquisa", "preco": 200, "terno": "b9bcc2", "luz": "e3e5e9", "acessorio": "oculos"},
	"func_macacao": {"tipo": "funcionario", "nome": "Macacão da Manutenção", "preco": 200, "terno": "2c3a4f", "luz": "41546f", "acessorio": "capacete"},
	"func_natal": {"tipo": "funcionario", "nome": "Gorro de Natal", "preco": 0, "terno": "1c3a26", "luz": "2f5a3c", "acessorio": "gorro", "so_tema": true},
	# Blocos.
	"bloco_padrao": {"tipo": "bloco", "nome": "Fichário", "preco": 0, "estilo": "padrao"},
	"bloco_papel": {"tipo": "bloco", "nome": "Papel Amassado", "preco": 150, "estilo": "papel"},
	"bloco_vidro": {"tipo": "bloco", "nome": "Vidro Fosco", "preco": 250, "estilo": "vidro"},
	"bloco_ferrugem": {"tipo": "bloco", "nome": "Arquivo Enferrujado", "preco": 250, "estilo": "ferrugem"},
	"bloco_natal": {"tipo": "bloco", "nome": "Presentes", "preco": 0, "estilo": "presente", "so_tema": true},
	# Sala.
	"sala_padrao": {"tipo": "sala", "nome": "Fluorescente", "preco": 0, "luz": [0.78, 0.95, 0.88], "esteira": [1.0, 0.72, 0.42], "pisca": false, "neve": false},
	"sala_sodio": {"tipo": "sala", "nome": "Luz de Sódio", "preco": 200, "luz": [1.0, 0.62, 0.3], "esteira": [1.0, 0.5, 0.25], "pisca": false, "neve": false},
	"sala_natal": {"tipo": "sala", "nome": "Pisca-pisca", "preco": 0, "luz": [1.0, 0.8, 0.55], "esteira": [1.0, 0.35, 0.3], "pisca": true, "neve": true, "so_tema": true},
	# Temas (pacotes).
	"tema_natal": {"tipo": "tema", "nome": "Natal na Vellum", "preco": 400,
		"descricao": "Gorros, blocos embrulhados como presente, pisca-pisca, luz quente e neve.",
		"itens": {"funcionario": "func_natal", "bloco": "bloco_natal", "sala": "sala_natal"}},
}

const PADRAO := {"funcionario": "func_padrao", "bloco": "bloco_padrao", "sala": "sala_padrao", "tema": ""}

## Cache do que está em uso (lido muitas vezes por quadro no desenho).
static var _uso := {}


## Prévia na loja: enquanto setado, o desenho usa este item no lugar do atual.
static var previa := ""


static func em_uso(tipo: String) -> Dictionary:
	if previa != "":
		var it: Dictionary = CATALOGO.get(previa, {})
		if it.get("tipo", "") == tipo:
			return it
		if it.get("tipo", "") == "tema":
			return CATALOGO[it["itens"][tipo]]
	if _uso.is_empty():
		atualiza()
	return _uso.get(tipo, CATALOGO[PADRAO[tipo]])


## Recalcula o que está em uso; um tema ativo vence as escolhas avulsas.
static func atualiza() -> void:
	_uso = {}
	var escolha: Dictionary = Config.skin_em_uso if Config else PADRAO
	var tema: String = escolha.get("tema", "")
	for tipo in ["funcionario", "bloco", "sala"]:
		var id: String = escolha.get(tipo, PADRAO[tipo])
		if tema != "" and CATALOGO.has(tema):
			id = CATALOGO[tema]["itens"][tipo]
		_uso[tipo] = CATALOGO.get(id, CATALOGO[PADRAO[tipo]])


static func tem(id: String) -> bool:
	return int(CATALOGO[id]["preco"]) == 0 or Config.skins.has(id)


static func usando(id: String) -> bool:
	var tipo: String = CATALOGO[id]["tipo"]
	if tipo == "tema":
		return Config.skin_em_uso.get("tema", "") == id
	return Config.skin_em_uso.get("tema", "") == "" and Config.skin_em_uso.get(tipo, PADRAO[tipo]) == id


static func comprar(id: String) -> bool:
	var preco: int = CATALOGO[id]["preco"]
	if tem(id):
		return true
	if Config.clipes < preco:
		return false
	Config.clipes -= preco
	Config.skins.append(id)
	Config.salva()
	return true


## Usa um item. Escolher uma skin avulsa desliga o tema; escolher o tema de
## novo, desliga ele.
static func usar(id: String) -> void:
	if not tem(id):
		return
	var tipo: String = CATALOGO[id]["tipo"]
	if tipo == "tema":
		Config.skin_em_uso["tema"] = "" if Config.skin_em_uso.get("tema", "") == id else id
	else:
		Config.skin_em_uso["tema"] = ""
		Config.skin_em_uso[tipo] = id
	Config.salva()
	atualiza()


static func cor(hex: String) -> Color:
	return Color(hex)


static func cor_lista(a: Array) -> Color:
	return Color(a[0], a[1], a[2])


## Itens que aparecem na loja, na ordem: temas, depois avulsos.
static func vitrine() -> Array:
	var r: Array = []
	for tipo in ["tema", "funcionario", "bloco", "sala"]:
		for id in CATALOGO:
			var it: Dictionary = CATALOGO[id]
			if it["tipo"] == tipo and not it.get("so_tema", false):
				r.append(id)
	return r
