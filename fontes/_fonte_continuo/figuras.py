"""Figuras (SVG em linha) e contas do Capítulo 2 · Divisão Justa (caso contínuo).
Uso: python3 _fonte_continuo/figuras.py
  -> lê cada _NN_*_modelo.qmd desta pasta e escreve ../_corpo_NN_*.qmd,
     trocando cada linha {{F:nome}} pela figura FIG[nome].
Todas as contas são feitas com frações exatas e verificadas com assert."""
import math, pathlib, re
from fractions import Fraction as Fr

# ---------------------------------------------------------------- cores
CHOC, BAUN, FRAMB, MOR = "#7b4a2e", "#f7e7b4", "#e4578a", "#f6a5c0"
LAR, ANAN = "#f6a13a", "#f3d54e"
COG, AZE = "#d6c4a3", "#9aa58a"
VEG, FRANGO = "#7cc26b", "#dfa064"
CINZA, BRANCO = "#c9ccd1", "#ffffff"
LINHA = "#334155"
REALCE = "#ea580c"          # laranja do tema: pedaço em destaque
ESCUROS = {CHOC, FRAMB}     # texto branco por cima

def _txtcor(fundo):
    return "#fff" if fundo in ESCUROS else "#111"

def _p(cx, cy, r, a):
    t = math.radians(a)
    return cx + r * math.cos(t), cy - r * math.sin(t)

def _setor(cx, cy, r, a1, a2):
    """Setor de a1 a a2 graus (sentido direto, a2 > a1)."""
    if a2 - a1 >= 359.999:
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/>'
    x1, y1 = _p(cx, cy, r, a1); x2, y2 = _p(cx, cy, r, a2)
    grande = 1 if a2 - a1 > 180 else 0
    return f'<path d="M{cx:.1f},{cy:.1f} L{x1:.1f},{y1:.1f} A{r:.1f},{r:.1f} 0 {grande} 0 {x2:.1f},{y2:.1f} Z"/>'

def _inter(a1, a2, b1, b2):
    """Interseção de dois intervalos de ângulos (com voltas): lista de (ini, fim) dentro de [a1, a2]."""
    res = []
    for k in (-720, -360, 0, 360, 720):
        lo, hi = max(a1, b1 + k), min(a2, b2 + k)
        if hi - lo > 1e-9:
            res.append((lo, hi))
    return res

ESCALA = 1.3   # as larguras indicadas nas figuras são multiplicadas por isto

def svg(w, h, corpo, largura=None):
    est = f' style="width:{round(largura * ESCALA)}px; max-width:100%"' if largura else ""
    return (f'```{{=html}}\n<div class="fig-continuo"><svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg"{est}'
            f' font-family="Source Sans Pro, Helvetica, Arial, sans-serif">{corpo}</svg></div>\n```')

def bolo(zonas, pecas=None, rot_zonas=(), arcos=(), afastar=14, R=150, rot_pecas=True,
         destaque=(), marg=55, extra="", largura=None, legenda=None):
    """zonas: [(a1, a2, cor, nome)]; pecas: [(a1, a2, rótulo)] que partem o círculo (sem pecas: inteiro).
    rot_zonas: [(ângulo, fração do raio, texto)] ; arcos: [(a1, a2, texto)] marcados junto ao centro.
    destaque: rótulos dos pedaços a contornar a laranja."""
    pecas = pecas or [(0, 360, "")]
    cx = cy = R + marg + afastar
    W = H = 2 * (R + marg + afastar)
    g = []
    if sum(p2 - p1 for (p1, p2, _r) in pecas) < 359.9:
        # os pedaços não cobrem o bolo todo: o bolo inteiro fica por baixo, esbatido
        for (z1, z2, cor, _n) in zonas:
            g.append(f'<g fill="{cor}" opacity=".35">{_setor(cx, cy, R, z1, z2)}</g>')
        g.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{LINHA}" stroke-width="1.5" stroke-dasharray="6 5" opacity=".6"/>')
    for (p1, p2, rp) in pecas:
        meio = (p1 + p2) / 2
        mexe = len(pecas) > 1 and rp
        dx, dy = (afastar * math.cos(math.radians(meio)), -afastar * math.sin(math.radians(meio))) if mexe else (0, 0)
        ox, oy = cx + dx, cy + dy
        for (z1, z2, cor, _n) in zonas:
            for (i1, i2) in _inter(p1, p2, z1, z2):
                g.append(f'<g fill="{cor}" stroke="none">{_setor(ox, oy, R, i1, i2)}</g>')
        realce = rp in destaque
        g.append(f'<g fill="none" stroke="{REALCE if realce else LINHA}" stroke-width="{5 if realce else 2.5}" '
                 f'stroke-linejoin="round">{_setor(ox, oy, R, p1, p2)}</g>')
        if rp and rot_pecas:
            lx, ly = _p(ox, oy, R + 16, meio)
            c = math.cos(math.radians(meio))
            anc = "start" if c > .35 else ("end" if c < -.35 else "middle")
            ly += 9 - 8 * math.sin(math.radians(meio)) - (0 if anc != "middle" else 0)
            g.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anc}" font-size="26" font-weight="700" '
                     f'fill="{REALCE if realce else "#111"}">{rp}</text>')
    for (a, fr, txt) in rot_zonas:
        cor = next((c for (z1, z2, c, _n) in zonas if _inter(a, a + 1e-6, z1, z2)), BRANCO)
        x, y = _p(cx, cy, R * fr, a)
        g.append(f'<text x="{x:.1f}" y="{y + 8:.1f}" text-anchor="middle" font-size="22" font-weight="600" '
                 f'fill="{_txtcor(cor)}">{txt}</text>')
    for (a1, a2, txt) in arcos:
        # o arco fica no pedaço que contém o ângulo (afastado com ele)
        meio = (a1 + a2) / 2
        dx = dy = 0
        if len(pecas) > 1:
            for (p1, p2, _r) in pecas:
                if _r and _inter(meio, meio + 1e-6, p1, p2):
                    m = (p1 + p2) / 2
                    dx, dy = afastar * math.cos(math.radians(m)), -afastar * math.sin(math.radians(m))
        ox, oy = cx + dx, cy + dy
        ra = 46
        x1, y1 = _p(ox, oy, ra, a1); x2, y2 = _p(ox, oy, ra, a2)
        grande = 1 if a2 - a1 > 180 else 0
        g.append(f'<path d="M{x1:.1f},{y1:.1f} A{ra},{ra} 0 {grande} 0 {x2:.1f},{y2:.1f}" fill="none" stroke="#111" stroke-width="2"/>')
        cor = next((c for (z1, z2, c, _n) in zonas if _inter(meio, meio + 1e-6, z1, z2)), BRANCO)
        tx, ty = _p(ox, oy, ra + 30, meio)
        g.append(f'<text x="{tx:.1f}" y="{ty + 8:.1f}" text-anchor="middle" font-size="22" font-weight="700" '
                 f'fill="{_txtcor(cor)}">{txt}</text>')
    g.append(extra.format(cx=cx, cy=cy, R=R))
    corpo = "".join(g)
    if legenda:
        corpo += _legenda(legenda, 10, H + 6)
        H += 44
    return svg(W, H, corpo, largura)

def _legenda(itens, x, y):
    s, xx = [], x
    for cor, nome in itens:
        s.append(f'<rect x="{xx}" y="{y}" width="24" height="24" rx="4" fill="{cor}" stroke="{LINHA}" stroke-width="1.5"/>'
                 f'<text x="{xx + 32}" y="{y + 19}" font-size="21" fill="#111">{nome}</text>')
        xx += 40 + 11 * len(nome)
    return "".join(s)

def barra(total, zonas, cortes=(), rot_pecas=(), unidade="cm", passo=4, W=980, H=86, destaque=(),
          rotulo_total=None, largura=None, rot_cima=()):
    """Sandwich, terreno ou parque em faixas. zonas: [(x0, x1, cor, nome)] (nome escrito na faixa);
    cortes: posições dos cortes; rot_pecas: [(x0, x1, texto)] por baixo da régua; destaque: [(x0, x1)].
    rot_cima: [(x0, x1, texto)] cotas por cima."""
    m, top = 30, 46 if rot_cima else 14
    esc = (W - 2 * m) / total
    X = lambda v: m + v * esc
    cortes = sorted(cortes)
    lim = [0] + list(cortes) + [total]
    g = []
    gap = 8
    for i in range(len(lim) - 1):
        a, b = lim[i], lim[i + 1]
        da = gap / 2 if i > 0 else 0
        db = gap / 2 if i < len(lim) - 2 else 0
        for (z0, z1, cor, _n) in zonas:
            lo, hi = max(a, z0), min(b, z1)
            if hi > lo:
                xa = X(lo) + (da if lo == a else 0); xb = X(hi) - (db if hi == b else 0)
                g.append(f'<rect x="{xa:.1f}" y="{top}" width="{xb - xa:.1f}" height="{H}" fill="{cor}"/>')
        xa, xb = X(a) + da, X(b) - db
        rea = (a, b) in destaque
        g.append(f'<rect x="{xa:.1f}" y="{top}" width="{xb - xa:.1f}" height="{H}" rx="6" fill="none" '
                 f'stroke="{REALCE if rea else LINHA}" stroke-width="{5 if rea else 2.5}"/>')
    for (z0, z1, cor, nome) in zonas:
        if nome:
            g.append(f'<text x="{X((z0 + z1) / 2):.1f}" y="{top + H / 2 + 8:.1f}" text-anchor="middle" font-size="24" '
                     f'font-weight="600" fill="{_txtcor(cor)}">{nome}</text>')
    yr = top + H + 14
    g.append(f'<line x1="{X(0)}" y1="{yr}" x2="{X(total)}" y2="{yr}" stroke="#111" stroke-width="2"/>')
    v = 0
    while v <= total + 1e-9:
        g.append(f'<line x1="{X(v):.1f}" y1="{yr - 6}" x2="{X(v):.1f}" y2="{yr + 6}" stroke="#111" stroke-width="2"/>'
                 f'<text x="{X(v):.1f}" y="{yr + 30}" text-anchor="middle" font-size="20" fill="#334155">{v:g}</text>')
        v += passo
    g.append(f'<text x="{X(total) + 4:.1f}" y="{yr + 52}" text-anchor="end" font-size="18" fill="#64748b">{unidade}</text>')
    for (a, b, txt) in rot_pecas:
        g.append(f'<text x="{X((a + b) / 2):.1f}" y="{yr + 62}" text-anchor="middle" font-size="24" font-weight="700" '
                 f'fill="{REALCE if (a, b) in destaque else "#111"}">{txt}</text>')
    for (a, b, txt) in rot_cima:
        g.append(f'<line x1="{X(a) + 2:.1f}" y1="22" x2="{X(b) - 2:.1f}" y2="22" stroke="#111" stroke-width="1.5"/>'
                 f'<line x1="{X(a) + 2:.1f}" y1="15" x2="{X(a) + 2:.1f}" y2="29" stroke="#111" stroke-width="1.5"/>'
                 f'<line x1="{X(b) - 2:.1f}" y1="15" x2="{X(b) - 2:.1f}" y2="29" stroke="#111" stroke-width="1.5"/>'
                 f'<text x="{X((a + b) / 2):.1f}" y="14" text-anchor="middle" font-size="20" fill="#111">{txt}</text>')
    altura = yr + (74 if rot_pecas else 56)
    return svg(W, altura, "".join(g), largura)

# terreno dividido em três parcelas (exemplo do Divisor Único)
_TERRENO = {
    "P1": [(20, 40), (190, 22), (165, 293), (30, 270)],
    "P2": [(190, 22), (300, 10), (370, 27), (385, 295), (260, 310), (165, 293)],
    "P3": [(370, 27), (500, 60), (510, 280), (385, 295)],
}
_DX = {"P1": -9, "P2": 0, "P3": 9}
JOG = {"Ana": ("#dbeafe", "#1d4ed8"), "Berta": ("#fee2e2", "#dc2626"), "Carla": ("#ffedd5", "#ea580c"),
       "?": ("#f1f5f9", "#64748b")}

def terreno(dono=None, rotulos=None, largura=430):
    """dono: {parcela: jogador} (pinta a parcela com a cor do jogador e escreve o nome);
    rotulos: {parcela: texto} para substituir o nome da parcela."""
    dono = dono or {}; rotulos = rotulos or {}
    g = []
    for k, pts in _TERRENO.items():
        dx = _DX[k]
        fundo, borda = JOG.get(dono.get(k), ("#dcfce7", LINHA))
        d = " ".join(f"{x + dx + 12},{y + 8}" for x, y in pts)
        g.append(f'<polygon points="{d}" fill="{fundo}" stroke="{borda}" stroke-width="{4 if k in dono else 2.5}" stroke-linejoin="round"/>')
        cx = sum(x for x, _ in pts) / len(pts) + dx + 12
        cy = sum(y for _, y in pts) / len(pts) + 8
        g.append(f'<text x="{cx:.0f}" y="{cy:.0f}" text-anchor="middle" font-size="34" font-weight="700" fill="#111">{rotulos.get(k, k)}</text>')
        if k in dono and dono[k] != "?":
            g.append(f'<text x="{cx:.0f}" y="{cy + 36:.0f}" text-anchor="middle" font-size="26" font-weight="700" fill="{borda}">{dono[k]}</text>')
    return svg(545, 330, "".join(g), largura)

# ---------------------------------------------------------------- contas (frações exatas)
def valor_setor(graus, valor_metade, metade=180):
    return Fr(graus) / metade * valor_metade

# 2.0 · Resumo: o bolo do Jacinto (24 €; 25 % baunilha, 75 % chocolate)
J_B, J_C = Fr(25, 100) * 24, Fr(75, 100) * 24
assert (J_B, J_C) == (6, 18)
assert valor_setor(60, J_B) + valor_setor(120, J_C) == 14          # 1/3 baunilha + 2/3 chocolate
assert valor_setor(45, J_C) + valor_setor(135, J_B) == Fr(9)        # 1/4 chocolate + 3/4 baunilha
assert valor_setor(120, J_C) == 12 and valor_setor(60, J_C) + J_B == 12   # corte justo do Jacinto
assert valor_setor(45, J_C) == Fr(9, 2)
# Jerónimo (exemplo do 2.1): gosta igualmente dos dois sabores, 12 € cada metade
assert valor_setor(120, 12) == 8 and valor_setor(60, 12) + 12 == 16

# Problema 2.0-1 · Angelina: 24 €, chocolate vale o triplo
A_F, A_C = Fr(24, 4), Fr(24 * 3, 4)
assert (A_F, A_C) == (6, 18) and valor_setor(60, A_F) == 2 and valor_setor(45, A_C) == Fr(9, 2)
# Problema 2.0-2 · Fred: 9 €, baunilha vale o dobro do morango
F_M, F_B = Fr(3), Fr(6)
S1, S2, S3 = valor_setor(60, F_M), valor_setor(45, F_B), valor_setor(30, F_M) + valor_setor(40, F_B)
assert (S1, S2, S3) == (1, Fr(3, 2), Fr(11, 6))
# Problema 2.0-3 · Anfiteatro (2021, 2.ª F): Oeste vale 1/5, Este 4/5 (frações da receita)
O_, E_ = Fr(1, 5), Fr(4, 5)
opc = {"A": valor_setor(110, O_), "B": valor_setor(28, E_), "C": valor_setor(40, O_) + valor_setor(20, E_),
       "D": valor_setor(20, O_) + valor_setor(24, E_)}
assert opc == {"A": Fr(110, 900), "B": Fr(112, 900), "C": Fr(120, 900), "D": Fr(116, 900)}
assert max(opc, key=opc.get) == "C"
# Problema 2.0-4 · Ilha (2018, 2.ª F): norte 90 000, sul 180 000; Bruno: 90 000, dos quais 15 000 no norte
assert Fr(15000, 90000) * 180 == 30 and Fr(90000 - 15000, 180000) * 180 == 75
# Problema 2.0-5 · Centro comercial (2019, Ép. esp.): 1650 €; E1 40 % (10 m), E2 40 % (12 m), E3 20 % (8 m)
cri = Fr(2, 3) * 1650; e1 = Fr(40, 100) * 1650
assert cri == 1100 and e1 == 660 and Fr(cri - e1, e1) * 12 == 8
# Problema 2.0-6 · Parque (2020, Ép. esp.): 36 h; zona B (900 m) o triplo da zona A (2700 m)
hA, hB = Fr(36, 4), Fr(36 * 3, 4)
assert (hA, hB) == (9, 27) and Fr(12 - 9, 27) * 900 == 100 and Fr(12, 27) * 900 == 400

# 2.1 · Problemas
# P1 · Sandwich (32 cm, 9 €): Mordecai só vegetariano; Rigby: frango vale o dobro (3 € + 6 €)
assert Fr(8, 16) * 9 == Fr(9, 2)                                    # Mordecai corta em 8 cm (vegetariano 0–16)
assert Fr(8, 16) * 3 == Fr(3, 2) and Fr(8, 16) * 3 + 6 == Fr(15, 2)  # Rigby: [0,8] 1,5 € · [8,32] 7,5 €
assert 3 + Fr(4, 16) * 6 == Fr(9, 2)                                # Rigby corta em 20 cm
# P2 · Zita e Tina: a Tina corta a 60°; P = 120° ananás + 60° laranja, Q = 60° ananás + 120° laranja
#   igual para a Tina  <=>  ananás e laranja valem o mesmo por grau (50 % cada metade)
z_a, z_l = Fr(1, 5), Fr(4, 5)                                       # Zita: laranja vale 4 vezes o ananás
zP, zQ = valor_setor(120, z_a) + valor_setor(60, z_l), valor_setor(60, z_a) + valor_setor(120, z_l)
assert (zP, zQ) == (Fr(2, 5), Fr(3, 5))
# P3 · Mordecai e Rigby (15 €): M: chocolate 10, framboesa 5 ; R: framboesa 12, chocolate 3
assert valor_setor(135, 10) == Fr(15, 2) and valor_setor(45, 10) + 5 == Fr(15, 2)
assert valor_setor(135, 3) == Fr(9, 4) and valor_setor(45, 3) + 12 == Fr(51, 4)
# P4 · Pizza do José (2023, 2.ª F): 42 €, cogumelos o dobro: 28 + 14
assert valor_setor(135, 28) + valor_setor(45, 14) == Fr(49, 2)
assert valor_setor(45, 28) + valor_setor(135, 14) == Fr(35, 2)
# P5 · Tó e Fred (12 €, três terços de 120°): Tó: morango 6, baunilha 6, chocolate 0 ;
#      Fred: baunilha 2, morango 4, chocolate 6
def v3(graus_m, graus_c, graus_b, vm, vc, vb):
    return Fr(graus_m, 120) * vm + Fr(graus_c, 120) * vc + Fr(graus_b, 120) * vb
TO, FR = (6, 0, 6), (4, 6, 2)
assert v3(120, 0, 0, *TO) == 6 and v3(0, 0, 120, *TO) == 6               # Tó: só morango | só baunilha
assert v3(60, 120, 60, *TO) == 6 and v3(60, 0, 60, *TO) == 6             # Tó: 60° morango + chocolate + 60° baunilha
assert v3(0, 120, 0, *FR) == 6 and v3(120, 0, 120, *FR) == 6             # Fred: só chocolate | o resto
assert v3(120, 40, 0, *FR) == 6 and v3(0, 80, 120, *FR) == 6             # Fred: morango + 40° de chocolate

# 2.2 · Divisor Único: declarações = partes que valem, para o jogador, pelo menos 1/N
from itertools import permutations
def declara(valores, N):
    total = sum(valores)
    return {f"P{i + 1}" for i, v in enumerate(valores) if Fr(v) >= Fr(total, N)}
def distribuicoes(decl, partes):
    """Todas as maneiras de dar a cada selecionador uma das partes que declarou (o divisor fica com a que sobra)."""
    sel = list(decl)
    res = []
    for p in permutations(partes, len(sel)):
        if all(p[i] in decl[s] for i, s in enumerate(sel)):
            res.append(dict(zip(sel, p)))
    return res
P3_ = ["P1", "P2", "P3"]; P4_ = ["P1", "P2", "P3", "P4"]
# resumo: exemplo 1 (duas soluções) e exemplo 2 (impasse)
assert len(distribuicoes({"Berta": {"P2", "P3"}, "Carla": {"P1"}}, P3_)) == 2
assert distribuicoes({"Berta": {"P1"}, "Carla": {"P1"}}, P3_) == []
assert Fr(1, 2) * Fr(2, 3) == Fr(1, 3)
# P1 · Mordecai, Rigby (40/30/30) e Skips (35/35/30)
d = {"Rigby": declara([40, 30, 30], 3), "Skips": declara([35, 35, 30], 3)}
assert d == {"Rigby": {"P1"}, "Skips": {"P1", "P2"}} and distribuicoes(d, P3_) == [{"Rigby": "P1", "Skips": "P2"}]
# P2 · três situações
assert distribuicoes({"S1": {"P1"}, "S2": {"P3"}}, P3_) == [{"S1": "P1", "S2": "P3"}]
assert len(distribuicoes({"S1": {"P2", "P3"}, "S2": {"P1", "P3"}}, P3_)) == 3
assert distribuicoes({"S1": {"P2"}, "S2": {"P2"}}, P3_) == []
# P3 · terreno da Arminda, do Bernardo e da Carla
d = {"Arminda": declara([10, 52, 38], 3), "Carla": declara([13, 44, 43], 3)}
assert d == {"Arminda": {"P2", "P3"}, "Carla": {"P2", "P3"}} and len(distribuicoes(d, P3_)) == 2
d = {"Arminda": declara([30, 52, 18], 3), "Carla": declara([32, 47, 21], 3)}
assert d == {"Arminda": {"P2"}, "Carla": {"P2"}} and distribuicoes(d, P3_) == []
# P4 · A, B e C: o A é o divisor (33,3 % cada)
d = {"B": declara([60, 30, 10], 3), "C": declara([50, 30, 20], 3)}
assert d == {"B": {"P1"}, "C": {"P1"}} and distribuicoes(d, P3_) == []
# P5, P6, P7 · quatro jogadores
assert distribuicoes({"S1": {"P2", "P3"}, "S2": {"P3", "P4"}, "S3": {"P4"}}, P4_) == [{"S1": "P2", "S2": "P3", "S3": "P4"}]
r = distribuicoes({"S1": {"P2", "P3"}, "S2": {"P1", "P3"}, "S3": {"P1", "P2"}}, P4_)
assert len(r) == 2 and all(set(x.values()) == {"P1", "P2", "P3"} for x in r)      # o divisor fica sempre com P4
assert distribuicoes({"S1": {"P1", "P2"}, "S2": {"P1", "P2"}, "S3": {"P2"}}, P4_) == []
# P8 · imóvel de 480 000 € (milhares): o Gui é o divisor; valores em falta pela soma
ed = [80, 85, 480 - 80 - 85 - 195, 195]; fi = [480 - 100 - 135 - 120, 100, 135, 120]; he = [95, 100, 480 - 95 - 100 - 110, 110]
assert (ed[2], fi[0], he[2]) == (120, 125, 175)
d = {"Edgar": declara(ed, 4), "Figo": declara(fi, 4), "Hélio": declara(he, 4)}
assert d == {"Edgar": {"P3", "P4"}, "Figo": {"P1", "P3", "P4"}, "Hélio": {"P3"}}
assert distribuicoes(d, P4_) == [{"Edgar": "P4", "Figo": "P1", "Hélio": "P3"}]
# P9 · pizza de 18 €: a Betty é a divisora (4,50 € = 18/4)
ab = [5, 5, Fr(7, 2), 18 - 5 - 5 - Fr(7, 2)]; co = [Fr(24, 5), Fr(21, 5), 4, 18 - Fr(24, 5) - Fr(21, 5) - 4]
di = [4, Fr(15, 4), Fr(17, 4), 18 - 4 - Fr(15, 4) - Fr(17, 4)]
assert (ab[3], co[3], di[3]) == (Fr(9, 2), 5, 6)
d = {"Abel": declara(ab, 4), "Corine": declara(co, 4), "Diana": declara(di, 4)}
assert d == {"Abel": {"P1", "P2", "P4"}, "Corine": {"P1", "P4"}, "Diana": {"P4"}}
assert distribuicoes(d, P4_) == [{"Abel": "P2", "Corine": "P1", "Diana": "P4"}]
# P10 · sandwich de 12 dm (vegetariana [0,6], frango [6,12]); o Jyrex corta [0,4], [4,8], [8,12]
def sand(a, b, v_veg, v_fr):          # valor do pedaço [a, b] (veg e frango em frações do total)
    veg = max(0, min(b, 6) - a); fr = max(0, b - max(a, 6))
    return Fr(veg, 6) * v_veg + Fr(fr, 6) * v_fr
kar = [sand(0, 4, 1, 0), sand(4, 8, 1, 0), sand(8, 12, 1, 0)]
lor = [sand(0, 4, Fr(1, 3), Fr(2, 3)), sand(4, 8, Fr(1, 3), Fr(2, 3)), sand(8, 12, Fr(1, 3), Fr(2, 3))]
assert kar == [Fr(2, 3), Fr(1, 3), 0] and lor == [Fr(2, 9), Fr(1, 3), Fr(4, 9)]
d = {"Karlix": declara(kar, 3), "Lorax": declara(lor, 3)}
assert d == {"Karlix": {"P1", "P2"}, "Lorax": {"P2", "P3"}} and len(distribuicoes(d, P3_)) == 3

# 2.3 · Selecionador Único: valor de um pedaço (união de setores) num sistema de valores por zonas
def val(zv, *setores):
    """zv: [(z1, z2, valor da zona)]; setores: (a1, a2) que formam o pedaço."""
    t = Fr(0)
    for (a1, a2) in setores:
        for (z1, z2, v) in zv:
            for (i1, i2) in _inter(a1, a2, z1, z2):
                t += Fr(i2 - i1) / (z2 - z1) * v
    return t
# bolo da Ângela, do Boris e do Carlos: baunilha em cima (0°–180°), framboesa em baixo (180°–360°)
ANG = [(0, 180, 9), (180, 360, 27)]; BOR = [(0, 180, 12), (180, 360, 18)]; CAR = [(0, 180, 24), (180, 360, 12)]
# resumo (ex. 30): o Boris corta pelo centro na vertical; a Ângela escolhe P1 (esquerda, 90°–270°)
assert val(BOR, (90, 270)) == val(BOR, (270, 450)) == 15
A1, A2, A3 = (90, 190), (190, 230), (230, 270)                 # a Ângela subdivide P1 (18 € para ela)
assert [val(ANG, x) for x in (A1, A2, A3)] == [6, 6, 6]
B1, B2, B3 = (15, 90), (320, 375), (270, 320)                  # o Boris subdivide P2 (15 € para ele)
assert [val(BOR, x) for x in (B1, B2, B3)] == [5, 5, 5]
assert [val(CAR, x) for x in (A1, A2, A3)] == [Fr(38, 3), Fr(8, 3), Fr(8, 3)]
assert [val(CAR, x) for x in (B1, B2, B3)] == [10, Fr(14, 3), Fr(10, 3)]
assert val(CAR, A1) + val(CAR, B1) == Fr(68, 3)                # Carlos: 22,67 € (≥ 12)
assert val(ANG, A2) + val(ANG, A3) == 12 and val(BOR, B2) + val(BOR, B3) == 10
# P1 · pizza (ex. 29): cogumelos em cima, pepperoni em baixo
AND = [(0, 180, 6), (180, 360, 24)]; BET = [(0, 180, 30), (180, 360, 0)]; CLA = [(0, 180, 12), (180, 360, 12)]
assert val(BET, (90, 270)) == val(BET, (270, 450)) == 15
C1, C2, C3 = (90, 150), (150, 210), (210, 270)                 # a Clara subdivide a metade esquerda
assert [val(CLA, x) for x in (C1, C2, C3)] == [4, 4, 4]
E1, E2, E3 = (60, 90), (30, 60), (270, 390)                    # o Beto subdivide a direita
assert [val(BET, x) for x in (E1, E2, E3)] == [5, 5, 5]
assert [val(AND, x) for x in (C1, C2, C3)] == [2, 5, 8] and [val(AND, x) for x in (E1, E2, E3)] == [1, 1, 13]
assert val(CLA, C1) + val(CLA, C2) == 8 and val(BET, E1) + val(BET, E2) == 10 and 8 + 13 == 21
# P2 · (ex. 32) a Ângela corta P1 = 120° de framboesa (180°–300°), P2 = o resto; o Boris escolhe P2
assert val(ANG, (180, 300)) == val(ANG, (300, 540)) == 18
assert (val(BOR, (180, 300)), val(BOR, (300, 540))) == (12, 18)
assert [val(BOR, x) for x in ((300, 360), (0, 90), (90, 180))] == [6, 6, 6]
assert [val(ANG, x) for x in ((180, 220), (220, 260), (260, 300))] == [6, 6, 6]
assert [val(CAR, x) for x in ((300, 360), (0, 90), (90, 180))] == [4, 12, 12] and val(CAR, (180, 220)) == Fr(8, 3)
assert val(ANG, (220, 300)) == 12 and val(BOR, (300, 360), (90, 180)) == 12 and Fr(8, 3) + 12 == Fr(44, 3)
# P3 · (ex. 33) o Carlos corta P1 = 135° de baunilha (45°–180°), P2 = o resto; a Ângela escolhe P2
assert val(CAR, (45, 180)) == val(CAR, (180, 405)) == 18
assert (val(ANG, (45, 180)), val(ANG, (180, 405))) == (Fr(27, 4), Fr(117, 4))
assert [val(ANG, x) for x in ((180, 245), (245, 310), (310, 405))] == [Fr(39, 4)] * 3
assert [val(CAR, x) for x in ((45, 90), (90, 135), (135, 180))] == [6, 6, 6]
assert [val(BOR, x) for x in ((180, 245), (245, 310), (310, 405))] == [Fr(13, 2), Fr(13, 2), 8]
assert val(BOR, (45, 90)) == 3 and 8 + 3 == 11
assert val(ANG, (180, 310)) == Fr(39, 2) and val(CAR, (90, 180)) == 12
# P4 · (ex. 34) quatro sabores: chocolate 90°–180°, laranja 0°–90°, baunilha 270°–360°, framboesa 180°–270° (em %)
ART = [(90, 180, 50), (0, 90, 50)]; BETO = [(90, 180, 50), (180, 270, 50)]; CLAU = [(90, 180, 50), (270, 360, 50)]
assert val(ART, (90, 270)) == val(ART, (270, 450)) == 50 and val(BETO, (90, 270)) == 100
assert [val(BETO, x) for x in ((90, 150), (150, 210), (210, 270))] == [Fr(100, 3)] * 3
assert [val(ART, x) for x in ((60, 90), (30, 60), (270, 390))] == [Fr(50, 3)] * 3
assert val(CLAU, (90, 150)) == Fr(100, 3) and val(CLAU, (270, 390)) == 50 and val(CLAU, (150, 210)) == Fr(50, 3)
assert val(BETO, (150, 270)) == Fr(200, 3) and val(ART, (30, 90)) == Fr(100, 3)
# P5 · sandwich XXL (ex. 37), 12 cm: vegetariana [0, 6], rosbife [6, 12]
def sw(a, b, veg, ros):
    return Fr(max(0, min(b, 6) - a), 6) * veg + Fr(max(0, b - max(a, 6)), 6) * ros
assert sw(0, 3, 1, 0) == sw(3, 12, 1, 0) == Fr(1, 2)                          # a Karla corta aos 3 cm
assert (sw(0, 3, Fr(1, 2), Fr(1, 2)), sw(3, 12, Fr(1, 2), Fr(1, 2))) == (Fr(1, 4), Fr(3, 4))
L = (Fr(1, 3), Fr(2, 3))                                                       # Lori: rosbife vale o dobro
assert [sw(a, a + 3, *L) for a in (3, 6, 9)] == [Fr(1, 6), Fr(1, 3), Fr(1, 3)]
assert sw(0, 1, *L) == Fr(1, 18) and Fr(1, 3) + Fr(1, 18) == Fr(7, 18)
assert sw(3, 6, Fr(1, 2), Fr(1, 2)) + sw(9, 12, Fr(1, 2), Fr(1, 2)) == Fr(1, 2) and sw(1, 3, 1, 0) == Fr(1, 3)

# 2.4 · Último a Diminuir (versão dos exames): a volta seguinte começa no jogador a seguir ao que recebeu
def ultimo_a_diminuir(ordem, diminuem):
    """diminuem: conjunto dos que diminuem (retificam) em cada volta. Devolve [(jogadores da volta, quem recebe)]
    e os dois que ficam no fim (pela ordem da última volta)."""
    ordem = list(ordem); inicio = 0; voltas = []
    for d in diminuem:
        jog = ordem[inicio:] + ordem[:inicio]
        recebe = jog[0]
        for j in jog[1:]:
            if j in d:
                recebe = j
        voltas.append((jog, recebe))
        k = ordem.index(recebe); ordem.remove(recebe); inicio = k % len(ordem)
    return voltas, ordem[inicio:] + ordem[:inicio]
v, fim = ultimo_a_diminuir(["Ana", "Bruno", "Carla", "Diogo", "Eva"], [{"Carla", "Diogo"}, set(), {"Bruno"}])
assert [r for _, r in v] == ["Diogo", "Eva", "Bruno"] and [j[0] for j, _ in v] == ["Ana", "Eva", "Ana"] and fim == ["Carla", "Ana"]
# exames
v, _ = ultimo_a_diminuir(["Barros", "Fernão", "Gomes", "Lemos", "Santos"], [{"Gomes"}, set(), {"Fernão", "Barros"}])
assert [r for _, r in v] == ["Gomes", "Lemos", "Fernão"]                                   # 2016, 1.ª F
v, _ = ultimo_a_diminuir(["Carlos", "Maria", "Elsa", "Pedro", "Sara"], [{"Elsa", "Pedro"}, {"Maria"}, {"Carlos"}])
assert [r for _, r in v] == ["Pedro", "Maria", "Carlos"] and v[2][0][0] == "Elsa"          # 2020, 2.ª F
v, _ = ultimo_a_diminuir(["Manuel", "Tomás", "Lara", "Vasco", "Paula"], [{"Tomás"}, {"Vasco"}, {"Manuel", "Lara"}])
assert [r for _, r in v] == ["Tomás", "Vasco", "Lara"] and [j[0] for j, _ in v] == ["Manuel", "Lara", "Paula"]   # 2022
v, fim = ultimo_a_diminuir(["Lurdes", "Carla", "José", "Edgar", "Paula"],
                           [{"Carla", "José", "Edgar", "Paula"}, {"José"}, {"Lurdes", "Carla"}])
assert [r for _, r in v] == ["Paula", "José", "Carla"] and [j[0] for j, _ in v] == ["Lurdes", "Lurdes", "Edgar"]
assert fim == ["Edgar", "Lurdes"]                                                            # 2025, 1.ª F
# P1 (ex. 41): 300 000 €, 4 jogadores (parte justa 75 000); P2 (ex. 42): 5 jogadores (60 000)
def dim(valores, justa):           # quem diminui: valor da parte R, no momento, maior do que a parte justa
    return {j for j, x in valores.items() if x > justa}
d = dim({"J2": 65000, "J3": 85000, "J4": 80000}, 75000)
v, _ = ultimo_a_diminuir(["J1", "J2", "J3", "J4"], [d]); assert d == {"J3", "J4"} and v[0][1] == "J4"
d = dim({"J2": 50000, "J3": 55000, "J4": 85000, "J5": 70000}, 60000)
v, _ = ultimo_a_diminuir(["J1", "J2", "J3", "J4", "J5"], [d]); assert d == {"J4", "J5"} and v[0][1] == "J5"
# P3 (ex. 47): sandwich XXL de 12 cm; Lori (vegetariana vale 3 vezes o rosbife), Karla (só vegetariana), Joana (igual)
LO = (Fr(3, 4), Fr(1, 4)); KA = (1, 0); JO = (Fr(1, 2), Fr(1, 2))
x = Fr(1, 3) / (LO[0] / 6); assert x == Fr(8, 3)                     # a Lori reclama [0, 8/3]
assert sw(0, x, *KA) == Fr(4, 9) and sw(0, 2, *KA) == Fr(1, 3)       # a Karla diminui para [0, 2]
assert sw(0, 2, *JO) == Fr(1, 6)                                     # a Joana passa: a Karla recebe [0, 2]
assert sw(2, 7, *JO) == sw(7, 12, *JO) == Fr(5, 12)                   # a Joana divide [2, 12] em [2, 7] e [7, 12]
assert sw(2, 7, *LO) == Fr(13, 24) and sw(7, 12, *LO) == Fr(5, 24)   # a Lori escolhe [2, 7]

# ---------------------------------------------------------------- figuras
# bolo do Jacinto: chocolate em cima (0°–180°), baunilha em baixo (180°–360°)
ZJ = [(0, 180, CHOC, "chocolate"), (180, 360, BAUN, "baunilha")]
RJ = [(90, .55, "chocolate"), (270, .55, "baunilha")]
FIG = {}
FIG["jac_bolo"] = bolo(ZJ, rot_zonas=RJ, largura=380)
FIG["jac_pedaco_c"] = bolo(ZJ, pecas=[(60, 240, "P"), (240, 420, "")], destaque=("P",),
                           arcos=[(60, 180, "120°"), (180, 240, "60°")], largura=400)
FIG["jac_pedaco_d"] = bolo(ZJ, pecas=[(135, 315, "Q"), (315, 495, "")], destaque=("Q",),
                           arcos=[(135, 180, "45°"), (180, 315, "135°")], largura=400)
FIG["jac_setor45"] = bolo(ZJ, pecas=[(45, 90, "S")], destaque=("S",),
                          arcos=[(45, 90, "45°")], largura=380)
FIG["jac_justo"] = bolo(ZJ, pecas=[(60, 180, "P1"), (180, 420, "P2")],
                        arcos=[(60, 180, "120°"), (0, 60, "60°")], largura=420)
FIG["jac_justo_P2"] = bolo(ZJ, pecas=[(60, 180, "P1"), (180, 420, "P2")], destaque=("P2",),
                           arcos=[(60, 180, "120°"), (0, 60, "60°")], largura=420)
# discreto vs contínuo
FIG["pizza_discreto"] = bolo([(0, 360, ANAN, "")], pecas=[(k * 45, k * 45 + 45, "") for k in range(8)], afastar=8, largura=250)

# Problemas 2.0
ZA = [(0, 180, CHOC, ""), (180, 360, FRAMB, "")]
FIG["ang_bolo"] = bolo(ZA, rot_zonas=[(90, .55, "chocolate"), (270, .55, "framboesa")], largura=330)
FIG["ang_fatias"] = bolo(ZA, pecas=[(240, 300, "c)"), (300, 405, ""), (405, 450, "d)"), (450, 600, "")],
                         destaque=("c)", "d)"), arcos=[(240, 300, "60°"), (45, 90, "45°")], largura=400)
ZF = [(0, 180, MOR, ""), (180, 360, BAUN, "")]
FIG["fred_bolo"] = bolo(ZF, rot_zonas=[(90, .55, "morango"), (270, .55, "baunilha")], largura=330)
FIG["fred_fatias"] = bolo(ZF, pecas=[(60, 120, "S1"), (150, 220, "S3"), (270, 315, "S2")],
                          destaque=("S1", "S2", "S3"), rot_pecas=True,
                          arcos=[(60, 120, "60°"), (150, 180, "30°"), (180, 220, "40°"), (270, 315, "45°")], largura=420)
# Anfiteatro: Oeste (cinzento) à esquerda, Este (branco) à direita; palco ao centro
PALCO = '<circle cx="{cx}" cy="{cy}" r="22" fill="#fff" stroke="#111" stroke-width="2"/>'
ZT = [(90, 270, CINZA, "Oeste"), (-90, 90, BRANCO, "Este")]
FIG["anf"] = bolo(ZT, rot_zonas=[(180, .6, "Oeste"), (0, .6, "Este")], extra=PALCO, largura=330)
FIG["anf_A"] = bolo(ZT, pecas=[(125, 235, "A")], destaque=("A",), arcos=[(125, 235, "110°")], extra=PALCO, afastar=10, R=110, largura=260)
FIG["anf_B"] = bolo(ZT, pecas=[(10, 38, "B")], destaque=("B",), arcos=[(10, 38, "28°")], extra=PALCO, afastar=10, R=110, largura=260)
FIG["anf_C"] = bolo(ZT, pecas=[(230, 290, "C")], destaque=("C",), arcos=[(230, 270, "40°"), (270, 290, "20°")], extra=PALCO, afastar=10, R=110, largura=260)
FIG["anf_D"] = bolo(ZT, pecas=[(66, 110, "D")], destaque=("D",), arcos=[(90, 110, "20°"), (66, 90, "24°")], extra=PALCO, afastar=10, R=110, largura=260)
# Ilha: norte (cinzento) em cima; setor do Bruno de 30° (norte) a −75° (sul)
ZI = [(0, 180, CINZA, "norte"), (180, 360, BRANCO, "sul")]
FIG["ilha"] = bolo(ZI, pecas=[(-75, 30, "Bruno"), (30, 285, "")], destaque=("Bruno",), marg=95,
                   rot_zonas=[(110, .55, "norte"), (200, .55, "sul")], largura=400)
FIG["ilha_sol"] = bolo(ZI, pecas=[(-75, 30, "Bruno"), (30, 285, "")], destaque=("Bruno",), marg=95,
                       arcos=[(0, 30, "30°"), (-75, 0, "75°")], largura=400)
# Centro comercial: E1 10 m, E2 12 m, E3 8 m
ZCC = [(0, 10, "#e5e7eb", "E1 · 40 %"), (10, 22, "#d1d5db", "E2 · 40 %"), (22, 30, "#e5e7eb", "E3 · 20 %")]
FIG["cc"] = barra(30, ZCC, cortes=[10, 22], unidade="m", passo=2, rot_cima=[(0, 10, "10 m"), (10, 22, "12 m"), (22, 30, "8 m")])
FIG["cc_sol"] = barra(30, [(0, 10, "#e5e7eb", "E1"), (10, 22, "#d1d5db", "E2"), (22, 30, "#e5e7eb", "E3")], cortes=[18],
                      unidade="m", passo=2, rot_pecas=[(0, 18, "Cristina · 1100 €"), (18, 30, "Jorge · 550 €")],
                      destaque=[(0, 18)])
# Parque: zona A 2700 m, zona B 900 m
ZP = [(0, 2700, "#dcfce7", "Zona A · 9 h"), (2700, 3600, "#bbf7d0", "B · 27 h")]
FIG["parque"] = barra(3600, ZP, cortes=[2700], unidade="m", passo=300, rot_cima=[(0, 2700, "2700 m"), (2700, 3600, "900 m")])
FIG["parque_sol"] = barra(3600, [(0, 2700, "#dcfce7", ""), (2700, 3600, "#bbf7d0", "")], cortes=[2800, 3200],
                          unidade="m", passo=300, rot_cima=[(0, 2700, "Zona A · 2700 m"), (2700, 3600, "B · 900 m")],
                          rot_pecas=[(0, 2800, "Paula · 2800 m"), (2800, 3200, "Rui"), (3200, 3600, "Xavier")])

# 2.1 · Divisor-Selecionador
ZS = [(0, 16, VEG, "Vegetariana"), (16, 32, FRANGO, "Frango")]
FIG["sand"] = barra(32, ZS)
ZS0 = [(0, 16, VEG, ""), (16, 32, FRANGO, "")]
CS = [(0, 16, "vegetariana"), (16, 32, "frango")]
FIG["sand_m"] = barra(32, ZS0, rot_cima=CS, cortes=[8], rot_pecas=[(0, 8, "P1"), (8, 32, "P2")], destaque=[(8, 32)])
FIG["sand_r"] = barra(32, ZS0, rot_cima=CS, cortes=[20], rot_pecas=[(0, 20, "P1"), (20, 32, "P2")], destaque=[(0, 20)])
ZZ = [(0, 180, ANAN, ""), (180, 360, LAR, "")]
FIG["zita"] = bolo(ZZ, rot_zonas=[(90, .55, "ananás"), (270, .55, "laranja")], largura=330)
FIG["zita_corte"] = bolo(ZZ, pecas=[(60, 240, "P"), (240, 420, "Q")], arcos=[(0, 60, "60°")], largura=400)
FIG["zita_Q"] = bolo(ZZ, pecas=[(60, 240, "P"), (240, 420, "Q")], destaque=("Q",), arcos=[(0, 60, "60°")], largura=400)
ZM = [(0, 180, CHOC, ""), (180, 360, FRAMB, "")]
FIG["mr_corte"] = bolo(ZM, pecas=[(0, 135, "P1"), (135, 360, "P2")], arcos=[(0, 135, "135°"), (135, 180, "45°")],
                       rot_zonas=[(270, .55, "framboesa")], largura=400)
FIG["mr_P2"] = bolo(ZM, pecas=[(0, 135, "P1"), (135, 360, "P2")], destaque=("P2",), arcos=[(0, 135, "135°"), (135, 180, "45°")],
                    rot_zonas=[(270, .55, "framboesa")], largura=400)
ZJO = [(0, 180, COG, ""), (180, 360, AZE, "")]
FIG["jose"] = bolo(ZJO, rot_zonas=[(90, .55, "cogumelos"), (270, .55, "azeitonas")], largura=330)
FIG["jose_corte"] = bolo(ZJO, pecas=[(45, 225, "P1"), (225, 405, "P2")], destaque=("P1",),
                         arcos=[(45, 180, "135°"), (180, 225, "45°")], largura=400)
ZTF = [(90, 210, MOR, ""), (210, 330, CHOC, ""), (330, 450, BAUN, "")]
RTF = [(150, .6, "morango"), (270, .6, "chocolate"), (30, .6, "baunilha")]
FIG["tf"] = bolo(ZTF, rot_zonas=RTF, largura=340)
FIG["tf_to1"] = bolo(ZTF, pecas=[(90, 210, "P1"), (210, 450, "P2")], afastar=10, R=110, largura=300)
FIG["tf_to2"] = bolo(ZTF, pecas=[(330, 450, "P1"), (90, 330, "P2")], afastar=10, R=110, largura=300)
FIG["tf_to3"] = bolo(ZTF, pecas=[(30, 150, "P1"), (150, 390, "P2")], afastar=10, R=110, largura=300)
FIG["tf_fr1"] = bolo(ZTF, pecas=[(210, 330, "P1"), (330, 570, "P2")], afastar=10, R=110, largura=300)
FIG["tf_fr2"] = bolo(ZTF, pecas=[(90, 250, "P1"), (250, 450, "P2")], arcos=[(210, 250, "40°")], afastar=10, R=110, largura=300)

# 2.2 · Divisor Único
FIG["du_terreno"] = terreno()
FIG["du_sol1"] = terreno(dono={"P1": "Carla", "P2": "Berta", "P3": "Ana"})
FIG["du_sol2"] = terreno(dono={"P1": "Carla", "P2": "Ana", "P3": "Berta"})
FIG["du_impasse"] = terreno(dono={"P2": "Ana", "P1": "?", "P3": "?"})
ZS12 = [(0, 6, VEG, "Vegetariana"), (6, 12, FRANGO, "Frango")]
FIG["du_sand"] = barra(12, ZS12, unidade="dm", passo=1)
FIG["du_sand_j"] = barra(12, [(0, 6, VEG, ""), (6, 12, FRANGO, "")], rot_cima=[(0, 6, "vegetariana"), (6, 12, "frango")],
                         cortes=[4, 8], unidade="dm", passo=1, rot_pecas=[(0, 4, "P1"), (4, 8, "P2"), (8, 12, "P3")])

# 2.3 · Selecionador Único
ZABC = [(0, 180, BAUN, ""), (180, 360, FRAMB, "")]
RABC = [(90, .55, "baunilha"), (270, .55, "framboesa")]
FIG["su_bolo"] = bolo(ZABC, rot_zonas=RABC, largura=330)
FIG["su_corte"] = bolo(ZABC, pecas=[(90, 270, "P1"), (270, 450, "P2")], rot_zonas=[(135, .55, "baunilha"), (225, .55, "framboesa")], largura=380)
_SUB = [(90, 190, "A1"), (190, 230, "A2"), (230, 270, "A3"), (270, 320, "B3"), (320, 375, "B2"), (375, 450, "B1")]
_ARC = [(90, 180, "90°"), (180, 190, "10°"), (190, 230, "40°"), (230, 270, "40°"), (270, 320, "50°"), (15, 90, "75°")]
FIG["su_sub"] = bolo(ZABC, pecas=_SUB, arcos=_ARC, afastar=12, largura=430)
FIG["su_escolha"] = bolo(ZABC, pecas=_SUB, destaque=("A1", "B1"), afastar=12, largura=430)
ZPZ = [(0, 180, COG, ""), (180, 360, "#e07a5f", "")]
FIG["pz_bolo"] = bolo(ZPZ, rot_zonas=[(90, .55, "cogumelos"), (270, .55, "pepperoni")], largura=320)
FIG["pz_sol"] = bolo(ZPZ, pecas=[(90, 150, "C1"), (150, 210, "C2"), (210, 270, "C3"), (270, 390, "B3"), (30, 60, "B2"), (60, 90, "B1")],
                     destaque=("C3", "B3"), afastar=12, largura=430)
FIG["su32_corte"] = bolo(ZABC, pecas=[(180, 300, "P1"), (300, 540, "P2")], arcos=[(180, 300, "120°"), (300, 360, "60°")],
                         rot_zonas=[(90, .55, "baunilha")], largura=400)
FIG["su32_sol"] = bolo(ZABC, pecas=[(180, 220, "A1"), (220, 260, "A2"), (260, 300, "A3"), (300, 360, "B1"), (0, 90, "B2"), (90, 180, "B3")],
                       destaque=("A1", "B2"), afastar=12, largura=430)
FIG["su33_corte"] = bolo(ZABC, pecas=[(45, 180, "P1"), (180, 405, "P2")], arcos=[(45, 180, "135°"), (0, 45, "45°")],
                         rot_zonas=[(270, .55, "framboesa")], largura=400)
FIG["su33_sol"] = bolo(ZABC, pecas=[(180, 245, "A1"), (245, 310, "A2"), (310, 405, "A3"), (45, 90, "C1"), (90, 135, "C2"), (135, 180, "C3")],
                       destaque=("A3", "C1"), afastar=12, largura=430)
Z4 = [(90, 180, CHOC, ""), (0, 90, LAR, ""), (270, 360, BAUN, ""), (180, 270, FRAMB, "")]
R4 = [(135, .55, "chocolate"), (45, .55, "laranja"), (315, .55, "baunilha"), (225, .55, "framboesa")]
FIG["q4_bolo"] = bolo(Z4, rot_zonas=R4, largura=340)
FIG["q4_sol"] = bolo(Z4, pecas=[(90, 150, "B1"), (150, 210, "B2"), (210, 270, "B3"), (270, 390, "A3"), (30, 60, "A2"), (60, 90, "A1")],
                     destaque=("B1", "A3"), afastar=12, largura=430)
ZXXL = [(0, 6, VEG, "Vegetariana"), (6, 12, "#c97b63", "Rosbife")]
FIG["xxl"] = barra(12, ZXXL, passo=1)
FIG["xxl_sol"] = barra(12, [(0, 6, VEG, ""), (6, 12, "#c97b63", "")], rot_cima=[(0, 6, "vegetariana"), (6, 12, "rosbife")],
                       cortes=[1, 2, 3, 6, 9], passo=1,
                       rot_pecas=[(0, 1, "K1"), (1, 2, "K2"), (2, 3, "K3"), (3, 6, "J1"), (6, 9, "J2"), (9, 12, "J3")],
                       destaque=[(6, 9), (0, 1)])

# 2.4 · Último a Diminuir
ZUD = [(0, 360, "#fde68a", "")]
FIG["ud_ana"] = bolo(ZUD, pecas=[(10, 100, "R")], destaque=("R",), afastar=16, R=120, largura=250)
FIG["ud_carla"] = bolo(ZUD, pecas=[(10, 85, "R"), (85, 100, "")], destaque=("R",), afastar=16, R=120, largura=250)
FIG["ud_diogo"] = bolo(ZUD, pecas=[(10, 75, "R"), (75, 100, "")], destaque=("R",), afastar=16, R=120, largura=250)
ZXL = [(0, 6, VEG, ""), (6, 12, "#c97b63", "")]
CXL = [(0, 6, "vegetariana"), (6, 12, "rosbife")]
FIG["ud_xxl"] = barra(12, [(0, 6, VEG, "Vegetariana"), (6, 12, "#c97b63", "Rosbife")], passo=1)
FIG["ud_xxl_lori"] = barra(12, ZXL, rot_cima=CXL, cortes=[8 / 3], passo=1, rot_pecas=[(0, 8 / 3, "R (Lori)")], destaque=[(0, 8 / 3)])
FIG["ud_xxl_karla"] = barra(12, ZXL, rot_cima=CXL, cortes=[2], passo=1, rot_pecas=[(0, 2, "R (Karla)")], destaque=[(0, 2)])
FIG["ud_xxl_fim"] = barra(12, ZXL, rot_cima=CXL, cortes=[2, 7], passo=1,
                          rot_pecas=[(0, 2, "Karla"), (2, 7, "Lori"), (7, 12, "Joana")])

# ---------------------------------------------------------------- gerar os corpos
aqui = pathlib.Path(__file__).resolve().parent
for modelo in sorted(aqui.glob("_[0-9][0-9]_*_modelo.qmd")):
    texto = modelo.read_text()
    em_falta = []
    def sub(m):
        nome = m.group(1)
        if nome not in FIG:
            em_falta.append(nome)
            return m.group(0)
        return FIG[nome]
    saida = re.sub(r"^\{\{F:([\w]+)\}\}$", sub, texto, flags=re.M)
    assert not em_falta, f"{modelo.name}: figuras em falta {em_falta}"
    destino = aqui.parent / ("_corpo" + modelo.name[:-len("_modelo.qmd")] + ".qmd")
    destino.write_text(saida)
    print(f"{modelo.name} -> {destino.name}")
