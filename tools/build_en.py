import sys, re
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sections_en import SECTIONS, NAV, FOOTER

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
UK = ('<svg viewBox="0 0 60 30" aria-hidden="true"><clipPath id="ukc"><path d="M30,15h30v15zv15h-30zh-30v-15zv-15h30z"/></clipPath>'
      '<path d="M0,0v30h60v-30z" fill="#012169"/><path d="M0,0L60,30M60,0L0,30" stroke="#fff" stroke-width="6"/>'
      '<path d="M0,0L60,30M60,0L0,30" clip-path="url(#ukc)" stroke="#C8102E" stroke-width="4"/>'
      '<path d="M30,0v30M0,15h60" stroke="#fff" stroke-width="10"/><path d="M30,0v30M0,15h60" stroke="#C8102E" stroke-width="6"/></svg>')
BR = ('<svg viewBox="0 0 60 42" aria-hidden="true"><rect width="60" height="42" fill="#009C3B"/><path d="M30 5L55 21L30 37L5 21Z" fill="#FFDF00"/>'
      '<circle cx="30" cy="21" r="9" fill="#002776"/><path d="M21.4 19.2Q30 17 38.7 23" stroke="#fff" stroke-width="1.6" fill="none"/></svg>')
CSS = ('<style id="css-lang">header{position:relative}.lang{position:absolute;top:12px;right:16px;z-index:5;display:inline-flex;align-items:center;gap:6px;'
       'padding:5px 10px 5px 6px;border:1px solid var(--line);border-radius:999px;background:#fff;font:700 12px/1 Montserrat,sans-serif;color:#1F2328;text-decoration:none}'
       '.lang:hover{border-color:#03923A}.lang svg{width:24px;height:auto;border-radius:2px;box-shadow:0 0 0 1px rgba(0,0,0,.18)}'
       '.lang:focus-visible{outline:3px solid #03923A;outline-offset:2px}.ptl{font-style:italic;opacity:.8}'
       '@media (max-width:560px){.lang{top:8px;right:8px;padding:4px}.lang span{display:none}}@media print{.lang{display:none}}</style>\n')
EN_PAGES = ['#inicio', '#territorio', '#apoio', '#mantem', '#decisoes', '#atualizacoes', '#galeria', '#regiao', '#normativos', '#sinergia', '#faq', '#opinioes', '#notas', '#interamericano', '#carrosseis', '#memoria', '#participe', '#indicadores', '#fontes', '#glossario', '#mapa', '#acessibilidade']

def rep(s, o, n, count=1):
    assert s.count(o) == count, (o[:80], s.count(o))
    return s.replace(o, n)

pt = open(SITE + 'index.html', encoding='utf-8').read()
# strip any previous language switch (idempotent build)
pt = re.sub(r'<style id="css-lang">.*?</style>\n', '', pt, flags=re.S)
pt = re.sub(r'<a class="lang".*?</a>', '', pt, flags=re.S)
pt = re.sub(r'<script id="js-lang">.*?</script>\n', '', pt, flags=re.S)
pt = re.sub(r'<link rel="alternate" hreflang[^>]*>\n?', '', pt)

ALT = ('<link rel="alternate" hreflang="pt-BR" href="https://nat-ambiental-trf1.github.io/">\n'
       '<link rel="alternate" hreflang="en" href="https://nat-ambiental-trf1.github.io/en.html">\n')

# ---------- Portuguese page: add switch to English
p2 = rep(pt, '<link rel="canonical"', ALT + '<link rel="canonical"')
p2 = rep(p2, '<style id="css-home">', CSS + '<style id="css-home">')
p2 = rep(p2, '<header><div class="jv">', '<header><a class="lang" id="langsw" href="en.html" hreflang="en" lang="en" title="English version" aria-label="English version">' + UK + '<span>EN</span></a><div class="jv">')
JS_PT = ('<script id="js-lang">(function(){var a=document.getElementById("langsw");if(!a)return;var ok=' + str(EN_PAGES).replace("'", '"') +
         ';a.addEventListener("click",function(){var h=location.hash||"";a.href="en.html"+(ok.indexOf(h)>=0?h:"")})})();</script>\n')
p2 = rep(p2, '</body>', JS_PT + '</body>')
open(SITE + 'index.html', 'w', encoding='utf-8').write(p2)

# ---------- English page
en = pt
en = rep(en, '<html lang="pt-BR">', '<html lang="en">')
head_map = [
 ('<title>Justiça Verde · Painel do acervo ambiental · NAT Ambiental/TRF1</title>', '<title>Justiça Verde · Environmental caseload panel · NAT Ambiental/TRF1</title>'),
 ('<meta name="description" content="Justiça Verde, 8ª edição: projeto do TRF1 para a jurisdição ambiental e climática. Notícias, decisões, estudos técnicos do NAT Ambiental e painel do acervo das varas da Amazônia Legal.">',
  '<meta name="description" content="Justiça Verde, 8th edition: the project of the Federal Regional Court of the 1st Region (Brazil) for environmental and climate adjudication. News, decisions and technical studies of NAT Ambiental.">'),
 ('<meta name="author" content="Corregedoria Regional da Justiça Federal da 1ª Região · NAT Ambiental">', '<meta name="author" content="Regional Oversight Office of the Federal Justice of the 1st Region · NAT Ambiental">'),
 ('<link rel="canonical" href="https://nat-ambiental-trf1.github.io/">', ALT + '<link rel="canonical" href="https://nat-ambiental-trf1.github.io/en.html">'),
 ('<meta property="og:locale" content="pt_BR">', '<meta property="og:locale" content="en_GB">'),
 ('<meta property="og:site_name" content="NAT Ambiental · Justiça Federal da 1ª Região">', '<meta property="og:site_name" content="NAT Ambiental · Federal Justice of the 1st Region">'),
 ('<meta property="og:title" content="Justiça Verde · Painel do acervo ambiental">', '<meta property="og:title" content="Justiça Verde · Environmental caseload panel">'),
 ('<meta property="og:description" content="Justiça Verde, 8ª edição: projeto do TRF1 para a jurisdição ambiental e climática. Notícias, decisões, estudos técnicos do NAT Ambiental e painel do acervo das varas da Amazônia Legal.">',
  '<meta property="og:description" content="Justiça Verde, 8th edition: the project of the Federal Regional Court of the 1st Region (Brazil) for environmental and climate adjudication. News, decisions and technical studies of NAT Ambiental.">'),
 ('<meta property="og:url" content="https://nat-ambiental-trf1.github.io/">', '<meta property="og:url" content="https://nat-ambiental-trf1.github.io/en.html">'),
 ('<meta property="og:image:alt" content="Justiça Verde, 8ª edição, Manaus, 2026, com as marcas do TRF1, NAT Ambiental, Copoma, Justiça + Clima e Fonamb">',
  '<meta property="og:image:alt" content="Justiça Verde, 8th edition, Manaus, 2026, with the logos of TRF1, NAT Ambiental, Copoma, Justiça + Clima and Fonamb">'),
]
for o, n in head_map:
    en = rep(en, o, n)
en = rep(en, '<style id="css-home">', CSS + '<style id="css-home">')

# header
hdr_map = [
 ('<header><div class="jv">', '<header><a class="lang" id="langsw" href="index.html" hreflang="pt-BR" lang="pt-BR" title="Versão em português" aria-label="Versão em português">' + BR + '<span>PT</span></a><div class="jv">'),
 ('title="Voltar à página inicial" aria-label="Justiça Verde: voltar à página inicial"', 'title="Back to the home page" aria-label="Justiça Verde: back to the home page"'),
 ('<p class="jv-ed">8ª edição · Manaus · 2026</p>', '<p class="jv-ed">8th edition · Manaus · 2026</p>'),
 ('alt="Justiça Federal, Tribunal Regional Federal da 1ª Região"', 'alt="Federal Justice, Federal Regional Court of the 1st Region"'),
 ('<img src="assets/logos/nat.png" width="928" height="240" alt="NAT Ambiental, Núcleo de Apoio Técnico às Ações Ambientais da Justiça Federal da 1ª Região">',
  '<img src="assets/logos/nat.png" width="928" height="240" alt="NAT Ambiental, Technical Support Unit for Environmental Cases of the Federal Justice of the 1st Region">'),
 ('title="Abrir o portal do TRF1"', 'title="Open the TRF1 website (in Portuguese)"'),
 ('title="Abrir a página do Copoma no portal do TRF1"', 'title="Open the Copoma page on the TRF1 website (in Portuguese)"'),
 ('title="Abrir a notícia do CNJ sobre o programa Justiça + Clima"', 'title="Open the CNJ news item on the Justiça + Clima programme (in Portuguese)"'),
 ('title="Abrir a página do Fonamb no portal do CNJ"', 'title="Open the Fonamb page on the CNJ website (in Portuguese)"'),
 ('title="Ir para a página inicial"', 'title="Go to the home page"'),
 ('title="Abrir o site do Projeto Ecoar"', 'title="Open the Ecoar Project website (in Portuguese)"'),
 ('alt="Projeto Ecoar, Escuta da Corregedoria para a Aceleração de Resultados, Corregedoria Regional da 1ª Região"', 'alt="Ecoar Project, the Regional Oversight Office\'s listening channel to accelerate results"'),
 ('alt="Copoma, Comitê Regional de Políticas Judiciárias para o Meio Ambiente"', 'alt="Copoma, Regional Committee on Judicial Policies for the Environment"'),
 ('alt="Justiça + Clima, Programa Nacional de Fortalecimento da Justiça Ambiental e Climática"', 'alt="Justiça + Clima, National Programme for Strengthening Environmental and Climate Justice"'),
 ('alt="Fonamb, Fórum Ambiental do Poder Judiciário, Conselho Nacional de Justiça"', 'alt="Fonamb, Environmental Forum of the Judiciary, National Council of Justice"'),
 ('<h1>Painel colaborativo para a tutela do clima e do meio ambiente na Amazônia</h1>', '<h1>Collaborative panel for the protection of the climate and the environment in the Amazon</h1>'),
 ('Etapa em Manaus concluída em 09/12</li>', 'Manaus stage completed on 9 Dec</li>'),
 ('7 equipes · 14 varas</li>', '7 teams · 14 courts</li>'),
 ('<span class="atz">Atualizado em 29/12/2026</span>', '<span class="atz">Updated 29 Dec 2026</span>'),
 ('<a class="skip" href="#inicio" id="skip">Ir para o conteúdo</a>', '<a class="skip" href="#inicio" id="skip">Skip to content</a>'),
 ('aria-label="Página anterior">‹</button>', 'aria-label="Previous page">‹</button>'),
 ('<span class="tc">Páginas ▾</span>', '<span class="tc">Pages ▾</span>'),
 ('aria-label="Próxima página">›</button>', 'aria-label="Next page">›</button>'),
]
for o, n in hdr_map:
    en = rep(en, o, n)

# nav
a = en.find('<nav class="menu nav2"'); b = en.find('</nav>', a) + 6
en = en[:a] + NAV + en[b:]
# main
a = en.find('<main>') + 6; b = en.find('</main>')
en = en[:a] + '\n' + '\n'.join(SECTIONS) + '\n' + en[b:]
# footer
a = en.find('<footer'); b = en.find('</footer>', a) + 9
en = en[:a] + FOOTER + en[b:]
# script strings
en = rep(en, "'⤓ Baixar quadro (CSV)'", "'⤓ Download table (CSV)'")
en = rep(en, "'Baixar o quadro '+tt+' em planilha'", "'Download the table '+tt+' as a spreadsheet'")
en = rep(en, "x.toLocaleString('pt-BR')", "x.toLocaleString('en-GB')")
for o_, n_ in [("'Informe o seu nome.'", "'Please enter your name.'"), ("'Escolha o seu perfil.'", "'Please choose your profile.'"),
               ("'Marque ao menos uma forma de participar.'", "'Tick at least one way to take part.'"), ("'Pedido copiado'", "'Request copied'"),
               ("'Copie o pedido:'", "'Copy the request:'"), ("'Link copiado'", "'Link copied'"),
               ("'Faça parte do Justiça Verde do TRF1, da Justiça Federal da 1ª Região.'", "'Join Justiça Verde at TRF1, the Federal Justice of the 1st Region.'")]:
    en = rep(en, o_, n_)
JS_EN = '<script id="js-lang">(function(){var a=document.getElementById("langsw");if(!a)return;a.addEventListener("click",function(){a.href="index.html"+(location.hash||"")})})();</script>\n'
en = rep(en, '</body>', JS_EN + '</body>')
open(SITE + 'en.html', 'w', encoding='utf-8').write(en)

# sanity: leftover Portuguese in visible English body?
import html as H
body = en[en.find('<body'):]
txt = H.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<script.*?</script>|<style.*?</style>', '', body, flags=re.S)))
pt_words = re.findall(r'\b(processos|equipe|página|não|são|ação|Região|edição|também|juízes)\b', txt)
print('EN written; residual PT tokens:', len(pt_words), sorted(set(pt_words)))
