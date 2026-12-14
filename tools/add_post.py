"""記事を追加・更新して、ブログ一覧とトップの新着を作り直すスクリプト。
使い方: python3 tools/add_post.py post.json
post.json の形:
{"slug": "toride-old-house", "title": "...", "date": "2026-12-20", "category": "古い家、訳あり物件",
 "description": "一覧と検索結果に出る1〜2文", "eyecatch": "/images/xxx.jpg"(省略可), "body_html": "<p>...</p>"}
"""
import json, sys, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
TINT = {'空き家のこと': '#FFF2C9', '古い家、訳あり物件': '#FCE1D1', '不動産売却': '#FFE3E2',
        '相続不動産': '#F1E4F0', '市街化調整区域': '#DCEBDC', '不動産屋の日常': '#FFE9DD'}

def ja(d):
    y, m, dd = d.split('-'); return f'{int(y)}年{int(m)}月{int(dd)}日'

def card(p):
    img = (f'<img src="{p["eyecatch"]}" alt="" style="display: block; width: 100%; height: 170px; object-fit: cover">'
           if p.get('eyecatch') else
           f'<div style="height: 120px; background: {TINT.get(p["category"], "#FFE9DD")}"></div>')
    return (f'<a href="/blog/{p["slug"]}.html" style="text-decoration: none; color: #352B30; background: #FFFFFF; border: 2px solid #F7C8C2; box-shadow: 7px 8px 0 #FFF0DD; border-radius: 20px; overflow: hidden; display: flex; flex-direction: column">'
            f'{img}<div style="padding: 20px 24px 26px; display: flex; flex-direction: column; gap: 6px">'
            f'<span style="font-size: 12px; font-weight: 700; color: #C2405A">{html.escape(p["category"])}　<span style="color: #62565A; font-weight: 500">{ja(p["date"])}</span></span>'
            f'<span style="font-family: \'Shippori Mincho\', serif; font-weight: 700; font-size: 18px; line-height: 1.6">{html.escape(p["title"])}</span>'
            f'<span style="font-size: 13px; color: #62565A; line-height: 1.8">{html.escape(p["description"])}</span></div></a>')

def between(s, start, end, new):
    a = s.index(start) + len(start); b = s.index(end); return s[:a] + '\n' + new + '\n' + s[b:]

BASE = 'https://kanojo-fudousan.netlify.app'

def write_sitemap(posts):
    urls = [BASE + '/', BASE + '/blog/', BASE + '/privacy.html'] + [f"{BASE}/blog/{p['slug']}.html" for p in posts]
    body = '\n'.join(f'  <url><loc>{u}</loc></url>' for u in urls)
    open(P('public', 'sitemap.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + '\n</urlset>\n')

def main(path):
    post = json.load(open(path, encoding='utf-8'))
    posts = [p for p in json.load(open(P('posts.json'), encoding='utf-8')) if p['slug'] != post['slug']]
    posts.append({k: post[k] for k in ('slug', 'title', 'date', 'category', 'description') if k in post} | ({'eyecatch': post['eyecatch']} if post.get('eyecatch') else {}))
    posts.sort(key=lambda p: p['date'], reverse=True)
    t = open(P('_templates', 'article.html'), encoding='utf-8').read()
    eye = (f'<img src="{post["eyecatch"]}" alt="" style="display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 20px; margin-bottom: 36px">' if post.get('eyecatch') else '')
    for k, v in {'{{TITLE}}': html.escape(post['title']), '{{DESCRIPTION}}': html.escape(post['description']),
                 '{{CATEGORY}}': html.escape(post['category']), '{{DATE_JA}}': ja(post['date']), '{{DATE}}': post['date'],
                 '{{EYECATCH}}': eye, '{{BODY}}': post['body_html']}.items():
        t = t.replace(k, v)
    open(P('public', 'blog', post['slug'] + '.html'), 'w', encoding='utf-8').write(t)
    json.dump(posts, open(P('posts.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    b = open(P('public', 'blog', 'index.html'), encoding='utf-8').read()
    b = between(b, '<!-- POST-LIST:START -->', '<!-- POST-LIST:END -->', '\n'.join(card(p) for p in posts))
    b = between(b, '<!-- EMPTY:START -->', '<!-- EMPTY:END -->', '' if posts else '<p>最初の記事を準備しています。</p>')
    open(P('public', 'blog', 'index.html'), 'w', encoding='utf-8').write(b)
    i = open(P('public', 'index.html'), encoding='utf-8').read()
    latest = '<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 22px">' + '\n'.join(card(p) for p in posts[:3]) + '</div>'
    i = between(i, '<!-- LATEST-POSTS:START -->', '<!-- LATEST-POSTS:END -->', latest)
    open(P('public', 'index.html'), 'w', encoding='utf-8').write(i)
    write_sitemap(posts)
    print('added', post['slug'], 'total', len(posts))

if __name__ == '__main__':
    main(sys.argv[1])
