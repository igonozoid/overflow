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
