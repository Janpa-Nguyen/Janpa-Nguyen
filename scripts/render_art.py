"""Rebuild profile graphics with Pillow. Fonts are local system fonts, not bundled."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math

ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'assets'
FONT='/usr/share/fonts/truetype/lato/'
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'

def f(n,kind='Regular'):
    return ImageFont.truetype(MONO if kind=='mono' else FONT+'Lato-'+kind+'.ttf', n)

def colors(theme):
    return dict(bg='#101e2c',panel='#152a3a',ink='#e9f0ec',muted='#a3bac8',grid='#203648',accent='#9dd6dc',line='#47677d',gold='#d7b78b') if theme=='dark' else dict(bg='#f4f2e9',panel='#e5ebea',ink='#10324c',muted='#465e6d',grid='#dfe2d8',accent='#176d7b',line='#a0b4ba',gold='#925b37')

def label(d,xy,text,c,size=17): d.text(xy,text,font=f(size,'mono'),fill=c)
def frame(w,h,c):
    im=Image.new('RGB',(w,h),c['bg']); d=ImageDraw.Draw(im)
    for x in range(0,w,24): d.line((x,0,x,h),fill=c['grid'],width=1)
    for y in range(0,h,24): d.line((0,y,w,y),fill=c['grid'],width=1)
    d.rounded_rectangle((12,12,w-13,h-13),radius=8,outline=c['line'],width=2)
    for x,y in [(12,12),(w-13,12),(12,h-13),(w-13,h-13)]:
        d.ellipse((x-3,y-3,x+3,y+3),fill=c['accent'])
    return im,d

def recolor(size,c):
    mark=Image.open(A/'emblem-mark.png').convert('RGBA'); mark.thumbnail((size,size),Image.Resampling.LANCZOS)
    out=Image.new('RGBA',mark.size,c); out.putalpha(mark.getchannel('A')); return out

def banner(theme):
    c=colors(theme); im,d=frame(1440,492,c)
    d.rectangle((12,12,813,480),fill=c['bg']); d.line((813,12,813,480),fill=c['line'],width=2)
    d.line((42,60,780,60),fill=c['line'],width=1)
    label(d,(42,30),'JANPA / ENGINEERING ARCHIVE',c['muted'],19)
    label(d,(589,30),'PLATE 01 / 10',c['muted'],18)
    d.rectangle((43,88,51,114),fill=c['accent']); label(d,(66,88),'MECHATRONICS ENGINEERING',c['accent'],23)
    d.text((39,122),'JANPA',font=f(104,'Black'),fill=c['ink'])
    d.text((39,215),'NGUYEN',font=f(104,'Black'),fill=c['ink'])
    d.text((44,337),'Design with intent. Build with precision.',font=f(30),fill=c['ink'])
    d.text((44,377),'Mechanics / Electronics / Intelligent systems',font=f(23),fill=c['muted'])
    d.line((44,435,780,435),fill=c['line'],width=1)
    label(d,(44,449),'PERSONAL WORKBENCH  /  @JANPA-NGUYEN',c['muted'],18)
    cx,cy=1128,242
    for r in [206,220]: d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=c['line'],width=1)
    for a in range(0,360,10):
        t=math.radians(a); r1=220; r2=226 if a%30 else 234
        d.line((cx+math.cos(t)*r1,cy+math.sin(t)*r1,cx+math.cos(t)*r2,cy+math.sin(t)*r2),fill=c['line'],width=2)
    for y in [108,375]:
        d.line((826,y,876,y,904,y+28,932,y+28),fill=c['line'],width=2); d.ellipse((928,y+24,936,y+32),outline=c['accent'],width=2)
    mark=recolor(385,c['ink']); im.paste(mark,(cx-mark.width//2,cy-mark.height//2),mark)
    label(d,(840,450),'FIG. A / TECHNICAL EMBLEM',c['muted'],17)
    im.save(A/f'header-{theme}.png',optimize=True)

def project(theme):
    c=colors(theme); im,d=frame(1440,350,c)
    d.rectangle((12,12,747,338),fill=c['bg']); d.line((747,12,747,338),fill=c['line'],width=2)
    label(d,(43,35),'SELECTED WORK / 01',c['accent'],20)
    d.text((40,86),'UAV /',font=f(74,'Black'),fill=c['ink'])
    d.text((40,155),'NO GPS',font=f(74,'Black'),fill=c['ink'])
    d.text((43,246),'UAV_NO-GPS_Project',font=f(27,'Bold'),fill=c['ink'])
    label(d,(43,292),'PYTHON  /  PUBLIC REPOSITORY',c['muted'],20)
    # Concept illustration, not an actual project schematic.
    cx,cy=1090,159
    for r in (56,102,140): d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=c['line'],width=1)
    for x,y in [(cx-106,cy-85),(cx+106,cy-85),(cx-106,cy+85),(cx+106,cy+85)]:
        d.line((cx,cy,x,y),fill=c['ink'],width=6); d.ellipse((x-37,y-37,x+37,y+37),outline=c['accent'],width=3); d.ellipse((x-8,y-8,x+8,y+8),fill=c['ink']); d.line((x-26,y,x+26,y),fill=c['line'],width=2)
    d.rounded_rectangle((cx-43,cy-52,cx+43,cy+52),radius=16,fill=c['panel'],outline=c['ink'],width=3)
    d.polygon([(cx,cy-29),(cx-15,cy+10),(cx,cy+4),(cx+15,cy+10)],fill=c['accent'])
    d.line((cx,cy+52,cx,cy+125,cx+63,cy+125,cx+102,cy+164),fill=c['accent'],width=2)
    label(d,(780,306),'CONCEPT ILLUSTRATION / NOT A SCHEMATIC',c['muted'],16)
    im.save(A/f'project-{theme}.png',optimize=True)

def signal(theme):
    c=colors(theme); w,h=1000,68; im=Image.new('RGB',(w,h),c['bg']); d=ImageDraw.Draw(im)
    # Thin technical signal strip, with bounded animation and visible static fallback.
    p=[(25,34),(170,34),(195,12),(355,12),(382,34),(620,34),(646,56),(806,56),(830,34),(975,34)]
    d.line(p,fill=c['line'],width=2)
    for x,y in p[1:-1]: d.ellipse((x-3,y-3,x+3,y+3),fill=c['line'])
    for x,y in [p[0],p[-1]]: d.ellipse((x-5,y-5,x+5,y+5),outline=c['accent'],width=2)
    lengths=[math.dist(a,b) for a,b in zip(p,p[1:])]; total=sum(lengths); frames=[]
    for i in range(52):
        fr=im.copy(); dr=ImageDraw.Draw(fr); v=total*i/51
        for (a,b),l in zip(zip(p,p[1:]),lengths):
            if v<=l:
                q=(a[0]+(b[0]-a[0])*v/l,a[1]+(b[1]-a[1])*v/l); break
            v-=l
        else: q=p[-1]
        x,y=q; dr.ellipse((x-6,y-6,x+6,y+6),fill=c['accent']); frames.append(fr.convert('P',palette=Image.Palette.ADAPTIVE,colors=32))
    frames[0].save(A/f'signal-{theme}.gif',save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True,disposal=2)
    im.save(A/f'signal-{theme}.png',optimize=True)

if __name__=='__main__':
    for theme in ('dark','light'): banner(theme); project(theme); signal(theme)
