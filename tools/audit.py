"""Check publication outputs after running print_book.py, from the project root."""
import os, sys, json, re, fitz
from pathlib import Path
from collections import Counter
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path.cwd()))
import build
checks=json.load(open('verification.json'))
assert checks['BLOOD']=='0.0.25'
assert all(c['ok'] for c in checks['rows'])
book=Path('Thinking-in-Blood.html').resolve()
d=fitz.open('Thinking-in-Blood.pdf')
outline=d.get_toc()
chapters={int(name.split()[0]):pn for level,name,pn in outline if level==2}
assert list(chapters)==list(range(1,28))
assert book.read_text()==build.make(chapters)
links=[x['page']+1 for p in (d[1],d[2]) for x in p.get_links()]
assert links==[z[2] for z in outline[3:]]
for n,pg in enumerate(d):
    txt=pg.get_text()
    assert txt.strip() and '\ufffd' not in txt
    if n>0:
        for block in pg.get_text('blocks'):
            x,y,x2,y2=block[:4]
            assert x>24 and x2<pg.rect.width-24, (n+1,block)
            assert y>26 and y2<pg.rect.height-10, (n+1,block)
for i,pn in chapters.items():
    assert ('CHAPTER %02d'%i) in d[pn-1].get_text()
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path=os.getenv('CHROMIUM') or None,args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(offline=True)
    page.goto(Path("index.html").resolve().as_uri())
    for ext in ('html','pdf'):
        link = page.locator('a[href="Thinking-in-Blood.'+ext+'"]')
        assert link.count() >= 1 and Path(link.first.get_attribute('href')).is_file()
    for width in (320,390,768,1280):
        page.set_viewport_size({'width':width,'height':820})
        assert page.evaluate('()=>document.body.scrollWidth<=innerWidth'),width
    page.locator('a[href="Thinking-in-Blood.html"]').first.click()
    assert page.url==book.as_uri()
    page.evaluate("document.fonts.ready")
    assert page.locator('.toc .tc').count()==27 and page.locator('.toc .tpart').count()==6
    assert page.locator('figure').count()==27
    assert page.locator('script').count()==0
    assert page.locator('a[href*="youtube"]').count()==1
    assert page.locator('article .qa').count()==27
    assert page.locator('article .next').count()==27
    assert page.locator('article .mem').count()==27
    assert not page.evaluate("""()=>[...document.querySelectorAll('a[href^="#"]')].filter(x=>!document.getElementById(x.hash.slice(1))).map(a=>a.href)""")
    assert page.evaluate("()=>new Set([...document.querySelectorAll('[id]')].map(e=>e.id)).size===document.querySelectorAll('[id]').length")
    for width in (320,360,390,768,1280):
        page.set_viewport_size({'width':width,'height':820})
        assert page.evaluate('()=>document.body.scrollWidth<=innerWidth'),width
        assert not page.evaluate("""()=>[...document.querySelectorAll('pre,.table')].filter(x=>x.scrollWidth>x.clientWidth+2).map(x=>x.innerText.slice(0,32))"""), width
    browser.close()
print('Publication checks passed.', len(d),'pages.',len(checks['rows']),'Blood listings.',dict(Counter(c['kind'] for c in checks['rows'])))
