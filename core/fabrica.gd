class_name Fabrica
extends RefCounted
## Fábrica de fases: a partir da fase 51, o desenho, o título e a legenda
## de cada fase vêm de levels/catalogo.json, montado por
## tools/desenhos/fabrica_fases.py a partir de um catálogo de objetos da
## empresa (um setor por andar; nos andares fundos, o objeto aparece como
## prova fotografada). Os cubículos são gerados aqui, sempre iguais para o
## mesmo número, com a dificuldade de uma fórmula que continua a curva das
## fases desenhadas à mão. O gerador de cubículos garante que toda fase tem saída.

const FASES_POR_ANDAR := 25
## 40 andares acima da rua e 20 de subsolo, 25 fases cada.
const TOTAL := 1500
const PRIMEIRA := 50
## A curva de dificuldade vai de 0 (fase 51) a 1 (térreo) e continua subindo
## no subsolo, até K_MAX no 20º subsolo.
const FIM_CURVA := 1000
const K_MAX := 1.5
const CATALOGO := "res://levels/catalogo.json"

static var _catalogo: Dictionary = {}


static func _dados() -> Dictionary:
	if _catalogo.is_empty():
		var j = JSON.parse_string(FileAccess.get_file_as_string(CATALOGO))
		if typeof(j) == TYPE_DICTIONARY:
			_catalogo = j
		else:
			push_error("Catálogo de fases inválido: " + CATALOGO)
	return _catalogo


## Texto da lista no idioma atual (arquivos de idioma), senão em português.
static func _texto(lista: String, i: int) -> String:
	var lingua := Textos.fabrica(lista)
	if i < lingua.size():
		return str(lingua[i])
	var pt: Array = _dados().get(lista, [])
	return str(pt[i]) if i < pt.size() else ""


static func criar(indice: int) -> Fase:
	var rng := RandomNumberGenerator.new()
	rng.seed = 104729 * (indice + 1)
	var n := indice + 1
	var andar := Fase.andar_de(indice)
	var k := clampf(float(indice - PRIMEIRA) / float(FIM_CURVA - PRIMEIRA), 0.0, K_MAX)
	var lista: Array = _dados().get("fases", [])
	var e: Dictionary = lista[clampi(indice - PRIMEIRA, 0, lista.size() - 1)]
	var dados := {
		"id": "f%04d" % n,
		"titulo": _texto("titulos", int(e["t"])),
		"andar": andar,
		"legenda": "%s %03d — %s" % [Textos.palavra_prova(), Fase.numero_exibido(indice), _texto("legendas", int(e["l"]))],
		"cores": e["cores"],
		"pixels": e["pixels"],
	}
	var f := Fase.new()
	f._ler(dados)
	# Dificuldade por fórmula: dente de serra de 5 em 5 fases.
	var pico := n % 5 == 0
	var respiro := n % 5 == 1
	var colunas := 4 if andar > 30 else 5
	var celulas := 0
	for c in f.grade:
		if c >= 0:
			celulas += 1
	var media := clampf(float(celulas) / (12.0 + 10.0 * k), 5.0, 40.0)
	# Dente de serra: no pico, cubículos menores (mais escolhas erradas); no respiro, maiores.
	var ajuste := 0.7 if pico and k > 0.1 else (1.4 if respiro else 1.0)
	var caixa_min := maxi(1, int(media * 0.5 * ajuste))
	var caixa_max := maxi(2, int(media * 1.3 * ajuste))
	var secretas := minf(lerpf(0.3, 0.6, k), 0.66)
	# Vagas fixas; a justiça é ajustada com a semente e o tamanho dos cubículos:
	# se quem joga com atenção perde demais, tenta outra ordem e cubículos maiores.
	f.n_vagas = Fase.VAGAS
	var semente := rng.randi()
	var melhor: Array = []
	var melhor_taxa := -1.0
	for tentativa in 7:
		var escala := 1.0 + tentativa * 0.35
		f.dados["colunas"] = Gerador.gerar(f, semente + tentativa, colunas, int(caixa_min * escala), int(caixa_max * escala), secretas)
		var taxa := Robo.taxa(f.regras(), 10, n, "atento")
		if taxa > melhor_taxa:
			melhor_taxa = taxa
			melhor = f.dados["colunas"]
		if taxa >= 0.8:
			break
	f.dados["colunas"] = melhor
	f.dados["vagas"] = f.n_vagas
	return f
