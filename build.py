"""Run at repository root. Python 3.10+. The HTML build uses the standard library."""
from pathlib import Path
import html,re,json,hashlib
from tools.figures import plates,diagram
esc=html.escape
TITLE='Thinking in Blood'
REVISION='r03'
REVISION_DATE='30 December 2026'
FAVICON='<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 32 32\'%3E%3Crect width=\'32\' height=\'32\' rx=\'7\' fill=\'%23601d30\'/%3E%3Cpath d=\'M5 8Q11 7 16 11Q21 7 27 8V24Q21 23 16 26Q11 23 5 24ZM16 11V26\' fill=\'none\' stroke=\'%23ffedd6\' stroke-width=\'2\'/%3E%3C/svg%3E">'
parts=[
('I',1,'Beginnings','How does a machine know what we mean?','A small theatre opens its doors. We count seats, give numbers meanings and count the settings of the stage lights. The same calculation will look quite different as a formula, a tree and a sequence of machine steps.'),
('II',4,'Representing the World','What should survive the journey from the world into a program?','Follow sensor readings from a technician’s log, and a calibration formula that can be stored, interpreted and counted. Watch how the shape of the data suggests the shape of the program.'),
('III',7,'Managing Complexity','What does a function owe its caller?','A helper may borrow a collection, reject a number or ask the outside world for information. Read a signature as a statement of responsibility. Then look for the choices that signature leaves open.'),
('IV',11,'Computing Together','What can happen while we wait?','An unfinished task makes room for another. From two ushers at a counter we will work our way to parallel reductions, with a stop along the way to ask what cancellation really cancels.'),
('V',17,'Trusting Programs','What exactly have we established?','One incorrect comparison is enough to overbook a room. Trace the distance between ruling a mistake out by construction, ruling it out for a tested set of inputs, and proving it cannot occur in a model.'),
('VI',20,'Thinking Computationally','What did the first attempt teach us?','Eight puzzles revisit earlier ideas. Start anywhere, and follow a cross-reference back when a puzzle names one. Predict one small result, keep a record of the surprise and follow the worked solution whenever it would help. Then change just one assumption and see whether the answer still holds.')]
data=[Path('text/%02d.md'%i).read_text().strip().split('\n\n') for i in range(37)]
names=[x[0][2:] for x in data]
def context(i):
    return max(k for k,p in enumerate(parts) if p[1]<=i)
def label(i):
    if i==0:return 'Preface'
    if 0<i<=27:return 'Chapter %02d'%i
    return ['Epilogue','Appendix A','Appendix B','Appendix C','Appendix D','Appendix E','Appendix F','Reference','Colophon'][i-28]
def inline(s):
    def replace(m):
        x=m[0]
        if x.startswith('~'):return '<code>'+esc(x[1:-1])+'</code>'
        if x.startswith('**'):return '<strong>'+esc(x[2:-2])+'</strong>'
        if x.startswith('*'):return '<em>'+esc(x[1:-1])+'</em>'
        a,b=x[1:-1].split('](');return '<a href="'+esc(b)+'">'+esc(a)+'</a>'
    out=[];a=0
    for m in re.finditer(r'~[^~]+~|\*\*[^*]+\*\*|\*[^*]+\*|\[[^]]+\]\([^\)]+\)',s):
        out.append(esc(s[a:m.start()]));out.append(replace(m));a=m.end()
    return ''.join(out)+esc(s[a:])
def syntax(s):
    out=[];a=0
    for m in re.finditer(r'"[^"]*"|\'[^\']*\'|//.*|\b(?:fn|let|return|if|else|is|match|for|while|in|struct|enum|service|layer|provide|fails|try|catch|fail|needs|type|where|requires|mut|move|pub|assert|test|all|scope|fork|race|race_ok)\b|\b(?:[iu](?:8|16|32|64)|f32|f64|str|bool|[A-Z]\w*)\b|\b(?:false|true|[0-9][\w]*(?:\.\d+\w*)?)\b',s):
        x=m[0];c='st' if x[0] in '"\'/' else 'num' if x[0].isdigit() or x in ['true','false'] else 'ty' if x[0].isupper() or re.fullmatch(r'[ifu]\d+|str|bool',x) else 'kw'
        out.extend([esc(s[a:m.start()]),f'<b class="{c}">{esc(x)}</b>']);a=m.end()
    return ''.join(out)+esc(s[a:])
def code(b,i,k):
    parts=b.splitlines()
    tag,_,out=parts[0][1:].partition(' ')
    badge=dict(lean='Lean 4',shell='Terminal',program='Blood  ·  Program',fail='Expected failure',error='Expected rejection',test='Blood  ·  Test').get(tag,'Blood')
    if tag=='test':out='Pass'
    if tag=='program':out='Source checked'
    if tag!='lean' and tag!='shell':
        src='\n'.join(parts[1:]);case=verified[f'{i:02d}.{k}']
        assert case['ok'] and hashlib.sha256(src.encode()).hexdigest()==case['hash'],(i,k)
        if tag=='value':assert case['actual']==out
        if tag in ('error','fail'):out=case['actual'].split(':')[0]
    long=max(len(l) for l in parts[1:])
    st=' compact' if long>53 else ''
    cl=' problem' if tag in ('error','fail') else ''
    result=f'<div class="result"><span>{"Result" if tag=="value" else "Check"}</span><samp>{esc(out)}</samp></div>' if out else ''
    lines=[];n=0
    for l in parts[1:]:
        if l=='%%':lines.append('<span class="sep"></span>');continue
        n+=1
        high=syntax(l) if tag not in ('lean','shell') else esc(l)
        lines.append(f'<span data-n="{n}">{high}</span>')
    ident=f'{i}.{k}' if i<=27 else f'{label(i)[-1]}.{k}'
    return f'<div class="listing{st}{cl}" id="l{i}-{k}"><div class="tiny"><span>{badge}</span><span>{ident}</span></div><pre>'+ ('' if (i,k)==(6,11) else '\n').join(lines)+'</pre>'+result+'</div>'
def body(i):
    buf=[];fig=0;k=0;sect=0
    for b in data[i][1:]:
        assert "\n" not in b or b[0] in "!$|", f"Check for code falling outside a listing in {i}"
        if b.startswith('## '):
            sect+=1;buf.append(f'<h3 id="s{i}-{sect}">{inline(b[3:])}</h3>')
        elif b.startswith('!'):
            k+=1;buf.append(code(b,i,k))
        elif b.startswith('@'):
            fig+=1;name,caption=b[1:].split('|')
            buf.append('<figure>'+diagram(name,caption)+f'<figcaption><strong>Fig. {i}.{fig}</strong> {inline(caption)}</figcaption></figure>')
        elif b.startswith('|'):
            rows=[]
            for j,row in enumerate(b.splitlines()):
                cell='th' if not j else 'td'
                rows.append('<tr>'+''.join(f'<{cell}>'+inline(x)+f'</{cell}>' for x in row.strip('|').split('|'))+'</tr>')
            buf.append('<div class="table"><table><thead>'+rows[0]+'</thead><tbody>'+''.join(rows[1:])+'</tbody></table></div>')
        elif b.startswith('*Remember|'):
            buf.append('<p class="mem"><span class="tiny">Ideas worth remembering</span>'+inline(b.split('|')[1])+'</p>')
        elif b.startswith('?'):
            buf.append('<div class="qa"><p><span class="tiny">Think about it</span>'+inline(b[1:])+'</p>')
        elif b.startswith('='):
            buf.append('<p class="ans"><strong>One way through.</strong> '+inline(b[1:])+'</p></div>')
        elif b.startswith('>'):
            buf.append('<p class="next"><span class="tiny">Looking ahead</span>'+inline(b[1:])+'</p>')
        elif b.startswith('$'):
            buf.append('<div class="gloss">')
            for s in b.splitlines():
                name,descr,refs=s[1:].split('|')
                buf.append('<p><strong>'+name+'</strong> '+descr+' '+' · '.join(f'<a href="#c{int(j):02d}">{j}</a>' for j in refs.split(','))+'</p>')
            buf.append('</div>')
        else:
            cls=' class="lead"' if not buf else ' class="entry"' if i in (33,34) else ''
            buf.append(f'<p{cls}>'+inline(b)+'</p>')
    return ''.join(buf)
def section(i):
    part=' &nbsp; · &nbsp; '+parts[context(i)][2] if 1<=i<=27 else ''
    intro=f'<header><div class="eyebrow">{label(i)}{part}</div><h2>{esc(names[i])}</h2></header>'
    prev=f'<a href="#c{i-1:02d}">← Previous</a>' if i else '<a href="#cover">← Cover</a>'
    end=(f'<a href="#c{i+1:02d}">{label(i+1)} →</a>' if i<36 else '<a href="#cover">Cover ↑</a>')
    return f'<article id="c{i:02d}">'+intro+body(i)+f'<nav>{prev}<a href="#contents">Contents</a>{end}</nav></article>'
def contents(pg):
    out='<section id="contents">'
    for g,(a,b) in enumerate([(0,3),(3,6)]):
        out+=f'<div class="toc"><div class="eyebrow">Thinking in Blood &nbsp; · &nbsp; {g+1} / 2</div><h2>Contents</h2>'
        for j in range(a,b):
            roman,k,name,*_=parts[j]
            out+=f'<a class="tpart" href="#p{j}"><b>{roman}</b>{name}</a>'
            for i in range(k,parts[j+1][1] if j<5 else 28):
                out+=f'<a class="tc" href="#c{i:02d}"><b>{i:02d}</b><span>{esc(names[i])}</span><small>{pg.get(i,"")}</small></a>'
        out+='</div>'
    return out+'</section>'
def make(pg={}):
    global verified
    verified={r['id']:r for r in json.load(open('verification.json'))['rows']}
    out=['<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#601d30">'+FAVICON+'<title>Thinking in Blood · Programming, Computation, and the Ideas Behind Them</title><style>'+Path('tools/book.css').read_text()+'</style></head><body>']
    out.append('<div class="bar"><a href="#cover">Thinking in Blood</a><a href="#contents">Contents</a><a href="#c35">Index</a></div><main>')
    out.append('<section id="cover"><div class="vtitle">A Blood Notebook companion</div><h1>Thinking<br><i>in</i> Blood</h1><div class="subtitle">Programming, Computation,<br>and the Ideas Behind Them</div>'+plates()+'<div class="vfoot"><span>Review edition</span><span>Blood 0.0.25 &nbsp; / &nbsp; Pre-alpha</span></div><div class="vrevision">Revision '+esc(REVISION)+' · '+esc(REVISION_DATE)+'</div></section>')
    out+=[contents(pg),section(0)]
    for j,(roman,k,name,question,desc) in enumerate(parts):
        out.append(f'<section class="part" id="p{j}"><div class="eyebrow">Part {roman}</div><h2>{name}</h2><p>{question}</p><p>{desc}</p><div class="arc">'+plates(j+1)+'</div></section>')
        for i in range(k,parts[j+1][1] if j<5 else 28):out.append(section(i))
    out+=list(map(section,range(28,37)))
    out.append('</main></body></html>')
    return '\n'.join(out)
if __name__=='__main__':Path('Thinking-in-Blood.html').write_text(make())
