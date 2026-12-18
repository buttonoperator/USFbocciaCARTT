"""Builds docs/wiring.html. Run: python3 tools/make_wiring.py"""
from pathlib import Path
G,R,B,Y,P,O='var(--grn)','var(--red)','var(--blue)','var(--yel)','var(--pur)','var(--org)'
o=[]
def a(s):o.append(s)
def T(x,y,s,sz=15,anc='start',w=400,c='var(--ink)'):a(f'<text x="{x}" y="{y}" font-size="{sz}" text-anchor="{anc}" font-weight="{w}" fill="{c}">{s}</text>')
def box(x,y,w,h,f='var(--panel)'):a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{f}" stroke="var(--ink)" stroke-width="1.6"/>')
def W(pts,c,w=2.6):a('<path d="M'+'L'.join(f'{x} {y}' for x,y in pts)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>')
def dot(x,y,c):a(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{c}"/>')
TC={'5V':'var(--red)','3V3':'var(--org)','GND':'var(--ink)'}
def tag(x,y,s):
    w=42;a(f'<rect x="{x}" y="{y-11}" width="{w}" height="22" rx="4" fill="{TC[s]}"/>');T(x+w/2,y+5,s,13.5,'middle',700,'var(--bg)')
def resv(x,y1,y2,lab,c='var(--ink)',side=1):
    m=(y1+y2)/2;W([(x,y1),(x,m-16)],c,2);W([(x,m+16),(x,y2)],c,2);a(f'<rect x="{x-6}" y="{m-16}" width="12" height="32" fill="var(--bg)" stroke="{c}" stroke-width="2"/>')
    T(x+12*side,m+5,lab,13.5,'start' if side>0 else 'end')
def resh(x1,x2,y,lab,c='var(--ink)',dy=-13):
    m=(x1+x2)/2;W([(x1,y),(m-20,y)],c,2);W([(m+20,y),(x2,y)],c,2);a(f'<rect x="{m-20}" y="{y-6}" width="40" height="12" fill="var(--bg)" stroke="{c}" stroke-width="2"/>');T(m,y+dy,lab,13.5,'middle')
# ---------- main diagram
PX,PW,Y0,S=610,190,150,38
L=['GP0','GP1','GND','GP2','GP3','GP4','GP5','GND','GP6','GP7','GP8','GP9','GND','GP10','GP11','GP12','GP13','GND','GP14','GP15']
Rr=['VBUS','VSYS','GND','3V3_EN','3V3 OUT','ADC_VREF','GP28','GND','GP27','GP26','RUN','GP22','GND','GP21','GP20','GP19','GP18','GND','GP17','GP16']
box(PX,Y0-40,PW,S*19+80);box(PX+65,Y0-62,60,34,'var(--bg)');T(PX+95,Y0-40,'USB',13.5,'middle')
T(PX+PW/2,Y0+360,'U1',22,'middle',800);T(PX+PW/2,Y0+384,'Pico H',15,'middle')
used={4,5,6,7,9,10,21,22,24,25,26,27,36,38,40}
for i in range(20):
    y=Y0+i*S
    for n,nm,x,anc,tx,nx,na in((i+1,L[i],PX,'start',PX+12,PX-7,'end'),(40-i,Rr[i],PX+PW,'end',PX+PW-12,PX+PW+7,'start')):
        u=n in used;a(f'<circle cx="{x}" cy="{y}" r="{5 if u else 3.5}" fill="{"var(--ink)" if u else "var(--soft)"}"/>');T(tx,y+5,nm,14,anc,700 if u else 400,'var(--ink)' if u else 'var(--soft)')
        if u:T(nx,y-6,n,13,na,400,'var(--soft)')
ly=lambda n:Y0+(n-1)*S
ry=lambda n:Y0+(40-n)*S
cols=[G,B,P,O]
for i,(ref,nm,pin,lane,note) in enumerate([('BB1','Start beam',4,470,'On ramp clip'),('BB2','Exit beam, 50 mm',5,500,'Emitter on left side'),('BB3','Exit beam, 150 mm',6,470,'Emitter on right side'),('BB4','End beam, sliding',7,500,'Slides 600 to 1,900 mm')]):
    y=70+i*138;box(20,y,300,116);T(34,y+24,f'{ref}  {nm}',16,w=800);T(34,y+44,note,13.5,c='var(--soft)')
    T(34,y+72,'Emitter',14);tag(100,y+67,'5V');tag(148,y+67,'GND')
    T(34,y+100,'Receiver',14);tag(100,y+95,'5V');tag(148,y+95,'GND');T(306,y+100,'white',13.5,'end')
    sy=y+95;W([(320,sy),(lane,sy),(lane,ly(pin)),(PX,ly(pin))],cols[i])
    dot(365,sy,cols[i]);resv(365,sy-58,sy,'4.7k');tag(344,sy-66,'3V3')
y=640;box(20,y,300,250);T(34,y+24,'Lane receiver board',16,w=800);T(34,y+44,'Mounted behind the backstop',13.5,c='var(--soft)')
T(34,y+76,'PD1  left photodiode',14);T(34,y+146,'PD2  right photodiode',14);T(34,y+200,'U2  LM393N comparator',14)
T(306,y+90,'OUT A',13.5,'end');T(306,y+160,'OUT B',13.5,'end')
tag(34,y+226,'5V');tag(82,y+226,'3V3');tag(130,y+226,'GND')
for yy,pin,ln,c in((y+85,9,530,Y),(y+155,10,560,R)):W([(320,yy),(ln,yy),(ln,ly(pin)),(PX,ly(pin))],c)
T(332,y+78,'left lane',13.5);T(332,y+148,'right lane',13.5);T(34,y+244+26,'Circuit drawn below. 4.7k pull-ups are on this board.',13.5,c='var(--soft)')
# right: power
for n,t in((40,'5V'),(38,'GND'),(36,'3V3')):W([(PX+PW,ry(n)),(850,ry(n))],TC[t]);tag(850,ry(n),t)
T(902,ry(40)+5,'5 V from USB: beams, lasers, HX711, LM393',14);T(902,ry(38)+5,'Common ground for every part',14);T(902,ry(36)+5,'3.3 V: pull-ups, photodiodes, HX711 logic',14)
a(f'<rect x="850" y="{ry(40)+14}" width="0" height="0"/>')
BX=1010
box(BX,400,350,62);T(BX+14,424,'SW1  Arm button',16,w=800);T(BX+14,446,'Other side to',14);tag(BX+106,441,'GND');W([(PX+PW,ry(27)),(830,ry(27)),(830,431),(BX,431)],P)
box(BX,484,350,72);T(BX+14,508,'LED1  Camera sync light',16,w=800);T(BX+14,534,'330 Ω in series, cathode to',14);tag(BX+196,529,'GND');W([(PX+PW,ry(26)),(850,ry(26)),(850,520),(BX,520)],Y)
ys=[]
for k,(i,pin,y,ln,c) in enumerate([(3,25,580,870,O),(2,24,704,890,B),(1,22,828,945,G)]):
    box(BX,y,350,106);T(BX+14,y+24,f'U{i+2}  HX711 amplifier {i}',16,w=800)
    T(BX+14,y+50,'DT',14,w=700);T(BX+14,y+80,'SCK',14,w=700)
    T(BX+64,y+50,'VCC',13.5);tag(BX+98,y+45,'5V');T(BX+64,y+80,'VDD',13.5);tag(BX+98,y+75,'3V3');T(BX+150,y+50,'GND',13.5);tag(BX+186,y+45,'GND')
    T(BX+150,y+80,f'LC{i}: red, blk, wht, grn',13.5)
    W([(PX+PW,ry(pin)),(ln,ry(pin)),(ln,y+45),(BX,y+45)],c);ys.append(y+75)
W([(PX+PW,ry(21)),(915,ry(21))],R);W([(915,ys[0]),(915,ys[2])],R);dot(915,ry(21),R)
for yy in ys:W([(915,yy),(BX,yy)],R)
dot(915,ys[1],R)
# lasers
box(560,985,470,104);T(574,1010,'LD1, LD2  Lane lasers, 1 mW',16,w=800);T(574,1042,'Positive leads, through switch SW2, to',14);tag(840,1037,'5V');T(574,1074,'Negative leads to',14);tag(722,1069,'GND')
T(20,1010,'How to read this',16,w=800)
for i,t in enumerate(['Tags with the same name are joined: 5V, 3V3, GND.','Crossing wires join only where there is a dot.','Small numbers are the Pico physical pin numbers.']):T(20,1034+i*22,t,14)
main=f'<svg viewBox="0 50 1380 1060" style="width:100%;min-width:1080px" role="img" aria-label="Wiring diagram">{"".join(o)}</svg>'
# ---------- receiver channel
o.clear()
tag(99,40,'3V3');W([(120,51),(120,84)],'var(--ink)',2)
a('<path d="M104 116H136L120 84Z" fill="var(--bg)" stroke="var(--ink)" stroke-width="2"/><path d="M104 84H136" stroke="var(--ink)" stroke-width="2.5"/><path d="M60 78l24 12m-9 -1l9 1l-5 -8M60 98l24 12m-9 -1l9 1l-5 -8" stroke="var(--red)" stroke-width="2" fill="none"/>')
T(148,96,'PD1  BPW34',14,w=700);T(148,114,'cathode to 3V3',13.5);T(52,72,'laser',13.5,'end',c='var(--red)')
W([(120,116),(120,190)],'var(--ink)',2);dot(120,170,'var(--ink)');resv(120,170,270,'R1 10k');tag(99,282,'GND')
W([(120,170),(420,170)],'var(--ink)',2);dot(330,170,'var(--ink)')
a('<path d="M420 140V250L530 195Z" fill="var(--panel)" stroke="var(--ink)" stroke-width="2"/>');T(430,176,'+',18,w=700);T(430,230,'−',18,w=700);T(448,201,'U2A',14,w=700)
T(414,164,'3',13,'end',c='var(--soft)');T(414,216,'2',13,'end',c='var(--soft)');T(536,188,'1',13,c='var(--soft)')
W([(420,222),(290,222),(290,300)],'var(--ink)',2)
tag(349,300-11+0,'3V3') if 0 else None
tag(219,250,'3V3') if 0 else None
a('<rect x="284" y="300" width="0" height="0"/>')
W([(225,312),(245,312)],'var(--ink)',2);a('<rect x="245" y="304" width="90" height="16" fill="var(--bg)" stroke="var(--ink)" stroke-width="2"/><path d="M290 300l-5 -9h10z" fill="var(--ink)"/>');W([(335,312),(355,312)],'var(--ink)',2);tag(183,312,'3V3');tag(355,312,'GND');T(290,342,'RV1 10k trimmer, start at 1.0 V',13.5,'middle')
W([(530,195),(720,195)],Y);dot(580,195,Y);dot(640,195,Y);resv(640,90,195,'R3 4.7k');tag(619,79,'3V3')
W([(330,170),(330,60)],'var(--ink)',2);resh(330,580,60,'R2 220k, stops chatter');W([(580,60),(580,195)],'var(--ink)',2)
T(728,200,'to GP6 (left)',15,w=700);T(728,222,'High: light. Low: ball in beam.',13.5)
T(470,276,'Pin 8 to',13.5);tag(526,271,'5V');T(470,302,'Pin 4 to',13.5);tag(526,297,'GND')
chan=f'<svg viewBox="0 0 960 365" style="width:100%;min-width:760px" role="img" aria-label="Lane receiver circuit, left channel">{"".join(o)}</svg>'
pins=[('4','GP2','BB1 start beam','Goes high at release, because the waiting ball blocks it'),('5','GP3','BB2 exit beam, 50 mm','Goes low when the ball arrives'),('6','GP4','BB3 exit beam, 150 mm','Goes low when the ball arrives'),('7','GP5','BB4 end beam','Goes low when the ball arrives'),('9','GP6','Left lane receiver','Goes low if the ball strays left'),('10','GP7','Right lane receiver','Goes low if the ball strays right'),('21','GP16','Clock for all three HX711','Output'),('22','GP17','HX711 1 data','Input'),('24','GP18','HX711 2 data','Input'),('25','GP19','HX711 3 data','Input'),('26','GP20','Camera sync light','On at release'),('27','GP21','Arm button','Input, internal pull-up'),('36','3V3 OUT','3.3 V supply',''),('38','GND','Ground',''),('40','VBUS','5 V supply from USB','')]
cab=[('Start beam','5V, GND, signal','1.5 m'),('Exit beams','5V, GND, 2 signals','1.5 m'),('End beam','5V, GND, signal. Plug at the carriage, slack for travel','4 m'),('Lane receiver board','5V, 3V3, GND, 2 signals','3.5 m'),('Lane lasers','Switched 5V, GND','1.5 m'),('Balance tray','5V, 3V3, GND, clock, 3 data','1 m'),('Camera sync light','Signal, GND','1.5 m')]
pw=[('4 beam emitters at 20 mA',80),('2 lasers at 40 mA',80),('Pico, allowance',50),('3 HX711 with load cells',18),('LM393 and sync light',7)]
tr=lambda rows,h:'<table class="stack"><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table>'
tot=sum(v for _,v in pw)
bars=''.join(f'<div class="bar"><span>{n}</span><b>{v} mA</b><i style="width:{v/80*100:.0f}%"></i></div>' for n,v in pw)
html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Boccia test rig wiring</title>
<meta name="claude:search" content="Wiring diagram for a boccia ball test rig: a Raspberry Pi Pico H connected to four break-beam sensors, two lane laser receivers, three load cell amplifiers, a sync light and a button. Includes the receiver circuit, pin table, cable list, power budget and first power-up checks. A schematic reference page in court green.">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0c1512);--ink:light-dark(#10201a,#eef5f1);--soft:light-dark(#50625a,#a9bbb2);--line:light-dark(#cfdbd5,#2c3d35);--panel:light-dark(#f1f6f3,#14211c);--court:light-dark(#0b6e4c,#0a5a3f);--red:light-dark(#c8202b,#ff7f83);--blue:light-dark(#1b5fd0,#7fb2ff);--grn:light-dark(#0f8a55,#45cf93);--yel:light-dark(#a87900,#ffd84a);--pur:light-dark(#8a35b5,#d69bf2);--org:light-dark(#c45500,#ffab5e)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Figtree,system-ui,sans-serif;overflow-x:clip}}
h1,h2{{line-height:1.1;margin:0 0 .4em;font-weight:800}}h1{{font-size:clamp(26px,4vw,36px);margin:0}}h2{{font-size:clamp(22px,3vw,28px)}}p{{margin:.4em 0 1em;max-width:68ch}}
header{{background:var(--court);color:#fff;padding:18px max(4vw,16px)}}header p{{margin:.3em 0 0}}.in{{max-width:1240px;margin:auto}}
.band{{padding:clamp(22px,3.5vw,44px) max(4vw,16px)}}.alt{{background:var(--panel)}}.scroll{{overflow-x:auto}}svg{{display:block;font-family:Figtree,system-ui,sans-serif}}
table{{border-collapse:collapse;width:100%}}th,td{{text-align:left;padding:8px 14px 8px 0;border-bottom:1px solid var(--line);vertical-align:top}}
.two{{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:40px}}li{{margin:.5em 0}}ol,ul{{padding-left:1.3em;margin:0}}
.bar{{display:grid;grid-template-columns:1fr auto;margin:.6em 0}}.bar i{{grid-column:1/-1;height:10px;background:var(--court);border-radius:3px}}
@media(max-width:760px){{.two{{grid-template-columns:minmax(0,1fr)}}}}
@media(max-width:600px){{.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}}.stack td{{border:0;padding:2px 0}}.stack td:first-child{{font-weight:800}}.stack td:empty{{display:none}}}}
</style><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;700;800&display=swap"></head><body>
<header><div class="in"><h1>Boccia test rig wiring</h1><p>Draft for review. The circuit has not been built or tested.</p></div></header>
<section class="band"><div class="in"><div class="scroll">{main}</div></div></section>
<section class="band alt"><div class="in"><h2>Lane receiver circuit</h2><p>Left channel shown. The right channel is the same, using PD2 and the other half of U2: pin 5 (+), pin 6 (−), output pin 7 to GP7.</p><div class="scroll">{chan}</div></div></section>
<section class="band"><div class="in two"><div><h2>Pin assignments</h2>{tr(pins,['Pin','Name','Connects to','Behavior'])}</div>
<div><h2>Cables</h2>{tr(cab,['Run to','Wires','Length'])}<p style="margin-top:.8em">Lengths are estimated from the layout model, with slack. Measure before cutting.</p>
<h2 style="margin-top:1.2em">5 V load: about {tot} mA</h2>{bars}<p>A standard USB 2.0 port supplies 500 mA, so no separate supply is needed.</p></div></div></section>
<section class="band alt"><div class="in two"><div><h2>First power-up, in this order</h2><ol>
<li>With nothing but the Pico connected, confirm 5 V on pin 40 and 3.3 V on pin 36.</li>
<li>Check for shorts between 5V, 3V3 and GND before connecting any sensor.</li>
<li>Connect one beam at a time. Its input should read high when clear and low when blocked.</li>
<li>Aim each laser at low height with nobody in line. Measure the voltage across R1 with the beam on, then blocked.</li>
<li>Set RV1 halfway between those two readings, under the gym lights you will use.</li>
<li>Before every roll, require the lane, exit and end inputs to be high, and the start input to be low.</li></ol></div>
<div><h2>Rules that prevent damage</h2><ul>
<li>Never pull a Pico input up to 5 V. Its pins are 3.3 V only. Every pull-up here goes to 3V3.</li>
<li>On the HX711 board, VCC is 5 V and VDD is 3.3 V. Swapping them puts 5 V on the Pico.</li>
<li>Confirm the laser label reads Class 2 before use near seated athletes. SW2 must cut both lasers.</li>
<li>Put the two exit emitters on opposite sides of the pad so one cannot light the other's receiver.</li>
<li>Fit 0.1 µF across the supply at U2 and each HX711, and 100 µF across 5V where it enters the board.</li>
<li>The sync light is accurate to one video frame, about 4 ms at 240 fps. Use the beams for timing.</li></ul></div></div></section></body></html>'''
open(Path(__file__).resolve().parent.parent/'docs'/'wiring.html','w',encoding='utf-8').write(html)
