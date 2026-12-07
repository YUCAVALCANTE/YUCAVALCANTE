"""Gera as imagens SVG do README do perfil, na estética de yucavalcante.com (versões clara e escura).

Uso: python assets/gerar.py   (lê a foto de ../site/img/yury-240.jpg, se existir)
Gera as versões em inglês (padrão do README.md) e em português (sufixo -pt, para README.pt-BR.md).
"""

import base64
import pathlib

AQUI = pathlib.Path(__file__).parent
FOTO = AQUI.resolve().parents[1] / "site" / "img" / "yury-240.jpg"
FONTE = "'Inter Tight', 'Helvetica Neue', Helvetica, Arial, sans-serif"
TEMAS = {
    "claro": dict(papel="#f1ede4", tinta="#151515", muted="#66635c", fio="#d6cfbf", red="#cf2a15", sage="#8fa39a", ocre="#e3a21a"),
    "escuro": dict(papel="#161513", tinta="#f1ede4", muted="#a39e93", fio="#3a3833", red="#e0432a", sage="#6f8a7f", ocre="#e3a21a"),
}
LUNETA = ('<circle cx="10" cy="7" r="4.2"/><path d="M5.2 13.5h9.6l.6 8 8.6-6 1.2 1.8-9.6 7.2.8 7.6h-2.6l-.9 28h-3.6'
          'L8.8 42l-.5 20H4.8l-.8-28H1.5z"/><path d="M15 9.5l17-7.5 1.4 3.2-17 7.4z"/>')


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
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 36" width="900" height="36" role="img" aria-label="{n:02d}">
  <text x="0" y="24" font-family="{FONTE}" font-size="15" font-weight="700" letter-spacing="3" fill="{c['red']}">{n:02d}</text>
  <line x1="40" y1="19" x2="868" y2="19" stroke="{c['fio']}" stroke-width="1.5"/>
  <circle cx="884" cy="19" r="{5 + n * 1.6:.1f}" fill="{c['red']}"/>
</svg>
'''


PESQUISA = {
    "pt": [("Daedalus", "aviação", "jan–jun 2027"), ("Veritas", "ciência", "jul–dez 2027"),
           ("Horizon", "mobilidade", "jan–jun 2028"), ("Argus", "compras públicas", "jul–dez 2028"),
           ("Gaia", "cheias", "jan–jun 2029")],
    "en": [("Daedalus", "aviation", "Jan–Jun 2027"), ("Veritas", "science", "Jul–Dec 2027"),
           ("Horizon", "mobility", "Jan–Jun 2028"), ("Argus", "public procurement", "Jul–Dec 2028"),
           ("Gaia", "floods", "Jan–Jun 2029")],
}
LEMA = {"pt": "DADOS · NEGÓCIOS · TECNOLOGIA", "en": "DATA · BUSINESS · TECHNOLOGY"}
ROTULO = {"pt": "Linha do tempo da pesquisa aplicada, 2027 a 2029", "en": "Applied research timeline, 2027 to 2029"}


def linha_pesquisa(c: dict, lingua: str) -> str:
    x0, passo = 90, 180
    itens = []
    for i, (nome, tema, per) in enumerate(PESQUISA[lingua]):
        x = x0 + i * passo
        r = 16 + i * 5
        itens.append(f'''  <circle cx="{x}" cy="112" r="{r}" fill="{c['red']}"/>
  <text x="{x}" y="{112 + r + 30}" text-anchor="middle" font-family="{FONTE}" font-size="17" font-weight="700" fill="{c['tinta']}">{nome}</text>
  <text x="{x}" y="{112 + r + 52}" text-anchor="middle" font-family="{FONTE}" font-size="13" fill="{c['muted']}">{tema}</text>
  <text x="{x}" y="{112 + r + 72}" text-anchor="middle" font-family="{FONTE}" font-size="12" letter-spacing="1.5" fill="{c['red']}">{per.upper()}</text>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 264" width="900" height="264" role="img" aria-label="{ROTULO[lingua]}">
  <rect width="900" height="264" fill="{c['papel']}" rx="4"/>
  <line x1="40" y1="112" x2="860" y2="112" stroke="{c['sage']}" stroke-width="2"/>
  <g fill="{c['tinta']}" transform="translate(800 14)">{LUNETA}</g>
{chr(10).join(itens)}
</svg>
'''


for tema, c in TEMAS.items():
    for lingua, sufixo in (("en", ""), ("pt", "-pt")):
        salvar(f"banner-{tema}{sufixo}.svg", banner(c, LEMA[lingua]))
        salvar(f"pesquisa-{tema}{sufixo}.svg", linha_pesquisa(c, lingua))
    for n in range(1, 6):
        salvar(f"secao-{n:02d}-{tema}.svg", divisoria(n, c))
print("ok")
