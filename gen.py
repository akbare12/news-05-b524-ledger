#!/usr/bin/env python3
"""Render entry.png: 1024x1024 news front page, Saturday 5 December 2026."""
import math, os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM=(243,236,216); INK=(24,26,30); TEAL=(18,49,61); RED=(179,35,27)
GOLD=(201,162,39); PAPER=(252,249,240); MUT=(96,92,80); LINE=(196,186,160)
SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIFR="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANSR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img,"RGBA")

def wrap(text,font,maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,s,font,fill=INK,anchor=None):
    d.text((x,y),s,font=font,fill=fill,anchor=anchor)
def block(x,y,s,font,maxw,lh,fill=INK,maxlines=9):
    for i,ln in enumerate(wrap(s,font,maxw)[:maxlines]):
        text(x,y+i*lh,ln,font,fill)
    return y+min(len(wrap(s,font,maxw)),maxlines)*lh
def pill(x,y,label,src):
    f=F(SANS,10); t=f"{label} · {src}"; w=d.textlength(t,font=f)+14
    col={"CONFIRMED":(22,101,52),"REPORTED":(146,90,8),"CLAIM":(154,38,32)}[label]
    d.rounded_rectangle([x,y,x+w,y+17],8,fill=col)
    text(x+7,y+3,t,f,(255,255,255)); return w
def numbadge(x,y,n,big=False):
    r=15 if big else 11
    d.ellipse([x,y,x+2*r,y+2*r],fill=RED,outline=(255,255,255),width=2)
    text(x+r,y+r,str(n),F(SANS,15 if big else 11),(255,255,255),"mm")

# ---- scenes (simple vector pictograms) ----
def _scene(kind,x,y,w,h):
    skies={"fire":(52,30,28),"vote":(38,84,66),"war":(30,36,58),"missile":(24,30,52),
      "court":(70,62,50),"jet":(36,74,104),"mine":(84,66,44),"btc":(28,28,34),
      "power":(26,30,44),"forum":(44,70,92),"tanker":(30,66,88),"blast":(64,44,36),"podium":(52,58,84)}
    d.rectangle([x,y,x+w,y+h],fill=skies.get(kind,(50,50,60)))
    cx,cy=x+w//2,y+h//2
    if kind=="fire":  # tunnel arch + flames
        d.pieslice([cx-70,y+8,cx+70,y+h+40],180,360,fill=(18,16,16))
        d.rectangle([cx-70,cy,cx+70,y+h],fill=(18,16,16))
        for i,dx in enumerate(range(-44,50,16)):
            fh=34+((i*17)%26)
            d.polygon([(cx+dx,y+h-6),(cx+dx+8,y+h-fh),(cx+dx+16,y+h-6)],fill=(240,120,30) if i%2 else (250,190,50))
        d.rectangle([cx-58,y+h-16,cx+58,y+h-4],fill=(120,40,30))
    elif kind=="vote":  # ballot drum + marbles
        d.rounded_rectangle([cx-52,y+16,cx+52,y+h-12],10,fill=(232,224,196),outline=GOLD,width=3)
        d.rectangle([cx-52,y+16,cx+52,y+34],fill=(22,101,52))
        for i in range(14):
            mx=cx-38+(i%5)*19; my=y+52+(i//5)*18
            d.ellipse([mx,my,mx+13,my+13],fill=[(200,50,40),(40,90,180),(240,190,50)][i%3])
    elif kind=="war":  # skyline + drones
        for i,bw in enumerate([34,26,44,30,38,28,42]):
            bx=x+8+i*(w-16)//7; bh=34+((i*23)%40)
            d.rectangle([bx,y+h-bh,bx+bw-6,y+h],fill=(14,16,26))
            for wy in range(y+h-bh+6,y+h-6,11):
                d.rectangle([bx+5,wy,bx+10,wy+5],fill=(250,210,110))
        for i in range(6):
            dx=x+26+i*(w-52)//5; dy=y+16+((i*13)%22)
            d.line([dx-9,dy,dx+9,dy],fill=(230,230,230),width=2)
            d.ellipse([dx-3,dy-3,dx+3,dy+3],fill=(255,90,60))
    elif kind=="missile":
        d.arc([x+16,y+6,x+w-16,y+h+30],200,340,fill=(240,200,120),width=3)
        d.polygon([(x+w-44,y+22),(x+w-20,y+34),(x+w-46,y+40)],fill=(235,235,235))
        d.ellipse([cx-16,y+h-34,cx+16,y+h-4],fill=(250,160,60))
        for i in range(5): d.rectangle([x+14+i*(w//5),y+h-20,x+34+i*(w//5),y+h],fill=(12,14,24))
    elif kind=="court":
        d.polygon([(cx-64,y+26),(cx,y+6),(cx+64,y+26)],fill=(214,204,178))
        for i in range(5):
            px=cx-52+i*26; d.rectangle([px,y+30,px+11,y+h-16],fill=(226,218,196))
        d.rectangle([cx-68,y+h-16,cx+68,y+h-6],fill=(190,178,150))
    elif kind=="jet":
        d.rectangle([x,y+h-26,x+w,y+h],fill=(20,70,110))
        d.polygon([(cx-58,cy-6),(cx+30,cy-16),(cx+62,cy-2),(cx+18,cy+8),(cx-30,cy+10)],fill=(220,226,232))
        d.polygon([(cx-6,cy-14),(cx+16,cy-34),(cx+26,cy-14)],fill=(180,190,200))
        d.ellipse([cx+44,y+h-20,cx+72,y+h-6],fill=(240,140,40))
    elif kind=="mine":
        d.polygon([(x+6,y+h),(cx-30,y+14),(cx+26,y+h)],fill=(110,88,58))
        d.polygon([(cx-6,y+h),(cx+52,y+24),(x+w-6,y+h)],fill=(92,72,46))
        d.rectangle([cx-16,y+h-30,cx+16,y+h],fill=(30,24,18))
        d.line([cx,y+h-30,cx,y+18],fill=(230,200,140),width=2)
    elif kind=="btc":
        pts=[(x+14+i*(w-28)//6, y+18+((i*i*7)%(h-40))) for i in range(7)]
        d.line(pts,fill=(250,170,40),width=4)
        d.ellipse([cx-24,cy-24,cx+24,cy+24],fill=(247,147,26))
        text(cx,cy,"B",F(SANS,30),(255,255,255),"mm")
    elif kind=="power":
        d.line([cx,y+8,cx-30,y+h],fill=(200,200,210),width=4)
        d.line([cx,y+8,cx+30,y+h],fill=(200,200,210),width=4)
        d.line([cx-44,y+22,cx+44,y+22],fill=(200,200,210),width=3)
        d.line([x+6,y+30,cx-44,y+22],fill=(150,150,160),width=2)
        d.line([cx+44,y+22,x+w-6,y+34],fill=(150,150,160),width=2)
        text(cx,y+h-20,"✕",F(SANS,20),(255,90,60),"mm")
    elif kind=="forum":
        d.pieslice([cx-56,y+10,cx+56,y+h+16],180,360,fill=(216,206,180))
        d.rectangle([cx-62,y+h-26,cx+62,y+h-8],fill=(196,184,152))
        for i in range(6):
            px=cx-48+i*19; d.rectangle([px,y+h-52,px+8,y+h-26],fill=(236,228,204))
    elif kind=="tanker":
        d.rectangle([x,y+h-24,x+w,y+h],fill=(18,64,102))
        d.polygon([(cx-66,y+h-24),(cx+66,y+h-24),(cx+48,y+h-8),(cx-48,y+h-8)],fill=(150,44,36))
        d.rectangle([cx-50,y+h-44,cx+34,y+h-24],fill=(210,200,180))
        for i,dx in enumerate(range(-30,40,18)):
            d.polygon([(cx+dx,y+h-44),(cx+dx+8,y+h-66-((i*11)%14)),(cx+dx+16,y+h-44)],fill=(245,140,40))
    elif kind=="blast":
        d.rectangle([cx-58,y+h-34,cx+58,y+h],fill=(90,86,80))
        d.rectangle([cx+30,y+26,cx+44,y+h-30],fill=(110,104,96))
        for r,col in [(34,(250,190,70)),(24,(245,130,40)),(14,(255,230,160))]:
            d.ellipse([cx-20-r,cy-16-r,cx-20+r,cy-16+r],fill=col)
    elif kind=="podium":
        d.polygon([(cx-40,y+h),(cx-30,cy+6),(cx+30,cy+6),(cx+40,y+h)],fill=(96,64,40))
        d.line([cx,cy+8,cx-16,cy-26],fill=(220,220,220),width=3)
        d.ellipse([cx-24,cy-38,cx-8,cy-22],fill=(40,40,46))
        d.rectangle([x+10,y+10,x+w-10,y+30],fill=(30,44,110))

def scene(kind,x,y,w,h):
    """Draw scene on a fixed tile, scale to fit (small cards stay legible)."""
    global d
    tile=Image.new("RGB",(328,108),(50,50,60)); old=d
    d=ImageDraw.Draw(tile,"RGBA"); _scene(kind,0,0,328,108); d=old
    img.paste(tile.resize((w,h),Image.LANCZOS),(x,y))

# ---- masthead ----
d.rectangle([0,0,W,88],fill=(250,244,222)); d.rectangle([0,88,W,92],fill=RED)
text(16,10,"THE DAILY LEDGER",F(SERIF,40),TEAL)
text(18,58,"World front page · 30 stories · 13 pictured",F(SANSR,13),MUT)
text(W-16,14,"Saturday",F(SERIF,30),INK,"ra")
text(W-16,50,"5 December 2026",F(SANS,19),RED,"ra")
# ticker
d.rectangle([0,92,W,116],fill=TEAL)
text(14,97,"LIVE  Fujian tunnel fire kills 26  •  Gambia votes  •  123 drones over Kyiv  •  F-16 down near Hormuz",F(SANS,14),(255,255,255))
# KPI strip
kpis=[("26","Fujian dead"),("1.15M","Gambia voters"),("123","drones"),("25","cruise missiles"),
      ("4","killed Kyiv/Kaniv"),("5 + ~30","Reko Diq dead/hostages"),("1961","last US execution")]
kw=(W-24)//7
for i,(v,l) in enumerate(kpis):
    x=12+i*kw
    d.rectangle([x,122,x+kw-6,164],fill=(32,36,44),outline=LINE)
    text(x+(kw-6)//2,126,v,F(SANS,19),GOLD,"ma")
    block(x+4,149,l,F(SANSR,10),kw-14,11,(220,224,230),2)

heroes=[
 (1,"fire","CHINA · DISASTER","Fujian tunnel truck fire kills 26",
  "WHY: one of the deadliest road fires of the year; tunnel safety under scrutiny.","CONFIRMED","Officials"),
 (2,"vote","GAMBIA · ELECTION","Gambia votes as Barrow seeks a third term",
  "WHY: 1.15M voters choose by marble among 7 candidates.","CONFIRMED","Wire"),
 (3,"war","UKRAINE · WAR","Russian barrage hits Kyiv and Kaniv overnight",
  "WHY: 123 drones and 25 cruise missiles; 4 killed.","CONFIRMED","Officials"),
]
for i,(n,kind,kick,head,why,label,src) in enumerate(heroes):
    x=12+i*340; y=170; w=328; h=266
    d.rectangle([x,y,x+w,y+h],fill=PAPER,outline=LINE,width=2)
    scene(kind,x+6,y+6,w-12,108); numbadge(x+12,y+12,n,True)
    text(x+12,y+120,kick,F(SANS,11),RED)
    yy=block(x+12,y+136,head,F(SERIF,21),w-24,24,INK,3)
    block(x+12,yy+2,why,F(SANSR,13),w-24,15,(70,66,56),3)
    pill(x+12,y+h-24,label,src)

cards=[
 (4,"missile","SAUDI · AIR DEFENCE","Houthi missile downed over Riyadh, 3rd night","REPORTED","Wire"),
 (5,"court","USA · MILITARY","Fort Hood: Hasan firing squad set 1pm CST","CONFIRMED","Officials"),
 (6,"jet","HORMUZ · CLAIM","US F-16 down off Oman; pilot rescued by drone boat","CLAIM","Both sides"),
 (7,"mine","PAKISTAN · ATTACK","Reko Diq mine attack: 5 killed, ~24–30 hostages","REPORTED","Wire"),
 (8,"btc","MARKETS · CRYPTO","Bitcoin below $50k, ~$41–45k intraday","REPORTED","Markets"),
 (9,"power","UKRAINE · GRID","All-day power cuts after grid strikes","CONFIRMED","Officials"),
 (10,"forum","QATAR · DIPLOMACY","Doha Forum opens; Araghchi attends","REPORTED","Forum"),
 (11,"tanker","UAE · SHIPPING","Tankers hit, on fire off Fujairah","REPORTED","Wire"),
 (12,"blast","RUSSIA · BLAST","Sarov explosion: 5 dead, radiation normal","REPORTED","Wire"),
 (13,"podium","USA · WHITE HOUSE","Waltz named White House press secretary","REPORTED","Wire"),
]
for i,(n,kind,kick,head,label,src) in enumerate(cards):
    col,row=i%5,i//5; x=12+col*202; y=444+row*132; w=194; h=126
    d.rectangle([x,y,x+w,y+h],fill=PAPER,outline=LINE)
    scene(kind,x+4,y+4,w-8,42); numbadge(x+8,y+8,n)
    text(x+8,y+50,kick,F(SANS,9),RED)
    block(x+8,y+62,head,F(SANS,12),w-16,14,INK,3)
    pill(x+8,y+h-21,label,src)

# ---- bottom: map left, ALSO light right ----
my=714
d.rectangle([12,my,512,976],fill=(226,232,228),outline=LINE,width=2)
text(22,my+6,"WHERE IT HAPPENED",F(SANS,13),TEAL)
# dotted continents (rough blobs)
blobs=[(60,760,150,830),(120,845,175,940),(250,745,330,800),(262,805,330,905),
       (345,740,470,820),(390,830,465,900),(440,905,495,950)]
for (x0,y0,x1,y1) in blobs:
    for yy in range(y0,y1,9):
        for xx in range(x0,x1,9):
            if ((xx-(x0+x1)/2)/((x1-x0)/2))**2+((yy-(y0+y1)/2)/((y1-y0)/2))**2<0.92:
                d.ellipse([xx,yy,xx+4,yy+4],fill=(140,168,150))
pins=[(1,452,792),(2,252,838),(3,330,758),(4,368,800),(5,105,792),(6,392,806),
      (7,412,800),(10,382,814),(11,404,820),(12,392,748)]
for n,px,py in pins:
    d.ellipse([px-10,py-10,px+10,py+10],fill=RED,outline=(255,255,255),width=2)
    text(px,py,str(n),F(SANS,10),(255,255,255),"mm")
text(22,948,"Pins match story numbers above",F(SANSR,11),MUT)

d.rectangle([520,my,1012,976],fill=PAPER,outline=LINE,width=2)
text(532,my+6,"ALSO TODAY",F(SANS,14),RED)
also=[
 (14,"Farasan pier hit, limited damage","REPORTED"),(15,"Kaniv dam hit; traffic closed","CLAIM"),
 (16,"950+ secured at Reko Diq mine","REPORTED"),(17,"Foreigners among the hostages","REPORTED"),
 (18,"Quantum/AI encryption fears weigh on Bitcoin","REPORTED"),(19,"Iran–US stalemate at Doha","REPORTED"),
 (20,"Hezbollah's Qassem protest campaign","REPORTED"),(21,"Artex hack claim; China denies","CLAIM"),
 (22,"2009 Fort Hood attack killed 13","CONFIRMED"),(23,"Marble voting decides in Gambia","CONFIRMED"),
 (24,"Seven candidates on Gambia ballot","CONFIRMED"),(25,"Pilot ejected off Oman, rescued","REPORTED"),
 (26,"Grid strikes trigger Ukraine cuts","CONFIRMED"),(27,"25 cruise missiles in barrage","CONFIRMED"),
 (28,"123 drones launched overnight","CONFIRMED"),(29,"Sarov radiation readings normal","REPORTED"),
 (30,"Barrow seeks third term","CONFIRMED"),
]
yy=my+30
for n,s,label in also:
    text(532,yy,f"{n}",F(SANS,11),RED)
    text(556,yy,s,F(SANSR,12),INK)
    text(1002,yy,label,F(SANS,9),MUT,"ra")
    yy+=13.6

# date check + footer
d.rectangle([0,982,W,1024],fill=TEAL)
text(14,986,"DATE CHECK: Bolton sentence, US jobs −6,000 and Tunisia migrant deaths are 4 Dec finals — left out of leads.",F(SANS,12),(250,246,230))
text(14,1004,"Hormuz cause and Kaniv dam are CLAIM.  Legend: CONFIRMED = verified · REPORTED = wire reports · CLAIM = disputed.",F(SANSR,12),(196,214,220))

out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out); print(out,img.size)
