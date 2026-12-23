"""Carcasa estilo MSX (Philips VG-8020) para Tides-Rider + USebio.
Coordenadas = STEP de la placa: origen en el centro, X derecha, Y hacia atras, Z=0 cara inferior del PCB.
Uso:  python carcasa.py            -> genera stl/ y carcasa_montada.step
"""
import math, os, sys
import cadquery as cq

# ---------------- PARAMETROS AJUSTABLES ----------------
INTERRUPTOR = False       # True si la placa lleva interruptor lateral (SW2)
USB_GAP   = 11.0          # separacion entre Tides-Rider y USebio (mm): MEDIR y ajustar
CART_W, CART_T = 113.5, 19.0   # hueco de cartucho (cartucho tipico 111 x 17)
HOLGURA   = 0.2           # holgura de placas insertables
PILOTO    = 2.7           # agujero para M3 roscado directamente en plastico
JOY_W, JOY_TOP = 33.6, 15.8    # hueco de cada joystick
FUENTE    = "Arial"
# -------------------------------------------------------
PCB_T = 1.51
XL, XR, YF, YB = -92.45, 97.0, -73.4, 73.4        # exterior
IXL, IXR, IYF, IYB = -89.55, 94.6, -70.5, 70.5    # interior
ZB, ZF = -7.4, -5.0                               # base: cara inferior / suelo
T = 2.4                                           # grosor del techo
K = math.tan(math.radians(2.5)); Z0 = 27.5        # techo en cuna
HOOD_Y, HOOD_Z, SPLIT = 20.4, 38.0, -43.0         # franja trasera
SLOT_X, SLOT_Y = 26.5, (33.15, 58.55)
H_FL, H_FR, H_RR = (-82.55,-63.5), (82.55,-63.5), (82.55,63.5)
H_ML = (-76.58,-6.73); H_SL = [(-20.26,33.15),(-20.26,58.55)]
SIDE = [(93.2,-60),(93.2,60)]
USB_Z = PCB_T + USB_GAP                           # cara inferior USebio
deck = lambda y: Z0 + (y-YF)*K

def box(x0,x1,y0,y1,z0,z1): return cq.Workplane("XY").box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def cyl(p,d,z0,z1): return cq.Workplane("XY").circle(d/2).extrude(z1-z0).translate((p[0],p[1],z0))
def rbox(x0,x1,y0,y1,z0,z1,r): return box(x0,x1,y0,y1,z0,z1).edges("|Z").fillet(r)
def under(dz=0, lo=-60):      # semiespacio por debajo del plano del techo desplazado dz
    return (cq.Workplane("YZ").polyline([(-120,lo),(120,lo),(120,deck(120)+dz),(-120,deck(-120)+dz)]).close().extrude(300).translate((-150,0,0)))
def txt(s,size,x,y,halign="center",kind="bold"):
    return cq.Workplane("XY").text(s,size,60,font=FUENTE,kind=kind,halign=halign,valign="center").translate((x,y,0))
def ftxt(s,size,x,z,y,d): # grabado en cara frontal
    return cq.Workplane("XZ",origin=(x,y+d,z)).text(s,size,d+1,font=FUENTE,kind="bold")
def rtxt(s,size,x,z,y,d): # grabado en cara trasera
    return cq.Workplane(cq.Plane((x,y-d,z),(-1,0,0),(0,1,0))).text(s,size,d+1,font=FUENTE,kind="bold")
def union(l):
    r=l[0]
    for s in l[1:]: r=r.union(s)
    return r

# ventanas con placa insertable: (eje, a0, a1, ztop)  a = X o Y del cajeado
WIN = dict(trasera=("yb",-88.7,-28.0,18.0), interruptor=("xl",37.8,59.0,12.0),
           sd=("xl",-34.5,-9.0,13.0), usb=("yf",-82.0,-56.5,24.4))
if not INTERRUPTOR: del WIN["interruptor"]
LIP, POCK = 1.1, 1.8
def wbox(n, grow=0., depth=(0,POCK), z=(0,None), top=0.):
    s,a0,a1,zt=WIN[n]; a0-=grow; a1+=grow; z1=(zt+top) if z[1] is None else z[1]
    if s=="yb": return box(a0,a1,IYB+depth[0],IYB+depth[1],z[0],z1)
    if s=="yf": return box(a0,a1,IYF-depth[1],IYF-depth[0],z[0],z1)
    return box(IXL-depth[1],IXL-depth[0],a0,a1,z[0],z1)

def make_base():
    b = rbox(XL,XR,YF,YB,ZB,0,5).faces("<Z").edges().chamfer(1.8)
    b = b.cut(rbox(IXL,IXR,IYF,IYB,ZF,1,2.1))
    # lengueta perimetral
    tg = rbox(IXL-1.1,IXR+1.0,IYF-1.1,IYB+1.1,-1,1.4,3.2).cut(rbox(IXL,IXR,IYF,IYB,-2,3,2.1))
    for n in WIN: tg = tg.cut(wbox(n,grow=.5,depth=(-1,4),z=(0,5)))
    tg = tg.cut(box(3.5,75.2,-80,-69,0,5))
    for p in SIDE: tg = tg.cut(box(88,99,p[1]-4.5,p[1]+4.5,0,5))
    b = b.union(tg)
    for n in WIN:   # labio que sujeta cada placa por abajo
        b = b.union(wbox(n,grow=-1.8,depth=(POCK+.05,POCK+LIP),z=(-1,1.4)))
    for p,d in [(H_FL,8),(H_FR,8),(H_ML,6),(H_RR,7.5)]+[(p,8) for p in H_SL]+[(p,7.6) for p in SIDE]:
        b = b.union(cyl(p,d,ZF-.5,0))
    for p in [H_FL,H_FR,H_ML]+SIDE: b = b.union(cyl(p,10,ZF-.5,-2.6))   # zocalo alrededor del avellanado
    for p in [(-86,66.3),(78,46),(-9,46),(0,-66.5)]: b = b.union(cyl(p,4.5,ZF-.5,0))
    b = b.intersect(rbox(XL,XR,YF,YB,ZB,5,5))
    b = b.cut(union([box(x0,x1,y-1.2,y+1.2,ZB-1,ZF+.01) for y in range(-44,24,6) for x0,x1 in [(-64,-30),(-12,22),(28,70)]]))
    for p in [H_FL,H_FR,H_ML]+SIDE:
        b = b.cut(cyl(p,3.4,ZB-1,1)).cut(cyl(p,6.2 if p!=H_ML else 6.2,ZB-1,ZB+3))
    for p in [H_RR]+H_SL: b = b.cut(cyl(p,PILOTO,ZB+1,1))
    for x in (-72,78):
        for y in (-56,56): b = b.cut(cyl((x,y),10.4,ZB-1,ZB+.8))   # patas de goma 10 mm
    return b

PEG = {"plata":[(-84,29),(-84,62),(-50,29),(-50,62)], "negra":[(-38,29),(-38,62),(90,29),(90,46)]}
LEDS = [(80.5,18.4),(80.5,-5.33)]; RST=(-80.9,-27.18)
def make_lid():
    l = rbox(XL,XR,YF,YB,0,60,5).intersect(under())
    l = l.cut(rbox(IXL,IXR,IYF,IYB,-1,60,2.1).intersect(under(-T)))
    bos = [cyl(p,7.6,0,40) for p in SIDE]+[cyl(H_FR,7,PCB_T+.1,40),cyl(H_ML,6,PCB_T+.1,40),cyl(H_FL,7,USB_Z+PCB_T+.1,40)]
    bos += [cyl(p,5.6,9,40) for p in LEDS]
    x,y=RST; bos.append(box(x-6.4,x+6.4,y-6.4,y+6.4,deck(y)-T-8,40))
    l = l.union(union(bos).intersect(under(-1)))
    for p in SIDE+[H_FR,H_ML]: l = l.cut(cyl(p,PILOTO,-1,14))
    l = l.cut(cyl(H_FL,PILOTO,10,24))
    for p in LEDS: l = l.cut(cyl(p,3.3,0,60))
    l = l.cut(box(x-5,x+5,y-5,y+5,5,60))
    # rebaje de lengueta y ventanas
    l = l.cut(rbox(IXL-1.3,IXR+1.2,IYF-1.3,IYB+1.3,-1,1.6,3.3).cut(union([cyl(p,7.6,-2,3) for p in SIDE])))
    for n in WIN:
        l = l.cut(wbox(n,depth=(-.5,POCK),z=(-1,None)))
        l = l.cut(wbox(n,grow=-1.5,depth=(0,5),z=(-1,None),top=-1.2))
    # joysticks
    for cx in (21.09,57.54): l = l.cut(box(cx-JOY_W/2,cx+JOY_W/2,-80,-69,-1,JOY_TOP))
    l = l.cut(box(2,76.6,-80,YF+1.2,-1,18.4))
    l = l.cut(ftxt("JOY 2",3.2,21.09,21.2,YF,.5)).cut(ftxt("JOY 1",3.2,57.54,21.2,YF,.5))
    # rejilla estilo Sony
    l = l.cut(union([box(a,c,yy-1.2,yy+1.2,10,60) for yy in range(-25,16,5) for a,c in [(-65,-22),(-18,25),(29,72)]]))
    # hueco de slots y anclajes de la franja
    l = l.cut(box(-32.4,85.4,21.8,70.1,15,60))
    for p in PEG["plata"]+PEG["negra"]: l = l.cut(cyl(p,7.2,15,60))
    ink = union([box(-65,90,-33.2,-31.4,0,60), txt("MSX2+",9,90,-42,"right"),
                 txt("RESET",2.8,-80.9,-36.5), txt("POWER",2.4,86.5,14.3), txt("TURBO",2.4,86.5,-9.6)])
    ink = ink.intersect(under()).cut(under(-.6))
    return l.cut(ink), ink

def make_hood():
    h = rbox(XL,XR,HOOD_Y,YB,10,HOOD_Z,5)
    h = h.union(box(XL,XR,HOOD_Y,HOOD_Y+10,10,HOOD_Z)).faces(">Z").edges().chamfer(1.4)
    out={}
    for n,a,b in (("plata",XL-1,SPLIT-.1),("negra",SPLIT+.1,XR+1)):
        q = h.intersect(box(a,b,0,90,0,60)).cut(under())
        q = q.union(union([cyl(p,6.8,20,HOOD_Z-1) for p in PEG[n]]).cut(under(-T+.3)))
        if n=="negra":
            for sy in SLOT_Y:
                w,t=CART_W/2,CART_T/2
                q = q.union(box(SLOT_X-w-1.6,SLOT_X+w+1.6,sy-t-1.5,sy+t+1.5,20,HOOD_Z-1))
            for sy in SLOT_Y:
                q = q.cut(box(SLOT_X-w,SLOT_X+w,sy-t,sy+t,0,60))
                q = q.cut(cq.Workplane("XY",origin=(SLOT_X,sy,HOOD_Z-1)).rect(2*w,2*t).workplane(offset=1.01).rect(2*w+2,2*t+2).loft())
        for p in PEG[n]: q = q.cut(cyl(p,2.6,0,HOOD_Z-1))
        out[n]=q
    slab = box(-200,200,-200,200,HOOD_Z-.6,HOOD_Z)
    ip = union([txt("TIDES RIDER",5.4,-67.8,60), box(-88,-47.6,53.6,54.4,0,60), txt("MSX2+ TURBO COMPUTER",2.6,-67.8,49.5)]).intersect(slab)
    ir = union([txt("1",6,90.7,SLOT_Y[0]), txt("2",6,90.7,SLOT_Y[1]), box(-40.5,-39,24,70,0,60), box(-37.8,-36.3,24,70,0,60)]).intersect(slab)
    return out["plata"].cut(ip), ip, out["negra"].cut(ir), ir

def plate(n):       # 2.2 mm de grosor: queda atrapada entre el PCB y el labio de la tapa
    return wbox(n,grow=-HOLGURA,depth=(-.45,POCK-.1),z=(.1,None),top=-HOLGURA)
def make_plates():
    P={}
    r=plate("trasera")
    r=r.cut(box(-85.95,-76.35,60,80,1.4,13.6)).cut(box(-59.05-15.9,-59.05+15.9,60,80,1.4,14.9))
    r=r.cut(cq.Workplane("XZ",origin=(-35.73,80,8)).circle(4.6).extrude(20))
    P["placa_trasera"]=r
    if INTERRUPTOR: P["placa_interruptor"]=plate("interruptor").cut(box(-99,-80,39.9,56.9,1.3,8.6))
    P["placa_sd"]=plate("sd").cut(box(-99,-80,-30.5,-13,1.3,10))
    P["placa_sd_ciega"]=plate("sd")
    zc=USB_Z+5.65
    P["placa_usb"]=plate("usb").cut(box(-69.22-8.1,-69.22+8.1,-80,-60,zc-4.9,zc+4.7)).cut(ftxt("USB",4,-69.22,7,IYF-POCK+.1,.6))
    return P
def make_small():
    S={}; x,y=RST; zt=deck(y)+1.8; zc=deck(y)-T-8
    S["tecla_reset"]=(box(x-4.7,x+4.7,y-4.7,y+4.7,zc-1,zt).edges("|Z").fillet(1).faces(">Z").edges().chamfer(.6)
        .union(box(x-6.2,x+6.2,y-6.2,y+6.2,zc-1.5,zc-.3)).union(cyl((x,y),5,6.2,zc)))
    S["separador_usebio"]=cyl(H_FL,6.5,PCB_T,USB_Z).cut(cyl(H_FL,3.4,0,40))
    for i,(p,n) in enumerate(zip(LEDS,("power","turbo"))): S["guia_luz_"+n]=cyl(p,3.0,3.2,deck(p[1])-.1)
    w,t=CART_W/2-.25,CART_T/2-.25; sy=SLOT_Y[0]
    c=box(SLOT_X-w-2,SLOT_X+w+2,sy-t-1.6,sy+t+1.6,HOOD_Z,HOOD_Z+1.8).edges("|Z").fillet(1.5).faces(">Z").edges().chamfer(.6)
    c=c.union(box(SLOT_X-w,SLOT_X+w,sy-t,sy+t,HOOD_Z-6,HOOD_Z+.1).cut(box(SLOT_X-w+1.6,SLOT_X+w-1.6,sy-t+1.6,sy+t-1.6,0,HOOD_Z)))
    S["tapa_slot_x2"]=c
    return S

def build(which=None):
    P={}
    if which in (None,"base"): P["base"]=make_base()
    if which in (None,"tapa"): P["tapa"],P["tapa_inserto_rojo"]=make_lid()
    if which in (None,"franja"): P["franja_plata"],P["franja_plata_inserto_negro"],P["franja_negra"],P["franja_negra_inserto_rojo"]=make_hood()
    if which in (None,"peq"): P.update(make_plates()); P.update(make_small())
    return P

def orient(n,s):    # orientacion de impresion, sin soportes
    if n.startswith("tapa_slot"): s=s.rotate((0,0,0),(1,0,0),180)
    elif n.startswith("tapa"): s=s.rotate((0,0,0),(1,0,0),180-2.5)
    elif n.startswith("franja"): s=s.rotate((0,0,0),(1,0,0),180)
    elif n.startswith(("placa_trasera",)): s=s.rotate((0,0,0),(1,0,0),90)
    elif n.startswith("placa_usb"): s=s.rotate((0,0,0),(1,0,0),90)
    elif n.startswith(("placa_int","placa_sd")): s=s.rotate((0,0,0),(0,1,0),-90)
    elif n.startswith("guia"): s=s.rotate((0,0,0),(1,0,0),90)
    elif n=="tecla_reset": s=s.rotate((0,0,0),(1,0,0),180)
    return s

if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__)); w=sys.argv[1] if len(sys.argv)>1 else None
    tmp=sys.argv[2] if len(sys.argv)>2 else None      # carpeta opcional para piezas en posicion de montaje
    os.makedirs(here+"/stl",exist_ok=True); P=build(w)
    ref={}
    for n,s in P.items():
        o=orient(n,s); grp=n.split("_inserto")[0]
        if grp not in ref:      # cada inserto usa el mismo origen que su pieza
            bb=o.val().BoundingBox() if len(o.vals())==1 else cq.Compound.makeCompound(o.vals()).BoundingBox()
            ref[grp]=(-(bb.xmin+bb.xmax)/2,-(bb.ymin+bb.ymax)/2,-bb.zmin)
        cq.exporters.export(o.translate(ref[grp]),f"{here}/stl/{n}.stl",tolerance=.03,angularTolerance=.2)
        if tmp: cq.exporters.export(s,f"{tmp}/{n}.step"); cq.exporters.export(s,f"{tmp}/{n}.stl",tolerance=.05,angularTolerance=.3)
        c=cq.Compound.makeCompound(s.vals()); b=c.BoundingBox()
        print(f"{n:30s} solidos={len(s.solids().vals())} valido={c.isValid()} vol={c.Volume()/1000:.1f}cm3 {b.xlen:.1f}x{b.ylen:.1f}x{b.zlen:.1f}")
