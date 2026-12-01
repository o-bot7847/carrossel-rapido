"""Carrossel estilo post do X. Uso: python3 carrossel.py <roteiro.json> [pasta-de-saida]
Sai 0 se tudo certo; 1 se o texto precisa mudar (linhas PROBLEMA dizem o que)."""
import json
import math
import re
import sys
import unicodedata
import zipfile
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

L, A, M = 1080, 1350, 96
TOPO, BASE = 100, A - 140
RODAPE_POST = 44 + 104  # respiro + barra de ações
TEMAS = {"claro": ("#FFFFFF", "#0F1419", "#536471"), "escuro": ("#000000", "#E7E9EA", "#8B98A5")}
FONTE = Path(__file__).resolve().parent.parent / "fontes" / "Inter.ttf"
AZUL = "#1D9BF0"
ALVO = r"(remédio|medicação|medicamento|antidepressivo|ansiolítico|tratamento)s?"

# Lista FECHADA: só o que nunca pode sair.
PROIBIDO = [
    (r"\b\d+([.,]\d+)?\s?(mg|mcg|miligramas?)\b", "dose de remédio"),
    (r"\b(cura|resultado|melhora)s? garantid[oa]s?\b", "promessa de resultado"),
    (r"\b100\s?% (eficaz|garantid[oa]|curad[oa]|de cura)", "promessa de resultado"),
    (r"(?:^|[.!?:]\s+|\n)(pare de tomar|pare com|pare|suspenda|corte|largue) (o|a|os|as|seu|sua|seus|suas) " + ALVO,
     "manda parar o remédio"),
    (r"\bantes e depois d[eoa]s? (paciente|tratamento)", "antes e depois"),
    (r"[—–]", "travessão (troque por ponto ou vírgula)"),
]


def checar(texto):
    texto = texto.replace("**", "")
    return [f'{motivo}: "{m.group(0).strip()}"' for rx, motivo in PROIBIDO for m in re.finditer(rx, texto, flags=re.I)]


@lru_cache(maxsize=None)
def fonte(tam, peso):
    f = ImageFont.truetype(str(FONTE), tam)
    try:
        val = []
        for e in f.get_variation_axes():
            nome = e["name"].decode() if isinstance(e["name"], bytes) else str(e["name"])
            val.append(peso if "eight" in nome else max(e["minimum"], min(e["maximum"], 18)))
        f.set_variation_by_axes(val)
    except Exception as erro:
        print(f"AVISO_FONTE: negrito indisponível ({type(erro).__name__})")
    return f


def limpar(t):
    """Tira emoji e símbolos que a fonte não desenha."""
    t = unicodedata.normalize("NFC", t).replace("‍", "").replace("️", "")
    return re.sub(r"[ \t]+\n", "\n", "".join(c for c in t if ord(c) < 0x2600)).strip()


def quebrar(texto, tam, largura):
    """Linhas de (pedaços, largura). [] = linha em branco. None = palavra maior que a tela."""
    n, b = fonte(tam, 430), fonte(tam, 800)
    linhas, neg = [], False
    for par in texto.split("\n"):
        if not par.strip():
            linhas.append([])
            continue
        atual, x = [], 0
        for palavra in par.split():
            pedacos = []
            for i, p in enumerate(palavra.split("**")):
                if i:
                    neg = not neg
                if p:
                    pedacos.append((p, neg))
            if not pedacos:
                continue
            w = sum((b if g else n).getlength(p) for p, g in pedacos)
            if w > largura:
                return None
            esp = n.getlength(" ") if atual else 0
            if atual and x + esp + w > largura:
                linhas.append(atual)
                atual, x, esp = [], 0, 0
            atual.append(pedacos)
            x += esp + w
        linhas.append(atual)
    return linhas


def altura(linhas, tam):
    return sum(tam * 1.34 if linha else tam * 0.72 for linha in linhas)


def avatar(caminho, nome, tam=118):
    k, im = 4, None
    if caminho:
        try:
            if str(caminho).lower().endswith((".heic", ".heif")):
                import pillow_heif
                pillow_heif.register_heif_opener()
            im = ImageOps.exif_transpose(Image.open(caminho)).convert("RGB")
            im = ImageOps.fit(im, (tam * k, tam * k), Image.LANCZOS, centering=(0.5, 0.3))
        except Exception as erro:
            print(f"AVISO_FOTO: não consegui abrir a foto ({type(erro).__name__}). Usei as iniciais.")
            im = None
    if im is None:
        im = Image.new("RGB", (tam * k, tam * k), "#2F5D62")
        ps = [p for p in re.sub(r"\b(dra?|doutora?)\b\.?", "", nome, flags=re.I).split() if p[0].isupper()]
        ini = "".join(p[0] for p in (ps[:1] + ps[-1:] if len(ps) > 1 else ps)) or nome[:1].upper()
        ImageDraw.Draw(im).text((tam * k / 2, tam * k / 2), ini, font=fonte(48 * k, 600), fill="white", anchor="mm")
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, im.size[0] - 1, im.size[1] - 1), fill=255)
    im.putalpha(mask)
    return im.resize((tam, tam), Image.LANCZOS)


def desenhar_selo(tam=38):
    s = tam * 6
    c = s / 2
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i in range(8):
        x, y, r = c + math.cos(math.pi / 4 * i) * s * .31, c + math.sin(math.pi / 4 * i) * s * .31, s * .18
        d.ellipse((x - r, y - r, x + r, y + r), fill=AZUL)
    d.ellipse((c - s * .36, c - s * .36, c + s * .36, c + s * .36), fill=AZUL)
    d.line([(s * .33, s * .51), (s * .45, s * .63), (s * .68, s * .38)], fill="white", width=int(s * .08), joint="curve")
    return im.resize((tam, tam), Image.LANCZOS)


X_FORA = [(18.244, 2.25), (21.552, 2.25), (14.325, 10.51), (22.827, 21.75), (16.17, 21.75), (10.956, 14.933),
          (4.99, 21.75), (1.68, 21.75), (9.41, 12.915), (1.254, 2.25), (8.08, 2.25), (12.793, 8.481)]
X_DENTRO = [(17.083, 19.77), (18.916, 19.77), (7.084, 4.126), (5.117, 4.126)]


@lru_cache(maxsize=None)
def icone(tipo, cor, tam):
    """Ícones num quadro de 24 x 24, desenhados grandes e reduzidos."""
    k = tam * 6 / 24
    im = Image.new("RGBA", (tam * 6, tam * 6), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    e = max(1, round(1.75 * k))

    def pt(ps):
        return [(x * k, y * k) for x, y in ps]

    def linha(ps):
        d.line(pt(ps), fill=cor, width=e, joint="curve")
        for x, y in pt((ps[0], ps[-1])):
            d.ellipse((x - e / 2, y - e / 2, x + e / 2, y + e / 2), fill=cor)

    if tipo == "x":
        d.polygon(pt(X_FORA), fill=cor)
        d.polygon(pt(X_DENTRO), fill=(0, 0, 0, 0))
    elif tipo == "responder":
        arco = [(12 + 9 * math.cos(math.radians(a)), 10.8 + 7.6 * math.sin(math.radians(a))) for a in range(110, 431, 4)]
        linha(arco + [(8.6, 22), arco[0]])
    elif tipo == "repostar":
        linha([(4.5, 7), (4.5, 17), (13, 17)])
        linha([(1.5, 9.8), (4.5, 6.6), (7.5, 9.8)])
        linha([(19.5, 17), (19.5, 7), (11, 7)])
        linha([(16.5, 14.2), (19.5, 17.4), (22.5, 14.2)])
    elif tipo == "curtir":
        c = []
        for g in range(0, 361, 4):
            t = math.radians(g)
            c.append((12 + .58 * 16 * math.sin(t) ** 3,
                      11.2 - .58 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))))
        linha(c)
    elif tipo == "ver":
        for x, y in ((4, 14), (9.3, 6), (14.6, 11), (20, 3.5)):
            linha([(x, 20.5), (x, y)])
    elif tipo == "salvar":
        linha([(5.5, 3.5), (18.5, 3.5), (18.5, 21), (12, 16.5), (5.5, 21), (5.5, 3.5)])
    elif tipo == "enviar":
        linha([(12, 15.5), (12, 3.6)])
        linha([(7.4, 8), (12, 3.4), (16.6, 8)])
        linha([(3.5, 14.5), (3.5, 20.5), (20.5, 20.5), (20.5, 14.5)])
    return im.resize((tam, tam), Image.LANCZOS)


def slide(r, texto, i, total, av):
    fundo, cor, cinza = TEMAS.get(r.get("tema", "claro"), TEMAS["claro"])
    im = Image.new("RGB", (L, A), fundo)
    d = ImageDraw.Draw(im)
    tam, minimo, larg, cab = (80 if i == 1 else 60), 40, L - 2 * M, 118 + 40
    while True:
        linhas = quebrar(texto, tam, larg)
        if linhas is not None and cab + altura(linhas, tam) + RODAPE_POST <= BASE - TOPO:
            break
        tam -= 2
        if tam < minimo:
            return None
    y = TOPO + (BASE - TOPO - cab - altura(linhas, tam) - RODAPE_POST) / 2
    im.paste(av, (M, int(y)), av)
    x, tn = M + 118 + 26, 42
    while fonte(tn, 700).getlength(r["nome"]) > L - M - x - 130 and tn > 26:
        tn -= 2
    d.text((x, y + 38), r["nome"], font=fonte(tn, 700), fill=cor, anchor="lm")
    if r.get("selo") is True:
        s = desenhar_selo()
        im.paste(s, (int(x + fonte(tn, 700).getlength(r["nome"]) + 10), int(y + 19)), s)
    d.text((x, y + 86), r["arroba"], font=fonte(34, 400), fill=cinza, anchor="lm")
    lx = icone("x", cor, 50)
    im.paste(lx, (L - M - 50, int(y + 12)), lx)
    y += cab
    n, b = fonte(tam, 430), fonte(tam, 800)
    for linha in linhas:
        if not linha:
            y += tam * 0.72
            continue
        x = M
        for pedacos in linha:
            for p, g in pedacos:
                f = b if g else n
                d.text((x, y + tam), p, font=f, fill=cor, anchor="ls")
                x += f.getlength(p)
            x += n.getlength(" ")
        y += tam * 1.34
    y += 44
    traco = "#CFD9DE" if fundo == "#FFFFFF" else "#2F3336"
    d.line((M, y, L - M, y), fill=traco, width=2)
    d.line((M, y + 104, L - M, y + 104), fill=traco, width=2)
    acoes = ("responder", "repostar", "curtir", "ver", "salvar", "enviar")
    for k, nome in enumerate(acoes):
        ic = icone(nome, cinza, 46)
        im.paste(ic, (int(M + 6 + k * (L - 2 * M - 58) / (len(acoes) - 1)), int(y + 29)), ic)
    if i == 1 and total > 1:
        d.text((M, A - 78), "arrasta pro lado →", font=fonte(30, 600), fill=cinza, anchor="lm")
    d.text((L - M, A - 78), f"{i}/{total}", font=fonte(30, 400), fill=cinza, anchor="rm")
    return im


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    arq = Path(sys.argv[1])
    r = json.loads(arq.read_text(encoding="utf-8"))
    saida = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("/mnt/user-data/outputs")
    saida.mkdir(parents=True, exist_ok=True)
    r["nome"] = limpar(r["nome"])
    r["arroba"] = "@" + limpar(r["arroba"]).lstrip("@").replace(" ", "")
    slides = [limpar(s) for s in r["slides"]]
    prob = [] if 5 <= len(slides) <= 10 else [f"tem {len(slides)} slides; use de 5 a 10"]
    for i, s in enumerate(slides, 1):
        puro = s.replace("**", "")
        lim = 110 if i == 1 else 260
        if not puro:
            prob.append(f"slide {i} vazio")
        if s.count("**") % 2:
            prob.append(f"slide {i}: destaque aberto e não fechado")
        if len(puro) > lim:
            prob.append(f"slide {i}: {len(puro)} letras; máximo {lim}")
        prob += [f"slide {i}: {a}" for a in checar(s)]
    prob += [f"legenda: {a}" for a in checar(r.get("legenda", ""))]
    ims = []
    if not prob:
        av = avatar(r.get("foto"), r["nome"])
        for i, s in enumerate(slides, 1):
            im = slide(r, s, i, len(slides), av)
            if im is None:
                prob.append(f"slide {i}: o texto não coube; encurte")
            ims.append(im)
    if prob:
        for p in prob:
            print("PROBLEMA:", p)
        return 1
    for velho in saida.glob("slide-*.png"):
        velho.unlink()
    nomes = []
    for i, im in enumerate(ims, 1):
        p = saida / f"slide-{i:02d}.png"
        im.save(p, optimize=True)
        nomes.append(p)
    leg = saida / "legenda.txt"
    leg.write_text(r.get("legenda", "").strip() + "\n", encoding="utf-8")
    with zipfile.ZipFile(saida / "carrossel.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for p in nomes + [leg]:
            z.write(p, p.name)
    cols, w, h = 4, 324, 405
    lin = -(-len(ims) // cols)
    folha = Image.new("RGB", (cols * (w + 12) + 12, lin * (h + 12) + 12), "#C9CED3")
    for k, im in enumerate(ims):
        folha.paste(im.resize((w, h), Image.LANCZOS), (12 + k % cols * (w + 12), 12 + k // cols * (h + 12)))
    conf = arq.parent / "conferir.png"
    folha.save(conf)
    print(f"OK: {len(ims)} imagens em {saida}\nCONFERIR={conf}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
