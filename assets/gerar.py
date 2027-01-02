"""Gera as imagens SVG do README do perfil, na estética de yucavalcante.com (versões clara e escura).

Uso: python assets/gerar.py   (lê a foto de assets/foto.jpg)
O painel de contribuições é gerado por contribuicoes.py; o de atividade e a cobrinha, por atividade.py.
Gera as versões em inglês (padrão do README.md) e em português (sufixo -pt, para README.pt-BR.md).
"""

import base64
import pathlib

AQUI = pathlib.Path(__file__).parent
FOTO = AQUI / "foto.jpg"
FONTE = "'Inter Tight', 'Helvetica Neue', Helvetica, Arial, sans-serif"
TEMAS = {
    "claro": dict(papel="#f1ede4", tinta="#151515", muted="#66635c", fio="#d6cfbf", red="#cf2a15", sage="#8fa39a", ocre="#e3a21a"),
    "escuro": dict(papel="#161513", tinta="#f1ede4", muted="#a39e93", fio="#3a3833", red="#e0432a", sage="#6f8a7f", ocre="#e3a21a"),
}
LUNETA = (
    '<circle cx="8" cy="7.5" r="4.3"/><path d="M3.8 13.8h8.6l1.3 20.4H2.4z"/><path d="M2.6 34H7l-.2 30H3.3z"/><path d="M9 34h4.4l-.7 30H9.2z"/><path d="M3.9 14.6l-2.6.9L-.2 32.1h2.5l1.4-12.4z"/><path d="M11.8 15.4l8.4-1.6.4 2.4-8.4 1.6z"/><path d="M18.4 15.8l11.5-9.3 1.9 2.4-11.6 9.1z"/><path d="M28.6 5.2l3.3-2.7 3.1 4.1-3.4 2.6z"/><path d="M17.2 16.6l1.4-1.1 1.1 1.4-1.4 1.1z"/><path d="M22.2 16.4h1.8L19.4 64h-1.7z"/><path d="M22.4 16.4h1.4l.2 47.6h-1.5z"/><path d="M22.4 16.4h1.8L30.4 64h-1.7z"/><circle cx="23.1" cy="15.4" r="1.6"/>'
)  # pessoa ao lado de uma luneta num tripé


def salvar(nome: str, svg: str) -> None:
    (AQUI / nome).write_text(svg, encoding="utf-8", newline="\n")


def banner(c: dict, lema: str) -> str:
    foto = ""
    if FOTO.exists():
        b64 = base64.b64encode(FOTO.read_bytes()).decode()
        foto = f'''
  <defs>
    <clipPath id="cf"><circle cx="806" cy="334" r="60"/></clipPath>
    <filter id="pb"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="linear" slope="1.08" intercept="-.04"/><feFuncG type="linear" slope="1.08" intercept="-.04"/><feFuncB type="linear" slope="1.08" intercept="-.04"/></feComponentTransfer></filter>
  </defs>
  <circle cx="806" cy="334" r="66" fill="{c['papel']}"/>
  <image href="data:image/jpeg;base64,{b64}" x="746" y="274" width="120" height="120" clip-path="url(#cf)" filter="url(#pb)" preserveAspectRatio="xMidYMid slice"/>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 420" width="1200" height="420" role="img" aria-label="Yury Cavalcante">
  <rect width="1200" height="420" fill="{c['papel']}"/>
  <text x="64" y="92" font-family="{FONTE}" font-size="14" letter-spacing="4" fill="{c['muted']}">KEEP MOVING FORWARD · 2007 — 2026</text>
  <text x="60" y="190" font-family="{FONTE}" font-size="92" font-weight="700" letter-spacing="-3" fill="{c['tinta']}">Yury</text>
  <text x="60" y="284" font-family="{FONTE}" font-size="92" font-weight="700" letter-spacing="-3" fill="{c['tinta']}">Cavalcante</text>
  <text x="64" y="336" font-family="{FONTE}" font-size="15" font-weight="700" letter-spacing="4" fill="{c['tinta']}">{lema}</text>
  <path d="M600 404 H700 a50 50 0 0 0 50-50" fill="none" stroke="{c['sage']}" stroke-width="2"/>
  <circle cx="930" cy="240" r="150" fill="{c['red']}"/>
  <circle cx="1128" cy="52" r="7" fill="{c['ocre']}"/>
  <ellipse cx="937" cy="90" rx="30" ry="3" fill="{c['tinta']}" opacity=".18"/>
  <g transform="translate(920 28)" fill="{c['tinta']}">{LUNETA}</g>{foto}
</svg>
'''


def divisoria(n: int, c: dict) -> str:
    """Número da seção, fio em degradê que corre devagar (parado para quem pede menos movimento) e o círculo que cresce."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 36" width="900" height="36" role="img" aria-label="{n:02d}">
  <style>.f{{animation:f 9s linear infinite}}@keyframes f{{to{{transform:translateX(-828px)}}}}@media (prefers-reduced-motion:reduce){{.f{{animation:none}}}}</style>
  <defs>
    <linearGradient id="g" gradientUnits="userSpaceOnUse" x1="40" y1="0" x2="868" y2="0" spreadMethod="repeat">
      <stop offset="0" stop-color="{c['red']}"/><stop offset=".33" stop-color="{c['ocre']}"/><stop offset=".66" stop-color="{c['sage']}"/><stop offset="1" stop-color="{c['red']}"/>
    </linearGradient>
    <clipPath id="r"><rect x="40" y="17.5" width="828" height="3" rx="1.5"/></clipPath>
  </defs>
  <text x="0" y="24" font-family="{FONTE}" font-size="15" font-weight="700" letter-spacing="3" fill="{c['red']}">{n:02d}</text>
  <g clip-path="url(#r)"><rect class="f" x="40" y="17" width="1656" height="4" fill="url(#g)"/></g>
  <circle cx="884" cy="19" r="{5 + n * 1.6:.1f}" fill="{c['red']}"/>
</svg>
'''


def retrato(c: dict) -> str:
    """Foto em preto e branco sobre o disco vermelho, com o ponto ocre em órbita."""
    b64 = base64.b64encode((AQUI / "foto-480.jpg").read_bytes()).decode()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 320" width="320" height="320" role="img" aria-label="Yury Cavalcante">
  <style>.o{{animation:o 24s linear infinite;transform-origin:160px 160px}}@keyframes o{{to{{transform:rotate(360deg)}}}}@media (prefers-reduced-motion:reduce){{.o{{animation:none}}}}</style>
  <defs>
    <clipPath id="c"><circle cx="160" cy="160" r="112"/></clipPath>
    <filter id="p"><feColorMatrix type="saturate" values="0"/></filter>
  </defs>
  <circle cx="160" cy="160" r="150" fill="none" stroke="{c['sage']}" stroke-width="1.5"/>
  <circle cx="172" cy="150" r="122" fill="{c['red']}"/>
  <image href="data:image/jpeg;base64,{b64}" x="48" y="48" width="224" height="224" clip-path="url(#c)" filter="url(#p)" preserveAspectRatio="xMidYMid slice"/>
  <g class="o"><circle cx="266" cy="54" r="8" fill="{c['ocre']}"/></g>
</svg>
'''


# título em até duas linhas, área e número ou frase de destaque; a cor do disco é uma chave de TEMAS
CARTOES = [
    ("red", {"en": (["Flight delays", "in Brazil"], "MACHINE LEARNING", "2.5M flights"),
             "pt": (["Atrasos de voos", "no Brasil"], "MACHINE LEARNING", "2,5 mi de voos")}),
    ("ocre", {"en": (["How an AI sees a game", "and decides where to click"], "COMPUTER VISION", "YOLOv8 in the browser"),
              "pt": (["Como uma IA enxerga um", "jogo e decide onde clicar"], "VISÃO COMPUTACIONAL", "YOLOv8 no navegador")}),
    ("sage", {"en": (["Cars nobody", "designed"], "GENETIC ALGORITHMS", "evolving live"),
              "pt": (["Carros que", "ninguém projetou"], "ALGORITMOS GENÉTICOS", "evoluindo ao vivo")}),
    ("red", {"en": (["LLMs don’t think", "in words"], "LANGUAGE MODELS", "GPT-2 from the inside"),
             "pt": (["LLMs não pensam", "em palavras"], "MODELOS DE LINGUAGEM", "GPT-2 por dentro")}),
    ("ocre", {"en": (["RAG in practice:", "with and without RAG"], "LLMS / RAG", "accuracy 7% → 58%"),
              "pt": (["RAG na prática:", "com e sem RAG"], "LLMS / RAG", "acerto de 7% → 58%")}),
    ("sage", {"en": (["Brazilian foreign trade", "to 2030"], "TIME SERIES", "monthly data since 1997"),
              "pt": (["Comércio exterior", "brasileiro até 2030"], "SÉRIES TEMPORAIS", "dados mensais desde 1997")}),
]


def cartao(n: int, cor: str, textos: tuple, c: dict) -> str:
    titulo, area, destaque = textos
    linhas = "".join(f'\n  <text x="26" y="{86 + i * 30}" font-family="{FONTE}" font-size="25" font-weight="700" letter-spacing="-.5" fill="{c["tinta"]}">{t}</text>'
                     for i, t in enumerate(titulo))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 200" width="440" height="200" role="img" aria-label="{' '.join(titulo)}">
  <defs><clipPath id="c"><rect width="440" height="200" rx="6"/></clipPath></defs>
  <g clip-path="url(#c)">
    <rect width="440" height="200" fill="{c['papel']}"/>
    <circle cx="404" cy="186" r="62" fill="{c[cor]}"/>
  </g>
  <rect x=".75" y=".75" width="438.5" height="198.5" rx="6" fill="none" stroke="{c['fio']}" stroke-width="1.5"/>
  <text x="26" y="40" font-family="{FONTE}" font-size="13" font-weight="700" letter-spacing="2" fill="{c['red']}">{n:02d}</text>
  <text x="54" y="40" font-family="{FONTE}" font-size="11" letter-spacing="2" fill="{c['muted']}">{area}</text>{linhas}
  <line x1="26" y1="142" x2="62" y2="142" stroke="{c[cor]}" stroke-width="3"/>
  <text x="26" y="170" font-family="{FONTE}" font-size="15" fill="{c['muted']}">{destaque}</text>
</svg>
'''


# um projeto por semestre, a partir de janeiro de 2027: (nome, tema em português, tema em inglês)
PESQUISA = [
    ("Daedalus", "aviação", "aviation"),
    ("Veritas", "ciência", "science"),
    ("Horizon", "mobilidade", "mobility"),
    ("Argus", "compras públicas", "procurement"),
    ("Gaia", "cheias", "floods"),
    ("Icarus", "aeroportos", "airports"),
    ("Hermes", "portos", "ports"),
    ("Metropolis", "ônibus", "buses"),
    ("Poseidon", "oceano", "ocean"),
    ("Helios", "energia", "energy"),
    ("Janus", "recessões", "recessions"),
    ("Hephaestus", "cristais", "crystals"),
]
LEMA = {"pt": "DADOS · NEGÓCIOS · TECNOLOGIA", "en": "DATA · BUSINESS · TECHNOLOGY"}
ROTULO = {"pt": "Linha do tempo do Project Pantheon, 2027 a 2032", "en": "Project Pantheon timeline, 2027 to 2032"}
SEMESTRES = {"pt": ("jan–jun", "jul–dez"), "en": ("Jan–Jun", "Jul–Dec")}


def linha_pesquisa(c: dict, lingua: str) -> str:
    """Doze projetos em duas fileiras, com círculos que crescem até o último, onde a pessoa da luneta fica."""
    itens, colunas, x0, passo, ys = [], 6, 92, 143, (64, 282)
    for i, (nome, pt, en) in enumerate(PESQUISA):
        x, y, r = x0 + (i % colunas) * passo, ys[i // colunas], 14 + i * 2
        per = f"{SEMESTRES[lingua][i % 2]} {2027 + i // 2}"
        itens.append(f'''  <circle cx="{x}" cy="{y}" r="{r}" fill="{c['red']}"/>
  <text x="{x}" y="{y + r + 27}" text-anchor="middle" font-family="{FONTE}" font-size="17" font-weight="700" fill="{c['tinta']}">{nome}</text>
  <text x="{x}" y="{y + r + 47}" text-anchor="middle" font-family="{FONTE}" font-size="13" fill="{c['muted']}">{pt if lingua == "pt" else en}</text>
  <text x="{x}" y="{y + r + 66}" text-anchor="middle" font-family="{FONTE}" font-size="11.5" letter-spacing="1" fill="{c['red']}">{per.upper()}</text>''')
    xf, rf = x0 + (colunas - 1) * passo, 14 + (len(PESQUISA) - 1) * 2
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 404" width="900" height="404" role="img" aria-label="{ROTULO[lingua]}">
  <rect width="900" height="404" fill="{c['papel']}" rx="4"/>
  <path d="M30 {ys[0]}H870M30 {ys[1]}H870" stroke="{c['sage']}" stroke-width="2"/>
  <g fill="{c['tinta']}" transform="translate({xf - 10} {ys[1] - rf - 63})">{LUNETA}</g>
{chr(10).join(itens)}
</svg>
'''


if __name__ == "__main__":
    for tema, c in TEMAS.items():
        for lingua, sufixo in (("en", ""), ("pt", "-pt")):
            salvar(f"banner-{tema}{sufixo}.svg", banner(c, LEMA[lingua]))
            salvar(f"pesquisa-{tema}{sufixo}.svg", linha_pesquisa(c, lingua))
            for n, (cor, textos) in enumerate(CARTOES, 1):
                salvar(f"projeto-{n:02d}-{tema}{sufixo}.svg", cartao(n, cor, textos[lingua], c))
        salvar(f"retrato-{tema}.svg", retrato(c))
        for n in range(1, 6):
            salvar(f"secao-{n:02d}-{tema}.svg", divisoria(n, c))
    print("ok")
