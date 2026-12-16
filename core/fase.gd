class_name Fase
extends RefCounted
## Uma fase lida de levels/fNNN.json.
##
## Esquema:
##   id, titulo, andar, legenda (texto da prova revelada), dica (opcional)
##   cores:   {"letra": "departamento"}
##   pixels:  linhas de texto; "." é vazio, cada letra é uma cor
##   vagas:   vagas na esteira
##   gerar:   {"semente", "colunas", "caixa_min", "caixa_max"} para tools/gerar_fases.gd
##   colunas: [[{"cor": "letra", "qtd": n}, ...], ...] com a frente primeiro

const PASTA := "res://levels"
## Vagas na esteira em todas as fases; mais só com o Temporário.
const VAGAS := 4
## O número 13 não existe no jogo: não há fase 13 nem 13º andar (como nos
## elevadores que pulam o 13). As fases são contadas por índice (0, 1, 2...);
## estas funções dão o número e o andar que o jogador vê.
## Abaixo do térreo vêm 20 andares de subsolo, com números negativos (-1 a -20).
const FASES_POR_ANDAR := 25
const ANDARES := [40, 39, 38, 37, 36, 35, 34, 33, 32, 31, 30, 29, 28, 27, 26, 25, 24, 23, 22, 21, 20, 19, 18, 17,
		16, 15, 14, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0,
		-1, -2, -3, -4, -5, -6, -7, -8, -9, -10, -11, -12, -13, -14, -15, -16, -17, -18, -19, -20]


## Número da fase que o jogador vê: pula o 13.
static func numero_exibido(indice: int) -> int:
	var n := indice + 1
	return n + 1 if n >= 13 else n


## Andar da fase: 40º ao 14º, 12º ao 1º, o térreo (0) e o subsolo (-1 a -20).
static func andar_de(indice: int) -> int:
	return ANDARES[clampi(indice / FASES_POR_ANDAR, 0, ANDARES.size() - 1)]


## "40º ANDAR", "TÉRREO", "SUBSOLO 3"... no idioma atual.
static func nome_andar(andar: int, formato: String = "%dº ANDAR") -> String:
	if andar < 0:
		return TranslationServer.translate("SUBSOLO %d") % -andar
	return TranslationServer.translate("TÉRREO") if andar == 0 else TranslationServer.translate(formato) % andar

var dados := {}
var id := ""
var titulo := ""
var andar := 40
var legenda := ""
var dica := ""
var largura := 0
var altura := 0
var letras: Array[String] = []
var deptos: Array[String] = []
var grade := PackedInt32Array()
var n_vagas := 5


static func lista() -> PackedStringArray:
	var r := PackedStringArray()
	var d := DirAccess.open(PASTA)
	if d == null:
		return r
	for f in d.get_files():
		# No APK os arquivos podem vir com sufixo de remapeamento.
		var nome := f.trim_suffix(".remap")
		if nome.begins_with("f") and nome.ends_with(".json") and not r.has(nome):
			r.append(nome)
	r.sort()
	return r


static func carregar(arquivo: String) -> Fase:
	var caminho := arquivo if arquivo.begins_with("res://") else PASTA + "/" + arquivo
	var txt := FileAccess.get_file_as_string(caminho)
	var j = JSON.parse_string(txt)
	if typeof(j) != TYPE_DICTIONARY:
		push_error("Fase inválida: " + caminho)
		return null
	var f := Fase.new()
	f._ler(j)
	return f


func _ler(j: Dictionary) -> void:
	dados = j
	id = str(j.get("id", ""))
	titulo = str(j.get("titulo", ""))
	andar = int(j.get("andar", 40))
	legenda = str(j.get("legenda", ""))
	dica = str(j.get("dica", ""))
	# Vagas fixas no jogo inteiro (o Temporário compra mais durante a fase).
	n_vagas = VAGAS
	# Textos no idioma atual: arquivos de idioma primeiro, depois o próprio arquivo da fase.
	var lingua: Dictionary = j.get(Textos.atual(), {})
	titulo = Textos.fase(id, "titulo", str(lingua.get("titulo", titulo)))
	legenda = Textos.fase(id, "legenda", str(lingua.get("legenda", legenda)))
	dica = Textos.fase(id, "dica", str(lingua.get("dica", dica)))
	# O número da prova na legenda segue o número exibido da fase.
	if id.begins_with("f") and id.substr(1).is_valid_int():
		var exibido := numero_exibido(int(id.substr(1)) - 1)
		var rx := RegEx.create_from_string("^(\\S+) \\d{3,4} —")
		legenda = rx.sub(legenda, "$1 %03d —" % exibido)
	var cs: Dictionary = j.get("cores", {})
	letras = []
	deptos = []
	for k in cs:
		letras.append(str(k))
		deptos.append(str(cs[k]))
	var linhas: Array = j.get("pixels", [])
	altura = linhas.size()
	largura = 0
	for l in linhas:
		largura = maxi(largura, str(l).length())
	grade = PackedInt32Array()
	grade.resize(largura * altura)
	grade.fill(-1)
	for y in altura:
		var l := str(linhas[y])
		for x in l.length():
			grade[y * largura + x] = letras.find(l[x])


func colunas_indexadas() -> Array:
	var r: Array = []
	for c in dados.get("colunas", []):
		var col: Array = []
		for cx in c:
			col.append({"cor": letras.find(str(cx["cor"])), "qtd": int(cx["qtd"]), "secreta": bool(cx.get("secreta", false))})
		r.append(col)
	return r


func regras() -> Regras:
	return Regras.new(largura, altura, grade, deptos, colunas_indexadas(), n_vagas)


## Confere se cada cor tem exatamente tantos funcionários quanto blocos.
func consistente() -> String:
	var soma := {}
	for c in colunas_indexadas():
		for cx in c:
			soma[cx["cor"]] = int(soma.get(cx["cor"], 0)) + int(cx["qtd"])
	for c in letras.size():
		var blocos := 0
		for g in grade:
			if g == c:
				blocos += 1
		if int(soma.get(c, 0)) != blocos:
			return "%s: cor %s tem %d blocos e %d funcionários" % [id, letras[c], blocos, int(soma.get(c, 0))]
	return ""
