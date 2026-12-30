"""Print the static HTML twice to resolve page references. Use CHROMIUM to override Playwright's binary."""
import fitz,os,re,json
from pathlib import Path
from playwright.sync_api import sync_playwright
from build import make, names, parts,context
path=Path('Thinking-in-Blood.html').resolve()
def run(p):
    p.goto(path.as_uri())
    p.evaluate("document.fonts.ready")
    p.emulate_media(media="print")
    return fitz.open(stream=p.pdf(print_background=True,prefer_css_page_size=True,outline=True,tagged=True),filetype='pdf')
def bookmarks(d):
    heads=[a for a in d.get_toc() if a[0] in [1,2]]
    return heads
with sync_playwright() as w:
    br=w.chromium.launch(executable_path=os.getenv('CHROMIUM') or None,args=['--no-sandbox','--disable-dev-shm-usage'])
    p=br.new_page(offline=True)
    path.write_text(make())
    doc=run(p)
    outline=bookmarks(doc)
    print('Original',len(doc),outline[:9],outline[-3:])
    def findpage(name):
        return next(z for _,a,z in outline if ''.join(a.split())==''.join(name.split()))
    pn={i:findpage(names[i]) for i in range(1,28)}
    path.write_text(make(pn))
    d=run(p);br.close()
    assert outline==bookmarks(d),'Contents changed pagination'
    print(len(d),'pages')
    print('chapter pages',pn)
    marks=[[1,'Thinking in Blood',1],[1,'Contents',2],[1,names[0],findpage(names[0])]]
    for j,(r,k,name,q,desc) in enumerate(parts):
        marks.append([1,'Part '+r+'  ·  '+name,findpage(name)])
        marks.extend([2,f'{i}   {names[i]}',pn[i]] for i in range(k,parts[j+1][1] if j<5 else 28))
    d.set_toc(marks)
    hdr='THINKING IN BLOOD'
    for i,pg in enumerate(d):
        num=i+1
        if num==1:continue
        x=37; y=pg.rect.height-21
        if num>=findpage(names[28]):hdr='NOTES & REFERENCE'
        elif num>=pn[1]:
            ch=max(k for k,v in pn.items() if v<=num)
            hdr='CHAPTER  %02d'%ch+'     /     '+parts[context(ch)][2].upper()
        tag='THINKING IN BLOOD' if not num%2 or num in [m[2] for m in marks if m[0]==1] else hdr
        pg.draw_line((x,y-13),(pg.rect.width-x,y-13),color=(.79,.8,.75),width=.48)
        pg.insert_text((x,y),tag,fontsize=6.6,fontname='hebo',color=(.12,.34,.3))
        pg.insert_text((pg.rect.width-x-len(str(num))*4.8,y),str(num),fontsize=8.25,fontname='hebo',color=(.52,.15,.22))
    d.set_metadata({'title':'Thinking in Blood','subject':'Programming, Computation, and the Ideas Behind Them · Blood 0.0.25'})
    d.save('Thinking-in-Blood.pdf',garbage=2,deflate=True)
