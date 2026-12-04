"""Gera o HTML das linhas de itens com marcas (método dos marcadores).
Uso: python3 linhas.py  -> lê _03_marcadores_modelo.qmd e escreve ../03_marcadores.qmd
No modelo, {{L:nome}} é substituído pela linha definida em LINHAS."""
import re, pathlib

def lab(s):
    return f"{s[0]}<sub>{s[1:]}</sub>"

def linha(itens, marcas=(), dono=None, sobras=(), compacta=False, idp="L", letra=False, fotos=False):
    """itens: lista de emojis/letras; marcas: lista (rotulo, classe, posicao) — posição = depois do item k;
    dono: dict item->classe; sobras: itens do excedente."""
    dono = dono or {}
    n = len(itens)
    por_pos = {}
    for r, c, p in marcas:
        por_pos.setdefault(p, []).append((r, c))
    h = [f'<div class="linha{" compacta" if compacta else ""}{" fotos" if fotos else ""}">']
    for k in range(1, n + 1):
        cls = dono.get(k, "sobra" if k in sobras else "")
        e = f'<span class="e{" letra" if letra else ""}">{itens[k-1]}</span>'
        h.append(f'<div class="it {cls}" data-id="{idp}it{k}">{e}<span class="n">{k}</span></div>')
        if k < n:
            if k in por_pos:
                ls = "".join(f'<span class="mk {c}" data-id="{idp}mk{r}">{lab(r)}</span>' for r, c in por_pos[k])
                h.append(f'<div class="gap"><div class="barras">{ls}</div><div class="barra" data-id="{idp}b{k}"></div></div>')
            else:
                h.append('<div class="gap"></div>')
    h.append('</div>')
    return "```{=html}\n" + "".join(h) + "\n```"

def M(prefixo, classe, posicoes):
    return [(f"{prefixo}{j+1}", classe, p) for j, p in enumerate(posicoes)]

def faixa(a, b, c):
    return {k: c for k in range(a, b + 1)}

S, C, K = "🍫", "🍬", "🍭"
doces = [S, S, S, C, C, C, K, K, K]
T, V, R = M("T", "p1", [3, 6]), M("V", "p2", [4, 5]), M("R", "p3", [2, 5])
LINHAS = {
    "i0": linha(doces, idp="i"),
    "i1": linha(doces, T, idp="i"),
    "i2": linha(doces, T + V, idp="i"),
    "i3": linha(doces, T + V + R, idp="i"),
    "i4": linha(doces, T + V, dono=faixa(1, 2, "p3"), idp="i"),
    "i5": linha(doces, T, dono={**faixa(1, 2, "p3"), 5: "p2"}, idp="i"),
    "i6": linha(doces, [], dono={**faixa(1, 2, "p3"), 5: "p2", **faixa(7, 9, "p1")}, sobras={3, 4, 6}, idp="i"),
    "i7": linha(doces, [], dono={**faixa(1, 3, "p3"), 4: "p2", 5: "p2", **faixa(6, 9, "p1")}, idp="i"),
}
# Exemplo do resumo: 20 doces do frasco (imagens de Tannenbaum, «Excursions in Modern Mathematics»,
# tiradas da apresentação do utilizador Metodo_Marcadores_0.pdf); marcas como na apresentação
FOTOS = [f'<img src="img/doces/d{k:02d}.png" alt="doce {k}">' for k in range(1, 21)]
CA, CB, CC, CD = M("A", "p1", [5, 11, 16]), M("B", "p2", [4, 8, 15]), M("C", "p3", [6, 9, 14]), M("D", "p4", [5, 10, 16])
_cf = dict(compacta=True, fotos=True, idp="c")
LINHAS["c0"] = linha(FOTOS, **_cf)
LINHAS["c1"] = linha(FOTOS, CA + CB + CC + CD, **_cf)
LINHAS["c2"] = linha(FOTOS, CA + CC + CD, dono=faixa(1, 4, "p2"), **_cf)
LINHAS["c3"] = linha(FOTOS, CA + CD, dono={**faixa(1, 4, "p2"), **faixa(7, 9, "p3")}, **_cf)
LINHAS["c4"] = linha(FOTOS, CD, dono={**faixa(1, 4, "p2"), **faixa(7, 9, "p3"), **faixa(12, 16, "p1")}, **_cf)
LINHAS["c5"] = linha(FOTOS, [], dono={**faixa(1, 4, "p2"), **faixa(7, 9, "p3"), **faixa(12, 16, "p1"), **faixa(17, 20, "p4")},
                     sobras={5, 6, 10, 11}, **_cf)
# Problema 1 (16 itens)
g16 = ["🎁"] * 16
P1M = M("A", "p1", [1, 6, 12]) + M("B", "p2", [3, 8, 15]) + M("C", "p3", [2, 9, 14]) + M("D", "p4", [2, 7, 12])
LINHAS["p1v"] = linha(g16, [], compacta=True, idp="a")
LINHAS["p1m"] = linha(g16, P1M, compacta=True, idp="a")
LINHAS["p1s"] = linha(g16, P1M, dono={1: "p1", **faixa(3, 7, "p4"), **faixa(10, 14, "p3"), 16: "p2"},
                      sobras={2, 8, 9, 15}, compacta=True, idp="a")
# Problema 2 (joias, 20 itens, empate)
j20 = ["💎"] * 20
P2M = M("A", "p1", [5, 8, 14]) + M("B", "p2", [5, 9, 14]) + M("C", "p3", [3, 8, 15]) + M("D", "p4", [4, 7, 13])
LINHAS["p2m"] = linha(j20, P2M, compacta=True, idp="b")
LINHAS["p2B"] = linha(j20, P2M, dono={**faixa(1, 3, "p3"), **faixa(5, 7, "p4"), **faixa(10, 14, "p2"), **faixa(15, 20, "p1")},
                      sobras={4, 8, 9}, compacta=True, idp="b")
LINHAS["p2A"] = linha(j20, P2M, dono={**faixa(1, 3, "p3"), **faixa(5, 7, "p4"), **faixa(9, 14, "p1"), **faixa(15, 20, "p2")},
                      sobras={4, 8}, compacta=True, idp="b")
# Problema 3 (Sérgio, Leonardo, Paula)
l3 = [S, C, C, C, K, K, S, S, K]
P3M = M("S", "p1", [2, 3]) + M("L", "p2", [5, 7]) + M("P", "p3", [3, 6])
LINHAS["p3v"] = linha(l3, [], idp="c")
LINHAS["p3m"] = linha(l3, P3M, idp="c")
LINHAS["p3s"] = linha(l3, P3M, dono={**faixa(1, 2, "p1"), **faixa(4, 6, "p3"), **faixa(8, 9, "p2")}, sobras={3, 7}, idp="c")
# Problema 4 (Rita, Bruno, Carla)
P4M = M("R", "p1", [7, 8]) + M("B", "p2", [2, 4]) + M("C", "p3", [3, 6])
LINHAS["p4v"] = linha(doces, [], idp="d")
LINHAS["p4m"] = linha(doces, P4M, idp="d")
LINHAS["p4s"] = linha(doces, P4M, dono={**faixa(1, 2, "p2"), **faixa(4, 6, "p3"), 9: "p1"}, sobras={3, 7, 8}, idp="d")
# Problema 5 (banda desenhada, marcas aproximadas)
bd = list("WSSGSWWBGGGSGSGSBB")
P5M = M("Q", "p1", [4, 7, 13]) + M("R", "p2", [5, 8, 14]) + M("S", "p3", [5, 9, 15]) + M("T", "p4", [5, 9, 14])
LINHAS["p5m"] = linha(bd, P5M, compacta=True, letra=True, idp="e")
LINHAS["p5s"] = linha(bd, P5M, dono={**faixa(1, 4, "p1"), **faixa(6, 8, "p2"), **faixa(10, 14, "p4"), **faixa(16, 18, "p3")},
                      sobras={5, 9, 15}, compacta=True, letra=True, idp="e")


# ================================================================ tabela de síntese (sempre presente)
from fractions import Fraction as F


def fmt(x):
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    return f"{float(x):.2f}".replace(".", ",")


def segmento(itens, a, b, mostrar_itens=True):
    rng = f"{a}" if a == b else f"{a}–{b}"
    if not mostrar_itens:
        return rng
    return f"{rng} " + "".join(itens[k - 1] for k in range(a, b + 1))


def atribuir(marcas, ordem_jog, n, desempate=None):
    """método dos marcadores; devolve lista [(jogador, a, b)] pela ordem de atribuição e as sobras"""
    desempate = desempate or {}
    ativos = list(ordem_jog); N = len(ordem_jog); res = []
    for j in range(N - 1):
        mn = min(marcas[p][j] for p in ativos)
        ws = [p for p in ativos if marcas[p][j] == mn]
        v = desempate.get(j, ws[0]) if len(ws) > 1 else ws[0]
        a = 1 if j == 0 else marcas[v][j - 1] + 1
        res.append((v, a, marcas[v][j])); ativos.remove(v)
    u = ativos[0]; res.append((u, marcas[u][N - 2] + 1, n))
    usados = {k for _, a, b in res for k in range(a, b + 1)}
    return res, [k for k in range(1, n + 1) if k not in usados]


SINTESE = {}


def def_sintese(nome, jog, itens, marcas, valores=None, est_marcas=None, desempate=None, escolhas=None,
                extra=None, mostrar_itens=True, compacta=False):
    """jog: [(nome, classe)]; valores: {jogador: {item: valor}} (opcional); escolhas: [(jogador, n.º do item)]
    extra: (título da coluna, {jogador: html}) mostrado no último estado."""
    nomes = [j for j, _ in jog]
    est_marcas = est_marcas or {j: 1 for j in nomes}
    res, sobras = atribuir(marcas, nomes, len(itens), desempate)
    base = max(est_marcas.values())
    est_atr = {v: base + 1 + k for k, (v, a, b) in enumerate(res)}
    ordem_atr = {v: k + 1 for k, (v, a, b) in enumerate(res)}
    seg = {v: (a, b) for v, a, b in res}
    est_exc = base + len(res)   # o último recebe e as sobras ficam no mesmo passo
    est_fin = est_exc + 1
    dados = dict(jog=jog, itens=itens, marcas=marcas, valores=valores, est_marcas=est_marcas, est_atr=est_atr,
                 ordem_atr=ordem_atr, seg=seg, sobras=sobras, est_exc=est_exc, est_fin=est_fin, escolhas=escolhas,
                 extra=extra, mostrar_itens=mostrar_itens, compacta=compacta)
    if valores:
        tot = {j: sum(valores[j][t] for t in itens) for j in nomes}
        dados["pj"] = {j: F(tot[j], len(nomes)) for j in nomes}
        dados["vale"] = {j: sum(valores[j][itens[k - 1]] for k in range(seg[j][0], seg[j][1] + 1)) for j in nomes}
        if escolhas:
            dados["final"] = {j: dados["vale"][j] + sum(valores[j][itens[k - 1]] for q, k in escolhas if q == j) for j in nomes}
    SINTESE[nome] = dados
    return dados


def sintese(nome, estados):
    d = SINTESE[nome]; S = set(estados); mx = max(S)
    cols = ["Jogador"] + (["Parte justa"] if d["valores"] else []) + ["Marcas", "Recebe"] + \
           (["Vale"] if d["valores"] else []) + (["Com o excedente"] if d.get("final") else []) + \
           ([d["extra"][0]] if d["extra"] else [])
    est_extra = d["est_fin"] + (1 if d.get("final") else 0)
    cls_tab = "tabela-metodo marcadores" + (" quatro" if len(d["jog"]) >= 4 or d["compacta"] else "")
    h = [f'<div class="{cls_tab}" data-id="tabmetodo"><table><tr><th></th>' + "".join(f"<th>{c}</th>" for c in cols) + "</tr>"]
    for j, cls in d["jog"]:
        em, ea = d["est_marcas"][j], d["est_atr"][j]
        varios = len(set(d["est_marcas"].values())) > 1
        if ea in S or (em in S and varios) or (S == {1} and varios and d["valores"]):
            rcls = "atual"
        elif em > mx and not (mx >= 1 and d["valores"] and varios):
            rcls = "futuro"
        else:
            rcls = "feito"
        badge = f'<span class="npasso">{d["ordem_atr"][j]}</span>' if ea <= mx else ""
        vis = lambda e: e <= mx
        a, b = d["seg"][j]
        celas = [f'<span class="q {cls}"></span> {j}']
        if d["valores"]:
            celas.append(fmt(d["pj"][j]) if vis(1) else "&nbsp;")
        celas.append(", ".join(str(x) for x in d["marcas"][j]) if vis(em) else "&nbsp;")
        celas.append(segmento(d["itens"], a, b, d["mostrar_itens"]) if vis(ea) else "&nbsp;")
        if d["valores"]:
            if vis(ea):
                ok = d["vale"][j] >= d["pj"][j]
                celas.append(f'<span class="{"pos" if ok else "neg"}">{fmt(d["vale"][j])} {"✔" if ok else "✘"}</span>')
            else:
                celas.append("&nbsp;")
        if d.get("final"):
            celas.append(f"<b>{fmt(d['final'][j])}</b>" if vis(d["est_fin"]) else "&nbsp;")
        if d["extra"]:
            celas.append(d["extra"][1][j] if vis(est_extra) else "&nbsp;")
        h.append(f'<tr class="{rcls}" data-id="r-{j}"><td class="colpasso">{badge}</td>' +
                 "".join(f'<td{" class=\"rot\"" if k == 0 else ""}>{c}</td>' for k, c in enumerate(celas)) + "</tr>")
    # excedente
    e = d["est_exc"]
    rcls = "atual" if e in S else ("futuro" if e > mx else "feito")
    sob = ", ".join(f"{k}{d['itens'][k - 1] if d['mostrar_itens'] else ''}" for k in d["sobras"]) or "—"
    txt = sob if e <= mx else "&nbsp;"
    if d["escolhas"] and d["est_fin"] <= mx:
        txt += " → " + "; ".join(f"{q}: {k}{d['itens'][k - 1] if d['mostrar_itens'] else ''}" for q, k in d["escolhas"])
    h.append(f'<tr class="{rcls}" data-id="r-exc"><td class="colpasso"><span class="npasso">★</span></td>'
             f'<td class="rot">Excedente</td><td colspan="{len(cols) - 1}" class="span">{txt}</td></tr>')
    h.append("</table></div>")
    return "```{=html}\n" + "".join(h) + "\n```"


# ---- dados das tabelas de síntese
_V = {"Teodoro": {S: 1, C: 1, K: 1}, "Vanessa": {S: 0, C: 2, K: 0}, "Rudy": {S: F(3, 2), C: F(3, 4), K: F(3, 4)}}
def_sintese("intro", [("Teodoro", "p1"), ("Vanessa", "p2"), ("Rudy", "p3")], doces,
            {"Teodoro": [3, 6], "Vanessa": [4, 5], "Rudy": [2, 5]}, _V,
            est_marcas={"Teodoro": 2, "Vanessa": 3, "Rudy": 4}, escolhas=[("Vanessa", 4), ("Rudy", 3), ("Teodoro", 6)])
def_sintese("p1", [("A", "p1"), ("B", "p2"), ("C", "p3"), ("D", "p4")], g16,
            {"A": [1, 6, 12], "B": [3, 8, 15], "C": [2, 9, 14], "D": [2, 7, 12]}, mostrar_itens=False)
_j = {"Ana": [5, 8, 14], "Beatriz": [5, 9, 14], "Clara": [3, 8, 15], "Diana": [4, 7, 13]}
_jj = [("Ana", "p1"), ("Beatriz", "p2"), ("Clara", "p3"), ("Diana", "p4")]
def_sintese("p2B", _jj, j20, _j, desempate={2: "Beatriz"}, mostrar_itens=False)
def_sintese("p2A", _jj, j20, _j, desempate={2: "Ana"}, mostrar_itens=False)
def_sintese("p3", [("Sérgio", "p1"), ("Leonardo", "p2"), ("Paula", "p3")], l3,
            {"Sérgio": [2, 3], "Leonardo": [5, 7], "Paula": [3, 6]},
            {"Sérgio": {S: 0, C: 1, K: 0}, "Leonardo": {S: 1, C: 0, K: 1}, "Paula": {S: 1, C: 1, K: 1}},
            escolhas=[("Leonardo", 7), ("Paula", 3)])
_vb = {"Rita": {S: 0, C: 0, K: 1}, "Bruno": {S: 1, C: 1, K: 0}, "Carla": {S: 1, C: 1, K: 1}}
_d4 = def_sintese("p4", [("Rita", "p1"), ("Bruno", "p2"), ("Carla", "p3")], doces,
                  {"Rita": [7, 8], "Bruno": [2, 4], "Carla": [3, 6]}, _vb)
_pb = {j: sum(_vb["Bruno"][doces[k - 1]] for k in range(_d4["seg"][j][0], _d4["seg"][j][1] + 1)) for j in ["Rita", "Bruno", "Carla"]}
_d4["extra"] = ("Para o Bruno", {j: (f'<span class="neg">{_pb[j]}</span>' if _pb[j] > _pb["Bruno"] else str(_pb[j])) for j in _pb})
_vc = {"Quintino": dict(W=12, S=7, G=4, B=6), "Ramon": dict(W=9, S=5, G=5, B=11),
       "Stephanie": dict(W=8, S=7, G=6, B=14), "Tim": dict(W=5, S=4, G=4, B=7)}
def_sintese("p5", [("Quintino", "p1"), ("Ramon", "p2"), ("Stephanie", "p3"), ("Tim", "p4")], bd,
            {"Quintino": [4, 7, 13], "Ramon": [5, 8, 14], "Stephanie": [5, 9, 15], "Tim": [5, 9, 14]}, _vc)

def_sintese("choc", [("Alice", "p1"), ("Bianca", "p2"), ("Carla", "p3"), ("Diana", "p4")], FOTOS,
            {"Alice": [5, 11, 16], "Bianca": [4, 8, 15], "Carla": [6, 9, 14], "Diana": [5, 10, 16]},
            desempate={2: "Alice"}, mostrar_itens=False)

# verificações
assert SINTESE["choc"]["seg"] == {"Bianca": (1, 4), "Carla": (7, 9), "Alice": (12, 16), "Diana": (17, 20)}
assert SINTESE["choc"]["sobras"] == [5, 6, 10, 11]
assert SINTESE["intro"]["seg"] == {"Rudy": (1, 2), "Vanessa": (5, 5), "Teodoro": (7, 9)} and SINTESE["intro"]["sobras"] == [3, 4, 6]
assert SINTESE["intro"]["final"] == {"Teodoro": 4, "Vanessa": 4, "Rudy": F(9, 2)}
assert SINTESE["p1"]["sobras"] == [2, 8, 9, 15] and SINTESE["p2B"]["sobras"] == [4, 8, 9] and SINTESE["p2A"]["sobras"] == [4, 8]
assert SINTESE["p3"]["sobras"] == [3, 7] and SINTESE["p4"]["sobras"] == [3, 7, 8] and _pb == {"Rita": 0, "Bruno": 2, "Carla": 3}
assert SINTESE["p5"]["vale"] == {"Quintino": 30, "Ramon": 29, "Stephanie": 35, "Tim": 20} and SINTESE["p5"]["sobras"] == [5, 9, 15]


# ================================================================ Problemas 7–12 (2026-12-04, pedido do utilizador)
# 7–9: itens de exame (2019 1.ª F, 2024 Ép. esp., 2026 2.ª F); 10–12: Tannenbaum, Excursions, cap. 3, ex. 58–60
# Problema 7 — Exame 2019, 1.ª fase: blogue com 10 caixas (Laura, Paulo, Rita)
cx10 = ["📦"] * 10
P7J = [("Laura", "p1"), ("Paulo", "p2"), ("Rita", "p3")]
P7K = {"Laura": [2, 7], "Paulo": [3, 7], "Rita": [4, 8]}
P7M = M("L", "p1", [2, 7]) + M("P", "p2", [3, 7]) + M("R", "p3", [4, 8])
_d7 = def_sintese("p7", P7J, cx10, P7K, mostrar_itens=False)
LINHAS["p7m"] = linha(cx10, P7M, idp="g")
LINHAS["p7s"] = linha(cx10, P7M, dono={**faixa(1, 2, "p1"), **faixa(4, 7, "p2"), **faixa(9, 10, "p3")}, sobras={3, 8}, idp="g")
assert _d7["seg"] == {"Laura": (1, 2), "Paulo": (4, 7), "Rita": (9, 10)} and _d7["sobras"] == [3, 8]

# Problema 8 — Exame 2024, Época especial: 12 levadas (Fernando, Helena, Joana)
lv12 = ["💧"] * 12
P8J = [("Fernando", "p1"), ("Helena", "p2"), ("Joana", "p3")]
P8K = {"Fernando": [2, 8], "Helena": [3, 8], "Joana": [5, 7]}
P8M = M("F", "p1", [2, 8]) + M("H", "p2", [3, 8]) + M("J", "p3", [5, 7])
_d8 = def_sintese("p8", P8J, lv12, P8K, mostrar_itens=False)
LINHAS["p8m"] = linha(lv12, P8M, compacta=True, idp="h")
LINHAS["p8s"] = linha(lv12, P8M, dono={**faixa(1, 2, "p1"), **faixa(6, 7, "p3"), **faixa(9, 12, "p2")},
                      sobras={3, 4, 5, 8}, compacta=True, idp="h")
assert _d8["seg"] == {"Fernando": (1, 2), "Joana": (6, 7), "Helena": (9, 12)} and _d8["sobras"] == [3, 4, 5, 8]

# Problema 9 — Exame 2026, 2.ª fase: 14 carros (Álvaro, Manuela, Paula); X e Y são as 2.ªs marcas do Álvaro e da Paula,
# não se sabe de quem é cada uma (classe px = cinzento)
ca14 = ["🚗"] * 14
P9J = [("Álvaro", "p1"), ("Manuela", "p2"), ("Paula", "p3")]
_m9 = M("M", "p2", [4, 8]) + [("A1", "p1", 6), ("P1", "p3", 6)]
LINHAS["p9m"] = linha(ca14, _m9 + [("X", "px", 10), ("Y", "px", 11)], compacta=True, idp="k")
_d9a = def_sintese("p9a", P9J, ca14, {"Álvaro": [6, 10], "Manuela": [4, 8], "Paula": [6, 11]}, mostrar_itens=False)
_d9b = def_sintese("p9b", P9J, ca14, {"Álvaro": [6, 11], "Manuela": [4, 8], "Paula": [6, 10]}, mostrar_itens=False)
LINHAS["p9a"] = linha(ca14, _m9 + [("X", "p1", 10), ("Y", "p3", 11)],
                      dono={**faixa(1, 4, "p2"), **faixa(7, 10, "p1"), **faixa(12, 14, "p3")}, sobras={5, 6, 11}, compacta=True, idp="k")
LINHAS["p9b"] = linha(ca14, _m9 + [("X", "p3", 10), ("Y", "p1", 11)],
                      dono={**faixa(1, 4, "p2"), **faixa(7, 10, "p3"), **faixa(12, 14, "p1")}, sobras={5, 6, 11}, compacta=True, idp="k")
assert _d9a["seg"] == {"Manuela": (1, 4), "Álvaro": (7, 10), "Paula": (12, 14)} and _d9a["sobras"] == [5, 6, 11]
assert _d9b["seg"] == {"Manuela": (1, 4), "Paula": (7, 10), "Álvaro": (12, 14)} and _d9b["sobras"] == [5, 6, 11]
# (a) mínimo 3 carros; (d) se a Paula fica com o C9, é ela que tem X: 4 carros
assert min(b - a + 1 for a, b in _d9a["seg"].values()) == 3 and _d9b["seg"]["Paula"][0] <= 9 <= _d9b["seg"]["Paula"][1]


def marcas_exatas(itens, val, N):
    """marcas de quem divide em N segmentos de valor exatamente igual (a marca fica logo a seguir ao item que
    completa o segmento); devolve None se não houver cortes exatos"""
    tot = sum(val[t] for t in itens); alvo = F(tot, N); acc = 0; res = []
    for k, t in enumerate(itens, 1):
        acc += val[t]
        if len(res) < N - 1 and acc == alvo * (len(res) + 1):
            res.append(k)
    return res if len(res) == N - 1 else None


# Problema 10 — Tannenbaum, ex. 58: 15 CD (O = ópera, G = Grateful Dead, B = Beach Boys)
cds = list("OOOGGGBBBGGGOOO")
_v10 = {"Queenie": dict(O=0, G=0, B=1), "Roxy": dict(O=0, G=1, B=1), "Sophie": dict(O=1, G=1, B=0)}
P10K = {j: marcas_exatas(cds, _v10[j], 3) for j in _v10}
assert P10K == {"Queenie": [7, 8], "Roxy": [6, 9], "Sophie": [4, 11]}
P10M = M("Q", "p1", P10K["Queenie"]) + M("R", "p2", P10K["Roxy"]) + M("S", "p3", P10K["Sophie"])
_d10 = def_sintese("p10", [("Queenie", "p1"), ("Roxy", "p2"), ("Sophie", "p3")], cds, P10K, _v10,
                   escolhas=[("Queenie", 7), ("Sophie", 5), ("Roxy", 6), ("Queenie", 9)], compacta=True)
LINHAS["p10v"] = linha(cds, [], compacta=True, letra=True, idp="m")
LINHAS["p10m"] = linha(cds, P10M, compacta=True, letra=True, idp="m")
LINHAS["p10s"] = linha(cds, P10M, dono={**faixa(1, 4, "p3"), 8: "p1", **faixa(10, 15, "p2")}, sobras={5, 6, 7, 9},
                       compacta=True, letra=True, idp="m")
assert _d10["seg"] == {"Sophie": (1, 4), "Queenie": (8, 8), "Roxy": (10, 15)} and _d10["sobras"] == [5, 6, 7, 9]
assert _d10["vale"] == {"Queenie": 1, "Roxy": 3, "Sophie": 4} == {j: _d10["pj"][j] for j in _d10["pj"]}
assert _d10["final"] == {"Queenie": 3, "Roxy": 4, "Sophie": 5}

# Problema 11 — Tannenbaum, ex. 59: 3 Choko (🍫), 3 Minto (🍬), 3 Frooto (🍭)
_v11 = {"Ana": {S: 1, C: 1, K: 1}, "Belle": {S: 0, C: 1, K: 0}, "Chloe": {S: 1, C: 1, K: 2}}
P11K = {j: marcas_exatas(doces, _v11[j], 3) for j in _v11}
assert P11K == {"Ana": [3, 6], "Belle": [4, 5], "Chloe": [4, 7]}
P11M = M("A", "p1", P11K["Ana"]) + M("B", "p2", P11K["Belle"]) + M("C", "p3", P11K["Chloe"])
_d11 = def_sintese("p11", [("Ana", "p1"), ("Belle", "p2"), ("Chloe", "p3")], doces, P11K, _v11,
                   escolhas=[("Belle", 4), ("Chloe", 7), ("Ana", 6)])
LINHAS["p11v"] = linha(doces, [], idp="n")
LINHAS["p11m"] = linha(doces, P11M, idp="n")
LINHAS["p11s"] = linha(doces, P11M, dono={**faixa(1, 3, "p1"), 5: "p2", **faixa(8, 9, "p3")}, sobras={4, 6, 7}, idp="n")
assert _d11["seg"] == {"Ana": (1, 3), "Belle": (5, 5), "Chloe": (8, 9)} and _d11["sobras"] == [4, 6, 7]
assert _d11["vale"] == {"Ana": 3, "Belle": 1, "Chloe": 4} == _d11["pj"]
assert _d11["final"] == {"Ana": 4, "Belle": 2, "Chloe": 6}

# Problema 12 — Tannenbaum, ex. 60: 3 Choko (🍫), 3 Frooto (🍭), 6 Rollo (🍪), 3 Minto (🍬), quatro jogadores
RO = "🍪"
d15 = [S] * 3 + [K] * 3 + [RO] * 6 + [C] * 3
_v12 = {"Arne": {S: 0, C: 1, K: 1, RO: 1}, "Bruno": {S: 1, C: 0, K: 1, RO: 1},
        "Chloe": {S: 3, C: 1, K: 0, RO: 0}, "Daphne": {S: 0, C: 0, K: 2, RO: 3}}
P12K = {j: marcas_exatas(d15, _v12[j], 4) for j in _v12}
assert P12K == {"Arne": [6, 9, 12], "Bruno": [3, 6, 9], "Chloe": [1, 2, 3], "Daphne": [6, 8, 10]}
P12M = (M("A", "p1", P12K["Arne"]) + M("B", "p2", P12K["Bruno"]) + M("C", "p3", P12K["Chloe"]) +
        M("D", "p4", P12K["Daphne"]))
_d12 = def_sintese("p12", [("Arne", "p1"), ("Bruno", "p2"), ("Chloe", "p3"), ("Daphne", "p4")], d15, P12K, _v12, compacta=True)
LINHAS["p12v"] = linha(d15, [], compacta=True, idp="o")
LINHAS["p12m"] = linha(d15, P12M, compacta=True, idp="o")
LINHAS["p12s"] = linha(d15, P12M, dono={1: "p3", **faixa(4, 6, "p2"), **faixa(9, 10, "p4"), **faixa(13, 15, "p1")},
                       sobras={2, 3, 7, 8, 11, 12}, compacta=True, idp="o")
assert _d12["seg"] == {"Chloe": (1, 1), "Bruno": (4, 6), "Daphne": (9, 10), "Arne": (13, 15)}
assert _d12["sobras"] == [2, 3, 7, 8, 11, 12] and _d12["vale"] == _d12["pj"] == {"Arne": 3, "Bruno": 3, "Chloe": 3, "Daphne": 6}
# (c) no excedente há 2 🍫 e 4 🍪: a Chloe quer 🍫; o Arne e a Daphne querem 🍪; ao Bruno é indiferente → chega para todos
_sob12 = [d15[k - 1] for k in _d12["sobras"]]
assert _sob12.count(S) == 2 and _sob12.count(RO) == 4


if __name__ == "__main__":
    aqui = pathlib.Path(__file__).parent
    modelo = (aqui / "_03_marcadores_modelo.qmd").read_text()
    def sub(m):
        return LINHAS[m.group(1)]
    saida = re.sub(r"\{\{L:(\w+)\}\}", sub, modelo)
    saida = re.sub(r"\{\{S:(\w+):([\d,\-]+)\}\}", lambda m: sintese(m.group(1), [int(x) for x in m.group(2).split(",")] if "-" not in m.group(2) else list(range(int(m.group(2).split("-")[0]), int(m.group(2).split("-")[1]) + 1))), saida)
    assert "{{S:" not in saida
    falta = re.findall(r"\{\{L:(\w+)\}\}", saida)
    assert not falta, falta
    (aqui.parent / "_corpo_03_marcadores.qmd").write_text(saida)
    print("escrito 03_marcadores.qmd")
