extends SceneTree
## Gera as colunas de cubículos de cada fase e mede a dificuldade com o robô.
## Uso: godot --headless --path . -s tools/gerar_fases.gd [-- fNNN]

const PARTIDAS := 120
const TENTATIVAS := 14


func _init() -> void:
	var so := OS.get_cmdline_user_args()
	var falhou := false
	for arq in Fase.lista():
		if not so.is_empty() and not so.has(arq.get_basename()):
			continue
		var caminho := Fase.PASTA + "/" + arq
		var f := Fase.carregar(caminho)
		var g: Dictionary = f.dados.get("gerar", {})
		if g.is_empty():
			continue
		# Procura a semente cuja vitória aleatória fica mais perto do alvo,
		# sem deixar a fase injusta para quem joga com atenção.
		var alvo := float(g.get("alvo", 0.8))
		var melhor := {}
		var nota := INF
		var vagas_base := int(f.dados.get("vagas", 5))
		# Procura semente e número de vagas: menos vagas aperta, mais vagas alivia.
		# Vagas fixas no jogo; o que varia é a ordem (semente) e o tamanho dos cubículos.
		var nv := Fase.VAGAS
		for escala in [1.0, 1.4, 0.75, 1.8]:
			f.n_vagas = nv
			for k in TENTATIVAS:
				var semente := int(g["semente"]) + k
				var cols := Gerador.gerar(f, semente, int(g["colunas"]), maxi(1, int(g["caixa_min"] * escala)), maxi(1, int(g["caixa_max"] * escala)), float(g.get("secretas", 0.0)))
				f.dados["colunas"] = cols
				var r := f.regras()
				r.vagas.resize(nv)
				var aleatorio := Robo.taxa(r, PARTIDAS, 7, "aleatorio")
				var atento := Robo.taxa(r, PARTIDAS, 7, "atento")
				var n := absf(aleatorio - alvo) + (10.0 if atento < 0.9 else 0.0)
				if n < nota:
					nota = n
					melhor = {"colunas": cols, "aleatorio": aleatorio, "atento": atento, "semente": semente, "vagas": nv}
				if n < 0.05:
					break
			if nota < 0.05:
				break
		f.dados["vagas"] = melhor["vagas"]
		f.n_vagas = melhor["vagas"]
		f.dados["colunas"] = melhor["colunas"]
		var aleatorio: float = melhor["aleatorio"]
		var atento: float = melhor["atento"]
		var erro := f.consistente()
		if erro != "":
			push_error(erro)
			falhou = true
			continue
		f.dados["robo"] = {"semente": melhor["semente"], "aleatorio": snappedf(aleatorio, 0.01), "atento": snappedf(atento, 0.01)}
		var n_cx := 0
		for c in f.dados["colunas"]:
			n_cx += c.size()
		print("%s  %-22s  %2dx%-2d  cores %d  cubículos %2d  vagas %d  alvo %3d%%  aleatória %3d%%  atenta %3d%%" % [
			f.id, f.titulo, f.largura, f.altura, f.letras.size(), n_cx, f.n_vagas, roundi(alvo * 100), roundi(aleatorio * 100), roundi(atento * 100)])
		if atento < 0.9:
			push_warning("%s: difícil demais para o robô atento" % f.id)
		f.dados["andar"] = int(f.dados.get("andar", 40))
		f.dados["vagas"] = int(f.dados["vagas"])
		for k in ["semente", "colunas", "caixa_min", "caixa_max"]:
			g[k] = int(g[k])
		var arquivo := FileAccess.open(ProjectSettings.globalize_path(caminho), FileAccess.WRITE)
		arquivo.store_string(_json(f.dados) + "\n")
	quit(1 if falhou else 0)


## JSON legível: uma linha por linha de pixels e por coluna.
func _json(d: Dictionary) -> String:
	var ordem := ["id", "titulo", "andar", "legenda", "dica", "en", "cores", "pixels", "vagas", "gerar", "colunas", "robo"]
	var partes: PackedStringArray = []
	for k in ordem:
		if not d.has(k):
			continue
		var v = d[k]
		var s := ""
		if k == "pixels" or k == "colunas":
			var linhas: PackedStringArray = []
			for item in v:
				linhas.append("  " + JSON.stringify(item))
			s = "[\n" + ",\n".join(linhas) + "\n ]"
		else:
			s = JSON.stringify(v)
		partes.append(" " + JSON.stringify(k) + ": " + s)
	return "{\n" + ",\n".join(partes) + "\n}"
