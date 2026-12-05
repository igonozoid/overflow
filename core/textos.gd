class_name Textos
extends RefCounted
## Traduções da interface. A chave é o texto em português, que é o idioma
## de origem; cada idioma novo é só mais um dicionário aqui. Os textos das
## fases (título, legenda, dica) ficam em cada arquivo de fase, no campo
## do idioma ("en": {...}).

const IDIOMAS := ["pt", "en"]
const NOMES := {"pt": "PORTUGUÊS", "en": "ENGLISH"}

const EN := {
	"%dº ANDAR · FASE %d": "FLOOR %d · LEVEL %d",
	"BATER O PONTO": "CLOCK IN",
	"PRÉDIO": "BUILDING",
	"LOJA": "SHOP",
	"SAIR": "QUIT",
	"IDIOMA": "LANGUAGE",
	"CONFIGURAÇÕES": "SETTINGS",
	"SOBRE": "ABOUT",
	"ESPAÇO PUBLICITÁRIO": "ADVERTISEMENT",
	"VÍDEO DO PATROCINADOR": "SPONSOR VIDEO",
	"(simulação: o anúncio de verdade entra com o SDK)": "(simulation: the real ad comes with the SDK)",
	"FECHAR SEM PRÊMIO": "CLOSE WITHOUT REWARD",
	"ASSISTIR VÍDEO · +%d CLIPES": "WATCH A VIDEO · +%d CLIPS",
	"CONTRATO VITALÍCIO": "LIFETIME CONTRACT",
	"Tira o banner de propaganda para sempre. Compra única.": "Removes the ad banner forever. One-time purchase.",
	"EM BREVE": "COMING SOON",
	"Nenhum vídeo disponível agora. Tente de novo em instantes.": "No video available right now. Try again in a moment.",
	"Saldo: %d clipes": "Balance: %d clips",
	"Clipes se ganham concluindo fases (%d na primeira vez, %d nas repetidas) e assistindo vídeos.": "Earn clips by finishing levels (%d the first time, %d on replays) and by watching videos.",
	"versão %s": "version %s",
	"Desenvolvido por": "Developed by",
	"SUPORTE E CONTATO": "SUPPORT AND CONTACT",
	"TORRE CENTRAL": "CENTRAL TOWER",
	"40 andares acima da rua. 13 abaixo. Você desce.": "40 floors above the street. 13 below. You are going down.",
	"VOLTAR": "BACK",
	"ALMOXARIFADO": "SUPPLY ROOM",
	"Clipes se ganham concluindo fases: %d na primeira vez, %d nas repetidas.": "Earn paper clips by finishing levels: %d the first time, %d on replays.",
	"COMPRAR · %d": "BUY · %d",
	"No estoque: %d": "In stock: %d",
	"Temporário": "Temp Worker",
	"Mais uma vaga na esteira nesta fase. Também salva um OVERFLOW.": "One more slot on the belt for this level. Also saves you from an OVERFLOW.",
	"Arquivo Morto": "Dead Files",
	"Devolve às colunas os cubículos parados na esteira.": "Sends idle cubicles on the belt back to the columns.",
	"Reestruturação": "Restructuring",
	"Reorganiza as colunas numa ordem que ainda tem saída.": "Reorders the columns into a sequence that can still be won.",
	"EXPEDIENTE CONCLUÍDO": "SHIFT COMPLETE",
	"+%d clipes": "+%d clips",
	"FIM DO TURNO": "END OF SHIFT",
	"PRÓXIMA FASE": "NEXT LEVEL",
	"A esteira de pendências transbordou.\nO RH foi notificado.": "The backlog belt overflowed.\nHR has been notified.",
	"CONTRATAR TEMPORÁRIO (×%d)": "HIRE A TEMP (×%d)",
	"CONTRATAR TEMPORÁRIO · %d clipes": "HIRE A TEMP · %d clips",
	"Mais uma vaga na esteira, e o expediente continua.": "One more slot on the belt, and the shift goes on.",
	"TENTAR DE NOVO": "TRY AGAIN",
	"ARQUIVADO · %s": "FILED · %s",
	"SIGILOSO": "CONFIDENTIAL",
	"INTERVALO": "BREAK",
	"CONTINUAR": "RESUME",
	"REINICIAR FASE": "RESTART LEVEL",
	"SOM": "SOUND",
	"VIBRAÇÃO": "VIBRATION",
	"SÍMBOLOS DAS CORES": "COLOR SYMBOLS",
	"EFEITOS DE TELA": "SCREEN EFFECTS",
	"LIGADO": "ON",
	"DESLIGADO": "OFF",
	"ANDAR %d": "FLOOR %d",
	"FASE %d": "LEVEL %d",
	">> ACELERADO": ">> FAST FORWARD",
	"VAGA": "SLOT",
	"VAZIO": "EMPTY",
	"+1 VAGA": "+1 SLOT",
	"ARQUIVAR": "ARCHIVE",
	"REORGANIZAR": "RESHUFFLE",
	"%s  %d clipes": "%s  %d clips",
	"%dº ANDAR": "FLOOR %d",
	"SUBSOLO %d": "BASEMENT %d",
	"fase %d de %d": "level %d of %d",
	"RUA": "STREET",
	"SUBSOLO -13": "BASEMENT -13",
	"SETOR DE PENDÊNCIAS": "BACKLOG DEPARTMENT",
}


## Registra as traduções e aplica o idioma escolhido ("auto" segue o celular).
static func aplicar(idioma: String) -> void:
	# O português é a língua de origem: o texto das chaves já é o texto final.
	# (O projeto usa "pt" como idioma reserva, senão o Godot cairia no inglês.)
	if TranslationServer.get_translation_object("en") == null:
		var t := Translation.new()
		t.locale = "en"
		for k in EN:
			t.add_message(k, EN[k])
		TranslationServer.add_translation(t)
	var loc := idioma
	if loc == "auto" or not IDIOMAS.has(loc):
		loc = OS.get_locale_language()
		if not IDIOMAS.has(loc):
			loc = "en"
	TranslationServer.set_locale(loc)


static func atual() -> String:
	var l := TranslationServer.get_locale().substr(0, 2)
	return l if IDIOMAS.has(l) else "pt"


## O próximo idioma da lista (para o botão que alterna).
static func proximo() -> String:
	var i := IDIOMAS.find(atual())
	return IDIOMAS[(i + 1) % IDIOMAS.size()]
