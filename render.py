from PIL import Image, ImageDraw, ImageFilter
import math, os, random

W,H,FPS,SECONDS = 960,540,12,8
OUT="output"
os.makedirs(OUT, exist_ok=True)
random.seed(7)

def polygon(d, pts, fill, outline="#171321", width=4):
    d.polygon(pts, fill=fill)
    if outline: d.line(pts+[pts[0]], fill=outline, width=width, joint="curve")

def line(d, pts, fill, width=5):
    d.line(pts, fill=fill, width=width, joint="curve")

def aura(img, x, y, color, radius, strength=100):
    layer=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(layer)
    d.ellipse((x-radius,y-radius,x+radius,y+radius),fill=(*color,strength))
    layer=layer.filter(ImageFilter.GaussianBlur(radius*.55))
    img.alpha_composite(layer)

def goku(d, x, y, s, pose, glow=0):
    # Original vector interpretation: orange gi, blue undershirt, iconic upright black spikes.
    # Pose changes from approach to strike and final clash.
    lean = -18 if pose in ("dash","punch") else 0
    if pose=="block": lean=12
    # legs
    if pose=="dash":
        line(d,[(x-8*s,y+95*s),(x-48*s,y+142*s),(x-95*s,y+145*s)],"#173d91",int(15*s))
        line(d,[(x+12*s,y+95*s),(x+58*s,y+120*s),(x+95*s,y+112*s)],"#173d91",int(15*s))
    else:
        line(d,[(x-8*s,y+92*s),(x-25*s,y+145*s),(x-44*s,y+148*s)],"#173d91",int(15*s))
        line(d,[(x+12*s,y+92*s),(x+30*s,y+145*s),(x+48*s,y+148*s)],"#173d91",int(15*s))
    # boots
    d.ellipse((x-60*s,y+137*s,x-22*s,y+157*s),fill="#df4d20",outline="#172044",width=max(2,int(3*s)))
    d.ellipse((x+20*s,y+137*s,x+60*s,y+157*s),fill="#df4d20",outline="#172044",width=max(2,int(3*s)))
    # torso and gi
    polygon(d,[(x-35*s,y+12*s),(x+30*s,y+8*s),(x+42*s,y+95*s),(x-30*s,y+100*s)],"#ef7927")
    polygon(d,[(x-12*s,y+10*s),(x+13*s,y+10*s),(x+8*s,y+86*s),(x-8*s,y+86*s)],"#194f9e")
    line(d,[(x-28*s,y+57*s),(x+29*s,y+57*s)],"#f6c34c",int(5*s))
    # arms
    if pose=="punch":
        line(d,[(x+27*s,y+30*s),(x+70*s,y+20*s),(x+125*s,y+12*s)],"#ef7927",int(17*s))
        d.ellipse((x+112*s,y-1*s,x+139*s,y+25*s),fill="#f0c29a",outline="#171321",width=3)
        line(d,[(x-28*s,y+30*s),(x-53*s,y+62*s)],"#ef7927",int(15*s))
    elif pose=="block":
        line(d,[(x+27*s,y+30*s),(x+60*s,y-4*s),(x+82*s,y-35*s)],"#ef7927",int(16*s))
        d.ellipse((x+68*s,y-47*s,x+96*s,y-20*s),fill="#f0c29a",outline="#171321",width=3)
        line(d,[(x-25*s,y+35*s),(x-50*s,y+55*s)],"#ef7927",int(15*s))
    else:
        line(d,[(x-28*s,y+30*s),(x-56*s,y+48*s)],"#ef7927",int(15*s))
        line(d,[(x+28*s,y+30*s),(x+54*s,y+49*s)],"#ef7927",int(15*s))
    # neck and face
    d.rectangle((x-11*s,y-17*s,x+12*s,y+10*s),fill="#efbd91")
    d.ellipse((x-28*s,y-55*s,x+28*s,y+5*s),fill="#f0c39a",outline="#171321",width=max(2,int(3*s)))
    # hair spikes
    polygon(d,[(x-24*s,y-30*s),(x-55*s,y-57*s),(x-33*s,y-55*s),(x-48*s,y-88*s),(x-12*s,y-63*s),(x-4*s,y-103*s),(x+10*s,y-65*s),(x+40*s,y-91*s),(x+28*s,y-53*s),(x+55*s,y-62*s),(x+30*s,y-24*s)],"#15151c",width=max(2,int(3*s)))
    d.ellipse((x-16*s,y-26*s,x-10*s,y-20*s),fill="#171321")
    d.ellipse((x+9*s,y-26*s,x+15*s,y-20*s),fill="#171321")
    line(d,[(x-8*s,y-8*s),(x+8*s,y-8*s)],"#8a3c32",max(1,int(2*s)))

def meruem(d,x,y,s,pose):
    # Green armored chimera king silhouette, purple crest, long tail.
    if pose=="strike":
        line(d,[(x+22*s,y+72*s),(x+72*s,y+130*s),(x+112*s,y+108*s)],"#4eaa76",int(9*s))
        line(d,[(x-22*s,y+32*s),(x-60*s,y+4*s),(x-95*s,y+10*s)],"#4eaa76",int(13*s))
        line(d,[(x+22*s,y+32*s),(x+70*s,y+8*s),(x+108*s,y-4*s)],"#4eaa76",int(13*s))
    else:
        line(d,[(x+18*s,y+80*s),(x+58*s,y+120*s),(x+88*s,y+105*s)],"#4eaa76",int(9*s))
        line(d,[(x-22*s,y+35*s),(x-49*s,y+67*s)],"#4eaa76",int(13*s))
        line(d,[(x+22*s,y+35*s),(x+48*s,y+65*s)],"#4eaa76",int(13*s))
    line(d,[(x+12*s,y+90*s),(x+58*s,y+155*s),(x+110*s,y+170*s)],"#4eaa76",int(6*s))
    # legs and torso
    line(d,[(x-10*s,y+80*s),(x-20*s,y+145*s)],"#3b8e64",int(15*s))
    line(d,[(x+10*s,y+80*s),(x+28*s,y+145*s)],"#3b8e64",int(15*s))
    polygon(d,[(x-31*s,y+5*s),(x+29*s,y+5*s),(x+32*s,y+91*s),(x-30*s,y+91*s)],"#3b9a6d")
    polygon(d,[(x-28*s,y+13*s),(x-8*s,y+23*s),(x-17*s,y+63*s),(x-31*s,y+55*s)],"#b5d4a0",width=2)
    polygon(d,[(x+28*s,y+13*s),(x+8*s,y+23*s),(x+17*s,y+63*s),(x+31*s,y+55*s)],"#b5d4a0",width=2)
    d.ellipse((x-26*s,y-53*s,x+26*s,y+5*s),fill="#75b88a",outline="#17251e",width=3)
    polygon(d,[(x-23*s,y-39*s),(x-45*s,y-71*s),(x-8*s,y-58*s),(x+8*s,y-80*s),(x+30*s,y-45*s),(x+18*s,y-28*s)],"#7047a1",width=3)
    d.ellipse((x-15*s,y-26*s,x-7*s,y-18*s),fill="#b92335")
    d.ellipse((x+8*s,y-26*s,x+16*s,y-18*s),fill="#b92335")
    line(d,[(x-8*s,y-8*s),(x+8*s,y-8*s)],"#173a2b",2)

for frame in range(FPS*SECONDS):
    t=frame/FPS
    img=Image.new("RGBA",(W,H),(12,15,34,255))
    d=ImageDraw.Draw(img)
    # distant rocky arena / dramatic sky
    for i in range(9):
        yy=300+i*35
        line(d,[(0,yy),(W,yy-18)],(30+i*2,36+i*2,62+i*3),2)
    polygon(d,[(0,450),(125,340),(220,430),(350,330),(490,440),(620,350),(780,435),(900,345),(960,390),(960,540),(0,540)],"#202a40",outline=None)
    # speed streaks during approach
    if t<2.0 or 3.0<t<5.3:
        for j in range(13):
            yy=(j*47+frame*19)%500
            line(d,[(0,yy),(random.randint(100,380),yy-8)],"#394e72",2)
    # stage positions
    gx=250 + (min(t/2,1)*160 if t<2 else (0 if t<5.2 else 0))
    mx=710 - (min(max(t-2,0)/1.2,1)*110 if t<3.2 else 0)
    if t>=5.2:
        gx=390; mx=570
    if t<1.8:
        gx=150+int(t*100); mx=780
    elif t<3.0:
        gx=330; mx=700
    elif t<5.2:
        gx=360; mx=600
    else:
        gx=390; mx=570
    # glow / impact
    if 5.2<=t<=6.7:
        aura(img,480,240,(120,180,255),150,105)
    d=ImageDraw.Draw(img)
    gp="dash" if t<2 else ("punch" if 3.0<=t<5.2 else "block")
    mp="strike" if 3.0<=t<5.2 else "guard"
    goku(d,gx,315,1.0,gp)
    meruem(d,mx,315,1.0,mp)
    if 1.8<=t<3.0:
        d.ellipse((430,215,530,315),outline="#8bdcff",width=4)
        for a in range(0,360,45):
            r=65
            xx=480+math.cos(math.radians(a))*r; yy=265+math.sin(math.radians(a))*r
            line(d,[(xx,yy),(xx+math.cos(math.radians(a))*35,yy+math.sin(math.radians(a))*35)],"#9ee9ff",4)
    if 3.0<=t<5.2:
        for k in range(5):
            yy=235+k*18
            line(d,[(430,yy),(520,yy-12)],"#eaf7ff",3)
    if 5.2<=t<6.8:
        # expanding collision ring
        rr=25+(t-5.2)*125
        d.ellipse((480-rr,250-rr*.55,480+rr,250+rr*.55),outline="#d7f5ff",width=5)
        for a in range(0,360,30):
            r=80+(t-5.2)*100
            xx=480+math.cos(math.radians(a))*r; yy=250+math.sin(math.radians(a))*r*.55
            line(d,[(xx,yy),(xx+math.cos(math.radians(a))*28,yy+math.sin(math.radians(a))*20)],"#9edfff",3)
    if t>=6.8:
        d.text((W//2-175,70),"¿QUIÉN GANARÁ?",fill="#ffffff",stroke_width=2,stroke_fill="#101522")
        d.text((W//2-120,105),"GOKU  VS  MERUEM",fill="#ffe6a3",stroke_width=2,stroke_fill="#101522")
    # subtle frame flash at hit
    if 5.2<=t<5.35:
        img.alpha_composite(Image.new("RGBA",(W,H),(230,245,255,85)))
    img.convert("RGB").save(f"{OUT}/frame_{frame:04d}.png",quality=95)

print(f"Rendered {FPS*SECONDS} frames")
