extends CanvasLayer
## Editor de fases (modo de teste). Pinta a imagem da fase numa grade com as
## cores dos departamentos, ajusta a dificuldade, testa com o robô, joga na
## hora e salva o arquivo da fase (em user://editor/ e na área de transferência).
## A grade de pintura é o módulo reutilizável addons/editor_pixel (GradePixel);
## aqui fica só o que é do OverFlow: departamentos, dificuldade, robô e jogar.

signal jogar(fase: Fase)
signal fechou

const DEPTOS := ["financeiro", "juridico", "rh", "diretoria", "operacoes", "ti", "marketing", "pesquisa",
		"arquivo", "limpeza", "almoxarifado", "seguranca"]
const LETRAS := "gbhryspoawmk"

var titulo := "Nova fase"
var legenda := ""
var colunas := 3
var vagas := 4
var caixa_min := 4
var caixa_max := 10
var secretas := 0.2

var _tela := Vector2(540, 960)
var _quadro: GradePixel
var _info: Label
var _botoes_cor: Array[Button] = []
var _botoes_ferr := {}
var _campos := {}


func _ready() -> void:
	layer = 12
	process_mode = Node.PROCESS_MODE_ALWAYS
	_tela = get_viewport().get_visible_rect().size
	var fundo := ColorRect.new()
	fundo.color = Color("0b0d12")
	fundo.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(fundo)
	var seguro := Config.margens_seguras(get_viewport())
	var rolagem := ScrollContainer.new()
	rolagem.position = Vector2(10, 10 + seguro.x)
	rolagem.size = Vector2(_tela.x - 20, _tela.y - 20 - seguro.x - seguro.y)
	rolagem.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	fundo.add_child(rolagem)
	var caixa := VBoxContainer.new()
	caixa.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	caixa.add_theme_constant_override("separation", 8)
	rolagem.add_child(caixa)
	# Cabeçalho.
	var topo := HBoxContainer.new()
	caixa.add_child(topo)
	var t := Tema.rotulo("EDITOR DE FASES", 22, Color("8fd9c2"), Config.fonte_titulo)
	t.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	t.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	topo.add_child(t)
	topo.add_child(_botao("FECHAR", func(): fechou.emit(); queue_free(), 110))
	# Quadro de pintura.
	_quadro = GradePixel.new()
	_quadro.paleta = DEPTOS.map(func(d): return Paleta.cor(d))
	_quadro.desenha_celula = func(ci, r, c): Desenho.bloco(ci, r, DEPTOS[c], Config.simbolos)
	_quadro.custom_minimum_size = Vector2(_tela.x - 20, _tela.x - 20)
	_quadro.nova(16, 16)
	_quadro.mudou.connect(_atualiza)
	caixa.add_child(_quadro)
	_info = Tema.rotulo("", 13, Color("8a93a6"))
	caixa.add_child(_info)
	# Paleta de departamentos (duas fileiras).
	for fileira in 2:
		var linha := HBoxContainer.new()
		linha.add_theme_constant_override("separation", 6)
		caixa.add_child(linha)
		for k in 6:
			var i := fileira * 6 + k
			var b := Button.new()
			b.custom_minimum_size = Vector2((_tela.x - 20 - 30) / 6.0, 40)
			b.focus_mode = Control.FOCUS_NONE
			b.add_theme_stylebox_override("normal", _caixa_cor(Paleta.cor(DEPTOS[i]), false))
			b.add_theme_stylebox_override("hover", _caixa_cor(Paleta.cor(DEPTOS[i]), false))
			b.add_theme_stylebox_override("pressed", _caixa_cor(Paleta.cor(DEPTOS[i]), true))
			b.pressed.connect(func():
				_quadro.cor_atual = i
				if _quadro.ferramenta in ["borracha", "conta_gotas"]:
					_quadro.ferramenta = "pincel"
				_atualiza())
			linha.add_child(b)
			_botoes_cor.append(b)
	# Ferramentas.
	var ferr := HBoxContainer.new()
	ferr.add_theme_constant_override("separation", 6)
	caixa.add_child(ferr)
	for par in [["pincel", "PINCEL"], ["borracha", "BORRACHA"], ["balde", "BALDE"], ["conta_gotas", "PEGAR COR"]]:
		var nome: String = par[0]
		var b := _botao(par[1], func(): _quadro.ferramenta = nome; _atualiza(), (_tela.x - 20 - 18) / 4.0)
		ferr.add_child(b)
		_botoes_ferr[nome] = b
	var ferr2 := HBoxContainer.new()
	ferr2.add_theme_constant_override("separation", 6)
	caixa.add_child(ferr2)
	var terco := (_tela.x - 20 - 12) / 3.0
	ferr2.add_child(_botao("DESFAZER", func(): _quadro.desfazer(), terco))
	ferr2.add_child(_botao("LIMPAR", func(): _quadro.limpar(), terco))
	ferr2.add_child(_botao("ESPELHAR", func(): _quadro.espelhar(), terco))
	# Tamanho e fase existente.
	caixa.add_child(_rotulo_secao("TAMANHO E ORIGEM"))
	caixa.add_child(_numero("largura", "Largura", 6, 40, 16))
	caixa.add_child(_numero("altura", "Altura", 6, 40, 16))
	var redim := _botao("APLICAR TAMANHO", func(): _quadro.redimensiona(int(_campos["largura"].value), int(_campos["altura"].value)), 260)
	caixa.add_child(redim)
	var abre := HBoxContainer.new()
	caixa.add_child(abre)
	var fase_n := SpinBox.new()
	fase_n.min_value = 1
	fase_n.max_value = Fabrica.TOTAL
	fase_n.value = Config.fase + 1
	fase_n.custom_minimum_size = Vector2(140, 44)
	abre.add_child(fase_n)
	abre.add_child(_botao("ABRIR FASE", func(): _abre_fase(int(fase_n.value) - 1), 200))
	# Textos.
	caixa.add_child(_rotulo_secao("TEXTOS"))
	caixa.add_child(_texto("titulo", "Título", titulo))
	caixa.add_child(_texto("legenda", "Legenda da prova", legenda))
	# Dificuldade.
	caixa.add_child(_rotulo_secao("DIFICULDADE"))
	caixa.add_child(_numero("colunas", "Colunas de cubículos", 1, 6, colunas))
	caixa.add_child(_numero("vagas", "Vagas na esteira", 2, 8, vagas))
	caixa.add_child(_numero("caixa_min", "Cubículo mínimo", 1, 60, caixa_min))
	caixa.add_child(_numero("caixa_max", "Cubículo máximo", 1, 80, caixa_max))
	caixa.add_child(_numero("secretas", "Fichas sigilosas (%)", 0, 90, int(secretas * 100)))
	var robo := Tema.rotulo("", 15, Color("e8c76a"))
	robo.name = "Robo"
	caixa.add_child(_botao("TESTAR COM O ROBÔ", func(): robo.text = _testa(), 300))
	caixa.add_child(robo)
	# Ações.
	caixa.add_child(_rotulo_secao("FASE PRONTA"))
	caixa.add_child(_botao("JOGAR AGORA", func():
		var f := _monta_fase()
		if f:
			jogar.emit(f)
			queue_free(), 300))
	var salvo := Tema.rotulo("", 13, Color("8a93a6"))
	caixa.add_child(_botao("SALVAR E COPIAR", func(): salvo.text = _salva(), 300))
	caixa.add_child(salvo)
	var fim := Control.new()
	fim.custom_minimum_size = Vector2(0, 40)
	caixa.add_child(fim)
	_atualiza()


# ------------------------------------------------------------- fase

func _abre_fase(i: int) -> void:
	var lista := Fase.lista()
	var f: Fase = Fase.carregar(lista[i]) if i < lista.size() else Fabrica.criar(i)
	if f == null:
		return
	var linhas: Array = []
	for y in f.altura:
		var l := ""
		for x in f.largura:
			var c := f.grade[y * f.largura + x]
			l += "." if c < 0 else LETRAS[DEPTOS.find(f.deptos[c])]
		linhas.append(l)
	_quadro.de_linhas(linhas, LETRAS)
	titulo = f.titulo
	legenda = f.legenda
	_campos["titulo"].text = titulo
	_campos["legenda"].text = legenda
	_campos["largura"].value = _quadro.largura
	_campos["altura"].value = _quadro.altura
	var g: Dictionary = f.dados.get("gerar", {})
	_campos["colunas"].value = int(g.get("colunas", f.colunas_indexadas().size()))
	_campos["vagas"].value = f.n_vagas
	if g.has("caixa_min"):
		_campos["caixa_min"].value = int(g["caixa_min"])
		_campos["caixa_max"].value = int(g["caixa_max"])
	_campos["secretas"].value = int(float(g.get("secretas", 0.2)) * 100)
	_atualiza()


func _le_campos() -> void:
	titulo = _campos["titulo"].text
	legenda = _campos["legenda"].text
	colunas = int(_campos["colunas"].value)
	vagas = int(_campos["vagas"].value)
	caixa_min = int(_campos["caixa_min"].value)
	caixa_max = maxi(caixa_min, int(_campos["caixa_max"].value))
	secretas = _campos["secretas"].value / 100.0


func _dados() -> Dictionary:
	_le_campos()
	var usadas := {}
	for c in _quadro.contagem():
		usadas[LETRAS[c]] = DEPTOS[c]
	var linhas := _quadro.para_linhas(LETRAS)
	return {"id": "editor", "titulo": titulo, "andar": Config.andar_da_fase(Config.fase), "legenda": legenda,
		"cores": usadas, "pixels": linhas, "vagas": vagas,
		"gerar": {"semente": randi() % 100000, "colunas": colunas, "caixa_min": caixa_min, "caixa_max": caixa_max,
			"secretas": secretas}}


func _monta_fase() -> Fase:
	var d := _dados()
	if d["cores"].is_empty():
		_info.text = "Pinte pelo menos um bloco."
		return null
	var f := Fase.new()
	f._ler(d)
	var g: Dictionary = d["gerar"]
	f.dados["colunas"] = Gerador.gerar(f, int(g["semente"]), colunas, caixa_min, caixa_max, secretas)
	f.n_vagas = vagas
	return f


func _testa() -> String:
	var f := _monta_fase()
	if f == null:
		return ""
	var r := f.regras()
	var alea := Robo.taxa(r, 80, 5, "aleatorio")
	var atento := Robo.taxa(r, 80, 5, "atento")
	var n_cx := 0
	for c in f.colunas_indexadas():
		n_cx += c.size()
	var nota := "fácil"
	if alea < 0.4:
		nota = "difícil"
	elif alea < 0.75:
		nota = "média"
	if atento < 0.9:
		nota += " (injusta: quem joga com atenção perde muito; aumente as vagas)"
	return "%d cubículos · ao acaso vence %d%% · com atenção %d%% · %s" % [n_cx, roundi(alea * 100), roundi(atento * 100), nota]


func _salva() -> String:
	var f := _monta_fase()
	if f == null:
		return ""
	var d: Dictionary = f.dados
	d["id"] = "editor_%s" % Time.get_datetime_string_from_system().replace(":", "").replace("-", "").replace("T", "_")
	var texto := JSON.stringify(d, " ")
	DirAccess.make_dir_recursive_absolute("user://editor")
	var caminho := "user://editor/%s.json" % d["id"]
	var arq := FileAccess.open(caminho, FileAccess.WRITE)
	if arq:
		arq.store_string(texto)
	DisplayServer.clipboard_set(texto)
	return "Salvo em %s e copiado. Cole a fase na conversa para eu incluir no jogo." % caminho


# ------------------------------------------------------------- interface

func _atualiza() -> void:
	if _quadro == null or _info == null:
		return
	for i in _botoes_cor.size():
		_botoes_cor[i].text = "●" if i == _quadro.cor_atual and _quadro.ferramenta != "borracha" else ""
	for nome in _botoes_ferr:
		_botoes_ferr[nome].add_theme_color_override("font_color", Color("8fd9c2") if nome == _quadro.ferramenta else Color("e9e6df"))
	var cont := _quadro.contagem()
	var blocos := 0
	for c in cont:
		blocos += int(cont[c])
	_info.text = "%d×%d · %d blocos · %d cores · cor: %s" % [_quadro.largura, _quadro.altura, blocos, cont.size(), Paleta.nome(DEPTOS[_quadro.cor_atual])]


func _botao(txt: String, acao: Callable, w: float) -> Button:
	var b := Tema.botao(txt, w, 14)
	b.custom_minimum_size.y = 44
	b.pressed.connect(acao)
	return b


func _rotulo_secao(txt: String) -> Label:
	var l := Tema.rotulo(txt, 15, Color("8fd9c2"), Config.fonte_titulo)
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	return l


func _numero(chave: String, nome: String, minimo: int, maximo: int, valor: int) -> HBoxContainer:
	var h := HBoxContainer.new()
	var l := Tema.rotulo(nome, 15)
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	l.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	h.add_child(l)
	var s := SpinBox.new()
	s.min_value = minimo
	s.max_value = maximo
	s.value = valor
	s.custom_minimum_size = Vector2(140, 40)
	h.add_child(s)
	_campos[chave] = s
	return h


func _texto(chave: String, nome: String, valor: String) -> VBoxContainer:
	var v := VBoxContainer.new()
	var l := Tema.rotulo(nome, 14, Color("a7aebb"))
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_LEFT
	v.add_child(l)
	var e := LineEdit.new()
	e.text = valor
	e.custom_minimum_size = Vector2(0, 42)
	v.add_child(e)
	_campos[chave] = e
	return v


func _caixa_cor(c: Color, marcada: bool) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = c
	s.border_color = Color.WHITE if marcada else c.darkened(0.5)
	s.set_border_width_all(3 if marcada else 2)
	return s
