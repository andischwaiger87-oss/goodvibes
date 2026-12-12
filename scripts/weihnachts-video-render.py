# GoodVibes – Erklärvideo (9:16) mit weihnachtlichem Touch
import subprocess, math, random, io, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import cairosvg
W,H,FPS=1080,1920,30
GV='/sessions/optimistic-lucid-mayer/mnt/GoodVibes/'
FD='/sessions/optimistic-lucid-mayer/.fonts/'
F=lambda w,s: ImageFont.truetype(FD+f'Inter-{w}.ttf',s)
NAVY='#0f172a'; SLATE='#475569'; BLUE='#2563eb'
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def back(t):
    t=max(0,min(1,t)); c=1.70158; return 1+(c+1)*(t-1)**3+c*(t-1)**2
def grad(w,h):
    g=Image.new('RGB',(w,h)); d=ImageDraw.Draw(g)
    for x in range(w):
        t=x/max(1,w-1); d.line((x,0,x,h),fill=(int(37+87*t),int(99-41*t),int(235+2*t)))
    return g
def svg(src,w,h=None):
    b=cairosvg.svg2png(bytestring=src.encode() if '<svg' in src else None, url=None if '<svg' in src else src, output_width=w, output_height=h or w)
    return Image.open(io.BytesIO(b)).convert('RGBA')
def text(t,font,fill=NAVY,g=False):
    d=ImageDraw.Draw(Image.new('L',(1,1))); bb=d.textbbox((0,0),t,font=font)
    w,h=bb[2]-bb[0]+8,bb[3]-bb[1]+8
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((4-bb[0],4-bb[1]),t,font=font,fill=255)
    im=(grad(w,h) if g else Image.new('RGB',(w,h),fill)).convert('RGBA'); im.putalpha(m); return im
def rrect(w,h,r,fill='white',outline=None,ow=2,shadow=False):
    pad=60 if shadow else 0
    im=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0))
    if shadow:
        s=Image.new('L',im.size,0); ImageDraw.Draw(s).rounded_rectangle((pad,pad+18,pad+w,pad+h+18),radius=r,fill=70)
        s=s.filter(ImageFilter.GaussianBlur(26)); im.paste(Image.new('RGBA',im.size,(49,46,129,255)),(0,0),s)
    ImageDraw.Draw(im).rounded_rectangle((pad,pad,pad+w-1,pad+h-1),radius=r,fill=fill,outline=outline,width=ow)
    return im,pad
def gpill(w,h):
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=h//2,fill=255)
    im=grad(w,h).convert('RGBA'); im.putalpha(m); return im
ICON={
 'bulb':'<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
 'thumb':'<path d="M7 10v12"/><path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2a3.13 3.13 0 0 1 3 3.88Z"/>',
 'code':'<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
 'check':'<path d="M20 6 9 17l-5-5"/>',
 'heart':'<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>'}
def icon(n,s,color='#ffffff',sw=2.2,fill='none'):
    return svg(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="{fill}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICON[n]}</svg>',s)
HAT='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 80"><path d="M12 58 C16 26 42 6 68 9 C83 11 92 21 95 31 C86 29 79 31 75 37 C80 43 84 51 88 58 Z" fill="#e11d48"/><path d="M30 52 C34 30 50 16 66 14" stroke="#fb7185" stroke-width="4" stroke-linecap="round" fill="none" opacity=".55"/><rect x="4" y="52" width="92" height="20" rx="10" fill="#fff" stroke="#e2e8f0" stroke-width="1.5"/><circle cx="95" cy="31" r="9" fill="#fff" stroke="#e2e8f0" stroke-width="1.5"/></svg>'''
def animal(name,S,l,t,w,rot=0):
    a=svg(GV+f'public/avatars/peek-{name}.svg',S)
    hw=int(S*w); h=svg(HAT,hw,int(hw*.8)); cx=S*l+hw/2; cy=S*t+hw*.4
    r=h.rotate(-12,expand=True,resample=Image.BICUBIC); a.alpha_composite(r,(int(cx-r.width/2),int(cy-r.height/2)))
    return a.rotate(-rot,resample=Image.BICUBIC) if rot else a
logo=Image.open(GV+'social/goodvibes-logo.png').convert('RGBA')

# ---------- Hintergrund ----------
bg=Image.new('RGB',(W,H),'#f8fafc')
for (cx,cy,r,col,a) in [(W*.92,H*.06,620,'#c7d2fe',175),(W*.02,H*.97,560,'#ddd6fe',150)]:
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).ellipse((cx-r,cy-r,cx+r,cy+r),fill=a); m=m.filter(ImageFilter.GaussianBlur(260))
    bg.paste(Image.new('RGB',(W,H),col),(0,0),m)
for (x,y,s,b,op,ro) in [(-50,330,190,9,.26,-12),(W-150,1090,220,13,.22,12),(110,1560,130,7,.16,-8)]:
    t=logo.resize((s,s)).rotate(ro,expand=True,resample=Image.BICUBIC); t.putalpha(t.split()[3].point(lambda v:int(v*op))); t=t.filter(ImageFilter.GaussianBlur(b)); bg.paste(t,(int(x),int(y)),t)
random.seed(7)
FL=[dict(x=random.random()*W,y=random.random()*H,r=2.5+random.random()*5.5,vy=38+random.random()*70,sw=10+random.random()*26,ph=random.random()*6.28,
         c=random.choice([(199,210,254),(191,219,254),(221,214,254),(255,255,255)]),a=int(130+random.random()*110)) for _ in range(85)]
def snow(im,t):
    o=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(o)
    for f in FL:
        y=(f['y']+f['vy']*t)%(H+40)-20; x=f['x']+math.sin(t*.9+f['ph'])*f['sw']
        d.ellipse((x-f['r'],y-f['r'],x+f['r'],y+f['r']),fill=f['c']+(f['a'],))
    im.paste(o,(0,0),o)

# ---------- Szenen-System ----------
class El:
    def __init__(s,layer,x,y,t=0,dy=46,pop=False,fn=None): s.l,s.x,s.y,s.t,s.dy,s.pop,s.fn=layer,x,y,t,dy,pop,fn
def cx(layer): return (W-layer.width)//2
def put(im,layer,x,y,alpha=1.0):
    if alpha<=0.01: return
    if alpha<.995:
        layer=layer.copy(); layer.putalpha(layer.split()[3].point(lambda v:int(v*alpha)))
    im.paste(layer,(int(x),int(y)),layer)
def draw_scene(im,els,t,dur):
    out=1-ease((t-(dur-.38))/.38)
    for e in els:
        p=(t-e.t)/.55
        if p<=0: continue
        layer=e.fn(t-e.t) if e.fn else e.l
        if e.pop:
            sc=max(.01,back(p)); a=ease(p*1.6)
            if sc!=1:
                l2=layer.resize((max(1,int(layer.width*sc)),max(1,int(layer.height*sc))),Image.BICUBIC)
                put(im,l2,e.x+(layer.width-l2.width)/2,e.y+(layer.height-l2.height)/2,a*out); continue
            put(im,layer,e.x,e.y,a*out)
        else:
            a=ease(p); put(im,layer,e.x,e.y+(1-a)*e.dy-(1-out)*30,a*out)

def chip(n):
    im=Image.new('RGBA',(120,120),(0,0,0,0)); m=Image.new('L',(120,120),0); ImageDraw.Draw(m).ellipse((0,0,119,119),fill=255)
    g=grad(120,120).convert('RGBA'); g.putalpha(m); ImageDraw.Draw(g).text((60,58),str(n),font=F(800,64),fill='white',anchor='mm'); return g
def eyebrow(t): 
    f=F(800,34); d=ImageDraw.Draw(Image.new('L',(1,1))); w=int(d.textlength(t,font=f)+len(t)*5)+10
    im=Image.new('RGBA',(w,50),(0,0,0,0)); d=ImageDraw.Draw(im); x=4
    for ch in t: d.text((x,4),ch,font=f,fill=BLUE); x+=d.textlength(ch,font=f)+5
    return im
def lines(ls,font,fill=NAVY,y0=0,gap=1.16,gl=None):
    out=[]; y=y0
    for i,l in enumerate(ls):
        L=text(l,font,fill,g=(gl is not None and i in gl)); out.append((L,y)); y+=int(font.size*gap)
    return out
def step_head(n,title_lines,sub_lines,gl=None):
    els=[El(chip(n),cx(chip(n)),300,0,pop=True)]
    t=.15
    for L,y in lines(title_lines,F(800,92),y0=470,gl=gl): els.append(El(L,cx(L),y,t)); t+=.12
    yb=470+len(title_lines)*107+34
    for L,y in lines(sub_lines,F(400,46),SLATE,y0=yb,gap=1.38): els.append(El(L,cx(L),y,t)); t+=.1
    return els,yb+len(sub_lines)*64

SC=[]
# ---- 1 Intro ----
els=[]
lg=logo.resize((190,190),Image.LANCZOS); els.append(El(lg,cx(lg),330,0,pop=True))
wm=text('GoodVibes',F(800,76)); els.append(El(wm,cx(wm),550,.25))
t=.5
for L,y in lines(['Deine Idee für','ein besseres','Miteinander.'],F(800,104),y0=720,gl={1,2}): els.append(El(L,cx(L),y,t)); t+=.14
panel,pad=rrect(920,330,64,shadow=True)
an=[(animal('baer',250,.28,.02,.44,-6),150,1.25),(animal('koala',290,.28,.05,.44),395,1.4),(animal('fuchs',250,.29,.01,.42,6),690,1.55)]
for a,x,tt in an: els.append(El(a,x,1365-int(a.height*.74),tt,dy=150))
els.append(El(panel,80-pad,1360-pad,1.0,dy=60))
for i,(L,y) in enumerate(lines(['Gemeinnützig.','Ehrenamtlich. Kostenlos.'],F(800,58),y0=1432,gap=1.3,gl={0})): els.append(El(L,cx(L),y,1.7+i*.15,dy=24))
SC.append((els,4.3))
# ---- 2 Idee ----
els,yb=step_head(1,['Du hast','eine Idee'],['für eine App, die vielen','Menschen hilft? Reich sie ein –','anonym und ohne Anmeldung.'],gl={1})
card,pad=rrect(900,330,56,shadow=True); cy0=yb+70
els.append(El(card,90-pad,cy0-pad,.9))
ib=Image.new('RGBA',(110,110),(0,0,0,0)); m=Image.new('L',(110,110),0); ImageDraw.Draw(m).rounded_rectangle((0,0,109,109),radius=32,fill=255)
g=grad(110,110).convert('RGBA'); g.putalpha(m); ic=icon('bulb',62); g.alpha_composite(ic,(24,24)); els.append(El(g,140,cy0+50,1.1,pop=True))
lab=text('Meine Idee',F(600,36),'#64748b'); els.append(El(lab,280,cy0+52,1.15,dy=0))
TY='Nachbarschaftshilfe'
def typed(tl):
    n=min(len(TY),int(max(0,tl-.2)*16)); s=TY[:n]; f=F(800,56)
    im=Image.new('RGBA',(640,80),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((0,6),s,font=f,fill=NAVY)
    if n<len(TY) or int(tl*2.5)%2==0: x=d.textlength(s,font=f)+4; d.rectangle((x,10,x+5,68),fill=BLUE)
    return im
els.append(El(None,280,cy0+98,1.25,dy=0,fn=typed))
inp,_=rrect(800,84,42,fill='#f1f5f9'); els.append(El(inp,140,cy0+200,1.2,dy=0))
it=text('Hilfe im Ort finden und anbieten',F(400,36),'#64748b'); els.append(El(it,176,cy0+220,2.3,dy=0))
for e in els: e.y+=130
SC.append((els,5.0))
# ---- 3 Abstimmen ----
els,yb=step_head(2,['Wir stimmen','gemeinsam ab'],['Jede Stimme zählt gleich viel.','Ab 100 Stimmen wird umgesetzt.'],gl={1})
card,pad=rrect(900,400,56,shadow=True); cy0=yb+70
els.append(El(card,90-pad,cy0-pad,.8))
av=svg(GV+'public/avatars/tiere-0.svg',120); m=Image.new('L',(120,120),0); ImageDraw.Draw(m).rounded_rectangle((0,0,119,119),radius=34,fill=255); av.putalpha(m)
els.append(El(av,140,cy0+48,1.0,pop=True))
tt=text('Nachbarschaftshilfe',F(800,50)); els.append(El(tt,290,cy0+52,1.0,dy=0))
ct=text('Zusammenleben',F(600,34),BLUE); els.append(El(ct,290,cy0+118,1.05,dy=0))
def prog(tl):
    p=ease((tl-.3)/2.2); n=int(round(100*p)); im=Image.new('RGBA',(800,190),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((0,0),f'{n} von 100 Stimmen',font=F(600,38),fill='#334155')
    d.rounded_rectangle((0,62,799,86),radius=12,fill='#eef2f7')
    if p>0.02:
        w=max(24,int(800*p)); mm=Image.new('L',(w,24),0); ImageDraw.Draw(mm).rounded_rectangle((0,0,w-1,23),radius=12,fill=255); im.paste(grad(w,24),(0,62),mm)
    if p>=1:
        q=ease((tl-2.55)/.35); b=gpill(330,66); ImageDraw.Draw(b).text((165,32),'Ziel erreicht',font=F(600,34),fill='white',anchor='mm')
        b.putalpha(b.split()[3].point(lambda v:int(v*q))); im.alpha_composite(b,(0,120))
    return im
els.append(El(None,140,cy0+200,1.2,dy=0,fn=prog))
def hearts(tl):
    im=Image.new('RGBA',(260,230),(0,0,0,0)); h=icon('heart',50,'#e11d48',fill='#fb7185')
    for i in range(5):
        u=((tl*.55+i*.2)%1); 
        if tl<.2: continue
        hh=h.copy(); a=math.sin(u*math.pi); hh.putalpha(hh.split()[3].point(lambda v:int(v*a)))
        im.alpha_composite(hh,(int(100+math.sin(i*2.1+u*4)*60),int(170-u*165)))
    return im
els.append(El(None,800,cy0-95,1.4,dy=0,fn=hearts))
for e in els: e.y+=130
SC.append((els,5.3))
# ---- 4 Umsetzen ----
els,yb=step_head(3,['Ich setze','sie um'],['mit neuester KI-Technik'],gl={1})
y=yb+80
for i,(a,b) in enumerate([('Kostenlos','für alle'),('Transparent','jeder Schritt sichtbar'),('Ohne Haken','keine Werbung, kein Abo')]):
    row,pad=rrect(900,150,48,shadow=True); els.append(El(row,90-pad,y-pad,.8+i*.3))
    c=Image.new('RGBA',(84,84),(0,0,0,0)); m=Image.new('L',(84,84),0); ImageDraw.Draw(m).ellipse((0,0,83,83),fill=255)
    g=Image.new('RGBA',(84,84),'#10b981'); g.putalpha(m); g.alpha_composite(icon('check',52,sw=3),(16,16)); els.append(El(g,130,y+33,.95+i*.3,pop=True))
    A=text(a,F(800,52)); els.append(El(A,250,y+22,.9+i*.3,dy=0)); B=text(b,F(400,36),'#64748b'); els.append(El(B,250,y+88,.95+i*.3,dy=0))
    y+=180
for e in els: e.y+=130
SC.append((els,4.6))
# ---- 5 Sinn ----
els=[]
hb=Image.new('RGBA',(170,170),(0,0,0,0)); m=Image.new('L',(170,170),0); ImageDraw.Draw(m).rounded_rectangle((0,0,169,169),radius=50,fill=255)
g=Image.new('RGBA',(170,170),'#fff1f2'); g.putalpha(m); g.alpha_composite(icon('heart',96,'#e11d48',fill='#fb7185'),(37,40)); els.append(El(g,cx(g),520,0,pop=True))
t=.3
for L,y in lines(['Eine digitale','Lösung kann','helfen.'],F(800,104),y0=760): els.append(El(L,cx(L),y,t)); t+=.14
for L,y in lines(['Gemeinsam entscheiden','wir, womit.'],F(800,72),y0=1170,gap=1.2,gl={0,1}): els.append(El(L,cx(L),y,t+.5)); t+=.14
SC.append((els,3.8))
# ---- 6 Abschluss ----
els=[]
lg2=logo.resize((170,170),Image.LANCZOS); els.append(El(lg2,cx(lg2),330,0,pop=True))
t=.3
for L,y in lines(['Mach mit.'],F(800,128),y0=560): els.append(El(L,cx(L),y,t))
for L,y in lines(['Idee einreichen.','Abstimmen. Teilen.'],F(800,66),y0=730,gap=1.25,gl={0,1}): els.append(El(L,cx(L),y,t+.25)); t+=.12
for a,x,tt in an: els.append(El(a,x,1255-int(a.height*.74),tt-.4,dy=150))
pl=gpill(900,150); ImageDraw.Draw(pl).text((450,73),'goodvibes.mosaik-design.at',font=F(800,54),fill='white',anchor='mm')
els.append(El(pl,90,1250,.75,dy=60))
L=text('Schöne Adventzeit!',F(600,44),SLATE); els.append(El(L,cx(L),1450,1.7,dy=20))
SC.append((els,5.0))

OUT=sys.argv[1]; PREVIEW=len(sys.argv)>2
total=sum(d for _,d in SC)
if PREVIEW:
    shots=[]; t0=0
    for els,d in SC:
        for tl in (d*.45,d-.5):
            im=bg.copy(); snow(im,t0+tl); draw_scene(im,els,tl,d); shots.append(im.resize((270,480)))
        t0+=d
    s=Image.new('RGB',(270*6+50,480*2+10),'#bbb')
    for i,im in enumerate(shots): s.paste(im,((i%6)*280,(i//6)*490))
    s.save(OUT); sys.exit()
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo',
  '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
t0=0; n=0
for els,d in SC:
    for i in range(int(d*FPS)):
        tl=i/FPS; im=bg.copy(); snow(im,t0+tl); draw_scene(im,els,tl,d)
        if n==int(1.9*FPS)+0 and t0==0: pass
        ff.stdin.write(im.tobytes()); n+=1
    t0+=d
ff.stdin.close(); ff.wait(); print('frames',n,'sec',total)
