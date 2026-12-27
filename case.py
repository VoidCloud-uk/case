# VoidCloud case: WD My Cloud Gen1 board + 3.5" HDD. Units mm. Frame: x along drive, ports at y=0 side, z up.
import numpy as np, trimesh, warnings; warnings.filterwarnings('ignore')
from manifold3d import Manifold as M, CrossSection as C
def box(x0,y0,z0,x1,y1,z1): return M.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cz(x,y,z0,z1,d): return M.cylinder(z1-z0,d/2,d/2,64).translate([x,y,z0])
def cy(x,z,y0,y1,d): return M.cylinder(y1-y0,d/2,d/2,64).rotate([-90,0,0]).translate([x,y0,z])
def rbox(x0,y0,z0,x1,y1,z1,r):
    return M.extrude(C.square([x1-x0-2*r,y1-y0-2*r]).offset(r,quality=64),z1-z0).translate([x0+r,y0+r,z0])
def U(l): 
    r=M()
    for a in l: r=r+a
    return r
# measured from reference: board screw holes, pins, ports
HOLES=[(57.53,23.57),(101.88,23.57),(56.39,119.14)]; PINS=[(14.22,25.36),(14.22,75.24)]
PORTS={'power':(34,46,10),'ethernet':(50.2,67.5,4.8),'usb':(71.5,87.5,10)} # x0,x1,z bottom in ref; top 21.5; board underside 21.2
# 3.5in drive (SFF-8301), connector end toward -x
DX,DY,DL,DW,DH=16.2,20.55,147.0,101.6,26.1
Zd=31.1; GAP=7.0  # GAP = height of the spacers between drive and board (measured: 7)
Zb=Zd+GAP; dz=Zb-21.2
X0,X1,Y0,Y1,H=-0.5,167.5,-2.6,127.0,48.0
ix0,ix1,iy0,iy1=2.0,165.0,2.6,124.5; FL=2.5
SZ=Zd-6.35; SX=[DX+28.5,DX+28.5+101.6]
LIDS=[(6,6.0),(6,116.53),(115,6.0),(159.5,6.0)]
# ---- body
b=rbox(X0,Y0,0,X1,Y1,H,5)-rbox(ix0,iy0,FL,ix1,iy1,H+1,2.5)
inside=rbox(X0,Y0,0,X1,Y1,H,5)
b+=U([cz(x,y,0,H,9) for x,y in LIDS])^inside
b+=U([box(x-5,122.4,SZ-5,x+5,125,SZ+5)+M.hull(box(x-5,122.4,SZ-5,x+5,125,SZ-4.9)+box(x-5,124.4,SZ-8,x+5,125,SZ-7.9)) for x in SX])
b+=box(SX[1]-6.5,1,0,SX[1]+6.5,20.3,Zd)
b+=U([box(x-5,y-5,1,x+5,y+5,4.7) for x in (30,150) for y in (32,110)])
b-=U([cz(x,y,H-14,H+1,2.5) for x,y in LIDS])
for x in SX: b-=cy(x,SZ,120,130,3.9)+cy(x,SZ,125.4,130,7.6)
b-=cy(SX[1],SZ,Y0-1,21,3.9)+cy(SX[1],SZ,Y0-1,16.8,8)
b-=box(30,Y0-1,14,103,iy0+1,H+1)+box(27.8,-1.6,12,105.2,0.3,H+1)     # port notch + groove
b-=box(38.3,120,30,42.9,130,40)                                     # status LED window
b-=U([box(x-1.4,28,-1,x+1.4,114,FL+.01) for x in range(40,141,7)])
b-=U([box(X1-5,y-1.4,8,X1+1,y+1.4,42) for y in range(28,114,7)])
b-=U([box(X0-1,y-1.4,8,X0+5,y+1.4,42) for y in range(28,106,7)])
b-=box(X1-5,116.5,H-6,X1+1,121.5,H+1)                                  # fan cable exit
# ---- port plate (flat, printed lying down)
def plate(gap):
    d=Zd+gap-21.2
    q=box(28,-1.45,12.2,105,0.15,H-0.1)
    for n,(x0,x1,z) in PORTS.items(): q-=box(x0-.5,-4,z+d+1.5,x1+.5,4,21.5+d+1.6)  # bottom edge raised 3 mm after a test print photo
    q-=box(92.5,-4,Zd+gap-6.5,99.5,4,Zd+gap-0.5)   # reset button, position read from a photo
    for i in range({4:1,6:2,8:3}.get(round(gap),0)): q-=cy(99+i*2.5,16,-4,4,1.5)  # 1/2/3 dots = 4/6/8 mm plate, none = 7 mm
    return q
p=plate(GAP)
# ---- lids
def lip(z0,z1):
    c=.25; l=rbox(ix0+c,iy0+c,z0,ix1-c,iy1-c,z1,2.3)-rbox(ix0+c+1.6,iy0+c+1.6,z0-1,ix1-c-1.6,iy1-c-1.6,z1+1,1)
    return l-U([cz(x,y,z0-1,z1+1,11.5) for x,y in LIDS])-box(26,-4,z0-1,107,6,z1+1)-box(X1-9,115,z0-1,X1,123,z1+1)
def slots(cx,cy0,r,z0,z1):
    s=U([box(cx-r,cy0+k-1.5,z0,cx+r,cy0+k+1.5,z1) for k in np.arange(-35,36,5.0)])
    return s^cz(cx,cy0,z0,z1,2*r)
LT,HD=5.0,3.2  # flat lid thickness, depth of the sunk-in screw head holes
flat=rbox(X0,Y0,H,X1,Y1,H+LT,5)+lip(H-2.5,H+.5)
flat-=U([cz(x,y,H-5,H+LT+1,3.4)+cz(x,y,H+LT-HD,H+LT+1,7) for x,y in LIDS])
# two thin steps so the hole's ledge prints as short bridges, no supports
flat-=U([(box(x-1.7,y-4,H+LT-HD-.2,x+1.7,y+4,H+LT-HD+.01)^cz(x,y,H,H+LT,7))+box(x-1.7,y-1.7,H+LT-HD-.4,x+1.7,y+1.7,H+LT-HD) for x,y in LIDS])
flat-=U([box(x-1.4,24,H-5,x+1.4,108,H+LT+1) for x in range(22,152,7)])
# name engraved 1.2 mm deep, reads from the status light side (opposite the ports)
def text(t,h):
    from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
    q=C([np.array(p[:-1])[::-1] for p in TextPath((0,0),t,size=100,prop=FontProperties(family='DejaVu Sans',weight='bold')).to_polygons()])
    x0,y0,x1,y1=q.bounds(); k=h/(y1-y0); return q.translate([-(x0+x1)/2,-(y0+y1)/2]).scale([k,k])
NAME=M.extrude(text('VoidCloud',12),3).rotate([0,0,180]).translate([83.5,117,H+LT-1.2])
flat-=NAME
FC=(75,64); T=H+30.5
fan=rbox(X0,Y0,H,X1,Y1,T,5)-rbox(ix0,iy0,H-1,ix1,iy1,T-3,2.5)
fan+=lip(H-2.5,H+3)+(U([cz(x,y,H,T,10.5) for x,y in LIDS])^rbox(X0,Y0,H,X1,Y1,T,5))
# tie the lip to the wall so it is not a loose ring
tie=(rbox(ix0-.1,iy0-.1,H,ix1+.1,iy1+.1,H+3,2.5)-rbox(ix0+1.85,iy0+1.85,H-1,ix1-1.85,iy1-1.85,H+4,1))
fan+=tie
fan-=U([cz(x,y,H-5,T+1,3.4)+cz(x,y,H+4,T+1,6.8) for x,y in LIDS])
fan-=slots(*FC,37.5,T-4,T+1)
fan-=U([cz(FC[0]+i*35.75,FC[1]+j*35.75,T-4,T+1,4.4) for i in(-1,1) for j in(-1,1)])
# ---- fit template
t=box(4,16,0,112,30,2)+box(49,16,0,64,126,2)+box(8,16,0,20,82,2)
t-=U([cz(x,y,-1,3,3.4) for x,y in HOLES]+[cz(x,y,-1,3,3.2) for x,y in PINS])
# ---- mock hardware for clash checks
drive=box(DX,DY,Zd-DH,DX+DL,DY+DW,Zd)
board=box(ix0+.5,iy0+.2,Zb,118,123.5,Zb+1.6)-U([cz(x,y,Zb-1,Zb+3,9.2) for x,y in [(6,6.),(6,116.53),(115,6.)]])
fanbox=box(35,24,T-3-25,115,104,T-3)
def mesh(m): 
    q=m.to_mesh(); return trimesh.Trimesh(np.array(q.vert_properties)[:,:3],np.array(q.tri_verts))
if __name__=='__main__':
    P={'body':b,**{f'port_plate_{g}mm':plate(g) for g in(4,6,7,8)},'lid_flat':flat,'lid_fan_80mm':fan,'fit_template':t}
    for n,m in P.items():
        g=mesh(m); print(n,m.status(),'pieces',len(m.decompose()),'watertight',g.is_watertight,g.extents.round(1),'cm3',round(m.volume()/1000,1))
    v=lambda a,c:round((a^c).volume(),2)
    print('clash mm3: body/drive',v(b,drive),'body/board',v(b,board),'body/plate',v(b,p),'flat/body',v(flat,b),'fan/body',v(fan,b),'flat/plate',v(flat,p),'fanlid/board',v(fan,board),'flat/board',v(flat,board),'fanlid/fan',v(fan,fanbox),'fan/board',v(fanbox,board),'plate/drive',v(p,drive))
    print('fan-to-board gap',round(T-28-(Zb+1.6),1))
    for g in (3,9):
        bd=board.translate([0,0,g-GAP]); print('spacer',g,'body/board',v(b,bd),'lids/board',v(flat,bd),v(fan,bd),'fan/board',v(fanbox,bd))
    for g in (4,6,7,8): print('plate',g,'body',v(b,plate(g)),'lids',v(flat,plate(g)),v(fan,plate(g)))
    ideal=[(DX+41.28,DY+3.18),(DX+85.73,DY+3.18),(DX+41.28,DY+98.43)]
    print('hole error vs drive standard',[tuple(np.round(np.subtract(a,c),2)) for a,c in zip(HOLES,ideal)])
    flip=lambda m,h: m.rotate([180,0,0]).translate([0,Y1+Y0,h])
    out={'body':b,**{f'port_plate_{g}mm':plate(g).rotate([90,0,0]) for g in(4,6,7,8)},'lid_flat':flip(flat,H+LT),'lid_fan_80mm':flip(fan,T),'fit_template':t}
    for n,m in out.items():
        g=mesh(m); g.apply_translation(-g.bounds[0]); g.export(f'{n}.stl')
        assert g.is_watertight
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    def draw(ax,items,el,az,title):
        L=np.array([.4,-.5,.8]);L/=np.linalg.norm(L); T_=[];Cc=[]
        for m,c,off in items:
            g=mesh(m).subdivide_to_size(14); s=.45+.55*np.clip(g.face_normals@L,0,1)
            T_.append(g.triangles+np.array(off));Cc.append(np.c_[np.outer(s,c),np.ones(len(s))])
        T_=np.vstack(T_); ax.add_collection3d(Poly3DCollection(T_,facecolors=np.vstack(Cc),linewidths=.3,edgecolors=np.vstack(Cc)))
        lo,hi=T_.min((0,1)),T_.max((0,1)); ax.set_xlim(lo[0],hi[0]);ax.set_ylim(lo[1],hi[1]);ax.set_zlim(lo[2],hi[2]);ax.set_box_aspect(hi-lo);ax.view_init(el,az);ax.set_axis_off();ax.set_title(title)
    g1,o,k,gr,bl=(.75,.78,.82),(.95,.5,.2),(.35,.35,.4),(.2,.6,.35),(.35,.5,.8)
    f=plt.figure(figsize=(22,16))
    def A(i): return f.add_subplot(2,2,i,projection='3d',computed_zorder=False)
    draw(A(1),[(b,g1,(0,0,0))],50,-60,'body')
    draw(A(2),[(b,g1,(0,0,0)),(drive,k,(0,0,0)),(board,gr,(0,0,0)),(p,o,(0,0,0))],35,-65,'drive + board (approx) fitted')
    draw(A(3),[(b,g1,(0,0,0)),(p,o,(0,0,0)),(fan,bl,(0,0,0))],25,-60,'closed, fan lid')
    draw(A(4),[(fan.rotate([180,0,0]),bl,(0,0,0))],50,-60,'fan lid, print side')
    plt.tight_layout();plt.savefig('preview.png',dpi=60)
