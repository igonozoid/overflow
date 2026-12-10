class_name Paleta
extends RefCounted
## Departamentos da Vellum Corp. Cada cor do jogo é um departamento e tem um
## símbolo próprio, para que dê para jogar sem distinguir as cores.

const DEPARTAMENTOS := {
	"financeiro": {"nome": "Financeiro", "cor": Color("3c9149"), "simbolo": "losango"},
	"juridico": {"nome": "Jurídico", "cor": Color("3d66b8"), "simbolo": "quadrado"},
	"rh": {"nome": "RH", "cor": Color("c04e86"), "simbolo": "circulo"},
	"diretoria": {"nome": "Diretoria", "cor": Color("b83a3a"), "simbolo": "triangulo"},
	"operacoes": {"nome": "Operações", "cor": Color("cfa437"), "simbolo": "barra"},
	"ti": {"nome": "TI", "cor": Color("38a9b4"), "simbolo": "cruz"},
	"marketing": {"nome": "Marketing", "cor": Color("cf6d2e"), "simbolo": "seta"},
	"pesquisa": {"nome": "Pesquisa", "cor": Color("7a52b8"), "simbolo": "anel"},
	"arquivo": {"nome": "Arquivo", "cor": Color("b3a586"), "simbolo": "xis"},
	"limpeza": {"nome": "Limpeza", "cor": Color("c9ccd1"), "simbolo": "ponto"},
	"almoxarifado": {"nome": "Almoxarifado", "cor": Color("875c42"), "simbolo": "meia_lua"},
	"seguranca": {"nome": "Segurança", "cor": Color("464c5a"), "simbolo": "linhas"},
}


# Cores calculadas uma vez só: estas funções rodam milhares de vezes por quadro.
static var _cor := {}
static var _clara := {}
static var _escura := {}


static func cor(depto: String) -> Color:
	var c = _cor.get(depto)
	if c == null:
		var d = DEPARTAMENTOS.get(depto)
		c = d["cor"] if d != null else Color.MAGENTA
		_cor[depto] = c
	return c


static func clara(depto: String) -> Color:
	var c = _clara.get(depto)
	if c == null:
		c = cor(depto).lerp(Color.WHITE, 0.35)
		_clara[depto] = c
	return c


static func escura(depto: String) -> Color:
	var c = _escura.get(depto)
	if c == null:
		c = cor(depto).darkened(0.42)
		_escura[depto] = c
	return c


static func simbolo(depto: String) -> String:
	return DEPARTAMENTOS.get(depto, {"simbolo": "ponto"})["simbolo"]


static func nome(depto: String) -> String:
	return DEPARTAMENTOS.get(depto, {"nome": "?"})["nome"]
