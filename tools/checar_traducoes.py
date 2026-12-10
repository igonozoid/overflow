"""Confere se todos os textos do jogo têm tradução em todos os idiomas.

1. Todo tr("...") do código precisa existir na interface de cada idioma.
2. Textos visíveis escritos direto (Tema.botao("..."), Tema.rotulo("..."),
   draw_string(..., "...")) sem tr() são apontados.
3. Cada idioma precisa ter título e legenda das 50 fases desenhadas e as
   listas completas da fábrica.

Uso: python3 tools/checar_traducoes.py   (sai com erro se faltar algo)
"""
import glob, json, os, re, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IGNORA = ("addons/", "tools/", "tests/", "ui/editor.gd", "ui/oficina.gd")


def arquivos():
    for p in glob.glob(os.path.join(RAIZ, "**", "*.gd"), recursive=True):
        rel = os.path.relpath(p, RAIZ)
        if not rel.startswith(IGNORA) and not rel.startswith("."):
            yield rel, open(p, encoding="utf-8").read()


def main():
    falhas = []
    chaves = set()
    for rel, s in arquivos():
        for m in re.finditer(r'tr\("((?:[^"\\]|\\.)*)"\)', s):
            chaves.add(m.group(1).encode().decode("unicode_escape").encode("latin-1").decode("utf-8"))
        for n, linha in enumerate(s.splitlines(), 1):
            if linha.strip().startswith("#"):
                continue
            for m in re.finditer(r'(?:Tema\.(?:botao\w*|rotulo)|draw_string\([^)]*?,\s*[^,]+,)\(?\s*"([^"]*[A-Za-zÀ-ú]{3,}[^"]*)"', linha):
                txt = m.group(1)
                if txt in ("OVERFLOW", "VELLUM", "OVER", "FLOW", "II", "·") or txt.startswith(("res://", "CNPJ")):
                    continue
                falhas.append("%s:%d texto sem tr(): %s" % (rel, n, txt))
    # Chaves vindas de dados (nomes da loja e das skins).
    s = open(os.path.join(RAIZ, "core", "config.gd"), encoding="utf-8").read()
    chaves |= set(re.findall(r'"(?:nome|descricao)": "([^"]+)"', s))
    s = open(os.path.join(RAIZ, "core", "skins.gd"), encoding="utf-8").read()
    chaves |= set(re.findall(r'"(?:nome|descricao)": "([^"]+)"', s))
    fases = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(os.path.join(RAIZ, "levels", "f*.json")))]
    cat = json.load(open(os.path.join(RAIZ, "levels", "catalogo.json"), encoding="utf-8"))
    for arq in sorted(glob.glob(os.path.join(RAIZ, "idiomas", "*.json"))):
        d = json.load(open(arq, encoding="utf-8"))
        cod = d["codigo"]
        if cod == "pt":
            continue
        ui = d.get("interface", {})
        for k in sorted(chaves):
            if k not in ui:
                falhas.append("[%s] interface sem tradução: %s" % (cod, k))
            elif k.count("%") != ui[k].count("%"):
                falhas.append("[%s] marcadores %% diferentes: %s" % (cod, k))
        for f in fases:
            t = d.get("fases", {}).get(f["id"], {})
            for campo in ("titulo", "legenda", "dica"):
                if campo in f and campo not in t:
                    falhas.append("[%s] fase %s sem %s" % (cod, f["id"], campo))
        fab = d.get("fabrica", {})
        if len(fab.get("titulos", [])) != len(cat["titulos"]) or len(fab.get("legendas", [])) != len(cat["legendas"]):
            falhas.append("[%s] listas da fábrica incompletas" % cod)
    for f in falhas:
        print(f)
    print("%d problema(s) de tradução" % len(falhas))
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
