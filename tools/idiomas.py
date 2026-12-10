"""Gera os arquivos de idioma (idiomas/*.json) e o modelo de tradução.

- Português é a língua de origem: as chaves são o próprio texto em português.
- Inglês sai do que já existe no código e nas fases; espanhol de tools/idiomas_es.py.
- O modelo para a comunidade fica em docs/traducao/modelo.csv (abre em qualquer planilha).

Uso: python3 tools/idiomas.py            (gera tudo)
     python3 tools/idiomas.py xx.csv     (converte uma tradução recebida em idiomas/xx.json)
"""
import csv, glob, json, os, re, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))

EXTRA_EN = {
    "MENU": "MENU",
    "SONS": "SOUND EFFECTS",
    "MÚSICA": "MUSIC",
    "AUTOMÁTICO (IDIOMA DO CELULAR)": "AUTOMATIC (PHONE LANGUAGE)",
    "Quer ver o jogo no seu idioma? Veja como traduzir no GitHub do jogo.": "Want the game in your language? See how to translate it on the game's GitHub.",
}
EXTRA_PT = list(EXTRA_EN.keys())


def ler_textos():
    # Fonte do inglês: idiomas/en.json (as traduções saíram do código para os arquivos).
    en = os.path.join(RAIZ, "idiomas", "en.json")
    if os.path.exists(en):
        return dict(json.load(open(en, encoding="utf-8"))["interface"])
    s = open(os.path.join(RAIZ, "core", "textos.gd"), encoding="utf-8").read()
    pares = re.findall(r'^\t"((?:[^"\\]|\\.)*)": "((?:[^"\\]|\\.)*)",$', s, re.M)
    dec = lambda t: t.encode().decode("unicode_escape").encode("latin-1").decode("utf-8")
    return {dec(a): dec(b) for a, b in pares}


def ler_fabrica():
    """Títulos e legendas das fases 51 a 1000, em pares (português, outro idioma)."""
    t = json.load(open(os.path.join(RAIZ, "tools", "desenhos", "fabrica_textos.json"), encoding="utf-8"))
    return t


def ler_fases():
    r = {}
    for f in sorted(glob.glob(os.path.join(RAIZ, "levels", "f*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        r[d["id"]] = d
    return r


def main():
    if len(sys.argv) > 1 and sys.argv[1].endswith(".csv"):
        return importar(sys.argv[1])
    ui_en = ler_textos()
    ui_en.update(EXTRA_EN)
    fab = ler_fabrica()
    tit = list(zip(fab["pt"]["titulos"], fab["en"]["titulos"]))
    leg = list(zip(fab["pt"]["legendas"], fab["en"]["legendas"]))
    fases = ler_fases()
    pt_ui = list(ui_en.keys())
    os.makedirs(os.path.join(RAIZ, "idiomas"), exist_ok=True)
    # Português: só o nome; os textos são as próprias chaves.
    json.dump({"codigo": "pt", "nome": "Português", "prova": "Prova"},
              open(os.path.join(RAIZ, "idiomas", "pt.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    en = {"codigo": "en", "nome": "English", "prova": "Exhibit", "interface": ui_en, "fases": {},
          "fabrica": {"titulos": [b for a, b in tit], "legendas": [b for a, b in leg]}}
    for fid, d in fases.items():
        e = d.get("en", {})
        en["fases"][fid] = {k: e[k] for k in ("titulo", "legenda", "dica") if k in e}
    json.dump(en, open(os.path.join(RAIZ, "idiomas", "en.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    import idiomas_es as es_src
    es = {"codigo": "es", "nome": "Español", "prova": es_src.PROVA, "interface": es_src.UI, "fases": {},
          "fabrica": fab["es"]}
    for fid, (t, l, h) in es_src.FASES.items():
        es["fases"][fid] = {"titulo": t, "legenda": l}
        if h:
            es["fases"][fid]["dica"] = h
    faltam = [k for k in pt_ui if k not in es_src.UI]
    if faltam:
        print("espanhol sem tradução para:", faltam)
    json.dump(es, open(os.path.join(RAIZ, "idiomas", "es.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # Modelo para a comunidade: chave, português, inglês (referência), tradução.
    destino = os.path.join(RAIZ, "docs", "traducao", "modelo.csv")
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8", newline="") as fp:
        w = csv.writer(fp)
        w.writerow(["chave", "portugues", "english", "traducao"])
        w.writerow(["@codigo", "pt", "en", ""])
        w.writerow(["@nome", "Português", "English", ""])
        w.writerow(["@prova", "Prova", "Exhibit", ""])
        for k in pt_ui:
            w.writerow(["ui:" + k, k, ui_en[k], ""])
        for fid, d in fases.items():
            e = en["fases"][fid]
            for campo in ("titulo", "legenda", "dica"):
                if campo in d:
                    w.writerow(["fase:%s:%s" % (fid, campo), d[campo], e.get(campo, ""), ""])
        for i, (a, b) in enumerate(tit):
            w.writerow(["fabrica:titulo:%d" % i, a, b, ""])
        for i, (a, b) in enumerate(leg):
            w.writerow(["fabrica:legenda:%d" % i, a, b, ""])
    print("idiomas gerados; modelo:", destino)


def importar(caminho):
    linhas = list(csv.DictReader(open(caminho, encoding="utf-8")))
    meta = {l["chave"][1:]: l["traducao"].strip() for l in linhas if l["chave"].startswith("@")}
    d = {"codigo": meta["codigo"], "nome": meta["nome"], "prova": meta.get("prova", "Prova"),
         "interface": {}, "fases": {}, "fabrica": {"titulos": [], "legendas": []}}
    tit, leg = {}, {}
    for l in linhas:
        k, t = l["chave"], l["traducao"]
        if not t.strip() or k.startswith("@"):
            continue
        if k.startswith("ui:"):
            d["interface"][k[3:]] = t
        elif k.startswith("fase:"):
            _, fid, campo = k.split(":")
            d["fases"].setdefault(fid, {})[campo] = t
        elif k.startswith("fabrica:titulo:"):
            tit[int(k.split(":")[2])] = t
        elif k.startswith("fabrica:legenda:"):
            leg[int(k.split(":")[2])] = t
    d["fabrica"]["titulos"] = [tit[i] for i in sorted(tit)]
    d["fabrica"]["legendas"] = [leg[i] for i in sorted(leg)]
    destino = os.path.join(RAIZ, "idiomas", d["codigo"] + ".json")
    json.dump(d, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("gravado", destino)


if __name__ == "__main__":
    main()
