"""Junta los STL en un proyecto multicolor para Bambu Studio (P2S, cama 256x256): python proyecto_3mf.py salida.3mf [ajustes.json]
Requiere: pip install trimesh numpy"""
import os,sys,zipfile,math,trimesh
H=os.path.dirname(os.path.abspath(__file__)); G,N,R,PL,TR=1,2,3,4,5      # ranuras: gris oscuro, negro, rojo, plata, transparente
PLACAS=[("Base",[("base",G,None,None,128,128,0)]),
 ("Tapa",[("tapa",G,"tapa_inserto_rojo",R,128,170,0)]),
 ("Franja negra y plaquitas",[("franja_negra",N,"franja_negra_inserto_rojo",R,150,210,0),("tapa_slot_x2",N,None,None,150,164,0),("tapa_slot_x2",N,None,None,150,134,0),
   ("placa_trasera",N,None,None,120,105,0),("placa_usb",N,"placa_usb_inserto_rojo",R,175,104,0),("placa_sd",N,None,None,205,104,0),("separador_usebio",N,None,None,225,104,0)]),
 ("Franja plata",[("franja_plata",PL,"franja_plata_inserto_negro",N,128,150,0)]),
 ("Tecla reset",[("tecla_reset",R,None,None,128,128,0)]),
 ("Guias de luz",[("guia_luz_power",TR,None,None,118,128,0),("guia_luz_turbo",TR,None,None,138,128,0)])]
n=len(PLACAS); v=math.sqrt(n); cols=round(v)+(1 if v>round(v) else 0); PASO=256*1.2
UU=lambda a,b:f"{a:08x}-{b:04x}-4000-8000-000000000000"
res=[];obj=[];tmp=[];build=[];cfg=[];plates=[];oid=0
def malla(f):
    global oid
    m=trimesh.load(f"{H}/stl/{f}.stl"); oid+=1
    tmp.append(f'<object id="{oid}" p:UUID="{UU(oid,1)}" type="model"><mesh><vertices>'+''.join('<vertex x="%.5f" y="%.5f" z="%.5f"/>'%tuple(p) for p in m.vertices)+'</vertices><triangles>'+''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(t) for t in m.faces)+'</triangles></mesh></object>')
    return oid
ident=100
for k,(nom,objs) in enumerate(PLACAS):
    inst=''
    for f,c,f2,c2,x,y,_ in objs:
        partes=[(malla(f),f,c)]+([(malla(f2),f2,c2)] if f2 else []); oid+=1; ident+=1
        obj.append(tmp); tmp=[]
        res.append(f'<object id="{oid}" p:UUID="{UU(oid,2)}" type="model"><components>'+''.join(f'<component p:path="/3D/Objects/object_{len(obj)}.model" objectid="{i}" p:UUID="{UU(i,3)}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>' for i,_,_ in partes)+'</components></object>')
        build.append(f'<item objectid="{oid}" p:UUID="{UU(oid,4)}" transform="1 0 0 0 1 0 0 0 1 {x+(k%cols)*PASO:.3f} {y-(k//cols)*PASO:.3f} 0" printable="1"/>')
        extra='<metadata key="brim_type" value="outer_only"/><metadata key="brim_width" value="4"/>' if f.startswith(("guia","sepa","tecla")) else ''
        cfg.append(f'<object id="{oid}"><metadata key="name" value="{f}"/><metadata key="extruder" value="{c}"/>{extra}'+''.join(f'<part id="{i}" subtype="normal_part"><metadata key="name" value="{g}"/><metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/><metadata key="extruder" value="{e}"/></part>' for i,g,e in partes)+'</object>')
        inst+=f'<model_instance><metadata key="object_id" value="{oid}"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="{ident}"/></model_instance>'
    plates.append(f'<plate><metadata key="plater_id" value="{k+1}"/><metadata key="plater_name" value="{nom}"/><metadata key="locked" value="false"/>{inst}</plate>')
X='<?xml version="1.0" encoding="UTF-8"?>\n'
model=X+'<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"><metadata name="Application">BambuStudio-02.09.02.65</metadata><metadata name="BambuStudio:3mfVersion">1</metadata><metadata name="Title">Carcasa Tides-Rider PROTO3</metadata><resources>'+'\n'.join(res)+'</resources><build p:UUID="'+UU(0,5)+'">'+''.join(build)+'</build></model>'
with zipfile.ZipFile(sys.argv[1],"w",zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml",X+'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/><Default Extension="config" ContentType="text/xml"/></Types>')
    z.writestr("_rels/.rels",X+'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    z.writestr("3D/3dmodel.model",model)
    cab=model[:model.index("<metadata")]+'<metadata name="BambuStudio:3mfVersion">1</metadata><resources>'
    for i,o in enumerate(obj,1): z.writestr(f"3D/Objects/object_{i}.model",cab+"".join(o)+"</resources><build/></model>")
    z.writestr("3D/_rels/3dmodel.model.rels",X+'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'+"".join(f'<Relationship Target="/3D/Objects/object_{i}.model" Id="rel-{i}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>' for i in range(1,len(obj)+1))+'</Relationships>')
    z.writestr("Metadata/model_settings.config",X+'<config>'+'\n'.join(cfg+plates)+'<assemble></assemble></config>')
    z.write(sys.argv[2] if len(sys.argv)>2 else H+"/bambu_p2s_ajustes.json","Metadata/project_settings.config")
print("ok",os.path.getsize(sys.argv[1]))
