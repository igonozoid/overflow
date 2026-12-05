class_name Textos
extends RefCounted
## Idiomas do jogo. O português é a língua de origem: as chaves de tradução
## são o próprio texto em português. Cada outro idioma é um arquivo JSON em
## res://idiomas/ (que vem no jogo) ou em user://idiomas/ (para testar uma
## tradução nova sem gerar outra versão). Formato e modelo para a comunidade:
## docs/traducao/.

static var idiomas := {}  # código -> dados do arquivo
static var _carregado := false


static func carregar() -> void:
	if _carregado:
		return
	_carregado = true
	for pasta in ["res://idiomas", "user://idiomas"]:
		var d := DirAccess.open(pasta)
		if d == null:
			continue
		for arq in d.get_files():
			var nome := arq.trim_suffix(".remap")
			if not nome.ends_with(".json"):
				continue
			var j = JSON.parse_string(FileAccess.get_file_as_string(pasta + "/" + nome))
			if typeof(j) != TYPE_DICTIONARY or not j.has("codigo"):
				continue
			idiomas[str(j["codigo"])] = j
	if not idiomas.has("pt"):
		idiomas["pt"] = {"codigo": "pt", "nome": "Português", "prova": "Prova"}
	for codigo in idiomas:
		var dados: Dictionary = idiomas[codigo]
		if codigo == "pt" or not dados.has("interface"):
			continue
		var t := Translation.new()
		t.locale = codigo
		var ui: Dictionary = dados["interface"]
		for k in ui:
			t.add_message(k, ui[k])
		TranslationServer.add_translation(t)


## Códigos disponíveis, português primeiro e o resto em ordem alfabética do nome.
static func lista() -> Array:
	carregar()
	var r := idiomas.keys()
	r.sort_custom(func(a, b):
		if a == "pt":
			return true
		if b == "pt":
			return false
		return str(idiomas[a]["nome"]) < str(idiomas[b]["nome"]))
	return r


static func nome(codigo: String) -> String:
	carregar()
	return str(idiomas.get(codigo, {}).get("nome", codigo))


## Aplica o idioma escolhido ("auto" segue o celular; sem tradução, inglês).
static func aplicar(idioma: String) -> void:
	carregar()
	var loc := idioma
	if loc == "auto" or not idiomas.has(loc):
		loc = OS.get_locale_language()
		if not idiomas.has(loc):
			loc = "en" if idiomas.has("en") else "pt"
	TranslationServer.set_locale(loc)


static func atual() -> String:
	carregar()
	var l := TranslationServer.get_locale().substr(0, 2)
	return l if idiomas.has(l) else "pt"


## Texto de uma fase desenhada à mão no idioma atual, ou `padrao`.
static func fase(id: String, campo: String, padrao: String) -> String:
	var d: Dictionary = idiomas.get(atual(), {})
	return str(d.get("fases", {}).get(id, {}).get(campo, padrao))


## Listas de títulos e legendas da fábrica no idioma atual (vazio = usar o português).
static func fabrica(lista_nome: String) -> Array:
	var d: Dictionary = idiomas.get(atual(), {})
	return d.get("fabrica", {}).get(lista_nome, [])


static func palavra_prova() -> String:
	return str(idiomas.get(atual(), {}).get("prova", "Prova"))
