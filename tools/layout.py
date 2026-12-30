"""Khung chung của mọi trang: đầu trang, menu, chân trang và các khối dựng sẵn."""
import re
from html import escape as e

LAB_MAIL = 'innotech.ai.solution@gmail.com'
LAB_PHONE = '0904 140 022'
LAB_PHONE_TEL = '0904140022'
LAB_ADDR = '14 Phố Pháo Đài Láng, Hà Nội, phòng 502'
SITE_URL = 'https://inu-khoacn.github.io/pitech-lab/'
VERSION = '9'

from courses import COURSES as _KHOA, GROUPS as NHOM_KHOA, SUBGROUPS as PHAN_KHOA
COURSES = [(c['slug'], c['short']) for c in _KHOA]
# Biểu tượng gây chú ý cho nhóm học thuật
ICON_HOC_THUAT = ('<span class="ic-hoc-thuat" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 4 2 9l10 5 8-4v6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>'
                  '<path d="M6 11.2V15c0 1.6 2.7 3 6 3s6-1.4 6-3v-3.8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
                  '<path d="M19.5 2.5l.6 1.4 1.4.6-1.4.6-.6 1.4-.6-1.4-1.4-.6 1.4-.6z" fill="currentColor"/></svg></span>')


ICON_NHOM = {
    'hoc-thuat': ICON_HOC_THUAT,
    'ky-su': ('<span class="ic-nhom ic-ky-su" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="4.5" width="18" height="15" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/>'
              '<path d="M7.5 10l2.5 2-2.5 2M12.5 14.5h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'),
    'di-lam': ('<span class="ic-nhom ic-di-lam" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="7.5" width="18" height="12" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/>'
               '<path d="M9 7.5V6a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 6v1.5M3 12.5h18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></span>'),
}


def _khoa_menu():
    m = [('khoa-hoc.html', 'Tất cả khóa học', '')]
    for g, ten, _ in NHOM_KHOA:
        m.append((None, ten, g))
        ds = [c for c in _KHOA if c['group'] == g]
        if any(c.get('sub') for c in ds):
            for sg, sten in PHAN_KHOA:
                m.append(('#sub', sten, sg))
                m += [(c['slug'], c['short'], '') for c in ds if c.get('sub') == sg]
        else:
            m += [(c['slug'], c['short'], '') for c in ds]
    return m


NAV = [
    ('home', 'Trang chủ', 'index.html', None),
    ('research', 'Nghiên cứu', 'nghien-cuu.html', None),
    ('activity', 'Công bố học thuật', 'hoat-dong.html', None),
    ('products', 'Sản phẩm và giải pháp', None, [
        ('san-pham.html', 'Tất cả sản phẩm và giải pháp', ''),
        ('webdoc.html', 'WebDoc Genadata', 'Quản lý và khai thác tài liệu có AI Agent'),
        ('poseai.html', 'PoseAI', 'Phân tích tư thế vận động'),
        ('face-recognition.html', 'Điểm danh bằng khuôn mặt', 'Nhận diện và báo cáo'),
    ]),
    ('courses', 'Đào tạo chuyên sâu', None, _khoa_menu()),
    ('team', 'Đội ngũ', 'team.html', None),
    ('about', 'Về Lab', None, [
        ('about.html', 'Giới thiệu', ''),
        ('doi-tac.html', 'Đối tác', ''),
        ('thuc-tap.html', 'Thực tập tại Lab', ''),
        ('su-kien.html', 'Sự kiện', ''),
    ]),
]

ICON = {
    'chev': '<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1.5 3.5 5 7l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'menu': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    'sun': '<svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    'moon': '<svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
    'close': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
}

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14a088"/><stop offset="1" stop-color="#0b5a54"/></linearGradient></defs><rect width="32" height="32" rx="8" fill="url(#lg)"/>'
        '<path d="M8 23V9h7.2a4.6 4.6 0 0 1 0 9.2H8" fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/>'
        '<circle cx="23.5" cy="21.5" r="2.6" fill="#b7f0dc"/></svg>')

THEME_BOOT = ("<script>(function(){var p=location.pathname;if(/\\.html$/.test(p)){p=p.replace(/index\\.html$/,'').replace(/\\.html$/,'');history.replaceState(null,'',p+location.search+location.hash);}"
              "try{var t=localStorage.getItem('pitech-theme');}catch(e){}"
              "if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';"
              "document.documentElement.dataset.theme=t;})();</script>")


def clean(name):
    """index.html -> '' ; khoa-hoc.html -> khoa-hoc"""
    return '' if name == 'index.html' else re.sub(r'\.html$', '', name)


def clean_links(html):
    """Bỏ đuôi .html ở mọi link nội bộ; trang chủ thành ./"""
    html = re.sub(r'(href|url)=(["\']?)index\.html(?=["\'#?;\s>])', r'\1=\2./', html)
    return re.sub(r'(href|url)=(["\']?)([a-z0-9-]+)\.html(?=["\'#?;\s>])', r'\1=\2\3', html)


def nav_html(current):
    items = []
    for key, label, href, sub in NAV:
        cur = ' is-current' if key == current else ''
        if not sub:
            aria = ' aria-current="page"' if key == current else ''
            items.append(f'<li class="nav-item{cur}"><a href="{href}"{aria}>{label}</a></li>')
            continue
        lk = lambda h, t, s: (f'<li class="submenu-sub submenu-sub--{s}">{e(t)}</li>' if h == '#sub' else
                              f'<li><a href="{h}">{e(t)}{f"<small>{e(s)}</small>" if s else ""}</a></li>')
        if any(h is None for h, _, _ in sub):
            # menu chia nhóm: mỗi nhóm một cột
            dau, nhom = [], []
            for h, t, s in sub:
                if h is None:
                    nhom.append([t, s, []])
                elif nhom:
                    nhom[-1][2].append((h, t, s if h == '#sub' else ''))
                else:
                    dau.append((h, t, s))
            cot = ''.join(f'<li class="submenu-col submenu-col--{g}"><p class="submenu-group">' + ICON_NHOM.get(g, '') +
                          f'<span>{e(t)}</span></p><ul>' + ''.join(lk(*x) for x in ds) + '</ul></li>' for t, g, ds in nhom)
            items.append(f'<li class="nav-item{cur}"><button class="nav-link" type="button" aria-expanded="false">{label}{ICON["chev"]}</button>'
                         f'<ul class="submenu submenu--nhom">' + ''.join(lk(*x) for x in dau).replace('<li>', '<li class="submenu-all">', 1) + cot + '</ul></li>')
            continue
        links = ''.join(lk(h, t, s) for h, t, s in sub)
        items.append(f'<li class="nav-item{cur}"><button class="nav-link" type="button" aria-expanded="false">{label}{ICON["chev"]}</button>'
                     f'<ul class="submenu">{links}</ul></li>')
    return ('<nav class="nav" id="nav" aria-label="Menu chính"><ul>' + ''.join(items) +
            '<li class="nav-item"><a href="contact.html" class="btn btn-primary btn-sm">Liên hệ<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 11 11 5M6 5h5v5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li></ul></nav>')


def header(current):
    return (f'<header class="site-header"><div class="wrap bar">'
            f'<a class="brand" href="index.html">{LOGO}<span>Pitech Lab<small>thuộc Innotech Solutions</small></span></a>'
            f'{nav_html(current)}'
            f'<div class="header-actions"><button class="icon-btn theme-btn" type="button" aria-label="Đổi chế độ sáng tối" aria-pressed="false">{ICON["sun"]}{ICON["moon"]}</button>'
            f'<button class="icon-btn menu-btn" type="button" aria-label="Mở menu" aria-controls="nav" aria-expanded="false">{ICON["menu"]}</button></div>'
            f'</div></header>')


def footer():
    course_links = ''.join(f'<li class="foot-group">{e(ten)}</li>' + ''.join(f'<li><a href="{c["slug"]}">{e(c["short"])}</a></li>' for c in _KHOA if c['group'] == g)
                           for g, ten, _ in NHOM_KHOA)
    return f'''<footer class="site-footer"><div class="wrap">
<div class="foot-grid">
  <div>
    <a class="brand" href="index.html">{LOGO}<span>Pitech Lab<small>thuộc Innotech Solutions</small></span></a>
    <p style="margin-top:16px;max-width:36ch">Nghiên cứu trí tuệ nhân tạo, phát triển sản phẩm, đào tạo người làm nghiên cứu và kỹ sư AI trên bài toán thật.</p>
    <ul>
      <li><a href="tel:{LAB_PHONE_TEL}">{LAB_PHONE}</a></li>
      <li><a href="mailto:{LAB_MAIL}">{LAB_MAIL}</a></li>
      <li>{LAB_ADDR}</li>
    </ul>
  </div>
  <div><h2>Lab</h2><ul>
    <li><a href="about.html">Giới thiệu</a></li><li><a href="nghien-cuu.html">Nghiên cứu</a></li>
    <li><a href="team.html">Đội ngũ</a></li><li><a href="hoat-dong.html">Công bố học thuật</a></li>
    <li><a href="thuc-tap.html">Thực tập</a></li><li><a href="su-kien.html">Sự kiện</a></li><li><a href="doi-tac.html">Đối tác</a></li></ul></div>
  <div><h2>Sản phẩm và giải pháp</h2><ul>
    <li><a href="webdoc.html">WebDoc Genadata</a></li><li><a href="poseai.html">PoseAI</a></li>
    <li><a href="face-recognition.html">Điểm danh bằng khuôn mặt</a></li></ul>
    <h2 class="foot-h2-sau">Đối tác</h2><ul>
    <li><a href="https://genadata.com" target="_blank" rel="noopener">Genadata</a></li>
    <li><a href="https://nghelaptrinh.com/" target="_blank" rel="noopener">Nghề lập trình</a></li>
    <li><a href="doi-tac.html">EverLearn</a></li></ul></div>
  <div><h2>Đào tạo chuyên sâu</h2><ul>{course_links}</ul></div>
</div>
<div class="foot-bottom"><span>© <span class="nam-ht">2026</span> Pitech Lab, Innotech Solutions</span><span>Nghiên cứu · Sản phẩm · Đào tạo</span></div>
</div></footer>'''


def page(filename, title, desc, current, body, *, full_title=None, extra_head=''):
    t = full_title or f'{title} | Pitech Lab'
    return clean_links(f'''<!DOCTYPE html>
<html lang="vi" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="phien-ban" content="__PHIEN_BAN__">
<title>{e(t)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0f766e">
<link rel="canonical" href="{SITE_URL}{clean(filename)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE_URL}assets/img/og.png">
<meta property="og:locale" content="vi_VN">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/be-vietnam-pro-vietnamese-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/be-vietnam-pro-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css?v={VERSION}">
{THEME_BOOT}{extra_head}
</head>
<body>
<a class="skip" href="#main">Bỏ qua menu</a>
{header(current)}
<main id="main">
{body}
</main>
{footer()}
<script src="cau-hinh.js"></script>
<script src="js/bao-ve.js"></script>
<script src="js/site.js?v={VERSION}" defer></script>
</body>
</html>
''')


def redirect(target, title):
    return clean_links(f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | Pitech Lab</title><meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{SITE_URL}{clean(target.split('#')[0])}">
<link rel="stylesheet" href="css/site.css?v={VERSION}"></head>
<body><main class="wrap section"><p>Trang này đã chuyển. <a href="{target}">Mở {e(title)}</a>.</p></main>
<script src="cau-hinh.js"></script><script src="js/bao-ve.js"></script></body></html>
''')


# ---------- Khối dựng sẵn ----------

def page_hero(title, lead, crumbs=None, actions=''):
    c = ''
    if crumbs:
        c = '<p class="crumbs">' + '<span>/</span>'.join(f'<a href="{h}">{e(t)}</a>' if h else e(t) for h, t in crumbs) + '</p>'
    return f'<section class="page-hero"><div class="wrap">{c}<h1>{e(title)}</h1><p class="lead">{lead}</p>{actions}</div></section>'


def section(inner, *, mist=False, tight=False, id=None):
    cls = 'section' + (' section--mist' if mist else '') + (' section--tight' if tight else '')
    i = f' id="{id}"' if id else ''
    return f'<section class="{cls}"{i}><div class="wrap">{inner}</div></section>'


def head(title, text='', kicker=''):
    k = f'<span class="kicker">{e(kicker)}</span>' if kicker else ''
    t = f'<p>{text}</p>' if text else ''
    return f'<div class="section-head">{k}<h2>{e(title)}</h2>{t}</div>'


def chips(items):
    return '<ul class="chips">' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul>'


def rows(items):
    """items: (tiêu đề, nội dung html, meta)"""
    out = []
    for it in items:
        t, body = it[0], it[1]
        meta = f'<div class="meta">{e(it[2])}</div>' if len(it) > 2 and it[2] else ''
        out.append(f'<li><div><h3>{e(t)}</h3>{meta}</div><div>{body}</div></li>')
    return '<ul class="rows">' + ''.join(out) + '</ul>'


def steps(items):
    out = []
    for it in items:
        t, body = it[0], it[1]
        meta = f'<p class="meta">{e(it[2])}</p>' if len(it) > 2 and it[2] else ''
        out.append(f'<li><h3>{e(t)}</h3>{meta}<p>{body}</p></li>')
    return '<ol class="steps">' + ''.join(out) + '</ol>'


def cards(items, cols=3):
    """items: (tagline, tiêu đề, nội dung, href hoặc None, chips)"""
    out = []
    for tag, t, body, href, ch in items:
        tg = f'<p class="tagline">{e(tag)}</p>' if tag else ''
        inner = f'{tg}<h3>{e(t)}</h3><p>{body}</p>{chips(ch) if ch else ""}'
        if href:
            out.append(f'<a class="card card-link" href="{href}">{inner}<span class="more">Xem chi tiết</span></a>')
        else:
            out.append(f'<div class="card">{inner}</div>')
    return f'<div class="grid g{cols}">' + ''.join(out) + '</div>'


def cta(title, text, href='contact.html', label='Liên hệ Lab'):
    return section(f'<div class="cta-band"><div><h2>{e(title)}</h2><p>{text}</p></div>'
                   f'<a class="btn btn-primary" href="{href}">{e(label)}</a></div>', tight=True)


def facts(pairs):
    return '<dl class="facts">' + ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in pairs) + '</dl>'
