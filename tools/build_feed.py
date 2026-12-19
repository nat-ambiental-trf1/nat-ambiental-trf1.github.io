"""Gera feed.xml (RSS 2.0) a partir das notícias de index.html. Rodar depois de publicar notícia:
python3 -I tools/build_feed.py"""
import re, os, html, email.utils, datetime
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
URL = 'https://nat-ambiental-trf1.github.io/'
s = open(SITE + 'index.html', encoding='utf-8').read()
a = s.find('<section id="s-atualizacoes"'); b = s.find('</section>', a); blk = s[a:b]
items = []
for hm in re.finditer(r'<h3 class="upd-h" id="([^"]+)">(.*?)<span', blk):
    tema = html.unescape(hm.group(2)).strip()
    ol = blk[hm.end(): blk.find('</ol>', hm.end())]
    for m in re.finditer(r'<li[^>]*><time datetime="(\d{4}-\d{2}-\d{2})">[^<]*</time><div><b>(.*?)</b>(?:<p[^>]*>(.*?)</p>)?', ol, re.S):
        tit = html.unescape(re.sub('<[^>]+>', '', m.group(2))).strip()
        lead = html.unescape(re.sub('<[^>]+>', '', m.group(3) or '')).strip()
        items.append((m.group(1), tema, tit, lead))
items.sort(key=lambda x: x[0], reverse=True)
def rfc(d):
    y, mo, da = map(int, d.split('-'))
    return email.utils.format_datetime(datetime.datetime(y, mo, da, 12, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=-3))))
esc = lambda t: html.escape(t, quote=False)
out = ['<?xml version="1.0" encoding="UTF-8"?>', '<rss version="2.0"><channel>',
       '<title>NAT Ambiental e Justiça Verde · Notícias</title>', f'<link>{URL}</link>',
       '<description>Notícias do NAT Ambiental e do Projeto Justiça Verde, da Justiça Federal da 1ª Região.</description>',
       '<language>pt-BR</language>', f'<lastBuildDate>{rfc(items[0][0])}</lastBuildDate>']
for d, tema, tit, lead in items[:40]:
    gid = re.sub(r'[^a-z0-9]+', '-', (d + '-' + tit).lower())[:120]
    out.append(f'<item><title>{esc(tit)}</title><link>{URL}#atualizacoes</link><guid isPermaLink="false">{gid}</guid><category>{esc(tema)}</category><pubDate>{rfc(d)}</pubDate><description>{esc(lead)}</description></item>')
out.append('</channel></rss>')
open(SITE + 'feed.xml', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('feed.xml:', len(items), 'notícias;', min(len(items), 40), 'no feed')
