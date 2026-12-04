"""Генератор страниц проектов и sitemap.xml: python3 build.py"""
import html
import json
import os
import re

CAT_TO_FILTER = {
    'Дизайн': 'design',
    'Реализация': 'repair',
    'Коммерция': 'commerce',
}

SITE = 'https://j-stroy.uz'

P = [
    {
        'slug': 'apart36',
        'title': 'Квартира 36 м²: дизайн-проект и ремонт',
        'cat': 'Реализация',
        'a': '#4b6a8f',
        'b': '#16263d',
        'facts': [
            ('Тип', 'Квартира'),
            ('Площадь', '36 м²'),
            ('Срок', '3 месяца'),
            ('Город', 'Ташкент'),
            ('Год', '2025')
        ],
        'task': 'Семья из трёх человек купила квартиру в новостройке и хотела светлое функциональное пространство с отдельной рабочей зоной.',
        'works': [
            'Обмеры и дизайн-проект',
            'Планировка и перенос перегородок',
            'Электрика, сантехника, отделка',
            'Мебель и декор под ключ'
        ],
        'result': 'Объект сдан в срок и в рамках утверждённой сметы. Клиенты заехали в готовую квартиру с мебелью и декором.',
        'review': ('', ''),
        'ba': False,
        'n': 6
    },
    {
        'slug': 'office50',
        'title': 'Офис под ключ',
        'cat': 'Коммерция',
        'a': '#8f7a4b',
        'b': '#3d3216',
        'facts': [
            ('Тип', 'Офис'),
            ('Площадь', '50 м²'),
            ('Срок', '4-5 недель'),
            ('Город', 'Ташкент'),
            ('Год', '2026')
        ],
        'task': 'Подготовить офисное пространство к работе компании в сжатые сроки.'
        ' Реализовать ремонт на основе готового дизайн-проекта,'
        ' обеспечить функциональность каждого помещения и полностью укомплектовать офис всем необходимым для комфортной работы сотрудников.',
        'works': [
            "Реализовали ремонт согласно утверждённому дизайн-проекту",
            "Выполнили отделочные и инженерные работы",
            "Укомплектовали офис мебелью и необходимым оборудованием",
            "Организовали переезд из старого офиса в новое пространство",
            "Подготовили офис к полноценной работе в кратчайшие сроки"
        ],
        'result': 'Офис площадью 50 м² был реализован в кратчайшие сроки и полностью подготовлен к работе.'
                  'Мы позаботились не только о ремонте, но и о деталях, которые делают пространство удобным для сотрудников и гостей компании.',
        'review': ('', ''),
        'ba': False,
        'n': 7
    },
    {
        'slug': 'design75',
        'title': 'Дизайн 3х комнатной квартиры',
        'cat': 'Дизайн',
        'a': '#8f7a4b',
        'b': '#3d3216',
        'facts': [
            ('Тип', 'Жилая недвижимость'),
            ('Площадь', '75 м²'),
            ('Срок', '2 недели'),
            ('Город', 'Ташкент'),
            ('Год', '2026')
        ],
        'task': 'Разработать дизайн-проект трёхкомнатной квартиры во вторичном жилом фонде для молодой пары.'
        ' Учесть индивидуальные предпочтения заказчиков, их образ жизни и представления о комфортном современном интерьере.'
        'Отдельной особенностью проекта стало наличие домашних питомцев — котиков. '
        'Важно было предусмотреть решения, которые позволят комфортно сосуществовать всем обитателям квартиры, сохранив эстетику и практичность интерьера.',
        'works': [
            "Проанализировали исходную планировку и особенности квартиры",
            "Разработали планировочные решения и функциональное зонирование",
            "Подобрали стилистическую концепцию и цветовую палитру интерьера",
            "Проработали отделочные материалы и фактуры с учётом практичности и простоты ухода",
            "Разработали концепцию освещения для каждого помещения",
            "Предусмотрели особенности интерьера с учётом проживания домашних питомцев",
            "Продумали функциональные зоны и детали для комфортного проживания котиков",
            "Подобрали мебель, сантехнику и элементы интерьера",
            "Подготовили визуализации и необходимую проектную документацию"
        ],
        'result': 'Для молодой пары был разработан индивидуальный дизайн-проект трёхкомнатной квартиры с учётом всех их предпочтений,'
                  ' образа жизни и даже особенностей проживания домашних питомцев.'
                  'Мы продумали каждую деталь будущего интерьера — от планировочных решений и подбора материалов до организации пространства для комфортной жизни людей и их пушистых компаньонов.',
        'review': ('', ''),
        'ba': False,
        'n': 7
    },
]

e = html.escape


def build_schema(p, desc_text):
    sl = p['slug']
    data = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": p['title'],
        "description": desc_text,
        "image": f"{SITE}/images/portfolio/{sl}/1.webp",
        "url": f"{SITE}/projects/{sl}.html",
        "author": {
            "@type": "Organization",
            "name": "J-STROY",
            "url": SITE
        },
        "publisher": {
            "@type": "Organization",
            "name": "J-STROY",
            "url": SITE
        }
    }
    return json.dumps(data, ensure_ascii=False, indent=2)


def page(p):
    sl = p['slug']
    st = f"--a:{p['a']};--b:{p['b']}"

    facts = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in p['facts'])
    works = ''.join(f'<li>{e(w)}</li>' for w in p['works'])

    gal = ''.join(
        f'<button class="ph g" style="{st}" data-b="../images/portfolio/{sl}/{i}"'
        f'data-alt="{e(p["title"])}, фото {i}" aria-label="Открыть фото {i}"></button>'
        for i in range(2, p['n'] + 1)
    )

    ba = f'''<h2>До и после</h2>
  <div class="ba"><div class="ph" style="--a:#7d8590;--b:#4a505a" data-b="../images/portfolio/{sl}/after.webp" data-alt="После"></div>
   <div class="ph before" style="--a:#bfc5cc;--b:#8a919b" data-b="../images/portfolio/{sl}/before..webp" data-alt="До"></div>
   <input type="range" min="0" max="100" value="50" aria-label="Сравнить до и после"><span class="tag l">До</span><span class="tag r">После</span></div>''' if p['ba'] else ''

    more = ''.join(
        f'<a class="card" href="{o["slug"]}.html"><h3>{e(o["title"].split(":")[0])}</h3><span>{e(o["cat"])}</span></a>'
        for o in P if o is not p
    )

    desc_raw = p['task'][:150]
    desc = e(desc_raw)
    schema_json = build_schema(p, desc_raw)

    rev_text, rev_author = p.get('review') or ('', '')
    review_html = (
        f'<h2>Отзыв клиента</h2>\n  <blockquote><p>{e(rev_text)}</p><footer>{e(rev_author)}</footer></blockquote>'
        if (rev_text.strip() or rev_author.strip())
        else ''
    )

    return f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(p['title'])} | J-STROY</title>
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/projects/{sl}.html">
<meta property="og:type" content="article">
<meta property="og:title" content="{e(p['title'])}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}/projects/{sl}.html">
<meta property="og:image" content="{SITE}/images/portfolio/{sl}/1.webp">
<meta name="theme-color" content="#16263d">
<link rel="stylesheet" href="../style.css">
<script type="application/ld+json">
{schema_json}
</script>
</head>
<body>
<header>
  <div class="wrap bar">
    <a class="logo" href="../index.html">J-STROY</a>
    <a class="btn" href="../index.html#contact">Консультация</a>
  </div>
</header>
<main class="cs wrap">
 <nav class="crumbs" aria-label="Навигация">
   <a href="../index.html">Главная</a> / <a href="../index.html#portfolio">Проекты</a> / {e(p['title'].split(':')[0])}
 </nav>
 <article>
  <p>{e(p['cat'])}</p>
  <h1>{e(p['title'])}</h1>
  <div class="ph hero-img" style="{st}" data-b="../images/portfolio/{sl}/1" data-alt="{e(p['title'])}"></div>
  <dl class="facts">{facts}</dl>
  <h2>Задача</h2><p>{e(p['task'])}</p>
  <h2>Что мы сделали</h2><ul class="works">{works}</ul>
  <h2>Результат</h2><p>{e(p['result'])}</p>
  {ba}
  <h2>Фотографии</h2><div class="gal">{gal}</div>
    {review_html}
  <div class="cta-band">
    <h2 style="margin:0">Хотите так же?</h2>
    <p>Расскажите о своём объекте, и мы подготовим предложение.</p>
    <a class="btn" href="../index.html#contact">Получить консультацию</a>
  </div>
 </article>
 <section class="more" aria-labelledby="hm">
   <h2 id="hm">Другие проекты</h2>
   <div class="grid c3">{more}</div>
 </section>
</main>
<footer style="margin-top:56px">
  <div class="wrap">© 2026 J-STROY. Все права защищены.</div>
</footer>
<dialog id="lb" aria-label="Просмотр фото">
  <div class="lbi ph"></div>
  <div class="bar2">
    <button class="prev" aria-label="Предыдущее">←</button>
    <span class="cnt"></span>
    <button class="next" aria-label="Следующее">→</button>
    <button class="close" aria-label="Закрыть">×</button>
  </div>
</dialog>
<script src="../case.js"></script>
</body></html>'''


def write_sitemap():
    urls = [
        f'  <url>\n    <loc>{SITE}/</loc>\n    <changefreq>weekly</changefreq>\n    <priority>1.0</priority>\n  </url>'
    ]
    for p in P:
        urls.append(
            f'  <url>\n    <loc>{SITE}/projects/{p["slug"]}.html</loc>\n'
            f'    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>'
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + '\n'.join(urls)
        + '\n</urlset>\n'
    )
    with open('sitemap.xml', 'w', encoding='utf-8') as f:
        f.write(xml)


os.makedirs('projects', exist_ok=True)
for p in P:
    with open(f"projects/{p['slug']}.html", 'w', encoding='utf-8') as f:
        f.write(page(p))

write_sitemap()
print('ok', len(P))