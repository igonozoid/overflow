class_name Paleta
extends RefCounted
## Departamentos da Vellum Corp. Cada cor do jogo é um departamento e tem um
## símbolo próprio, para que dê para jogar sem distinguir as cores.

const DEPARTAMENTOS := {
	"financeiro": {"nome": "Financeiro", "cor": Color("3fa34d"), "simbolo": "losango"},
	"juridico": {"nome": "Jurídico", "cor": Color("3b6fd8"), "simbolo": "quadrado"},
	"rh": {"nome": "RH", "cor": Color("e0559a"), "simbolo": "circulo"},
	"diretoria": {"nome": "Diretoria", "cor": Color("d23c3c"), "simbolo": "triangulo"},
	"operacoes": {"nome": "Operações", "cor": Color("e8b931"), "simbolo": "barra"},
	"ti": {"nome": "TI", "cor": Color("34c3d0"), "simbolo": "cruz"},
	"marketing": {"nome": "Marketing", "cor": Color("ee7a2b"), "simbolo": "seta"},
	"pesquisa": {"nome": "Pesquisa", "cor": Color("8a55d6"), "simbolo": "anel"},
	"arquivo": {"nome": "Arquivo", "cor": Color("cdbb97"), "simbolo": "xis"},
	"limpeza": {"nome": "Limpeza", "cor": Color("e6e9ee"), "simbolo": "ponto"},
	"almoxarifado": {"nome": "Almoxarifado", "cor": Color("9a6646"), "simbolo": "meia_lua"},
	"seguranca": {"nome": "Segurança", "cor": Color("4a5160"), "simbolo": "linhas"},
}


static func cor(depto: String) -> Color:
	return DEPARTAMENTOS.get(depto, {"cor": Color.MAGENTA})["cor"]


static func clara(depto: String) -> Color:
	return cor(depto).lerp(Color.WHITE, 0.35)


static func escura(depto: String) -> Color:
	return cor(depto).darkened(0.42)


static func simbolo(depto: String) -> String:
	return DEPARTAMENTOS.get(depto, {"simbolo": "ponto"})["simbolo"]


static func nome(depto: String) -> String:
	return DEPARTAMENTOS.get(depto, {"nome": "?"})["nome"]
