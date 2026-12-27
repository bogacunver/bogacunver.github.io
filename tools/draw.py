"""Draws every picture on the site as a grid of lit cells and writes it to img/.

Run from anywhere: python3 tools/draw.py
"""
import math, random
from pathlib import Path

IMG=Path(__file__).resolve().parent.parent/'img'
OFF='#141B28'; GRID='#0B0F17'
# Inks. A capital is the dim version of the same colour.
INK={'l':'#F2A33A','L':'#7D5722','e':'#DC6A3C','E':'#6E3A2A','r':'#6E9BDD','R':'#2C4670','q':'#1C2A42','b':'#E8ECF2','B':'#5C687B','m':'#56AE97','M':'#28564F'}

class G:
    """A grid of cells, 24 x 24 unless told otherwise."""
    def __init__(s,w=24,h=24): s.w,s.h,s.c=w,h,{}
    def set(s,x,y,c):
        x,y=int(round(x)),int(round(y))
        if 0<=x<s.w and 0<=y<s.h:
            if c is None: s.c.pop((x,y),None)
            else: s.c[(x,y)]=c
    def rect(s,x,y,w,h,c):
        for j in range(h):
            for i in range(w): s.set(x+i,y+j,c)
    def line(s,x0,y0,x1,y1,c,over=True):
        n=max(abs(x1-x0),abs(y1-y0),1)
        for i in range(n+1):
            p=(round(x0+(x1-x0)*i/n),round(y0+(y1-y0)*i/n))
            if over or p not in s.c: s.set(*p,c)
    def svg(s):
        by={}
        for y in range(s.h):
            x=0
            while x<s.w:
                c=s.c.get((x,y))
                if not c: x+=1; continue
                n=1
                while s.c.get((x+n,y))==c: n+=1
                by.setdefault(c,[]).append(f'M{x} {y}h{n}v1h-{n}z'); x+=n
        paths=''.join(f'<path fill="{INK[c]}" d="{"".join(d)}"/>' for c,d in by.items())
        grid=''.join(f'M{x} 0V{s.h}' for x in range(s.w+1))+''.join(f'M0 {y}H{s.w}' for y in range(s.h+1))
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w*10}" height="{s.h*10}" viewBox="0 0 {s.w} {s.h}"><rect width="{s.w}" height="{s.h}" fill="{OFF}"/>{paths}<path fill="none" stroke="{GRID}" stroke-width="0.16" d="{grid}"/></svg>\n'

# Sleeves

WING="""............
........RRR.
......RRrrrR
..R..RrrrrrR
...RRrrrbrrR
b.RrrrbbbrrR
bRrrrbbbbrrR
bRrrbblbbrR.
bRrrblllbrR.
bRrrbblbrrR.
bRrrrbbrrR..
bRrrrrrrR...
bRRrrrRR....
bRrrrrrR....
bRrrbbrrR...
bRrbllbrR...
bRrbllbrR...
bRrrbbrrR...
b.RrrrrrR...
b..RrrrR....
....RRR.....""".split()

def tabular():
    g=G();rows=['.'*12]*2+WING+['.'*12];rows=rows[:24]
    for y in range(24):
        for x in range(12):
            if rows[y][x]!='.': g.set(12+x,y,rows[y][x])
    for by in range(8):
        for bx in range(4):
            v=''.join('r' if bx==0 and i==0 and rows[by*3+j][0]=='b' else rows[by*3+j][bx*3+i] for j in range(3) for i in range(3))
            n={c:v.count(c) for c in set(v)}
            c=max(n,key=lambda k:(n[k]*(2.2 if k=='l' else 1.2 if k=='b' else 1),k))
            if c!='.': g.rect(12-(bx+1)*3,by*3,3,3,c)
    return g

def city():
    g=G();rnd=random.Random(5)
    x=0
    for w,h,c in [(4,9,'q'),(5,14,'R'),(3,7,'q'),(5,16,'q'),(4,11,'R'),(3,8,'q')]:
        g.rect(x,17-h,w,h,c)
        for y in range(18-h,16,2):
            for i in range(x+1,x+w-1+(w<4),2):
                if rnd.random()<.42: g.set(i,y,rnd.choice('rrblee'))
        x+=w
    for x in range(24):
        for y in range(17,24):
            s=g.c.get((x,33-y-(y-17)))
            if s in('r','b','l','e') and (x+y)%2==0 or s in('r','e') : g.set(x,y,{'r':'R','b':'B','l':'L','e':'E'}[s])
    g.rect(0,17,24,1,'B')
    return g

def ensemble():
    g=G()
    def dia(cx,cy,r,c,hollow=False):
        for y in range(-r,r+1):
            for x in range(-r,r+1):
                d=abs(x)+abs(y)
                if d<=r and (not hollow or d>=r-1): g.set(cx+x,cy+y,c)
    dia(5,4,3,'e');dia(12,4,3,'l');dia(19,4,3,'r')
    dia(12,16,7,'b',True);dia(12,16,3,'B')
    return g

def board():
    """Each experiment under the one it grew out of. Full = yes, hollow = no, broken up = unclear, amber = running.
    The tree is made up."""
    g=G()
    look={'yes':'111111111','no':'111101111','unclear':'101010101','running':'111111111'}
    # x, y, parent's x and y, how it ended, length of its summary
    for x,y,up,end,n in [(2,2,None,'no',12),(7,6,(2,2),'unclear',9),(12,10,(7,6),'no',5),(7,14,(2,2),'yes',10),(12,18,(7,14),'running',4)]:
        if up:
            g.line(up[0]+1,up[1]+3,up[0]+1,y+1,'B',False); g.line(up[0]+1,y+1,x-1,y+1,'B',False)
        for k,v in enumerate(look[end]):
            if v=='1': g.set(x+k%3,y+k//3,'l' if end=='running' else 'b')
        g.rect(x+4,y+1,n,1,'R')
    return g

# Panels

def street_wide():
    """140 x 32 cells. One lit window per piece on the site: l = still open, b = answered."""
    g=G(140,32);rnd=random.Random(21);x=0;b=[]
    while x<140:
        w=rnd.choice([8,10,12,14,9]);h=rnd.randint(9,23)
        if x+w>134: w=140-x
        c='q' if len(b)%2 else 'R'
        b.append((x,w,h)); g.rect(x,25-h,w,h,'q')
        if len(b)%2: g.rect(x,25-h,w,1,'R')
        for wy in range(27-h,22,4):
            for wx in range(x+2,x+w-2,3): g.rect(wx,wy,1,2,'R')
        x+=w
    lit=[(2,'l'),(4,'b'),(6,'l'),(9,'b')]
    g.rect(0,25,140,1,'B')
    for i,c in lit:
        if i>=len(b): i=len(b)-1
        x,w,h=b[i]; cols=list(range(x+2,x+w-2,3)); rows=list(range(27-h,22,4))
        wx=cols[len(cols)//2]; wy=rows[(i*2)%max(1,len(rows)-1) if len(rows)>1 else 0]
        g.rect(wx,wy,2,3,c)
        d={'l':'L','b':'B'}[c]
        for k,y in enumerate(range(26,32)):
            if k%2==0: g.rect(wx-(k%4==2),y,3 if k<4 else 2,1,c if k==0 else d)
    return g

def street_narrow():
    """The same street for a phone, 44 x 36 cells. Keep its lit windows in step with street_wide."""
    g=G(44,36);x=0
    lit={(0,1):(2,'l'),(1,2):(3,'b'),(2,1):(2,'l'),(3,0):(3,'b')}
    for i,(w,h) in enumerate([(11,20),(11,25),(11,17),(11,27)]):
        g.rect(x,29-h,w,h,'q')
        if i%2: g.rect(x,29-h,w,1,'R')
        for c in range(3):
            wx=x+2+c*3; n=0
            for wy in range(32-h,26,4):
                L=lit.get((i,c))
                if L and L[0]==n:
                    k=L[1]; g.rect(wx,wy,2,3,k); d={'l':'L','b':'B'}[k]
                    g.rect(wx,30,2,1,k);g.rect(wx-1,32,2,1,d);g.rect(wx,34,2,1,d)
                else: g.rect(wx,wy,1,2,'R')
                n+=1
        x+=w
    g.rect(0,29,44,1,'B')
    return g

def train():
    """Night City, wide: a train crossing the viaduct in the rain. 140 x 22 cells."""
    g=G(140,22);rnd=random.Random(8);x=0;k=0
    while x<140:
        w=rnd.choice([7,9,12,8]);h=rnd.randint(4,13)
        g.rect(x,14-h,w,h,'q');k+=1
        if k%4==1: g.rect(x+w//2,14-h+2,1,min(5,h-2),['m','r','e'][k//4%3])
        elif k%4==3 and h>6: g.rect(x+1,14-h+2,4,1,['r','e','m'][k//4%3])
        x+=w+rnd.choice([0,1,3])
    for _ in range(46):
        x,y=rnd.randint(0,139),rnd.randint(0,12)
        for d in range(2):
            if (x-d,y+d) not in g.c: g.set(x-d,y+d,'R')
    for car in range(4):
        x0=38+car*17
        g.rect(x0,8,16,5,'B')
        for wx in range(x0+1,x0+15,3): g.rect(wx,9,2,2,'b' if (wx+car)%5 else 'l')
        g.rect(x0+16,11,1,1,'B')
    g.rect(37,11,1,2,'e');g.rect(105,11,1,2,'b')
    g.rect(0,13,140,1,'R');g.rect(0,14,140,1,'B')
    for x in range(4,140,12): g.rect(x,15,2,5,'q')
    g.rect(0,20,140,1,'R')
    for x in range(40,104,3):
        if x%2: g.set(x,21,'B')
    return g

# Figures

def patch():
    """The 5 x 5 pixels the spreadsheet figure starts from, taken from the butterfly."""
    t=tabular(); g=G(5,5)
    for y in range(5):
        for x in range(5): g.set(x,y,t.c.get((15+x,6+y)))
    return g

def patch_row():
    p=patch(); g=G(25,1)
    for i in range(25): g.set(i,0,p.c.get((i%5,i//5)))
    return g

def patch_out():
    g=G(2,2); g.rect(0,0,2,2,'l'); g.set(0,0,'b')
    return g

def moods():
    """Traffic, neon, echo, unease and rain, each at its own level."""
    g=G(19,15)
    for i,(level,c,dim) in enumerate([(5,'e','E'),(9,'m','M'),(11,'b','B'),(4,'l','L'),(13,'r','R')]):
        g.rect(i*4,15-level,3,level,dim); g.rect(i*4,15-level,3,1,c)
    return g

def sound():
    g=G(60,15)
    for x in range(60):
        a=round(6*abs(math.sin(x*.21))*(.55+.45*abs(math.sin(x*1.7))))
        g.rect(x,7-a,1,2*a+1,'R'); g.rect(x,7-a//2,1,2*(a//2)+1,'r')
    return g

def odds(a,b,c,ink):
    """Three options as rows of ten cells. The likeliest is lit."""
    g=G(10,5)
    for i,n in enumerate((a,b,c)): g.rect(0,i*2,n,1,ink if n==max(a,b,c) else ink.upper())
    return g

def favicon():
    g=G(9,9)
    for y,row in enumerate(['1000102','1000000','1110101','1010101','1110111']):
        for x,v in enumerate(row):
            if v!='0': g.set(x+1,y+2,'l' if v=='2' else 'b')
    return g

DRAW={'sleeve-rpt-sr':tabular(),'sleeve-night-city':city(),'sleeve-decision-ensemble':ensemble(),'sleeve-experiment-board':board(),
      'street-wide':street_wide(),'street-narrow':street_narrow(),'train':train(),
      'patch':patch(),'patch-row':patch_row(),'patch-out':patch_out(),
      'moods':moods(),'sound':sound(),
      # An example, not a measurement: the last is the mean of the first three.
      'odds-1':odds(7,2,1,'e'),'odds-2':odds(3,6,1,'l'),'odds-3':odds(8,1,1,'r'),'odds-mean':odds(6,3,1,'b'),
      'favicon':favicon()}
IMG.mkdir(exist_ok=True)
for name,g in DRAW.items(): (IMG/f'{name}.svg').write_text(g.svg())
print(len(DRAW),'pictures written to',IMG)
