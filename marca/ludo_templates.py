"""Ludo Group – biblioteca de layouts editoriais para Instagram.

Formatos: feed/carrossel 1080x1350 (padrão) e story/reels 1080x1920.
    set_formato("story")  # antes de gerar artes 9:16 (Stories e Reels)
    set_formato("feed")   # volta ao 4:5
Carrossel: gere cada slide com page="01/05" e swipe=True na capa (editorial).
Reels de artes: reel([img1, img2, ...], ...) está DESATIVADO desde 26/10/2026 (regra do usuário: vídeo só com
gravação real da pasta do Drive). Conteúdo de artes vira Carrossel ou Feed.

Layouts: editorial, pontos, numero (big_size para números longos), manifesto,
fluxo (diagrama estilo Sankey: origem → destinos, valores proporcionais),
grafico (dados oficiais em barras/linha; referencia=(valor, rótulo) traça linha de meta/teto),
degraus (decisões que valem até a próxima, como a meta Selic por reunião do Copom: uma data por decisão,
         degraus em vez de diagonais; NUNCA use grafico(tipo='linha') para a trajetória da Selic),
foto (foto real de pessoas/eventos da pasta fotos/, com véu marinho e título),
frase (foto do Luis + frase com destaque: fala real dele entre aspas ou informação relevante;
       modo="base" = foto em tela cheia e frase em faixas cor de papel; modo="topo" = frase no alto, foto embaixo).
Vídeo real: reel_de_video("fotos/<video>.mp4", "posts/AAAA-MM-DD-slug.mp4", title=[...]).

Uso:
    import sys; sys.path.insert(0, "marca")
    from ludo_templates import *
    img = editorial(label="Planejamento tributário", title=["O novo imposto", "sobre *dividendos*"],
                    body="Texto curto...", foot="Ludo Law · Ludo A&T")
    img.save("posts/AAAA-MM-DD-slug.jpg", "JPEG", quality=94)

Convenção de títulos: lista de linhas; trechos entre *asteriscos* saem em itálico
na cor de destaque. Rode sempre a partir da raiz do repositório.
"""
from PIL import Image, ImageDraw, ImageFont
import math
import os

W, H = 1080, 1350
M = 96   # margem lateral
TOP = 0  # deslocamento vertical do conteúdo (story: afasta da área da interface do Instagram)
BOT = 0  # margem inferior extra do rodapé (story)

def set_formato(fmt):
    """'feed' (1080x1350, feed e carrossel) ou 'story' (1080x1920, Stories e Reels)."""
    global H, TOP, BOT
    if fmt == "story":
        H, TOP, BOT = 1920, 260, 260
    else:
        H, TOP, BOT = 1350, 0, 0
BASE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(BASE, "fontes")

def _h(x):
    x = x.lstrip("#"); return tuple(int(x[i:i + 2], 16) for i in (0, 2, 4))

NAVY, BLUE, GRAPH = _h("00214d"), _h("5271ff"), _h("4c4c4c")
G1, G2, OFF, CARAMEL = _h("bfbfbf"), _h("d9d9d9"), _h("fffff9"), _h("a2876c")
PAPER = _h("f6f4ee")  # off-white quente para fundos editoriais

def font(kind, size):
    files = {
        "serif": "playfair-display-400-normal.ttf",
        "serif-i": "playfair-display-400-italic.ttf",
        "display": "playfair-display-400-normal.ttf",
        "display-i": "playfair-display-400-italic.ttf",
        "sans-l": "manrope-300-normal.ttf",
        "sans": "manrope-400-normal.ttf",
        "sans-m": "manrope-500-normal.ttf",
        "sans-sb": "manrope-600-normal.ttf",
        "sans-b": "manrope-700-normal.ttf",
    }
    return ImageFont.truetype(os.path.join(FD, files[kind]), size)

def _logo(name, width):
    im = Image.open(os.path.join(BASE, name)).convert("RGBA")
    im = im.crop(im.split()[3].getbbox())
    return im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)

def _tint(im, color, alpha=1.0):
    a = im.split()[3].point(lambda v: int(v * alpha))
    out = Image.new("RGBA", im.size, color + (0,)); out.putalpha(a); return out

def spaced(d, x, y, text, f, fill, track=0.28):
    """Texto em caixa alta com espaçamento entre letras. Retorna largura."""
    x0 = x
    for ch in text.upper():
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + f.size * track
    return x - x0

def spaced_width(d, text, f, track=0.28):
    return sum(d.textlength(c, font=f) + f.size * track for c in text.upper())

def rich_line(d, x, y, line, size, color, accent, serif=True):
    """Desenha uma linha com trechos *itálicos* em cor de destaque."""
    parts = line.split("*")
    for i, p in enumerate(parts):
        if not p: continue
        it = i % 2 == 1
        f = font(("serif-i" if it else "serif") if serif else ("display-i" if it else "display"), size)
        d.text((x, y), p, font=f, fill=accent if it else color)
        x += d.textlength(p, font=f)
    return x

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def _footer(img, d, dark, foot, page=None, swipe=False):
    col = G2 if dark else GRAPH
    H = img.height - BOT
    rule = (255, 255, 255, 60) if dark else (0, 33, 77, 50)
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.line([M, H - 150, W - M, H - 150], fill=rule, width=1)
    img.alpha_composite(ov)
    logo = _logo("logo-branco-transparente.png" if dark else "logo-cinza-transparente.png", 150)
    if not dark: logo = _tint(logo, NAVY)
    img.alpha_composite(logo, (M, H - 112))
    f = font("sans-m", 17)
    txt = foot or "ludogroup.com.br"
    wdt = spaced_width(d, txt, f, 0.22)
    spaced(d, W - M - wdt, H - 96, txt, f, col, 0.22)
    if page:
        spaced(d, M, H - 190, page, f, col, 0.22)
    if swipe:
        fs = font("sans-m", 17); t = "DESLIZE"
        ax = W - M; ay = H - 186
        d.line([ax - 44, ay, ax, ay], fill=col, width=2)
        d.line([ax - 10, ay - 7, ax, ay], fill=col, width=2); d.line([ax - 10, ay + 7, ax, ay], fill=col, width=2)
        spaced(d, ax - 60 - spaced_width(d, t, fs, 0.22), ay - 12, t, fs, col, 0.22)

def _gradient(c1, c2, c3=None):
    g = Image.new("RGB", (W, H)); px = g.load()
    for y in range(H):
        for x in range(0, W, 2):
            t = x / W * 0.35 + y / H * 0.65
            if c3 and t > 0.55:
                u = (t - 0.55) / 0.45; a, b = c2, c3
            else:
                u = t / (0.55 if c3 else 1); a, b = c1, c2
            c = tuple(int(a[i] + (b[i] - a[i]) * min(u, 1)) for i in range(3))
            px[x, y] = c
            if x + 1 < W: px[x + 1, y] = c
    return g.convert("RGBA")

# ---------------------------------------------------------------- LAYOUTS

def editorial(label, title, body=None, foot=None, dark=False, page=None, title_size=84, swipe=False):
    """Capa editorial: selo em caixa alta, título serifado grande, corpo curto.
    dark=False -> papel off-white com texto marinho; dark=True -> marinho profundo."""
    bg = NAVY if dark else PAPER
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    ink, soft, acc = (OFF, G2, _h("8fa5ff")) if dark else (NAVY, GRAPH, BLUE)
    sym = _tint(_logo("simbolo-branco.png", 520), OFF if dark else NAVY, 0.06 if dark else 0.05)
    img.alpha_composite(sym, (W - 380, 120 + TOP))
    d.line([M, 150 + TOP, M + 56, 150 + TOP], fill=CARAMEL, width=2)
    spaced(d, M, 170 + TOP, label, font("sans-sb", 20), soft)
    y = 300 + TOP
    for line in title:
        rich_line(d, M - 4, y, line, title_size, ink, acc); y += int(title_size * 1.18)
    if body:
        y += 40
        fb = font("sans-l", 32)
        for l in wrap(d, body, fb, W - 2 * M - 120):
            d.text((M, y), l, font=fb, fill=soft); y += 48
    _footer(img, d, dark, foot, page, swipe)
    return img.convert("RGB")

def manifesto(quote, author=None, label=None, foot=None, page=None):
    """Frase de impacto centralizada sobre degradê da marca, símbolo em marca d'água."""
    img = _gradient(BLUE, NAVY, (6, 12, 30)); d = ImageDraw.Draw(img)
    sym = _tint(_logo("simbolo-branco.png", 760), OFF, 0.07)
    img.alpha_composite(sym, ((W - sym.width) // 2, 230 + TOP))
    if label:
        f = font("sans-sb", 19); wdt = spaced_width(d, label, f)
        spaced(d, (W - wdt) / 2, 200 + TOP, label, f, G2)
    size = 70; y = 500 + TOP
    for line in quote:
        plain = line.replace("*", "")
        f = font("serif", size)
        x = (W - d.textlength(plain, font=f)) / 2
        rich_line(d, x, y, line, size, OFF, _h("aab8ff")); y += int(size * 1.25)
    if author:
        f = font("sans-m", 20); y += 30; wdt = spaced_width(d, author, f)
        spaced(d, (W - wdt) / 2, y, author, f, G2)
    _footer(img, d, True, foot, page)
    return img.convert("RGB")

def pontos(label, title, items, foot=None, dark=False, title_size=64, page=None):
    """Título + 2 a 4 pontos numerados em estilo editorial (01, 02, 03)."""
    bg = NAVY if dark else PAPER
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    ink, soft, acc = (OFF, G2, _h("8fa5ff")) if dark else (NAVY, GRAPH, BLUE)
    rule = (255, 255, 255, 50) if dark else (0, 33, 77, 40)
    d.line([M, 150 + TOP, M + 56, 150 + TOP], fill=CARAMEL, width=2)
    spaced(d, M, 170 + TOP, label, font("sans-sb", 20), soft)
    y = 260 + TOP
    for line in title:
        rich_line(d, M - 3, y, line, title_size, ink, acc); y += int(title_size * 1.2)
    y += 50
    fn, ft, fb = font("serif-i", 44), font("sans-sb", 30), font("sans-l", 26)
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for i, (t, b) in enumerate(items, 1):
        od.line([M, y, W - M, y], fill=rule, width=1)
        y += 28
        d.text((M, y - 10), f"{i:02d}", font=fn, fill=CARAMEL)
        d.text((M + 120, y), t, font=ft, fill=ink)
        yy = y + 46
        for l in wrap(d, b, fb, W - 2 * M - 120):
            d.text((M + 120, yy), l, font=fb, fill=soft); yy += 38
        y = yy + 28
    img.alpha_composite(ov)
    _footer(img, d, dark, foot, page)
    return img.convert("RGB")

def numero(label, big, caption, body=None, foot=None, page=None, big_size=250):
    """Número/dado em destaque monumental (ex.: 'R$ 50 mil', '10%').
    big_size: reduza (ex.: 200) quando o número for longo, como 'R$ 522,90' (limite: largura útil da arte)."""
    img = Image.new("RGBA", (W, H), NAVY + (255,)); d = ImageDraw.Draw(img)
    d.line([M, 150 + TOP, M + 56, 150 + TOP], fill=CARAMEL, width=2)
    spaced(d, M, 170 + TOP, label, font("sans-sb", 20), G2)
    fbig = font("display", big_size)
    while big_size > 120 and d.textlength(big, font=fbig) > W - 2 * M + 10:
        big_size -= 6; fbig = font("display", big_size)   # nunca ultrapassa a margem
    d.text((M - 10, 300 + TOP), big, font=fbig, fill=OFF)
    y = 300 + int(big_size * 1.6) + TOP
    for l in caption:
        rich_line(d, M, y, l, 50, OFF, _h("8fa5ff")); y += 64
    if body:
        y += 30; fb = font("sans-l", 30)
        for l in wrap(d, body, fb, W - 2 * M - 80):
            d.text((M, y), l, font=fb, fill=G2); y += 44
    _footer(img, d, True, foot, page)
    return img.convert("RGB")


def fmt_valor(v, unidade="", casas=None):
    """Número no padrão brasileiro com unidade: fmt_valor(13.75, '%') -> '13,75%'; 'R$' vai antes."""
    s = f"{v:,.{2 if casas is None else casas}f}"
    if casas is None and "." in s:
        s = s.rstrip("0").rstrip(".")          # 13.75 -> 13,75 · 14.50 -> 14,5 · 15.00 -> 15
    s = s.replace(",", "X").replace(".", ",").replace("X", ".")
    if unidade.startswith("R$"):
        return f"{unidade} {s}"
    return s + unidade


def _veu(alpha_topo=0.0, inicio=0.38, alpha_base=0.93, cor=None):
    """Véu marinho vertical (transparente em cima, denso na base) para textos sobre fotos."""
    cor = cor or NAVY
    col = Image.new("L", (1, H))
    for y in range(H):
        t = y / H
        if t < inicio:
            a = alpha_topo * (1 - t / inicio)
        else:
            u = (t - inicio) / (1 - inicio)
            a = alpha_base * (u ** 1.35)
        col.putpixel((0, y), int(255 * max(0.0, min(1.0, a))))
    mask = col.resize((W, H))
    veu = Image.new("RGBA", (W, H), cor + (0,))
    veu.putalpha(mask)
    return veu


def _bloco_inferior(img, d, label, title, body, title_size=72):
    """Selo + título + corpo, alinhados à esquerda e apoiados acima do rodapé."""
    fb = font("sans-l", 30)
    corpo = wrap(d, body, fb, W - 2 * M - 60) if body else []
    altura = (60 if label else 0) + len(title) * int(title_size * 1.18) + (30 + 44 * len(corpo) if corpo else 0)
    y = img.height - BOT - 220 - altura
    if label:
        d.line([M, y, M + 56, y], fill=CARAMEL, width=2)
        spaced(d, M, y + 18, label, font("sans-sb", 20), G2)
        y += 60
    for line in title:
        rich_line(d, M - 4, y, line, title_size, OFF, _h("aab8ff"))
        y += int(title_size * 1.18)
    if corpo:
        y += 30
        for l in corpo:
            d.text((M, y), l, font=fb, fill=G2)
            y += 44


def foto(path, title, label=None, body=None, foot=None, page=None, focus=(0.5, 0.4), swipe=False,
         title_size=72):
    """Foto real em tela cheia (pessoas, eventos, bastidores) com véu marinho, título e logo.
    path: arquivo em fotos/. focus=(x, y), de 0 a 1: ponto da foto que fica no centro do recorte
    (use a posição dos rostos). Funciona em feed (1080x1350) e story/reels (1080x1920)."""
    from PIL import ImageOps
    src = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    esc = max(W / src.width, H / src.height)
    nw, nh = int(src.width * esc + 0.5), int(src.height * esc + 0.5)
    src = src.resize((nw, nh), Image.LANCZOS)
    left = int(min(max(focus[0] * nw - W / 2, 0), nw - W))
    top = int(min(max(focus[1] * nh - H / 2, 0), nh - H))
    img = src.crop((left, top, left + W, top + H)).convert("RGBA")
    img.alpha_composite(_veu(alpha_topo=0.35, inicio=0.30 if H > 1400 else 0.36))
    d = ImageDraw.Draw(img)
    _bloco_inferior(img, d, label, title, body, title_size)
    _footer(img, d, True, foot, page, swipe)
    return img.convert("RGB")


AMPLIACAO_MAX_LUIS = 1.15   # Padrão de imagem do Luis (02/11/2026): foto pequena demais estraga a nitidez


def _recorte(path, larg, alt, focus, ampliacao_max=None):
    """Abre a foto e recorta larg x alt mantendo o ponto focus=(x, y) o mais perto possível do centro.
    ampliacao_max: recusa a foto se precisar ampliar mais que isso (fotos do Luis em frase())."""
    from PIL import ImageOps
    src = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    esc = max(larg / src.width, alt / src.height)
    if ampliacao_max and esc > ampliacao_max and os.environ.get("LIAM_PERMITIR_FOTO_PEQUENA") != "1":
        raise ValueError(f"{path}: {src.width}x{src.height} é pequena para {larg}x{alt} (ampliação {esc:.2f}x > "
                         f"{ampliacao_max}). Padrão de imagem do Luis: use foto aprovada no Banco de mídia "
                         f"(Nota da imagem >= 75) ou frase(None, ...) sem foto.")
    nw, nh = int(src.width * esc + 0.5), int(src.height * esc + 0.5)
    src = src.resize((nw, nh), Image.LANCZOS)
    left = int(min(max(focus[0] * nw - larg / 2, 0), nw - larg))
    top = int(min(max(focus[1] * nh - alt / 2, 0), nh - alt))
    return src.crop((left, top, left + larg, top + alt)).convert("RGBA")


def _veu_bloco(y_ini, y_cheio, alpha_meio, alpha_base, cor=None):
    """Véu que começa em y_ini, chega a alpha_meio em y_cheio e a alpha_base na base (texto sobre foto)."""
    cor = cor or NAVY
    col = Image.new("L", (1, H))
    for y in range(H):
        if y <= y_ini:
            a = 0.0
        elif y <= y_cheio:
            u = (y - y_ini) / max(1, y_cheio - y_ini); a = alpha_meio * (u * u * (3 - 2 * u))
        else:
            u = (y - y_cheio) / max(1, H - y_cheio); a = alpha_meio + (alpha_base - alpha_meio) * u
        col.putpixel((0, y), int(255 * max(0.0, min(1.0, a))))
    veu = Image.new("RGBA", (W, H), cor + (0,))
    veu.putalpha(col.resize((W, H)))
    return veu


def _partes(linha):
    """'texto *destaque* texto' -> [(texto, destaque?)]"""
    return [(p, i % 2 == 1) for i, p in enumerate(linha.split("*")) if p]


def _quebrar_frase(d, texto, f, maxw):
    """Quebra uma frase com *destaques* em linhas, mantendo os asteriscos abertos/fechados em cada linha."""
    palavras, linhas, cur, aberto = texto.split(), [], [], False
    for w in palavras:
        teste = " ".join(cur + [w]).replace("*", "")
        if cur and d.textlength(teste, font=f) > maxw:
            linha = " ".join(cur)
            if aberto and linha.count("*") % 2 == 1:
                linha += "*"
            linhas.append(linha)
            cur = (["*" + w] if aberto and not w.startswith("*") else [w])
        else:
            cur.append(w)
        aberto ^= (w.count("*") % 2 == 1)
    if cur:
        linhas.append(" ".join(cur))
    return linhas


def frase(path, frase, modo="base", label=None, apoio=None, assinatura="Luis Dornela", cargo=None,
          aspas=False, foot=None, page=None, swipe=False, focus=(0.5, 0.35), size=None):
    """Foto do Luis + frase (estilo dos perfis de líderes: foto grande, frase curta com destaque).
    Use para frases ditas por ele (aspas=True; texto fiel à transcrição do Banco de mídia) ou para uma
    informação/ideia relevante (aspas=False). Feed 1080x1350 ou story 1080x1920.
    path: foto em fotos/ aprovada no Padrão de imagem do Luis (Nota da imagem >= 75 no Banco de mídia).
    focus=(x, y): posição do rosto (campo Foco). path=None: frase tipográfica, sem foto (modo "topo"), para
    quando não houver foto aprovada; nunca use foto fraca só para cumprir a presença do Luis.
    Recusa (ValueError) foto que precise de ampliação > 1,15x no recorte.
    frase: lista de linhas ou texto corrido (quebra automática); trechos entre *asteriscos* são o destaque.
    modo="base": foto em tela cheia, nome nos cantos superiores, frase em faixas cor de papel na parte de baixo.
    modo="topo": fundo marinho, frase grande no alto, foto na metade de baixo, fundida ao fundo.
    label: contexto curto (ex.: "Entrevista · Jovem Pan News"). apoio: linha menor abaixo da frase.
    assinatura/cargo: crédito (só nome e cargo informados na Base ou pela equipe; None para omitir).
    Carrossel: capa com page="01/05" e swipe=True; os slides seguintes seguem nos layouts da marca."""
    texto = frase if isinstance(frase, str) else " ".join(frase)
    if modo == "topo" or path is None:
        return _frase_topo(path, frase, texto, label, apoio, assinatura, cargo, aspas, foot, page, swipe, focus, size)
    img = _recorte(path, W, H, focus, ampliacao_max=AMPLIACAO_MAX_LUIS)
    d = ImageDraw.Draw(img)
    size = size or (68 if len(texto) <= 70 else 60 if len(texto) <= 110 else 54)
    f_reg = font("serif", size)
    linhas = frase if not isinstance(frase, str) else _quebrar_frase(d, texto, f_reg, W - 2 * M - 60)
    if aspas:
        linhas = list(linhas)
        linhas[0] = "\u201c" + linhas[0]
        linhas[-1] = linhas[-1] + "\u201d"
    px, py, alt = 24, int(size * 0.20), int(size * 1.30)
    larguras = []
    for ln in linhas:
        larguras.append(sum(d.textlength(t, font=font("serif-i" if it else "serif", size)) for t, it in _partes(ln)))
    fb = font("sans-l", 28)
    apoio_l = wrap(d, apoio, fb, W - 2 * M - 40) if apoio else []
    cred = (assinatura.upper() + (f" · {cargo.upper()}" if cargo else "")) if (aspas and assinatura) else None
    bloco = (64 if label else 0) + len(linhas) * alt + (28 + 42 * len(apoio_l) if apoio_l else 0) + (58 if cred else 0)
    y = img.height - BOT - 210 - bloco
    img.alpha_composite(_veu_bloco(y - 280, y + 20, 0.72, 0.92))   # véu sob o bloco de texto e o rodapé
    if assinatura:
        img.alpha_composite(_veu(alpha_topo=0.45, inicio=0.20, alpha_base=0.0))   # sombra leve no topo
    d = ImageDraw.Draw(img)
    if assinatura:                                    # nome nos cantos superiores, discreto
        partes = assinatura.split(" ", 1)
        fn = font("sans-sb", 22)
        yn = 92 + TOP
        spaced(d, M, yn, partes[0], fn, OFF, 0.30)
        if len(partes) > 1:
            spaced(d, W - M - spaced_width(d, partes[1], fn, 0.30), yn, partes[1], fn, OFF, 0.30)
    if label:
        fl = font("sans-sb", 20); lw = spaced_width(d, label, fl)
        d.line([(W - 56) / 2, y, (W + 56) / 2, y], fill=CARAMEL, width=2)
        spaced(d, (W - lw) / 2, y + 18, label, fl, G2)
        y += 64
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for ln, lw in zip(linhas, larguras):              # faixas cor de papel, uma por linha (centralizadas)
        x = (W - lw) / 2
        od.rectangle([x - px, y, x + lw + px, y + alt - 4], fill=PAPER + (255,))
        y += alt
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img)
    y -= len(linhas) * alt
    for ln, lw in zip(linhas, larguras):
        x = (W - lw) / 2
        rich_line(d, x, y + py - int(size * 0.10), ln, size, NAVY, BLUE)
        y += alt
    if apoio_l:
        y += 28
        for l in apoio_l:
            d.text(((W - d.textlength(l, font=fb)) / 2, y), l, font=fb, fill=OFF); y += 42
    if cred:
        fc = font("sans-m", 18); cw = spaced_width(d, cred, fc, 0.24)
        spaced(d, (W - cw) / 2, y + 26, cred, fc, G2, 0.24)
    _footer(img, d, True, foot, page, swipe)
    return img.convert("RGB")


def _frase_topo(path, frase, texto, label, apoio, assinatura, cargo, aspas, foot, page, swipe, focus, size):
    """modo='topo' de frase(): fundo marinho, frase no alto, foto embaixo fundida ao fundo.
    path=None: só tipografia (frase maior, centralizada na altura), sem foto."""
    fundo = (3, 20, 48)
    img = Image.new("RGBA", (W, H), fundo + (255,))
    d = ImageDraw.Draw(img)
    if path is None:
        size = size or (76 if len(texto) <= 90 else 66 if len(texto) <= 130 else 58)
    size = size or (64 if len(texto) <= 90 else 56 if len(texto) <= 130 else 50)
    linhas = frase if not isinstance(frase, str) else _quebrar_frase(d, texto, font("serif", size), W - 2 * M)
    if aspas:
        linhas = list(linhas)
        linhas[0] = "“" + linhas[0]
        linhas[-1] = linhas[-1] + "”"
    alt = int(size * 1.24)
    fb = font("sans-l", 30)
    apoio_l = wrap(d, apoio, fb, W - 2 * M - 40) if apoio else []
    y = 150 + TOP
    if path is None:                                   # sem foto: bloco de texto no meio da arte
        bloco = (90 if label else 10) + len(linhas) * alt + (24 + 44 * len(apoio_l) if apoio_l else 0) + 60
        y = max(y, int((H - bloco) / 2) - 40)
    if label:
        d.line([M, y, M + 56, y], fill=CARAMEL, width=2)
        spaced(d, M, y + 20, label, font("sans-sb", 20), G2)
        y += 90
    else:
        y += 10
    topo_texto = y
    fim_texto = y + len(linhas) * alt + (24 + 44 * len(apoio_l) if apoio_l else 0)
    # foto na parte de baixo, começando logo abaixo do texto e fundida ao fundo
    y_foto = max(int(H * 0.36), fim_texto - 40)
    alt_foto = H - y_foto
    if path is None:
        foto_im = None
    else:
        foto_im = _recorte(path, W, alt_foto, focus, ampliacao_max=AMPLIACAO_MAX_LUIS)
    if foto_im is not None:
        mask = Image.new("L", (1, alt_foto))
        for yy in range(alt_foto):
            t = yy / alt_foto
            a = min(1.0, t / 0.30) ** 1.4 if t < 0.30 else 1.0
            if t > 0.80:                               # escurece de leve a base para o rodapé
                a = 1.0
            mask.putpixel((0, yy), int(255 * a))
        foto_im.putalpha(mask.resize((W, alt_foto)))
        img.alpha_composite(foto_im, (0, y_foto))
    img.alpha_composite(_veu_bloco(H - BOT - 330, H - BOT - 150, 0.62, 0.90, cor=fundo))   # rodapé legível
    # destaque: faixa translúcida atrás do trecho entre asteriscos (como um marca-texto discreto)
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    y = topo_texto
    for ln in linhas:
        x = M
        for t, it in _partes(ln):
            f = font("serif-i" if it else "serif", size)
            tw = d.textlength(t, font=f)
            if it:
                t0 = t.lstrip(); x0 = x + (tw - d.textlength(t0, font=f))
                od.rectangle([x0 - 10, y + int(size * 0.12), x + tw + 10, y + int(size * 1.18)],
                             fill=(255, 255, 255, 34))
            x += tw
        y += alt
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img)
    y = topo_texto
    for ln in linhas:
        rich_line(d, M, y, ln, size, OFF, OFF)
        y += alt
    if apoio_l:
        y += 24
        for l in apoio_l:
            d.text((M, y), l, font=fb, fill=G2); y += 44
    if aspas and assinatura:
        cred = assinatura.upper() + (f" · {cargo.upper()}" if cargo else "")
        spaced(d, M, y + 22, cred, font("sans-m", 18), CARAMEL, 0.24)
    _footer(img, d, True, foot, page, swipe)
    return img.convert("RGB")


def _linha_tracejada(od, xa, xb, y, cor, larg=3, traco=14, vao=10):
    x = xa
    while x < xb:
        od.line([x, y, min(x + traco, xb), y], fill=cor, width=larg); x += traco + vao


def _rotulo_referencia(d, od, ref_y, texto, x0, x1, ocupado, cor):
    """Escreve o rótulo de uma linha de referência onde não encosta na série nem nos rótulos.
    ocupado(xa, ya, xb, yb) -> True se a caixa colide com algo já desenhado."""
    f = font("sans-sb", 18); lw = spaced_width(d, texto, f, 0.22)
    for acima in (True, False):
        ya, yb = (ref_y - 36, ref_y - 8) if acima else (ref_y + 10, ref_y + 38)
        livres = [x for x in range(int(x0), int(x1 - lw) + 1, 8)
                  if not ocupado(x - 8, ya - 6, x + lw + 8, yb + 6)]
        if livres:                       # centraliza no maior trecho livre (mais respiro)
            trechos, atual = [], [livres[0]]
            for x in livres[1:]:
                if x - atual[-1] == 8: atual.append(x)
                else: trechos.append(atual); atual = [x]
            trechos.append(atual)
            melhor = max(trechos, key=len)
            spaced(d, melhor[len(melhor) // 2], ya + 3, texto, f, cor, 0.22); return
    spaced(d, x1 - lw, ref_y - 33, texto, f, cor, 0.22)   # último recurso: canto direito


def grafico(label, title, dados, unidade="", fonte=None, foot=None, dark=False, page=None,
            tipo="barras", destaque=None, title_size=60, casas=None, referencia=None):
    """Gráfico editorial com dados oficiais (sempre cite a fonte).
    dados: [(rótulo, valor), ...] com até 13 pontos. tipo='barras' (comparação) ou 'linha' (evolução).
    destaque: índice ou lista de índices realçados em azul (padrão: o último).
    referencia: (valor, 'rótulo') ou lista delas – linha tracejada caramelo, ex.: (4.5, 'Teto da meta 4,5%')."""
    refs = referencia if isinstance(referencia, list) else ([referencia] if referencia else [])
    bg = NAVY if dark else PAPER
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    ink, soft, acc = (OFF, G2, _h("8fa5ff")) if dark else (NAVY, GRAPH, BLUE)
    d.line([M, 150 + TOP, M + 56, 150 + TOP], fill=CARAMEL, width=2)
    spaced(d, M, 170 + TOP, label, font("sans-sb", 20), soft)
    y = 260 + TOP
    for line in title:
        rich_line(d, M - 3, y, line, title_size, ink, acc); y += int(title_size * 1.2)
    n = len(dados)
    if destaque is None:
        destaque = [n - 1]
    elif isinstance(destaque, int):
        destaque = [destaque]
    destaque = {i % n for i in destaque}
    vals = [v for _, v in dados]
    y0, y1 = y + 110, H - BOT - 330          # área do gráfico (deixa espaço para fonte e paginação)
    x0, x1 = M, W - M
    fv, fr = font("sans-sb", 28), font("sans-m", 21)
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    regua = (255, 255, 255, 70) if dark else (0, 33, 77, 60)
    neutro = (255, 255, 255, 70) if dark else G1 + (255,)
    realce = _h("8fa5ff") if dark else BLUE
    if tipo == "barras":
        lo = min(0.0, min(vals + [r[0] for r in refs]))
        hi = max(0.0, max(vals + [r[0] for r in refs]))
        span = (hi - lo) or 1.0
        passo = (x1 - x0) / n
        larg = passo * 0.62
        zero = y1 - (0 - lo) / span * (y1 - y0) * 0.86
        for i, (rot, v) in enumerate(dados):
            cx = x0 + passo * (i + 0.5)
            topo = zero - v / span * (y1 - y0) * 0.86
            cor = realce + (255,) if i in destaque else neutro
            od.rectangle([cx - larg / 2, min(topo, zero), cx + larg / 2, max(topo, zero)], fill=cor)
            txt = fmt_valor(v, unidade, casas)
            ty = (topo - 44) if v >= 0 else (topo + 12)
            d.text((cx - d.textlength(txt, font=fv) / 2, ty), txt, font=fv,
                   fill=(realce if i in destaque else ink))
            d.text((cx - d.textlength(rot, font=fr) / 2, y1 + 22), rot, font=fr, fill=soft)
        od.line([x0, zero, x1, zero], fill=regua, width=2)
        fref = font("sans-sb", 18)
        for rv, rt in refs:
            ry = zero - rv / span * (y1 - y0) * 0.86
            _linha_tracejada(od, x0, x1, ry, CARAMEL + (235,))
            spaced(d, x1 - spaced_width(d, rt, fref, 0.22), ry - 30, rt, fref, CARAMEL, 0.22)
    else:
        ext = vals + [r[0] for r in refs]
        lo, hi = min(ext), max(ext)
        pad = (hi - lo) * 0.18 or abs(hi) * 0.1 or 1.0
        lo, hi = lo - pad, hi + pad
        passo = (x1 - x0 - 60) / max(n - 1, 1)
        pts = [(x0 + 30 + passo * i, y1 - (v - lo) / (hi - lo) * (y1 - y0)) for i, v in enumerate(vals)]
        for k in range(4):                    # grade discreta
            gy = y0 + (y1 - y0) * k / 3
            od.line([x0, gy, x1, gy], fill=regua[:3] + (30,), width=1)
        ref_ys = []
        for rv, rt in refs:                   # referência (ex.: teto da meta) por baixo da série
            ry = y1 - (rv - lo) / (hi - lo) * (y1 - y0)
            _linha_tracejada(od, x0, x1, ry, CARAMEL + (235,))
            ref_ys.append((ry, rt))
        od.line(pts, fill=(ink + (255,)), width=5, joint="curve")
        caixas = []
        cada = max(1, round(n / 6))
        for i, ((px, py), (rot, v)) in enumerate(zip(pts, dados)):
            r = 11 if i in destaque else 6
            od.ellipse([px - r, py - r, px + r, py + r], fill=(realce if i in destaque else ink) + (255,))
            if i in destaque or i == 0:
                txt = fmt_valor(v, unidade, casas)
                tw = d.textlength(txt, font=fv)
                viz = pts[i - 1] if i > 0 else (pts[i + 1] if n > 1 else (px, py))
                abaixo = viz[1] < py - 4            # linha chega de cima: rótulo vai abaixo do ponto
                if i == n - 1 and n > 1:            # último ponto: rótulo à esquerda, longe da borda
                    tx = px - tw - 22
                else:
                    tx = min(max(px - tw / 2, x0), x1 - tw)
                ty = py + 20 if abaixo else py - 58
                d.text((tx, ty), txt, font=fv, fill=(realce if i in destaque else ink))
                caixas.append((tx, ty, tx + tw, ty + 38))
            caixas.append((px - r, py - r, px + r, py + r))
            if i % cada == 0 or i == n - 1:
                d.text((px - d.textlength(rot, font=fr) / 2, y1 + 22), rot, font=fr, fill=soft)

        def ocupado(xa, ya, xb, yb):
            if ya < y0 - 60 or yb > y1:
                return True
            for ax, ay, bx, by in caixas:
                if xa < bx and xb > ax and ya < by and yb > ay:
                    return True
            for (pa, qa), (pb, qb) in zip(pts, pts[1:]):
                if pb < xa - 6 or pa > xb + 6:
                    continue
                passos = int(pb - pa) + 1
                for s in range(passos + 1):
                    sx = pa + (pb - pa) * s / passos; sy = qa + (qb - qa) * s / passos
                    if xa - 6 <= sx <= xb + 6 and ya - 8 <= sy <= yb + 8:
                        return True
            return False
        for ry, rt in ref_ys:
            _rotulo_referencia(d, od, ry, rt, x0 + 30, x1, ocupado, CARAMEL)
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img)
    if fonte:
        d.text((M, y1 + 76), f"Fonte: {fonte}", font=font("sans", 20), fill=soft)
    _footer(img, d, dark, foot, page)
    return img.convert("RGB")


def degraus(label, title, dados, unidade="%", fonte=None, foot=None, dark=True, page=None, title_size=58,
            casas=2, nota=None, eixo=None):
    """Gráfico em degraus para decisões que valem até a próxima (ex.: meta Selic por reunião do Copom).
    dados: [('data da decisão', valor), ...], um ponto por decisão (até 9). Cada valor fica em linha reta
    até a decisão seguinte e cai ou sobe em degrau (nunca em diagonal). Variações ficam marcadas em caramelo
    ('−0,25'); decisão igual à anterior sai como 'mantida'. O último ponto fica em destaque.
    eixo: rótulos extras sob as datas (ex.: meses). nota: [(texto, 'sans-sb' | 'sans-m'), ...] no canto
    superior direito (área livre quando a série cai)."""
    bg = NAVY if dark else PAPER
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    ink, soft, acc = (OFF, G2, _h("8fa5ff")) if dark else (NAVY, GRAPH, BLUE)
    d.line([M, 150 + TOP, M + 56, 150 + TOP], fill=CARAMEL, width=2)
    spaced(d, M, 170 + TOP, label, font("sans-sb", 20), soft)
    y = 260 + TOP
    for line in title:
        rich_line(d, M - 3, y, line, title_size, ink, acc); y += int(title_size * 1.2)
    n = len(dados); vals = [v for _, v in dados]
    y0, y1 = y + 110, H - BOT - 330
    x0, x1 = M, W - M
    lo, hi = min(vals), max(vals)
    span = (hi - lo) or 1.0
    py0, py1 = y0 + 70, y1 - 110                     # faixa dos pontos: espaço p/ rótulos acima e abaixo
    passo = (x1 - x0 - 80) / max(n - 1, 1)
    pts = [(x0 + 40 + passo * i, py1 - (v - lo) / span * (py1 - py0)) for i, v in enumerate(vals)]
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    regua = (255, 255, 255, 70) if dark else (0, 33, 77, 60)
    od.line([x0, y1, x1, y1], fill=regua, width=2)
    for i in range(n - 1):                           # degrau: horizontal até a próxima decisão, depois vertical
        (xa, ya), (xb, yb) = pts[i], pts[i + 1]
        od.line([(xa, ya), (xb, ya), (xb, yb)], fill=ink + (255,), width=5, joint="curve")
    realce = acc
    fv, fd, fm, fdel = font("sans-sb", 28), font("sans-sb", 22), font("sans-m", 19), font("sans-sb", 20)
    for i, ((px, py), (rot, v)) in enumerate(zip(pts, dados)):
        ultimo = i == n - 1
        r = 12 if ultimo else 7
        od.ellipse([px - r, py - r, px + r, py + r], fill=(realce if ultimo else ink) + (255,))
        od.line([px, y1 - 10, px, y1], fill=regua, width=2)
        mantida = i > 0 and abs(v - vals[i - 1]) < 1e-9
        txt = fmt_valor(v, unidade, casas)
        if ultimo:
            tw = d.textlength(txt, font=font("sans-b", 34))
            d.text((min(px - tw / 2, x1 - tw), py - 66), txt, font=font("sans-b", 34), fill=realce)
            if mantida:                              # "MANTIDA" logo acima do valor em destaque
                t2 = "MANTIDA"; w2 = spaced_width(d, t2, fdel, 0.2)
                spaced(d, min(px - w2 / 2, x1 - w2), py - 100, t2, fdel, CARAMEL, 0.2)
        else:
            tw = d.textlength(txt, font=fv)
            d.text((px - tw / 2, py + 18), txt, font=fv, fill=ink)
        if i > 0 and not mantida:                    # tamanho do degrau, à esquerda do trecho vertical
            dv = v - vals[i - 1]
            t = ("−" if dv < 0 else "+") + fmt_valor(abs(dv), "", casas)
            ym = (pts[i - 1][1] + py) / 2
            d.text((px - 12 - d.textlength(t, font=fdel), ym - 12), t, font=fdel, fill=CARAMEL)
        dw = d.textlength(rot, font=fd)
        d.text((px - dw / 2, y1 + 20), rot, font=fd, fill=ink)
        if eixo:
            ew = d.textlength(eixo[i], font=fm)
            d.text((px - ew / 2, y1 + 52), eixo[i], font=fm, fill=soft)
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img)
    if nota:
        nx, ny = W - M - 385, y0 + 10
        d.line([nx, ny - 18, nx + 40, ny - 18], fill=CARAMEL, width=2)
        for k, (t, f) in enumerate(nota):
            d.text((nx, ny + k * 40), t, font=font(f, 30), fill=ink if f == "sans-sb" else soft)
    if fonte:
        d.text((M, y1 + (100 if eixo else 76)), f"Fonte: {fonte}", font=font("sans", 20), fill=soft)
    _footer(img, d, dark, foot, page)
    return img.convert("RGB")


def fluxo(label, title, origem, itens, fonte=None, foot=None, dark=False, page=None, title_size=58,
          destaque=None, nota=None):
    """Diagrama de fluxo (estilo Sankey) de uma origem para várias destinações, com faixas proporcionais.
    Para temas de dinheiro que entra e sai (orçamento público, renda da família, custos da empresa).
    origem: texto do selo acima do fluxo, ex.: 'Gasto federal 2025 · R$ 2,39 tri'.
    itens: [(valor_numérico, 'R$ 43', 'Aposentadorias e pensões do INSS'), ...] (até 7, do maior ao menor).
    destaque: índices realçados em azul (padrão: o primeiro). nota: linha curta abaixo do fluxo.
    Sempre com dados oficiais e a fonte."""
    bg = NAVY if dark else PAPER
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    ink, soft, acc = (OFF, G2, _h("8fa5ff")) if dark else (NAVY, GRAPH, BLUE)
    d.line([M, 150 + TOP, M + 56, 150 + TOP], fill=CARAMEL, width=2)
    spaced(d, M, 170 + TOP, label, font("sans-sb", 20), soft)
    y = 250 + TOP
    for line in title:
        rich_line(d, M - 3, y, line, title_size, ink, acc); y += int(title_size * 1.2)
    fo = font("sans-sb", 18)
    spaced(d, M, y + 34, origem, fo, CARAMEL, 0.22)
    y0, y1 = y + 92, H - BOT - 300 - (34 if nota else 0)
    destaque = {0} if destaque is None else ({destaque} if isinstance(destaque, int) else set(destaque))
    total = float(sum(v for v, _, _ in itens)) or 1.0
    fv, fr = font("serif", 40), font("sans-m", 21)
    xl, bw, xr = M, 18, 500
    xt = xr + bw + 26
    maxw = W - M - xt
    alturas_txt = [46 + 27 * len(wrap(d, r, fr, maxw)) for _, _, r in itens]
    gap = 14
    disp = y1 - y0
    hs = disp
    while hs > 60:                     # maior fluxo que deixa espaço para todos os rótulos
        slots = [max(v / total * hs, a) for (v, _, _), a in zip(itens, alturas_txt)]
        if sum(slots) + gap * (len(itens) - 1) <= disp:
            break
        hs -= 4
    hb = [v / total * hs for v, _, _ in itens]
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    realce = _h("8fa5ff") if dark else BLUE
    neutro = (255, 255, 255) if dark else NAVY
    ly = y0 + (disp - hs) / 2          # barra de origem centralizada
    ry = y0
    for i, ((v, vt, rot), h, slot) in enumerate(zip(itens, hb, slots)):
        cy = ry + slot / 2
        r_top, r_bot = cy - h / 2, cy + h / 2
        l_top, l_bot = ly, ly + h
        cor = realce if i in destaque else neutro
        alfa = 205 if i in destaque else (70 if dark else 46)
        pts_top, pts_bot = [], []
        xa, xb = xl + bw, xr
        for s in range(41):
            t = s / 40
            k = (1 - math.cos(t * math.pi)) / 2
            x = xa + (xb - xa) * t
            pts_top.append((x, l_top + (r_top - l_top) * k))
            pts_bot.append((x, l_bot + (r_bot - l_bot) * k))
        od.polygon(pts_top + pts_bot[::-1], fill=cor + (alfa,))
        od.rectangle([xr, r_top, xr + bw, r_bot], fill=cor + (255,))
        od.rectangle([xl, l_top, xl + bw, l_bot], fill=(ink if not dark else OFF) + (255,))
        # rótulos
        yy = cy - alturas_txt[i] / 2
        d.text((xt, yy), vt, font=fv, fill=realce if i in destaque else ink)
        yy += 50
        for l in wrap(d, rot, fr, maxw):
            d.text((xt, yy), l, font=fr, fill=soft); yy += 27
        ly += h
        ry += slot + gap
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img)
    yb = y1 + 30
    if nota:
        d.text((M, yb), nota, font=font("sans-m", 21), fill=ink); yb += 34
    if fonte:
        d.text((M, yb), f"Fonte: {fonte}", font=font("sans", 20), fill=soft)
    _footer(img, d, dark, foot, page)
    return img.convert("RGB")


def reel_de_video(entrada, saida, title=None, label=None, foot=None, inicio=0.0, duracao=None,
                  focus_x=0.5, title_size=68):
    """Reel a partir de vídeo real (pessoas, eventos, bastidores) da pasta fotos/: recorta para
    1080x1920, mantém o áudio original (ou silêncio) e sobrepõe véu marinho, título e logo.
    duracao em segundos (recomendado 8 a 60). Requer ffmpeg/ffprobe."""
    import subprocess, tempfile, json as _json
    global H, TOP, BOT
    antigo = (H, TOP, BOT)
    set_formato("story")
    try:
        cam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cam.alpha_composite(_veu(alpha_topo=0.30, inicio=0.30))
        d = ImageDraw.Draw(cam)
        if title:
            _bloco_inferior(cam, d, label, title, None, title_size)
        _footer(cam, d, True, foot)
        tmp = tempfile.mkdtemp()
        png = os.path.join(tmp, "overlay.png"); cam.save(png)
    finally:
        H, TOP, BOT = antigo
    info = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", entrada],
                          capture_output=True, text=True, check=True)
    tem_audio = any(s.get("codec_type") == "audio" for s in _json.loads(info.stdout).get("streams", []))
    corte = ["-ss", str(inicio)] + (["-t", str(duracao)] if duracao else [])
    cmd = ["ffmpeg", "-y", *corte, "-i", entrada, "-loop", "1", "-i", png]
    if not tem_audio:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    filtro = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,"
              f"crop=1080:1920:(in_w-1080)*{focus_x}:(in_h-1920)/2,fps=30,setsar=1[v];"
              f"[v][1:v]overlay=0:0:shortest=1,format=yuv420p[out]")
    cmd += ["-filter_complex", filtro, "-map", "[out]", "-map", "0:a" if tem_audio else "2:a",
            "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30", "-b:v", "5M",
            "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-shortest", "-movflags", "+faststart", saida]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return saida


def reel(frames, out, secs=3.6, fade=0.7):
    """Monta um Reel/Story em vídeo (1080x1920, H.264 + AAC silencioso, 30 fps) a partir de
    uma lista de imagens PIL 1080x1920, com leve zoom e transições suaves. Duração: ~secs por quadro.
    DESATIVADO desde 26/10/2026: vídeo só com gravação real (use os cortes do Banco de mídia ou reel_de_video).
    Para reativar, o usuário precisa liberar no Manual do LIAM; então defina LIAM_PERMITIR_REEL_DE_ARTES=1."""
    if os.environ.get("LIAM_PERMITIR_REEL_DE_ARTES") != "1":
        raise RuntimeError("reel() de artes desativado (regra do usuário, 26/10/2026): vídeo só com gravação "
                           "real. Faça Carrossel ou Feed.")
    import subprocess, tempfile
    tmp = tempfile.mkdtemp()
    paths = []
    for i, im in enumerate(frames):
        p = os.path.join(tmp, f"f{i}.png"); im.save(p); paths.append(p)
    inputs, filters = [], []
    for i, p in enumerate(paths):
        inputs += ["-loop", "1", "-t", str(secs), "-i", p]
        filters.append(f"[{i}:v]scale=1188:2112,zoompan=z='min(zoom+0.0006,1.06)':d={int(secs*30)}:"
                       f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,setsar=1,format=yuv420p[v{i}]")
    last = "v0"; off = secs - fade
    for i in range(1, len(paths)):
        filters.append(f"[{last}][v{i}]xfade=transition=fade:duration={fade}:offset={off:.2f}[x{i}]")
        last = f"x{i}"; off += secs - fade
    total = secs * len(paths) - fade * (len(paths) - 1)
    cmd = ["ffmpeg", "-y", *inputs, "-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=44100:cl=stereo",
           "-filter_complex", ";".join(filters), "-map", f"[{last}]", "-map", f"{len(paths)}:a",
           "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30", "-b:v", "4M",
           "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return out


def comparativo(label, title, a, b, nota=None, foot=None, dark=False, page=None, title_size=60):
    """Comparativo A x B em duas colunas (padrão "o que pensam x o que realmente é", conteúdo para salvar).
    a, b: (titulo_da_coluna, [itens curtos]) – até 4 itens por coluna, cada um com até ~6 palavras.
    A coluna b é a destacada (painel suave e cabeçalho em azul). nota: linha curta abaixo (ex.: fonte/regra).
    Incluído em 11/12/2026 (teste LIAM; referência visual: comparativos em duas colunas de concorrentes)."""
    bg = NAVY if dark else PAPER
    img = Image.new("RGBA", (W, H), bg + (255,)); d = ImageDraw.Draw(img)
    ink, soft, acc = (OFF, G2, _h("8fa5ff")) if dark else (NAVY, GRAPH, BLUE)
    d.line([M, 150 + TOP, M + 56, 150 + TOP], fill=CARAMEL, width=2)
    spaced(d, M, 170 + TOP, label, font("sans-sb", 20), soft)
    y = 250 + TOP
    for line in title:
        rich_line(d, M - 3, y, line, title_size, ink, acc); y += int(title_size * 1.2)
    y += 56
    gap = 60
    colw = (W - 2 * M - gap) // 2
    xa, xb = M, M + colw + gap
    fh, fi = font("sans-sb", 22), font("sans-m", 29)
    # alturas
    def linhas(itens):
        return [wrap(d, t, fi, colw - 56) for t in itens]
    la, lb = linhas(a[1]), linhas(b[1])
    alt_item = lambda ls: 30 + len(ls) * 40 + 30
    corpo = max(sum(alt_item(x) for x in la), sum(alt_item(x) for x in lb))
    topo, base = y, y + 90 + corpo
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    painel = (255, 255, 255, 20) if dark else (0, 33, 77, 14)
    od.rounded_rectangle([xb - 24, topo - 24, W - M, base + 6], radius=6, fill=painel)
    rule = (255, 255, 255, 50) if dark else (0, 33, 77, 40)
    img.alpha_composite(ov); ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for x, (cab, _), ls, cor_cab, cor_txt in ((xa, a, la, soft, soft), (xb, b, lb, acc, ink)):
        spaced(d, x, topo, cab.upper(), fh, cor_cab, 0.2)
        yy = topo + 60
        for bloco in ls:
            od.line([x, yy, x + colw - (16 if x == xb else 0), yy], fill=rule, width=1)
            yy += 28
            d.ellipse([x, yy + 14, x + 9, yy + 23], fill=CARAMEL)
            for l in bloco:
                d.text((x + 28, yy), l, font=fi, fill=cor_txt); yy += 40
            yy += 30
    img.alpha_composite(ov)
    if nota:
        fn = font("sans-l", 26); yy = base + 50
        for l in wrap(d, nota, fn, W - 2 * M):
            d.text((M, yy), l, font=fn, fill=soft); yy += 38
    _footer(img, d, dark, foot, page)
    return img.convert("RGB")
