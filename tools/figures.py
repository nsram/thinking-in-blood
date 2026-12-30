"""Geometric figures. Coordinates are in a 520-unit drawing space."""
from html import escape as esc
import math
R='#942e44'; G='#156456'; D='#253a38'; M='#546865'; Y='#b58043'
P='#f9e5e6'; S='#dceee8'; W='#fffdfa'; L='#c9d8d3'; T='#f2e9d8'
def plates(part=0):
    # Concentric arcs of theatre seats around an empty stage.
    s=''
    for i in range(10):
        radius=66+22*i
        for k in range(7+i*2):
            a=math.radians((k-(6+2*i)/2)*136/(6+2*i))
            x=305+radius*math.sin(a);y=12+radius*math.cos(a)
            c=('#ebbc8b' if (k+i)%4==0 else '#fff0cd') if not part else (R if k%5==part%5 else G)
            if k==4+i and i==6:c=('#fffef7' if not part else R)
            s+=f'<g transform="translate({x:.2f} {y:.2f}) rotate({-a*180/math.pi:.2f})" fill="{c}" opacity="{1 if k==4+i and i==6 else .42+(i%4)*.15}"><rect x="-6.5" y="-6" width="13" height="9.5" rx="2"/><rect x="-8" y="5" width="16" height="3" rx="1.5"/></g>'
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 610 305" aria-hidden="true">'+s+'</svg>'
def diagram(key,alt):
    out=[]
    def t(x,y,s,c=D,size=17,weight=600,anc='middle'):
        out.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{weight}" text-anchor="{anc}" dominant-baseline="central">{esc(str(s))}</text>')
    def line(x,y,X,Y,c=M,arrow=False,dash=False,w=2):
        out.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}" stroke-width="{w}" fill="none" '+('stroke-dasharray="5 5"' if dash else '')+'/>')
        if arrow:out.append(f'<path d="M-9 -4.7 L1 0 L-9 4.7 Z" transform="translate({X} {Y}) rotate({math.degrees(math.atan2(Y-y,X-x))})" fill="{c}"/>')
    def rect(x,y,w,h,col,edge='none',rad=6):
        out.append(f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="{rad}" fill="{col}" stroke="{edge}" stroke-width="1.4"/>')
    def box(x,y,v,w=90,h=38,col=S,c=G,size=17):
        rect(x,y,w,h,col);t(x,y,v,c,size)
    def dot(x,y,v,c=G,r=20):
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>');t(x,y,v,W,18)
    def arrow(x,y,X,Y,c=M):line(x,y,X,Y,c,True)
    def path(d,c=M):
        out.append(f'<path d="{d}" stroke="{c}" fill="none" stroke-width="2"/>')
    def cap(x,y,v):t(x,y,v,M,14,700)
    h=210
    if key=='trees':
        for a in (0,255):
            k=1 if a==0 else -1
            x=132+a; b=x-49*k
            cap(x,15,'WHOLE ROOM' if not a else 'EACH ROW')
            line(x,59,b,113);line(x,59,x+62*k,113);line(b,113,b-38,169);line(b,113,b+38,169)
            dot(x,59,'−' if not a else '×',R);dot(b,113,'×' if not a else '−')
            for q,r,v in [(x+62*k,113,2 if not a else 7),(b-38,169,7 if not a else 12),(b+38,169,12 if not a else 2)]:box(q,r,v,49,34,T,D)
            t(x+70*k,170,'82' if not a else '70',R,25)
        line(260,8,260,190,L)
    elif key=='bits':
        h=154
        for i in range(8):
            x=43+i*62;v=i in (4,6);cap(x,18,2**(7-i));box(x,62,int(v),54,50,G if v else T,W if v else D,22)
        t(260,122,'8 + 2   =   10',R,21)
    elif key=='stack':
        h=251;cap(113,13,'ASK');cap(384,13,'RETURN')
        for i in range(5):
            x=77+20*i;y=47+i*44
            box(x,y,f'power(2, {4-i})',126,32);box(436-i*17,y,('2 × '+str(2**(3-i))+' = '+str(2**(4-i))) if i<4 else '1',120,32,P,R)
            if i<4:arrow(x+64,y,x+84,y+31);arrow(373-(i+1)*17,y+44,357-i*17,y+6,R)
            else:arrow(224,y,301,y)
    elif key=='sum':
        h=183;cap(128,16,'2 SENSORS  ×  3 VALUES');cap(391,16,'3 CELSIUS  +  3 FAHRENHEIT')
        for i in range(2):
            for j in range(3):
                box(48+j*80,61+i*49,str(i+1)+' / '+str(j),71)
                box(310+j*80,61+i*49,str(j)+(' °F' if i else ' °C'),71,38,P if i else S,R if i else G)
        t(128,157,'6 pairs',G);t(390,157,'6 tagged readings',R);line(260,10,260,169,L)
    elif key in ('expr','reduce'):
        if key=='expr':
            h=193
            for a,b in [((105,155),(170,95)),((235,155),(170,95)),((170,95),(283,34)),((395,95),(283,34))]:line(*a,*b)
            for x,y,v in [(105,155,'X = 4'),(235,155,'3'),(395,95,'2')]:box(x,y,v,80)
            box(170,95,'Add  →  7',114,37,T,D);box(283,34,'Mul  →  14',128,39,R,W)
        else:
            h=205
            for i in range(4):
                x=66+129*i;line(x,45,131+258*(i//2),105);box(x,37,[16,4,1,9][i],82)
            for x,v in [(131,20),(389,10)]:line(x,105,260,170);box(x,105,v,104,36,T,D)
            box(260,170,'30',103,40,G,W)
    elif key=='fold':
        h=121
        for i,v in enumerate([0,-2,-2,1,6]):
            x=37+111*i;box(x,73,v,62,44,G if i==4 else S,W if i==4 else G,22)
            if i:arrow(x-76,73,x-35,73);t(x-55,33,['','− 2','+ 0','+ 3','+ 5'][i],R,19)
    elif key=='owner':
        h=179
        for i,(a,b) in enumerate([('Read','sum'),('Change','add_sample'),('Transfer','consume')]):
            y=31+55*i;t(9,y,a,D,15,700,'start');box(143,y,'caller',95,38);box(289,y,b,129,38,T,D)
            arrow(194,y,220,y);arrow(358,y,383,y)
            box(448,y,'caller' if i!=2 else 'new owner',120,38,S if i!=2 else P,G if i!=2 else R,16)
    elif key in ('failure','policy','handler'):
        h=173
        if key=='handler':
            box(83,39,'Ask for price',148);arrow(159,39,198,39);box(271,39,'Handler',136,40,G,W)
            arrow(344,39,373,39);box(444,39,'Reply 8',130)
            arrow(444,63,444,105);box(444,130,'3 × 8 + 2',130)
            arrow(374,130,316,130);box(256,130,'26',112,40,T,D)
            arrow(238,63,135,111,R);box(83,130,'No quote',145,40,P,R)
        else:
            if key=='policy':first='Score 78';data=[('Standard','≥ 80','false'),('Trial','≥ 75','true')]
            else:first='accept';data=[('80','× 10','800'),('101','TooHigh','caller')]
            box(68,86,first,116,43,D,W)
            for i,row in enumerate(data):
                y=39+93*i;arrow(128,86,164,y)
                for j,v in enumerate(row):
                    x=216+j*123;box(x,y,v,99,40,S if not i else P,G if not i else R,16)
                    if j<2:arrow(x+50,y,x+70,y)
    elif key in ('time','race'):
        h=235
        data=[('In series',0,4,'Warm up',G),('',4,3,'Signs',R),('Overlap',0,4,'Warm up',G),('',0,3,'Signs',R)] if key=='time' else [('race',0,1,'Error',R),('',1,.6,'',Y),('race_ok',0,1,'Error',R),('',0,3,'Valid map',G)]
        k=54 if key=='time' else 120
        for j in range(8 if key=='time' else 4):
            x=116+j*k;line(x,35,x,224,L);cap(x,18,str(j if key=='time' else j*10)+(' min' if key=='time' else ' ms'))
        for i,(label,start,length,s,c) in enumerate(data):
            y=58+i*44+int(i>=2)*12
            t(10,y,label,D,17,700,'start');box(116+(start+length/2)*k,y,s,length*k-2,35,c,W,16)
        if key=='race':
            box(176,102,'In flight',118,35,G,W,16);line(236,38,236,124,D,False,True);t(413,102,'Cleanup to 16 ms',M,16)
        line(6,130,510,130,L)
    elif key=='pool':
        h=202
        rect(191,100,360,189,'#f1f5ef',L);cap(190,25,'PROCESS A')
        for i in range(4):box(69+i*81,65,'T'+str(i+1),68,38,T,D)
        for i in range(2):
            arrow(69+i*81,89,96+155*i,128)
            box(103+161*i,152,'Worker '+str(1+i),132,39,G,W)
        rect(447,100,125,189,P);cap(447,25,'PROCESS B');t(447,89,'separate',R);t(447,114,'memory',R)
    elif key in ('lost','clerks'):
        a=key=='lost'
        events=[('Read 17','',17),('','Read 17',17),('Write 18','',18),('','Write 18',18)] if a else [('See free','','free'),('','See free','free'),('Issue 1','','free'),('','Issue 2','free'),('Mark sold','','sold'),('','Mark sold','sold')]
        h=len(events)*41+51
        for x,v in zip((111,272,433),('USHER A' if a else 'CLERK A','USHER B' if a else 'CLERK B','DISPLAY')):cap(x,16,v);line(x,38,x,h-13,L,False,True)
        arrow(16,37,16,h-17)
        for i,row in enumerate(events):
            y=56+i*41
            for j,v in enumerate(row):
                if v:box(111+j*161,y,v,134 if j<2 else 97,34,[S,P,T][j],[G,R,D][j],16)
    elif key=='queue':
        h=193
        for i,(op,res,slot) in enumerate([('Send 8','accepted','8'),('Send 9','full','8'),('Receive','returns 8','empty')]):
            y=47+54*i;box(74,y,op,119);arrow(144,y,202,y);box(262,y,slot,99,39,T,D)
            t(406,y,res,R if i==1 else G)
        cap(262,12,'ONE SLOT')
    elif key=='cuts':
        h=214
        for i,v in enumerate(['20','12.5','14.667','26.75']):
            y=30+50*i
            for j,n in enumerate([0,3,5,7,9]):box(43+66*j,y,n,54,34,S if j<=i else P,G if j<=i else R)
            line(76+66*i,y-21,76+66*i,y+21,D)
            box(429,y,'Loss  '+v,149,36,G if i==1 else T,W if i==1 else D)
    elif key=='tests':
        h=208
        for i,v in enumerate(['0 + 2','1 + 2','2 + 0','1 + 1']):cap(215+i*84,19,v)
        for j,(title,nums) in enumerate([('Whole group',[2,1,2,2]),('Fill to capacity',[2,2,2,2]),('Always refuse',[0,1,2,1])]):
            y=57+j*52;t(8,y,title,D,16,600,'start')
            for i,v in enumerate(nums):
                wrong=v!=[2,1,2,2][i]
                box(215+i*84,y,str(v)+(' ×' if wrong else ''),74,40,R if wrong else S,W if wrong else G)
    elif key=='runs':
        h=209
        for j,(title,nums) in enumerate([('Log',[0,1,1,0,1]),('Distinct',[0,1]),('Runs',[0,1,0,1])]):
            y=44+j*62;t(7,y,title,D,16,600,'start')
            for i,v in enumerate(nums):box(131+85*i,y,'Broken' if v else 'OK',76,39,P if v else S,R if v else G,16)
    elif key=='states':
        h=206
        for i in range(3):
            x=85+175*i;dot(x,103,i,G,27)
            if i<2:
                arrow(x+30,90,x+144,90);arrow(x+144,116,x+30,116,R)
                t(x+87,68,'Book',G,16);t(x+87,140,'Cancel',R,16)
        path('M64 86 C-1 30 0 168 57 128',R);arrow(54,130,66,122,R);t(64,170,'Cancel',R,16)
        path('M456 120 C517 165 517 34 464 78',G);arrow(467,76,455,85,G);t(447,34,'Book',G,16)
    elif key=='mirror':
        h=153
        for i,(x0,s,label,col) in enumerate([(35,'0110','MATCH',G),(307,'110','DIFFER',R)]):
            for j,v in enumerate(s):box(x0+54*j+16,78,v,45,42,S if i==0 else P,col,22)
            end=x0+16+(len(s)-1)*54
            path(f'M{x0+16} 54 V29 H{end} V54',col)
            if not i:path('M105 55 V42 H159 V55',G)
            t((x0+16+end)/2,126,label,col,15)
    elif key=='merge':
        h=194
        for i in range(2):
            y=33+i*51;cap(35,y,'A' if i==0 else 'B')
            for j,v in enumerate(([3,'6A',9],[2,'6B',10])[i]):box(108+97*j,y,v,78,36,(G if i==0 else R) if j==1 else T,W if j==1 else D)
        arrow(357,51,399,51);line(399,51,399,104);arrow(399,104,399,128)
        for i,v in enumerate([2,3,'6A','6B',9,10]):box(52+i*83,154,v,68,40,G if i==2 else R if i==3 else T,W if i in (2,3) else D)
    elif key in ('files','diamond'):
        h=201;d=key=='diamond'
        for x in (116,404):
            line(260,32,x,97);line(x,96,x if not d else 260,164)
            if d:line(x,96,72 if x<200 else 448,164)
        box(260,29,'5 choose 2' if d else 'project',141,40,G,W)
        for i,x in enumerate((116,404)):
            box(x,96,(['4 choose 1','4 choose 2'] if d else ['practice','live'])[i],134)
            if not d:box(x,163,['settings.json  ·  41','settings.json  ·  73'][i],195,40,P,R)
        if d:
            for x,s in [(72,'3 choose 0'),(260,'3 choose 1'),(448,'3 choose 2')]:box(x,164,s,124,40,R if x==260 else T,W if x==260 else D)
    elif key=='window':
        h=152
        for i in range(2):
            y=42+i*68;rect(137+i*80,y,235,57,'#fffdf9',G)
            for j,v in enumerate([9,1,2,3]):
                k=j==(3 if i else 0)
                box(57+j*80,y,v,65,43,R if k else S if i<=j<=i+2 else T,W if k else G if i<=j<=i+2 else M)
            arrow(351,y,387,y);t(448,y,'peak '+str(9 if i==0 else 3),D)
    elif key=='grid':
        h=284
        for c in range(5):
            cap(120+c*75,18,f'col {c}')
            cap(40,55+c*49,f'row {c}')
            for r in range(5):
                d=r+c;n=d*(d+1)//2+r
                box(120+c*75,55+r*49,n,66,41,R if n==4 else [S,T,'#c4e0d7'][d%3],W if n==4 else D,19)
    else:raise ValueError(key)
    return f'<svg viewBox="0 0 520 {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(alt)}" font-family="Arial, sans-serif">' + ''.join(out)+'</svg>'
