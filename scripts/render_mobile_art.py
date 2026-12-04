
from render_art import *
for theme in ('dark','light'):
 c=colors(theme); im,d=frame(720,390,c)
 d.rectangle((14,14,406,376),fill=c['bg']);d.line((407,14,407,376),fill=c['line'],width=2)
 label(d,(31,30),'ENGINEERING ARCHIVE',c['muted'],16)
 d.rectangle((31,73,38,95),fill=c['accent']); label(d,(49,73),'MECHATRONICS',c['accent'],18)
 d.text((27,111),'JANPA',font=f(69,'Black'),fill=c['ink']); d.text((27,178),'NGUYEN',font=f(69,'Black'),fill=c['ink'])
 d.text((30,271),'Design with intent.',font=f(26),fill=c['ink']);d.text((30,302),'Build with precision.',font=f(26),fill=c['ink'])
 label(d,(30,348),'@JANPA-NGUYEN',c['muted'],17)
 cx,cy=560,190;d.ellipse((cx-139,cy-139,cx+139,cy+139),outline=c['line'],width=1)
 m=recolor(252,c['ink']); im.paste(m,(cx-m.width//2,cy-m.height//2),m)
 im.save(A/f'header-{theme}-mobile.png',optimize=True)
 # A tighter mobile crop of project card, containing only essential information.
 im,d=frame(720,280,c); d.rectangle((14,14,393,266),fill=c['bg']);d.line((393,14,393,266),fill=c['line'],width=2)
 label(d,(28,34),'SELECTED WORK / 01',c['accent'],16)
 d.text((26,73),'UAV / NO GPS',font=f(41,'Black'),fill=c['ink']);d.text((28,135),'UAV_NO-GPS_Project',font=f(24,'Bold'),fill=c['ink']); label(d,(28,202),'PYTHON / PUBLIC REPO',c['muted'],16)
 cx,cy=554,130
 for x,y in [(cx-63,cy-55),(cx+63,cy-55),(cx-63,cy+55),(cx+63,cy+55)]:
  d.line((cx,cy,x,y),fill=c['ink'],width=4);d.ellipse((x-24,y-24,x+24,y+24),outline=c['accent'],width=2);d.ellipse((x-4,y-4,x+4,y+4),fill=c['ink'])
 d.rounded_rectangle((cx-25,cy-32,cx+25,cy+32),radius=8,fill=c['panel'],outline=c['ink'],width=2)
 label(d,(422,235),'CONCEPT ONLY',c['muted'],16)
 im.save(A/f'project-{theme}-mobile.png',optimize=True)
