"""Gera o painel de atividade (calendário em 3D, números e linguagens) e a cobrinha, nas cores do perfil.

Lê as contribuições públicas do último ano pela API GraphQL do GitHub e grava
atividade-{claro,escuro}{,-pt}.svg e cobra-{claro,escuro}.svg.

Uso: python assets/atividade.py   (precisa de GITHUB_TOKEN ou GH_TOKEN)
"""

import json
import os
import urllib.request
from collections import Counter

from gerar import FONTE, TEMAS, salvar

USUARIO = os.environ.get("PERFIL_USUARIO", "YUCAVALCANTE")
CONSULTA = """
query($login: String!, $depois: String) {
  user(login: $login) {
    createdAt
    contributionsCollection { contributionCalendar {
      totalContributions
      weeks { contributionDays { contributionCount date weekday } }
    } }
    repositories(first: 100, after: $depois, privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes { primaryLanguage { name } }
    }
  }
}"""
TEXTO = {
    "en": dict(rotulo="GitHub activity over the last year", contrib="contributions in the last year", dias="active days",
               seq="day best streak", melhor="on the best day", repos="public repositories", desde="on GitHub since",
               ling="MAIN LANGUAGE, BY REPOSITORY", outras="Other"),
    "pt": dict(rotulo="Atividade no GitHub no último ano", contrib="contribuições no último ano", dias="dias ativos",
               seq="dias na maior sequência", melhor="no melhor dia", repos="repositórios públicos", desde="no GitHub desde",
               ling="LINGUAGEM PRINCIPAL, POR REPOSITÓRIO", outras="Outras"),
}


def buscar() -> dict:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        raise SystemExit("Defina GITHUB_TOKEN ou GH_TOKEN.")
    depois, linguagens, usuario = None, Counter(), None
    while True:
        corpo = json.dumps({"query": CONSULTA, "variables": {"login": USUARIO, "depois": depois}}).encode()
        req = urllib.request.Request("https://api.github.com/graphql", data=corpo, headers={
            "Authorization": f"Bearer {token}", "User-Agent": "perfil-atividade"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            dados = json.load(resp)
        if dados.get("errors"):
            raise SystemExit(f"Erro da API: {dados['errors']}")
        pagina = dados["data"]["user"]
        usuario = usuario or pagina
        linguagens.update(r["primaryLanguage"]["name"] for r in pagina["repositories"]["nodes"] if r["primaryLanguage"])
        if not pagina["repositories"]["pageInfo"]["hasNextPage"]:
            break
        depois = pagina["repositories"]["pageInfo"]["endCursor"]
    cal = usuario["contributionsCollection"]["contributionCalendar"]
    semanas = [[(d["weekday"], d["contributionCount"]) for d in s["contributionDays"]] for s in cal["weeks"]]
    dias = [n for s in semanas for _, n in s]
    maior = atual = 0
    for n in dias:
        atual = atual + 1 if n else 0
        maior = max(maior, atual)
    return dict(semanas=semanas, total=cal["totalContributions"], ativos=sum(n > 0 for n in dias), sequencia=maior,
                melhor=max(dias), repos=usuario["repositories"]["totalCount"], desde=usuario["createdAt"][:4],
                linguagens=linguagens)


def nivel(n: int, melhor: int) -> int:
    """0 (nada) a 4, em escala de raiz para um dia fora da curva não apagar os outros."""
    return 0 if not n else min(4, 1 + int((n / melhor) ** .5 * 4))


def misturar(a: str, b: str, t: float) -> str:
    va, vb = ([int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(va, vb))


def cores(c: dict) -> list:
    return [c["fio"], c["sage"], c["ocre"], misturar(c["ocre"], c["red"], .55), c["red"]]


def milhar(n: int, lingua: str) -> str:
    return f"{n:,}".replace(",", "." if lingua == "pt" else ",")


def painel(d: dict, c: dict, lingua: str) -> str:
    tx, paleta = TEXTO[lingua], cores(c)
    lx, ly, x0, y0, alto = 7.6, 3.8, 82, 96, 130  # meia largura e meia altura do ladrilho, origem, maior torre
    blocos = []
    for s, semana in enumerate(d["semanas"]):
        for dia, n in semana:
            x, y = x0 + (s - dia) * lx, y0 + (s + dia) * ly
            h = (n / d["melhor"]) ** .5 * alto if n else 0
            topo = paleta[nivel(n, d["melhor"])]
            w, v = lx - .7, ly - .35
            if h:
                blocos.append(
                    f'<path fill="{misturar(topo, "#000000", .32)}" d="M{x - w:.1f} {y - h:.1f}l{w:.1f} {v:.1f}v{h:.1f}l-{w:.1f}-{v:.1f}z"/>'
                    f'<path fill="{misturar(topo, "#000000", .16)}" d="M{x + w:.1f} {y - h:.1f}l-{w:.1f} {v:.1f}v{h:.1f}l{w:.1f}-{v:.1f}z"/>')
            blocos.append(f'<path fill="{topo}" d="M{x - w:.1f} {y - h:.1f}l{w:.1f}-{v:.1f} {w:.1f} {v:.1f}-{w:.1f} {v:.1f}z"/>')

    numeros = [(d["ativos"], tx["dias"]), (d["sequencia"], tx["seq"]), (d["melhor"], tx["melhor"]), (d["repos"], tx["repos"])]
    caixas = "".join(
        f'\n  <text x="{590 + (i % 2) * 146}" y="{150 + (i // 2) * 58}" font-family="{FONTE}" font-size="24" font-weight="700" fill="{c["tinta"]}">{milhar(n, lingua)}</text>'
        f'\n  <text x="{590 + (i % 2) * 146}" y="{168 + (i // 2) * 58}" font-family="{FONTE}" font-size="12" fill="{c["muted"]}">{r}</text>'
        for i, (n, r) in enumerate(numeros))

    principais = d["linguagens"].most_common(4)
    resto = sum(d["linguagens"].values()) - sum(n for _, n in principais)
    fatias = principais + ([(tx["outras"], resto)] if resto else [])
    tons = [c["red"], c["ocre"], c["sage"], c["tinta"], c["muted"]]
    soma, x, barra, legenda = sum(n for _, n in fatias), 590.0, "", ""
    for i, (nome, n) in enumerate(fatias):
        larg = 286 * n / soma
        barra += f'\n  <rect x="{x:.1f}" y="288" width="{max(larg - 2, 1):.1f}" height="10" fill="{tons[i]}"/>'
        x += larg
        cx, cy = 595 + (i % 2) * 146, 320 + (i // 2) * 21
        legenda += (f'\n  <circle cx="{cx}" cy="{cy - 4}" r="4.5" fill="{tons[i]}"/>'
                    f'<text x="{cx + 11}" y="{cy}" font-family="{FONTE}" font-size="12.5" fill="{c["tinta"]}">{nome} '
                    f'<tspan fill="{c["muted"]}">{n}</tspan></text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 384" width="900" height="384" role="img" aria-label="{tx['rotulo']}: {milhar(d['total'], lingua)} {tx['contrib']}">
  <rect width="900" height="384" rx="4" fill="{c['papel']}"/>
  {''.join(blocos)}
  <text x="588" y="72" font-family="{FONTE}" font-size="52" font-weight="700" letter-spacing="-2" fill="{c['red']}">{milhar(d['total'], lingua)}</text>
  <text x="590" y="96" font-family="{FONTE}" font-size="14" font-weight="700" fill="{c['tinta']}">{tx['contrib']}</text>
  <line x1="590" y1="114" x2="876" y2="114" stroke="{c['fio']}" stroke-width="1.5"/>{caixas}
  <text x="590" y="272" font-family="{FONTE}" font-size="11" font-weight="700" letter-spacing="1.1" fill="{c['muted']}">{tx['ling']}</text>{barra}{legenda}
  <text x="24" y="362" font-family="{FONTE}" font-size="12" letter-spacing="1" fill="{c['muted']}">{tx['desde']} {d['desde']}</text>
</svg>
'''


def cobra(d: dict, c: dict) -> str:
    """Grade do ano com uma cobrinha que come os dias, linha por linha. Só CSS; parada para quem pede menos movimento."""
    paleta, passo, lado, x0, y0 = cores(c), 16, 12, 26, 26
    colunas, seg = len(d["semanas"]), .075
    fora = 6                                              # casas fora da grade, na entrada e na saída
    casas = 7 * colunas + 6 + 2 * fora                    # passos do percurso inteiro
    dur = casas * seg
    grade = {(s, dia): n for s, semana in enumerate(d["semanas"]) for dia, n in semana}
    celulas = []
    for (s, dia), n in grade.items():
        x, y = x0 + s * passo, y0 + dia * passo
        na_linha = s if dia % 2 == 0 else colunas - 1 - s
        quando = (fora + dia * (colunas + 1 - 1) + dia + na_linha) * seg
        attrs = f'x="{x}" y="{y}" width="{lado}" height="{lado}" rx="2.5"'
        celulas.append(f'<rect {attrs} fill="{c["fio"]}"/>')
        if n:
            celulas.append(f'<rect class="d" style="animation-delay:{quando - dur:.2f}s" {attrs} fill="{paleta[nivel(n, d["melhor"])]}"/>')
    # cantos do percurso, em passos desde o início
    pontos, t = [(0, -fora, 0)], fora
    for dia in range(7):
        a, b = (0, colunas - 1) if dia % 2 == 0 else (colunas - 1, 0)
        pontos += [(t, a, dia), (t + colunas - 1, b, dia)]
        t += colunas
    pontos.append((casas, colunas - 1 + fora, 6))
    quadros = "".join(f"{p / casas * 100:.3f}%{{transform:translate({x0 + s * passo}px,{y0 + dia * passo}px)}}" for p, s, dia in pontos)
    corpo = "".join(
        f'<rect class="s" style="animation-delay:{i * seg - dur:.3f}s" x="{i * .5}" y="{i * .5}" width="{lado - i}" height="{lado - i}" '
        f'rx="{4 if i else 5}" fill="{misturar(c["tinta"], c["red"], .0 if not i else .25 + i * .15)}"/>' for i in range(5))
    larg, alt = 2 * x0 + colunas * passo - 4, 2 * y0 + 7 * passo - 4
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {larg} {alt}" width="{larg}" height="{alt}" role="img" aria-label="Snake">
  <style>
    .d{{animation:d {dur:.2f}s linear infinite}}
    .s{{animation:s {dur:.2f}s linear infinite}}
    @keyframes d{{0%{{opacity:0}}55%{{opacity:0}}62%{{opacity:1}}100%{{opacity:1}}}}
    @keyframes s{{{quadros}}}
    @media (prefers-reduced-motion:reduce){{.d{{animation:none}}.s{{display:none}}}}
  </style>
  <rect width="{larg}" height="{alt}" rx="4" fill="{c['papel']}"/>
  {''.join(celulas)}
  {corpo}
</svg>
'''


def main() -> None:
    d = buscar()
    for tema, c in TEMAS.items():
        for lingua, suf in (("en", ""), ("pt", "-pt")):
            salvar(f"atividade-{tema}{suf}.svg", painel(d, c, lingua))
        salvar(f"cobra-{tema}.svg", cobra(d, c))
    print({k: v for k, v in d.items() if k != "semanas"})


if __name__ == "__main__":
    main()
