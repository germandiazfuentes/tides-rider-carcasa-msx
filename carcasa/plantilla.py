"""Plantilla de papel A4 a escala 1:1 sacada de stl/base.stl, para presentar la placa encima.
Requiere: pip install trimesh matplotlib scipy networkx      Uso: python plantilla.py"""
import os, numpy as np, trimesh, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle
H=os.path.dirname(os.path.abspath(__file__)); W,A=297.,210.; CX,CY=148.5,107.      # pagina y centro de la base
DX=-3.5                                      # el STL esta centrado; X de la placa = X del STL + DX
m=trimesh.load(H+"/stl/base.stl")
P=lambda x,y:(CX+x-DX,CY+y)                  # coordenadas de la placa -> pagina (mm)
fig=plt.figure(figsize=(W/25.4,A/25.4)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,A); ax.axis("off")
mm=72/25.4
agujeros=[]
for z,lw in ((6.9,.25),):                    # corte 0,5 mm por debajo del apoyo del PCB
    for l in m.section([0,0,1],[0,0,z]).discrete:
        ax.plot(CX+l[:,0],CY+l[:,1],color="k",lw=lw*mm)
        d=np.ptp(l[:,:2],axis=0)
        if max(d)<3.6: c=(l[:,:2].max(0)+l[:,:2].min(0))/2; agujeros.append((c[0]+DX,c[1],d.mean()))
# referencia de la placa (medidas del STEP)
AZ="#0060c0"
x,y=P(-88.9,-69.85); ax.add_patch(FancyBboxPatch((x+6.35,y+6.35),177.8-12.7,139.7-12.7,boxstyle="round,pad=6.35",fc="none",ec=AZ,lw=.2*mm,ls=(0,(6,3))))
PCB=[(-82.55,-63.5),(82.55,-63.5),(82.55,63.5),(-20.26,33.15),(-20.26,58.55)]
for q in PCB:
    x,y=P(*q); ax.add_patch(Circle((x,y),1.625,fc="none",ec=AZ,lw=.15*mm))
    ax.plot([x-7,x+7],[y,y],color=AZ,lw=.12*mm); ax.plot([x,x],[y-7,y+7],color=AZ,lw=.12*mm)
def marca(x0,x1,y0,y1,t):
    a,b=P(x0,y0); ax.add_patch(Rectangle((a,b),x1-x0,y1-y0,fc="#eeeeee",ec="#888888",lw=.12*mm,zorder=0)); ax.text(a+(x1-x0)/2,b+(y1-y0)/2,t,ha="center",va="center",fontsize=6,color="#444444")
marca(-85.65,-76.65,55.4,69.8,"12 V"); marca(-74.5,-43.6,55,69.85,"VGA"); marca(-41.73,-29.73,58.2,69.85,"AUDIO")
marca(5.57,36.61,-69.85,-57.1,"JOY 2"); marca(42.02,73.06,-69.85,-57.1,"JOY 1"); marca(-49.28,-28.96,-64.64,-59.56,"TECLADO (J8)")
marca(-99.8,-68.2,-23.8,1,"MODULO\nmicroSD"); marca(-83.9,-77.9,-30.2,-24.2,"RESET"); marca(-.5,62.9,28.6,37.7,"SLOT 1"); marca(-.5,62.9,54,63.1,"SLOT 2")
for yy,t in ((18.9,"LED power"),(-5.33,"LED turbo")): a,b=P(80.5,yy); ax.add_patch(Circle((a,b),1,fc="#eeeeee",ec="#888888",lw=.12*mm)); ax.text(a,b-3.4,t,ha="center",fontsize=5,color="#444444")
# reglas de control de 100 mm
def regla(x,y,v):
    f=(lambda t,s:(x+s,y+t)) if v else (lambda t,s:(x+t,y+s))
    p,q=f(0,0),f(100,0); ax.plot([p[0],q[0]],[p[1],q[1]],color="k",lw=.2*mm)
    for i in range(101):
        p,q=f(i,0),f(i,5 if i%10==0 else 3.5 if i%5==0 else 2); ax.plot([p[0],q[0]],[p[1],q[1]],color="k",lw=.12*mm)
regla(98.5,14,False); regla(22,57,True)
ax.text(148.5,9,"Esta regla debe medir 100 mm exactos",ha="center",fontsize=8); ax.text(18,107,"Esta regla debe medir 100 mm exactos",rotation=90,va="center",ha="center",fontsize=8)
ax.text(148.5,198,"Tides-Rider: plantilla 1:1 de base.stl (vista desde arriba)",ha="center",fontsize=12,weight="bold")
ax.text(148.5,191.5,"Imprimir en A4 horizontal al 100 % / «tamaño real», sin ajustar a la página.   Negro = base.stl    Azul = borde y taladros del PCB según el STEP",ha="center",fontsize=7.5)
ax.text(148.5,184,"TRASERA",ha="center",fontsize=8); ax.text(148.5,27.5,"FRONTAL",ha="center",fontsize=8)
fig.savefig(H+"/plantilla_base_A4.pdf"); fig.savefig(H+"/plantilla_base_A4.png",dpi=600)
for q in PCB:
    b=min(agujeros,key=lambda a:np.hypot(a[0]-q[0],a[1]-q[1])); print(q,"-> base.stl (%.2f, %.2f) d=%.2f  error %.3f mm"%(*b,np.hypot(b[0]-q[0],b[1]-q[1])))
