#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني صفحات موقع التاريخ المصري — تانية بكالوريا من content/lessons.json"""
import json, os, sys, html, re

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, '..', 'content')
SCRIPTS = os.path.join(CONTENT, 'scripts')

def load():
    with open(os.path.join(CONTENT, 'lessons.json'), encoding='utf-8') as f:
        return json.load(f)

def head(title, extra=''):
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0d3b66">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="styles.css">
{extra}</head>
<body>
"""

PLAYER = """  <section class="player">
    <div class="top">
      <span class="ic"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><path d="M4 14h2.5a1 1 0 0 1 1 1v4a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1zM20 14h-2.5a1 1 0 0 0-1 1v4a1 1 0 0 0 1 1H19a1 1 0 0 0 1-1z"/></svg></span>
      <div>
        <b>الشرح الصوتي</b>
        <small>صوت مدرس مصري · نفس الدرس بالعامية المصرية</small>
      </div>
    </div>
    <div class="row">
      <button class="pbtn" id="playBtn" aria-label="تشغيل">▶</button>
      <div class="pbody">
        <div class="bars" id="bars"></div>
        <input type="range" id="seek" min="0" max="100" value="0" step="0.1" aria-label="موضع التشغيل">
        <div class="ptime"><span id="cur">0:00</span><span id="dur">--:--</span></div>
      </div>
      <button class="speed" id="speed">1×</button>
    </div>
    <audio id="audio" src="audio/lesson{n}.mp3" preload="metadata"></audio>
  </section>
"""

def lesson_page(d, total):
    n = d['lesson']
    unit = d['unit']
    title = d['title']
    quiz_js = ''
    if d.get('quiz'):
        quiz_js = "<script>window.QUIZ = %s;</script>\n" % json.dumps(d['quiz'], ensure_ascii=False)
    prev_link = f'<a class="back" href="lesson{n-1}.html" aria-label="الدرس السابق">›</a>' if n > 1 else '<a class="back" href="index.html" aria-label="رجوع">›</a>'
    out = head(f"{title} | التاريخ المصري — الثانية الثانوية")
    out += f"""<header class="appbar">
  {prev_link}
  <span class="ttl">التاريخ المصري · الثانية الثانوية</span>
  <div class="crumbs">التاريخ المصري / الوحدة {unit['num']} / <b>الدرس {d['lesson_in_unit']}</b></div>
</header>

<main class="container">
  <h1>{html.escape(title)}</h1>
{d['body']}

{PLAYER.format(n=n)}
  <section class="quiz" id="quiz">
    <div class="quiz-head">
      <h2>اختبر نفسك</h2>
      <span class="cnt" id="cnt">0 / 5</span>
    </div>
    <p class="quiz-sub">5 أسئلة اختيار من متعدد · التصحيح فوري مع تفسير لكل إجابة</p>
    <div id="qlist"></div>
    <div class="result" id="result">
      <div class="ring" id="ring"><b id="score">0/5</b></div>
      <h3 id="rTitle">خلصت الأسئلة</h3>
      <p id="rText"></p>
      <div class="actions">
        <button class="btn primary" id="again">أعد المحاولة</button>
        <button class="btn ghost" id="review">راجع الدرس</button>
      </div>
    </div>
  </section>

  <p class="foot">
    <b>شرح من تأليفنا</b> مبني على كتاب التاريخ المصري الرسمي للصف الثاني الثانوي — نظام البكالوريا المصرية 2026 / 2027، {html.escape(unit['title'])}، الدرس {d['lesson_in_unit']}.<br>
    النص مش منقول حرفيًا من كتاب الوزارة، والموقع مش بينشر ملفات الوزارة.
  </p>
  <div class="credit">تم التصميم بواسطة Abdulrahman El-Fouly</div>
</main>
{quiz_js}<script src="player.js"></script>
<script src="quiz.js"></script>
</body>
</html>
"""
    return out

def index_page(units, lessons):
    cards = ''
    for u in units:
        ls = [l for l in lessons if l['unit']['num'] == u['num']]
        if not ls: continue
        items = ''
        for l in sorted(ls, key=lambda x: x['lesson']):
            mins = l.get('minutes', '')
            meta = f"{mins} دقيقة صوت · {l.get('sections', '')} أقسام" if mins else ""
            items += f"""      <a class="lesson now" href="lesson{l['lesson']}.html">
        <span class="ln">{l['lesson_in_unit']}</span>
        <span class="lt">{html.escape(l['title'])}<small>{meta}</small></span>
      </a>
"""
        cards += f"""  <section class="unit">
    <h2 class="unit-t">الوحدة {u['num']}: {html.escape(u['title'])}</h2>
    <div class="lessons">
{items}    </div>
  </section>
"""
    out = head('التاريخ المصري — الثانية الثانوية | منهج الثانوي')
    out += f"""<header class="appbar">
  <div class="brand">
    <span class="logo">م</span>
    <div>
      <strong>منهج الثانوي</strong>
      <small>شرح مناهج مصر · 2026 / 2027</small>
    </div>
  </div>
</header>

<main class="container">
  <section class="hero">
    <h1>التاريخ المصري<br><span>الثانية الثانوية · البكالوريا المصرية</span></h1>
    <p>٦ وحدات و٢٤ درسًا: شرح مكتوب مفصّل، وشرح صوتي بالعامية المصرية، و٥ أسئلة بتصحيح فوري على كل درس.</p>
  </section>
{cards}
  <p class="note">الشرح مبني على كتاب التاريخ المصري الرسمي للصف الثاني الثانوي (نظام البكالوريا المصرية) 2026 / 2027. المحتوى من تأليفنا، ومش منقول حرفيًا من الكتاب.</p>
  <div class="credit">تم التصميم بواسطة Abdulrahman El-Fouly</div>
</main>
</body>
</html>
"""
    return out

def main():
    data = load()
    units = data['units']
    lessons = data['lessons']
    os.makedirs(SCRIPTS, exist_ok=True)
    for l in lessons:
        u = [x for x in units if x['num'] == l['unit']][0]
        l['unit'] = u
        open(os.path.join(HERE, f"lesson{l['lesson']}.html"), 'w', encoding='utf-8').write(lesson_page(l, len(lessons)))
        if l.get('script'):
            txt = l['script'].strip() + '\n'
            open(os.path.join(SCRIPTS, f"lesson{l['lesson']}.txt"), 'w', encoding='utf-8').write(txt)
    open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(index_page(units, lessons))
    print(f"built {len(lessons)} lessons")

if __name__ == '__main__':
    main()
