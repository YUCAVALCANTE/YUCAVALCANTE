"""Atualiza as contribuições aceitas em projetos de outras pessoas, no README.md e no README.pt-BR.md.

Busca no GitHub os PRs do usuário aceitos (merged) em repositórios que não são dele, da mais
nova para a mais velha, gera o painel contrib-{claro,escuro}{,-pt}.svg e reescreve o trecho
entre <!-- contribuicoes:inicio --> e <!-- contribuicoes:fim --> nos dois READMEs.

Textos: assets/contribuicoes.json, por "dono/repo#número". Um PR que não esteja lá entra com o
próprio título (sem o prefixo "tipo(escopo):").

Uso: python assets/contribuicoes.py   (usa GITHUB_TOKEN ou GH_TOKEN, se houver)
"""

import json
import os
import pathlib
import re
import urllib.parse
import urllib.request

from gerar import FONTE, TEMAS, salvar

AQUI = pathlib.Path(__file__).parent
RAIZ = AQUI.parent
USUARIO = os.environ.get("PERFIL_USUARIO", "YUCAVALCANTE")
INICIO, FIM = "<!-- contribuicoes:inicio -->", "<!-- contribuicoes:fim -->"
MAX_CARTOES = 9  # o painel mostra as mais recentes; a lista completa fica no README
MESES = {"pt": "jan fev mar abr mai jun jul ago set out nov dez".split(),
         "en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()}
BUSCA = f"is:pr author:{USUARIO} is:merged -user:{USUARIO}"
TODAS = "https://github.com/search?" + urllib.parse.urlencode({"q": BUSCA, "type": "pullrequests"})
TEXTO = {
    "pt": dict(titulo="Contribuições em projetos de outras pessoas",
               sub="correções revisadas e aceitas por quem mantém cada projeto", todas="todas as aceitas",
               detalhe="O que fiz em cada uma", cab="| Projeto | O que fiz | Status |", aceito="aceito",
               r1="contribuições aceitas", proj=("projeto", "projetos"), desde="desde",
               mais="mais na lista abaixo",
               rotulo="{t} contribuições aceitas em {p} projetos de outras pessoas, da mais nova para a mais velha"),
    "en": dict(titulo="Contributions to other people’s projects",
               sub="fixes reviewed and accepted by each project’s maintainers", todas="all merged",
               detalhe="What I did in each one", cab="| Project | What I did | Status |", aceito="merged",
               r1="accepted contributions", proj=("project", "projects"), desde="since",
               mais="more in the list below",
               rotulo="{t} accepted contributions to {p} other people's projects, newest first"),
}


def buscar() -> list:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    itens, pagina = [], 1
    while True:
        url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
            {"q": BUSCA, "per_page": 100, "page": pagina})
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                                   "User-Agent": "perfil-contribuicoes"})
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req, timeout=30) as resp:
            dados = json.load(resp)
        itens += dados.get("items", [])
        if len(itens) >= dados.get("total_count", 0) or not dados.get("items"):
            break
        pagina += 1
    prs = []
    for it in itens:
        merged = (it.get("pull_request") or {}).get("merged_at")
        if not merged:
            continue
        repo = it["repository_url"].split("/repos/", 1)[1]
        prs.append({"repo": repo, "numero": it["number"], "titulo": it["title"],
                    "url": it["html_url"], "data": merged[:10]})
    prs.sort(key=lambda p: (p["data"], p["numero"]), reverse=True)
    return prs


def limpar_titulo(titulo: str) -> str:
    t = re.sub(r"^\w+(\([^)]*\))?!?:\s*", "", titulo).strip()
    return t[:1].upper() + t[1:]


def completar(prs: list) -> list:
    textos = json.loads((AQUI / "contribuicoes.json").read_text(encoding="utf-8"))["contribuicoes"]
    for p in prs:
        t = textos.get(f"{p['repo']}#{p['numero']}", {})
        titulo = limpar_titulo(p["titulo"])
        p["nome"] = t.get("nome") or p["repo"].split("/")[1]
        p["curto"] = t.get("curto") or {"pt": titulo, "en": titulo}
        p["descricao"] = t.get("descricao") or {"pt": titulo, "en": titulo}
        p["status"] = t.get("status")
    return prs


def data(iso: str, lingua: str, curta: bool = False) -> str:
    a, m, d = (int(x) for x in iso.split("-"))
    mes = MESES[lingua][m - 1]
    if curta:
        return f"{mes}/{a}" if lingua == "pt" else f"{mes} {a}"
    return f"{d} {mes} {a}" if lingua == "pt" else f"{mes} {d}, {a}"


def quebrar(texto: str, largura: int = 36, linhas: int = 2) -> list:
    out, atual = [], ""
    for palavra in texto.split():
        if len(atual) + len(palavra) + 1 > largura and atual:
            out.append(atual)
            atual = palavra
        else:
            atual = f"{atual} {palavra}".strip()
    out.append(atual)
    if len(out) > linhas:
        out = out[:linhas]
        out[-1] = out[-1].rstrip(".,;:") + "…"
    return out


def esc(t: str) -> str:
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def painel(prs: list, c: dict, lingua: str) -> str:
    tx = TEXTO[lingua]
    total, projetos = len(prs), len({p["repo"] for p in prs})
    desde = f"{tx['desde']} {data(min(p['data'] for p in prs), lingua, curta=True)}"
    cartoes = prs[:MAX_CARTOES]
    colunas, w, h, gap, topo = 3, 276, 112, 12, 104
    altura = topo + ((len(cartoes) + colunas - 1) // colunas) * (h + gap) + 20
    itens = []
    for i, p in enumerate(cartoes):
        x = 24 + (i % colunas) * (w + gap)
        y = topo + (i // colunas) * (h + gap)
        novo = i == 0
        linhas = "".join(
            f'\n  <text x="{x + 18}" y="{y + 72 + k * 18}" font-family="{FONTE}" font-size="13" fill="{c["muted"]}">{esc(t)}</text>'
            for k, t in enumerate(quebrar(p["curto"][lingua])))
        itens.append(f'''  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="{c['red'] if novo else c['fio']}" stroke-width="{2 if novo else 1.5}"/>
  <circle cx="{x + 24}" cy="{y + 28}" r="5" fill="{c['red'] if novo else c['sage']}"/>
  <text x="{x + 38}" y="{y + 33}" font-family="{FONTE}" font-size="16" font-weight="700" fill="{c['tinta']}">{esc(p['nome'])}</text>
  <text x="{x + w - 18}" y="{y + 33}" text-anchor="end" font-family="{FONTE}" font-size="14" font-weight="700" fill="{c['red']}">#{p['numero']}</text>
  <text x="{x + 18}" y="{y + 52}" font-family="{FONTE}" font-size="11" letter-spacing="1.2" fill="{c['muted']}">{data(p['data'], lingua).upper()}</text>{linhas}''')
    rodape = ""
    if total > len(cartoes):
        rodape = (f'\n  <text x="876" y="{altura - 8}" text-anchor="end" font-family="{FONTE}" font-size="12" '
                  f'fill="{c["muted"]}">+ {total - len(cartoes)} {tx["mais"]}</text>')
    xn = 24 + 34 * len(str(total)) + 14
    rotulo = tx["rotulo"].format(t=total, p=projetos)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {altura}" width="900" height="{altura}" role="img" aria-label="{esc(rotulo)}">
  <rect width="900" height="{altura}" fill="{c['papel']}" rx="4"/>
  <text x="24" y="70" font-family="{FONTE}" font-size="56" font-weight="700" letter-spacing="-2" fill="{c['red']}">{total}</text>
  <text x="{xn}" y="48" font-family="{FONTE}" font-size="18" font-weight="700" fill="{c['tinta']}">{tx['r1']}</text>
  <text x="{xn}" y="70" font-family="{FONTE}" font-size="13" letter-spacing="1.5" fill="{c['muted']}">{projetos} {tx['proj'][projetos != 1].upper()} · {desde.upper()}</text>
  <line x1="24" y1="86" x2="876" y2="86" stroke="{c['fio']}" stroke-width="1.5"/>
{chr(10).join(itens)}{rodape}
</svg>
'''


def secao(prs: list, lingua: str) -> str:
    tx, suf = TEXTO[lingua], "-pt" if lingua == "pt" else ""
    rotulo = tx["rotulo"].format(t=len(prs), p=len({p["repo"] for p in prs}))
    por_repo = {}
    for p in prs:
        por_repo.setdefault(p["repo"], []).append(p)
    links = " · ".join(
        f"[**{lista[0]['nome']}**](https://github.com/{repo}) " + " ".join(f"[#{p['numero']}]({p['url']})" for p in lista)
        for repo, lista in por_repo.items())
    linhas = []
    for p in prs:
        status = (p["status"] or {}).get(lingua) or tx["aceito"]
        desc = p["descricao"][lingua].replace("|", "\\|")
        linhas.append(f"| [**{p['nome']}**](https://github.com/{p['repo']}) · [#{p['numero']}]({p['url']}) | "
                      f"{desc} | {status} · {data(p['data'], lingua, curta=True)} |")
    return f'''{INICIO}
**{tx['titulo']}** · {tx['sub']} · [{tx['todas']}]({TODAS})

<a href="{TODAS}">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contrib-escuro{suf}.svg">
  <img src="assets/contrib-claro{suf}.svg" alt="{esc(rotulo)}" width="100%">
</picture>
</a>

{links}

<details>
<summary>{tx['detalhe']} ({len(prs)})</summary>

{tx['cab']}
|---|---|---|
{chr(10).join(linhas)}

</details>
{FIM}'''


def atualizar_readme(caminho: pathlib.Path, bloco: str) -> None:
    texto = caminho.read_text(encoding="utf-8")
    i, f = texto.index(INICIO), texto.index(FIM) + len(FIM)
    caminho.write_text(texto[:i] + bloco + texto[f:], encoding="utf-8", newline="\n")


def main() -> None:
    prs = completar(buscar())
    if not prs:
        raise SystemExit("Nenhuma contribuição aceita encontrada; nada foi alterado.")
    for tema, c in TEMAS.items():
        for lingua, suf in (("en", ""), ("pt", "-pt")):
            salvar(f"contrib-{tema}{suf}.svg", painel(prs, c, lingua))
    atualizar_readme(RAIZ / "README.md", secao(prs, "en"))
    atualizar_readme(RAIZ / "README.pt-BR.md", secao(prs, "pt"))
    print(f"{len(prs)} contribuições: " + ", ".join(f"{p['repo']}#{p['numero']}" for p in prs))


if __name__ == "__main__":
    main()
