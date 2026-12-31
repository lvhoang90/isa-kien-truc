# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. CC BY 4.0, có thể dùng lại theo GPL-3.0. Xem LICENSE.txt
"""Tạo nhân vật mới bằng tiện ích MPFB (bản kế tục MakeHuman) và tài sản CC0. Đọc DOC-TRUOC.md trước.
    MPFB=<thư mục> python tao_nguoi.py <mã,...> [thư mục ra=../nguoi3d] [số mẫu ảnh xem thử=8]
Thêm nhân vật: thêm một dòng vào NG. Đổi đồng phục: sửa TRANG_, XANH_, W(...), ao(...), hoặc chạy dong_phuc.py để tô lại vải."""
import glob
import sys,math,os
MB=os.path.abspath(os.environ.get('MPFB','mpfb')); DP=os.path.join(os.path.dirname(os.path.abspath(__file__)),'dong_phuc')
if not os.path.isdir(MB): raise SystemExit('Chưa thấy thư mục MPFB: '+MB+'. Xem DOC-TRUOC.md.')
os.environ.setdefault('BLENDER_USER_RESOURCES',MB)
import bpy      # phải nạp sau khi đặt BLENDER_USER_RESOURCES
from mathutils import Matrix,Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
P='bl_ext.user_default.mpfb.services.'
import importlib; H=importlib.import_module(P+'humanservice').HumanService; A=importlib.import_module(P+'animationservice').AnimationService; TS=importlib.import_module(P+'targetservice').TargetService
D=MB+'/extensions/.user/user_default/mpfb/data/'
TR,NV,XN,DE,XA=(.74,.75,.78),(.016,.024,.066),(.10,.28,.62),(.03,.03,.035),(.45,.47,.5)
def ao(c): return ('namuhekam_male_polo_shirt',c)
W=lambda c:('toigo_wool_pants',c)
# mã: nam?, tuổi, cân, cao, da, tóc, đồ, dáng, bước chân
TT=('toigo_basic_tucked_t-shirt',None); HS=[TT,W(NV),('shoes05',None)]; HN=[TT,W(NV),('toigo_ballet_flats',None)]
NG={'a':(1,.40,.36,.62,'young_asian_male','short04',HS,'callharvey3d_standingnatural',22),
'b':(0,.40,.32,.64,'young_asian_female','long01',HN,'callharvey3d_standingnatural',19),
'c':(0,.33,.34,.66,'young_asian_female','culturalibre_hair_01',HN,'sohh_standing1',0),
'd':(1,.40,.42,.59,'young_asian_male','short02',[('male_casualsuit06',None),('shoes04',None)],'sohh_standing2',0),
'e':(1,.62,.52,.58,'middleage_asian_male','short01',[('male_elegantsuit01',None),('shoes03',None)],'callharvey3d_standingnatural',0),
'f':(0,.58,.42,.62,'young_asian_female','toigo_curled_under_bob',[('female_elegantsuit01',None),('toigo_ballet_flats',None)],'callharvey3d_standingmodest',0),
'j':(0,.50,.38,.60,'young_asian_female','long01',[('female_elegantsuit01',None),('toigo_ballet_flats',None)],'callharvey3d_standingnatural',0),
'k':(1,.55,.42,.57,'young_asian_male','short02',[('male_casualsuit03',None),('shoes03',None)],'callharvey3d_standingnatural',0),
'g':(1,.33,.36,.66,'young_asian_male','culturalibre_hair_02',HS,'callharvey3d_standingnatural',0),
'h':(0,.38,.34,.60,'young_asian_female','toigo_inverted_bob_with_bangs',HN,'callharvey3d_sittingdefault',0),
'i':(1,.40,.40,.58,'young_asian_male','short04',HS,'callharvey3d_sittingnatural',0)}
BALO={'o':(.05,.05,.055),'a':(.05,.09,.22),'b':(.30,.07,.10),'g':(.42,.13,.03)}
TX=[('male_elegantsuit01',None)]; SM=[('male_casualsuit03',None),('shoes03',None)]; CO=[('female_elegantsuit01',None),('toigo_ballet_flats',None)]
HT=[('toigo_basic_tucked_t-shirt',(.70,.20,.05)),W(NV),('shoes05',None)]; HX=[('toigo_basic_tucked_t-shirt',(.05,.16,.48)),W(NV),('shoes05',None)]
SN='callharvey3d_standingnatural'
NG.update({'l':(1,.40,.38,.60,'young_asian_male','short04',HT,SN,0),'m':(0,.38,.32,.63,'young_asian_female','culturalibre_hair_01',HX,SN,0),
'n':(1,.41,.38,.62,'young_asian_male','culturalibre_hair_02',HX,SN,0),'o':(1,.38,.36,.60,'young_asian_male','short02',HS,SN,0),
'p':(0,.54,.40,.62,'young_asian_female','toigo_curled_under_bob',CO,SN,0),'q':(0,.50,.38,.61,'young_asian_female','long01',CO,'callharvey3d_sittingdefault',0),
'r':(1,.55,.42,.57,'young_asian_male','short02',SM,'callharvey3d_sittingnatural',0),'s':(0,.36,.34,.62,'young_asian_female','toigo_inverted_bob_with_bangs',HN,SN,0),
't':(1,.57,.45,.58,'middleage_asian_male','short01',SM,SN,20),'u':(0,.52,.38,.62,'young_asian_female','long01',CO,SN,17)})
NG.update({'v':(0,.40,.34,.64,'young_asian_female','ponytail01' if False else 'long01',HT,SN,0),'w':(1,.42,.36,.60,'young_asian_male','short02',HX,SN,0),'x':(1,.39,.40,.59,'young_asian_male','short04',HT,SN,0)})
AD=[W((.80,.80,.81)),('toigo_ballet_flats',(.8,.8,.8))]
NG['c']=NG['c'][:6]+(AD,SN,0); NG['s']=NG['s'][:6]+(AD,SN,0); NG['y']=(0,.41,.33,.63,'young_asian_female','long01',AD,SN,13)
# bếp: d bếp trưởng đứng chảo, q bếp nữ sơ chế, z bếp phó bưng khay
BT=[('toigo_fisherman_sweater',(.80,.80,.80)),W((.030,.031,.036)),('shoes05',(.03,.03,.035))]
NG.update({'d':(1,.56,.50,.58,'middleage_asian_male','short01',BT,SN,0),'q':(0,.44,.38,.62,'young_asian_female','toigo_curled_under_bob',BT,SN,0),'z':(1,.44,.40,.60,'young_asian_male','short04',BT,SN,0)})
# công trường, nhà máy: cn1 nam, cn2 nữ (mũ vàng); ks1 nam, ks2 nữ (mũ trắng)
CN=[('toigo_basic_tucked_t-shirt',(.035,.10,.28)),W((.030,.050,.11)),('shoes05',(.05,.035,.02))]; KS=[('toigo_basic_tucked_t-shirt',(.72,.74,.76)),W((.040,.045,.06)),('shoes05',(.05,.035,.02))]
NG.update({'cn1':(1,.46,.50,.57,'middleage_asian_male','short01',CN,SN,0),'cn2':(0,.44,.40,.60,'young_asian_female','toigo_curled_under_bob',CN,SN,0),'ks1':(1,.52,.44,.60,'young_asian_male','short02',KS,SN,0),'ks2':(0,.46,.38,.62,'young_asian_female','long01',KS,SN,0)})
BAOHO={'cn1':((.85,.50,.02),(.85,.20,.02)),'cn2':((.85,.50,.02),(.60,.75,.04)),'ks1':((.86,.86,.84),(.85,.20,.02)),'ks2':((.86,.86,.84),(.60,.75,.04))}
# hành khách, người dân mặc đồ thường, đủ lứa tuổi: hk01 đến hk12
_T=lambda c:('elvs_crude_t-shirt_male',c); _F=lambda c:('joepal_crude_t-shirt_female',c); _G=('toigo_flats',(.10,.055,.035))
NG.update({'hk01':(1,.52,.46,.58,'young_asian_male','short02',[('male_casualsuit01',None),('shoes03',None)],SN,20),'hk02':(1,.46,.38,.62,'young_asian_male','short04',[ao((.055,.085,.16)),('cortu_cargo_pants',None),('shoes05',None)],SN,16),
'hk03':(0,.46,.36,.60,'young_asian_female','long01',[_F((.62,.42,.36)),('cortu_cargo_pants',(.055,.085,.17)),_G],SN,17),'hk04':(0,.50,.40,.58,'young_asian_female','bob02',[_F((.72,.70,.64)),W((.20,.15,.11)),_G],SN,0),
'hk05':(0,.93,.42,.42,'old_asian_female','toigo_curled_under_bob',[_F((.34,.20,.30)),('toigo_harem_pants',None),_G],SN,0),'hk06':(1,.93,.42,.46,'old_asian_male','short01',[ao((.60,.57,.50)),W((.09,.085,.08)),('shoes03',None)],SN,0),
'hk07':(1,.235,.42,.50,'young_asian_male','short04',[_T((.80,.42,.05)),W((.05,.08,.16)),('shoes05',None)],SN,15),'hk08':(0,.215,.40,.50,'young_asian_female','ponytail01',[_F((.78,.36,.42)),('cortu_jeans_shorts',None),_G],SN,0),
'hk09':(1,.72,.52,.52,'middleage_asian_male','short01',[ao((.12,.22,.17)),W((.11,.10,.085)),('shoes03',None)],SN,0),'hk10':(0,.70,.44,.50,'middleage_asian_female','toigo_curled_under_bob',[_F((.10,.27,.32)),W((.045,.045,.05)),_G],SN,14),
'hk11':(1,.44,.36,.63,'young_asian_male','culturalibre_hair_02',[_T((.045,.045,.05)),('cortu_cargo_pants',(.22,.19,.13)),('shoes05',None)],SN,0),'hk12':(1,.50,.44,.60,'young_asian_male','short02',[('male_casualsuit05',None),('shoes03',None)],SN,18)})
# cử chỉ: (xương, trục, độ); trục X âm là đưa ra trước
X_,Y_,Z_=(1,0,0),(0,1,0),(0,0,1)
CUCHI={'k':[('lowerarm01.R',X_,-78),('head',Z_,10)],'j':[('head',Z_,-12)],'e':[('lowerarm01.L',X_,-62),('lowerarm01.R',X_,-30),('head',Z_,-8)],
'o':[('lowerarm01.R',X_,-85),('head',Z_,-10)],'p':[('lowerarm01.L',X_,-80),('lowerarm01.R',X_,-55),('head',Z_,8)],'s':[('lowerarm01.R',X_,-70),('lowerarm01.L',X_,-66),('head',Z_,-8)],
'l':[('spine03',X_,-0),('upperarm01.R',X_,-38),('lowerarm01.R',X_,-62),('upperarm01.L',X_,-18),('lowerarm01.L',X_,-50),('upperleg01.L',X_,-24),('lowerleg01.L',X_,36),('upperleg01.R',X_,-8),('lowerleg01.R',X_,22)],
'm':[('upperarm01.R',X_,-30),('lowerarm01.R',X_,-70),('upperarm01.L',X_,-12),('lowerarm01.L',X_,-40),('upperleg01.R',X_,-24),('lowerleg01.R',X_,34),('upperleg01.L',X_,-6),('lowerleg01.L',X_,18)],
'n':[('upperarm01.R',X_,-138),('lowerarm01.R',X_,-32),('upperarm01.L',X_,-138),('lowerarm01.L',X_,-32),('head',X_,-22),('upperleg01.L',X_,-20),('lowerleg01.L',X_,30)]}
CUCHI.update(v=CUCHI['n'],w=CUCHI['m'],x=CUCHI['l'])
CUCHI.update(d=[('upperarm01.R',X_,-26),('lowerarm01.R',X_,-34),('upperarm01.L',X_,-20),('lowerarm01.L',X_,-44),('head',X_,14)],q=[('upperarm01.R',X_,-20),('lowerarm01.R',X_,-62),('upperarm01.L',X_,-20),('lowerarm01.L',X_,-62),('lowerarm01.L',Z_,8),('lowerarm01.R',Z_,-8),('head',X_,18)],z=[('upperarm01.R',X_,-8),('lowerarm01.R',X_,-80),('upperarm01.L',X_,-8),('lowerarm01.L',X_,-80),('head',X_,6)])
CUCHI['c']=[('lowerarm01.R',X_,-58),('lowerarm01.L',X_,-58),('head',Z_,10)]
CUCHI.update(cn1=[('upperarm01.R',X_,-16),('lowerarm01.R',X_,-58),('upperarm01.L',X_,-16),('lowerarm01.L',X_,-58),('head',X_,10)],cn2=[('upperarm01.R',X_,-22),('lowerarm01.R',X_,-48),('upperarm01.L',X_,-10),('lowerarm01.L',X_,-30),('head',X_,8)],ks1=[('upperarm01.R',X_,-58),('lowerarm01.R',X_,-22),('lowerarm01.L',X_,-30),('head',Z_,-8)],ks2=[('lowerarm01.L',X_,-84),('lowerarm01.R',X_,-62),('head',X_,12)])
CUCHI.update(hk04=[('lowerarm01.R',X_,-80),('head',X_,12)],hk05=[('lowerarm01.L',X_,-55),('head',Z_,8)],hk06=[('lowerarm01.R',X_,-40)],hk08=[('upperarm01.R',X_,-30),('lowerarm01.R',X_,-40),('head',X_,-10)],hk09=[('lowerarm01.L',X_,-70),('head',Z_,-10)],hk11=[('lowerarm01.R',X_,-92),('head',X_,16)])
CUOI={'l':.4,'n':.3}
KHEP={'cn1':7,'cn2':7,'ks1':6,'ks2':8,'t':8,'u':10,'l':-6,'m':-4,'n':0,'o':6,'p':8,'s':8,'j':8,'k':6,'a':8,'c':14,'d':6,'q':8,'z':9,'e':6,'g':6}      # khép tay sát người (độ)
KHEP.update({f'hk{i:02d}':7 for i in range(1,13)})
def tim(d,n,ext='.mhclo'):
    q=D+d+'/'+n; return q+'/'+next(f for f in sorted(os.listdir(q)) if f.endswith(ext))
def nhuom(o,c,trungtinh=True):
    for s in o.material_slots:
        m=s.material
        if not m or not m.use_nodes: continue
        N,K=m.node_tree.nodes,m.node_tree.links
        for b in [n for n in N if n.type=='BSDF_PRINCIPLED']:
            i=b.inputs['Base Color']; im=[n for n in N if n.type=='TEX_IMAGE' and n.image]
            if not im: i.default_value=(*c,1); continue
            src=i.links[0].from_socket if i.links else im[0].outputs[0]
            import numpy as np; I=im[0].image; px=np.array(I.pixels[:]).reshape(-1,4)[::97]; px=px[px[:,3]>.5]; tb=float((px[:,:3].mean(1)**2.2).mean())
            bw=N.new('ShaderNodeRGBToBW'); g=N.new('ShaderNodeMath'); g.operation='MULTIPLY'; g.inputs[1].default_value=1/max(tb,.01); g2=N.new('ShaderNodeMath'); g2.operation='POWER'; g2.inputs[1].default_value=.55; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1
            K.new(src,bw.inputs[0]); K.new(bw.outputs[0],g.inputs[0]); K.new(g.outputs[0],g2.inputs[0]); K.new(g2.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*c,1); K.new(mx.outputs[2],i)
def quay(r,ten,truc,do):
    pb=r.pose.bones.get(ten)
    if not pb: print('THIEU XUONG',ten); return
    h=pb.head.copy(); pb.matrix=Matrix.Translation(h)@Matrix.Rotation(math.radians(do),4,truc)@Matrix.Translation(-h)@pb.matrix; bpy.context.view_layer.update()
def mt(n,c,r=.8):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; return m
def balo(ma,L,c):      # ba lô ôm lưng, quai bám theo vai
    from mathutils.bvhtree import BVHTree
    import bmesh
    V=[];F=[]
    for n,m in L[1:]:
        if 'hair' in n.lower() or 'long' in n.lower() or 'short' in n.lower() or 'bob' in n.lower(): continue
        k=len(V); V+=[v.co.copy() for v in m.vertices]; F+=[tuple(k+i for i in p.vertices) for p in m.polygons]
    T=BVHTree.FromPolygons(V,F); z0=min(v.z for v in V); h=max(v.co.z for v in L[0][1].vertices)-z0
    zc=z0+.70*h; lung=T.ray_cast(Vector((0,2,zc)),Vector((0,-1,0)))[0]; nguc=T.ray_cast(Vector((0,-2,zc)),Vector((0,1,0)))[0]; ym=(lung.y+nguc.y)/2
    bm=bmesh.new(); r=[]
    for w,d,cao,y,z in((.29,.13,.42,lung.y+.055,zc),(.22,.05,.20,lung.y+.135,zc-.08)):
        q=bmesh.ops.create_cube(bm,size=1)['verts']; bmesh.ops.scale(bm,vec=(w,d,cao),verts=q); bmesh.ops.translate(bm,vec=(0,y,z),verts=q)
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.035 if True else 0,segments=4,affect='EDGES',clamp_overlap=True)
    for x in(-.095,.095):
        P=[]
        for i in range(25):
            g=25+i*8.4; e_=max(0,min(1,(g-128)/85)); x1=x+math.copysign(.062*e_*e_,x); a=math.radians(g); d=Vector((0,math.cos(a),math.sin(a))); R_=[]
            for dx in(-.019,.019):
                t=T.ray_cast(Vector((x1+dx,ym,zc))+d*1.2,-d)[0]; R_.append((t if t else Vector((x1+dx,ym,zc))+d*.13)+d*.010)
            P.append([bm.verts.new(v) for v in R_])
        [bm.faces.new((p[0],p[1],q[1],q[0])) for p,q in zip(P,P[1:])]
    me=bpy.data.meshes.new('balo_'+ma); bm.to_mesh(me); [setattr(p,'use_smooth',True) for p in me.polygons]; me.materials.append(mt('balo_'+ma,c)); L.append(('balo',me))
def cavat(L,nam):      # cà vạt đồng phục, bám theo ngực áo
    from mathutils.bvhtree import BVHTree
    import bmesh
    V=[];F=[]
    for n,m in L[1:]:
        if 'suit' in n.lower(): k=len(V); V+=[v.co.copy() for v in m.vertices]; F+=[tuple(k+i for i in p.vertices) for p in m.polygons]
    T=BVHTree.FromPolygons(V,F); va=[v.co for v in L[0][1].vertices]; z0=min(v.z for v in va); h=max(v.z for v in va)-z0
    zt=z0+h*(.835 if nam else .83); dai=h*(.30 if nam else .125); n=26; bm=bmesh.new(); P=[]; yt=None
    for i in range(n+1):
        t=i/n; z=zt-dai*t; w=(.020-.006*min(1,t/.08) if t<.12 else .014+(.044 if nam else .042)*(t-.12)/.88)/(1 if nam else 1)
        if nam and t>.94: w*=1-(t-.94)/.06*.9
        q=[T.ray_cast(Vector((x,-1.5,z)),Vector((0,1,0)))[0] for x in(-.03,0,.03)]; q=[p.y for p in q if p and p.y<.02]; y=min(q)-.010 if q else yt; y=(yt+max(-.008,min(.004,y-yt))) if yt is not None and y is not None else y
        if y is None: continue
        if q and yt is not None and min(q)-.010<yt-.035: break      # gặp cánh tay thì dừng
        yt=y; lech=0 if nam else .018*(t*2-1)*(t>.8)
        P.append((t,[bm.verts.new((-w,y+.003,z-lech)),bm.verts.new((0,y-.006,z)),bm.verts.new((w,y+.003,z+lech))]))
    for (t,a),(_,b) in zip(P,P[1:]):
        for j in(0,1): f=bm.faces.new((a[j],a[j+1],b[j+1],b[j])); f.material_index=1 if not nam and (.80<t<.86 or t>.91) else 0
    me=bpy.data.meshes.new('cavat'); bm.to_mesh(me); [me.materials.append(mt(a,c,.45)) for a,c in(('cv_xanh',(.006,.022,.105)),('cv_trang',(.8,.82,.86)))]; L.append(('cavat',me))
def bia(L,R):      # cô giáo ôm bìa hồ sơ trước ngực
    import bmesh
    q=(R.matrix_world@R.pose.bones['wrist.L'].head+R.matrix_world@R.pose.bones['wrist.R'].head)/2; bm=bmesh.new(); v=bmesh.ops.create_cube(bm,size=1)['verts']; bmesh.ops.scale(bm,vec=(.23,.025,.31),verts=v); bmesh.ops.rotate(bm,cent=(0,0,0),matrix=Matrix.Rotation(-.12,3,'X'),verts=v); bmesh.ops.translate(bm,vec=(q.x,q.y+.012,q.z+.03),verts=v)
    me=bpy.data.meshes.new('bia'); bm.to_mesh(me); me.materials.append(mt('bia',(.02,.06,.20),.5)); L.append(('bia',me))
def bvh_(L,loc):
    from mathutils.bvhtree import BVHTree
    V=[];F=[]
    for n,m in L:
        if loc(n.lower()): k=len(V); V+=[v.co.copy() for v in m.vertices]; F+=[tuple(k+i for i in p.vertices) for p in m.polygons]
    return BVHTree.FromPolygons(V,F),V
TRANG_=(.80,.80,.83); XANH_=(.010,.016,.060)
def tha_ao(L):      # áo thả ngoài quần: hạ gấu, phồng nhẹ quanh hông, cắt cạp quần nằm dưới áo
    import bmesh
    A=[m for n,m in L if any(k in n.lower() for k in('crude_t-shirt','polo'))]; Q=[m for n,m in L if any(k in n.lower() for k in('pants','shorts'))]
    if not A or not Q: return
    a=A[0]; z0=min(v.co.z for v in a.vertices); N=[v.normal.copy() for v in a.vertices]
    for v,n in zip(a.vertices,N):
        t=max(0,1-(v.co.z-z0)/.20)
        if abs(v.co.x)<.24 and t>0: v.co+=Vector((n.x,n.y,0))*.017*min(1,t*1.6); v.co.z-=.045*t
    z0-=.045
    for m in Q: bm=bmesh.new(); bm.from_mesh(m); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>z0+(.055 if any('t-shirt' in n.lower() for n,_ in L) else .13)],context='VERTS'); bm.to_mesh(m); bm.free()
def dongphuc_hs(L,nam):      # sơ mi trắng, cổ và nẹp viền xanh đậm
    import bmesh
    for n,m in L:
        if 't-shirt' in n.lower(): m.materials.clear(); m.materials.append(mt('somi',TRANG_)); [setattr(p,'material_index',0) for p in m.polygons]
    T,V=bvh_(L,lambda n:'t-shirt' in n); T2,_=bvh_(L[:1],lambda n:True)
    zt=max(v.z for v in V); co=[v for v in V if v.z>zt-.035]; cy=sum(v.y for v in co)/len(co); bm=bmesh.new(); P=[]; n=56
    for i in range(n+1):
        a=math.radians(-90+5+350*i/n); g=abs((i/n)*2-1); f=max(0,(g-.55)/.45)      # g=1 ở phía trước
        ro=.108+(.020*f**2 if nam else .016*math.sin(math.pi*min(1,f))) ; vong=[]
        if not nam: ro=.120-.022*max(0,(g-.9)/.1)**2
        zg=zt-.030*max(0,g-.3)
        for r_ in(.056,.064,.074,.084,.094,ro-.006,ro):
            r_=min(r_,ro); x,y=r_*math.cos(a),cy+r_*math.sin(a)*1.02; t=T.ray_cast(Vector((x,y,zt+.3)),Vector((0,0,-1)))[0]
            vong.append(Vector((x,y,min(zg,max(t.z if t else zg,zt-.115))+.010)))
        vong[2].z=max(vong[2].z,zg-.004); vong[1].z=zg+.012; vong[0].z=zg+.016
        P.append([bm.verts.new(v) for v in vong])
    for a,b in zip(P,P[1:]):
        for j in range(6): f=bm.faces.new((a[j],a[j+1],b[j+1],b[j])); f.material_index=1 if j==5 else 0; f.smooth=True
    # nẹp áo
    vt=min((v for v in V if abs(v.x)<.02),key=lambda v:v.y); zd=min(v.z for v in V if abs(v.x)<.03 and v.y<cy); Q=[]
    for i in range(41):
        z=zt-.075-(zt-.075-zd-.01)*i/40; q=[]
        for x in(.012,.0185):
            t=T.ray_cast(Vector((x,-1.5,z)),Vector((0,1,0)))[0]
            if t: q.append(bm.verts.new((x,t.y-.004,z)))
        Q.append(q)
    for a,b in zip(Q,Q[1:]):
        if len(a)==2==len(b): bm.faces.new((a[0],a[1],b[1],b[0])).material_index=1
    me=bpy.data.meshes.new('co_ao'); bm.to_mesh(me); me.materials.append(mt('somi_co',TRANG_)); me.materials.append(mt('vien',XANH_)); L.append(('co_ao',me))
def aodai(L,NHOM,X):      # áo dài trắng: thân ôm, tay dài, cổ đứng, hai tà
    import bmesh
    b=L[0][1]; tay=[]; canh=[]
    for v in b.vertices:
        g=max([g for g in v.groups if g.group<len(NHOM) and NHOM[g.group]],key=lambda g:g.weight,default=None); w=NHOM[g.group] if g else ''; canh.append(any(k in w for k in('arm','shoulder','clavicle')))
        tay.append(any(k in w for k in('wrist','finger','metacarpal','head','jaw','eye','tongue','oris','levator','risorius','orbicul','special','temporalis')) or 'leg' in w and v.co.z<X['upperleg01.L']-.12)
    bm=bmesh.new(); bm.from_mesh(b); bm.verts.ensure_lookup_table(); lt_=bm.verts.layers.int.new('canh')
    for v in bm.verts: v[lt_]=int(canh[v.index])
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if tay[v.index]],context='VERTS')
    zc=X['neck02']+.004; zh=X['upperleg01.L']-.05
    for z,o in((zc,1),(zh,-1)): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z),plane_no=(0,0,o),clear_outer=True)
    # chỉ giữ mảng lớn nhất
    con=set(bm.verts); lon=[]
    while con:
        s0=[con.pop()]; m=list(s0)
        while s0:
            for e in s0.pop().link_edges:
                for v in e.verts:
                    if v in con: con.discard(v); s0.append(v); m.append(v)
        if len(m)>len(lon): lon=m
    lon=set(lon); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v not in lon],context='VERTS')
    for _ in range(38): bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary and not v[lt_] and v.co.z<X['neck02']-.09],factor=.5,use_axis_x=False,use_axis_y=True,use_axis_z=False)
    for _ in range(6): bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.normal_update(); N_={v:v.normal.copy() for v in bm.verts}
    for v in bm.verts: v.co+=N_[v]*(.018 if v.co.z<X['neck02']-.05 else .007)
    for f in bm.faces: f.material_index=0; f.smooth=True
    than=([v.co.copy() for v in bm.verts],[tuple(v.index for v in f.verts) for f in bm.faces if not any(v[lt_] for v in f.verts)]) if not bm.verts.index_update() else 0
    me=bpy.data.meshes.new('ao_dai'); bm.to_mesh(me); me.materials.clear(); me.materials.append(mt('aodai',(.82,.82,.83),.62)); L.append(('aodai',me))
    # bỏ phần da nằm dưới áo
    bo=bmesh.new(); bo.from_mesh(b); bo.verts.ensure_lookup_table(); bmesh.ops.delete(bo,geom=[v for v in bo.verts if not tay[v.index] and zh<v.co.z<zc-.03 and not any(tay[w.index] for e in v.link_edges for w in e.verts)],context='VERTS'); bo.to_mesh(b)
    from mathutils.bvhtree import BVHTree
    V=[];F=[]
    for n,m in L:
        if 'pants' in n.lower(): V+=[v.co.copy() for v in m.vertices]; F+=[tuple(p.vertices) for p in m.polygons]
    k=len(V); V+=than[0]; F+=[tuple(k+i for i in f) for f in than[1]]; T=BVHTree.FromPolygons(V,F); z0=min(v.co.z for _,m in L for v in m.vertices); zw=X['upperleg01.L']+.09; zk=z0+.085; bt=bmesh.new()
    for d in(-1,1):      # tà trước, tà sau
        H=[]; yt=None; n=34; mx=22
        for i in range(n+1):
            t=i/n; z=zw+(zk-zw)*t; w=.135+.050*min(1,t*2.2)+.018*t; y=[]
            for x in(-.10,-.05,0,.05,.10):
                h=T.ray_cast(Vector((x,1.5*d,z)),Vector((0,-d,0)))[0]
                if h and abs(h.y)<.6: y.append(h.y*d)
            ym=(max(y) if y else yt)+.010*min(1,3*t)+.002; yt=ym if yt is None else max(yt-.006,min(yt+.03,ym)); h_=[]
            for j in range(mx+1):
                u=2*j/mx-1; x=w*u; c=.055*(1-t*.75)*u*u; song=.012*t*math.sin(u*8+d)+.006*t*math.sin(u*17)
                h=T.ray_cast(Vector((x,1.5*d,z)),Vector((0,-d,0)))[0]; yy=yt-c+song
                if h and abs(h.y)<.6: yy=max(yy,h.y*d+.003+.004*min(1,3*t)) if t>.12 else h.y*d+.002+.02*t
                h_.append(bt.verts.new((x,yy*d,z)))
            H.append(h_)
        for a,b_ in zip(H,H[1:]):
            for j in range(mx): bt.faces.new((a[j],a[j+1],b_[j+1],b_[j])).smooth=True
    for _ in range(2): bmesh.ops.smooth_vert(bt,verts=[v for v in bt.verts if not v.is_boundary],factor=.4,use_axis_x=False,use_axis_y=True,use_axis_z=False)
    me=bpy.data.meshes.new('ta_ao'); bt.to_mesh(me); me.materials.append(mt('aodai2',(.82,.82,.83),.62)); L.append(('ta',me))
def dobep(L,khan):      # áo bếp hai hàng nút, khăn cổ, tạp dề buộc eo, mũ cao
    import bmesh
    trang=mt('bep_trang',(.84,.84,.82),.75); den=mt('bep_nut',(.02,.02,.022),.35); td=mt('bep_tapde',(.030,.034,.042),.85); kh=mt('bep_khan',khan,.7)
    for n,m in L:
        if 'sweater' in n.lower() or 't-shirt' in n.lower(): m.materials.clear(); m.materials.append(trang); [setattr(p,'material_index',0) for p in m.polygons]
    ao=lambda n:'sweater' in n or 't-shirt' in n; T,V=bvh_(L,ao); T0,V0=bvh_(L,lambda n:not any(k in n for k in('shoes','eye'))); zt=max(v.z for v in V); cy=sum(v.y for v in V if v.z>zt-.04)/len([v for v in V if v.z>zt-.04]); z0=min(v.z for _,m in L for v in [q.co for q in m.vertices]); h=max(v.z for v in V0)-z0
    # hai hàng nút
    bm=bmesh.new()
    for s in(-1,1):
        for i in range(5):
            z=zt-.115-i*.075; t=T.ray_cast(Vector((s*(.062-.003*i),-1.5,z)),Vector((0,1,0)))
            if t[0] and t[0].y<cy: q=bmesh.ops.create_uvsphere(bm,u_segments=14,v_segments=8,radius=.0085)['verts']; bmesh.ops.scale(bm,vec=(1,.5,1),verts=q); bmesh.ops.translate(bm,vec=t[0],verts=q)
    me=bpy.data.meshes.new('nut'); bm.to_mesh(me); me.materials.append(den); L.append(('nut',me))
    # nẹp vạt áo chéo
    bm=bmesh.new(); P=[]
    for i in range(30):
        z=zt-.065-i*.0125; q=[T.ray_cast(Vector((.088-.0004*i+d,-1.5,z)),Vector((0,1,0)))[0] for d in(0,.004)]
        if all(q) and max(k.y for k in q)<cy: P.append([bm.verts.new(k+Vector((0,-.0015,0))) for k in q])
    [bm.faces.new((a[0],a[1],b[1],b[0])) for a,b in zip(P,P[1:])]; me=bpy.data.meshes.new('nep'); bm.to_mesh(me); me.materials.append(mt('bep_nep',(.45,.45,.44))); L.append(('nep',me))
    vong=lambda T,z,a,c,r=1.0: T.ray_cast(Vector((c[0]+r*math.cos(a),c[1]+r*math.sin(a),z)),Vector((-math.cos(a),-math.sin(a),0)))[0]
    def ong_(ten,H,m,kin=True):      # lưới từ các vòng điểm
        bm=bmesh.new(); R=[[bm.verts.new(p) for p in q] for q in H]; n=len(H[0])
        for a,b in zip(R,R[1:]):
            for j in range(n if kin else n-1): bm.faces.new((a[j],a[(j+1)%n],b[(j+1)%n],b[j])).smooth=True
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(ten); bm.to_mesh(me); me.materials.append(m); L.append((ten,me))
    # khăn cổ
    n=40; c=(0,cy); H=[]
    for z,e in((zt-.028,.014),(zt-.012,.022),(zt+.010,.020),(zt+.022,.008)): H.append([Vector((c[0]+k*math.cos(a),c[1]+k*math.sin(a),z-.018*max(0,-math.sin(a)))) for a in[j*2*math.pi/n for j in range(n)] for k in[min(.105,((lambda q:(q.xy-Vector(c)).length if q else .07)(vong(T0,zt+.012,a,c,.14)))+e)]])
    ong_('khan',H,kh)
    g=T.ray_cast(Vector((0,-1.5,zt-.06)),Vector((0,1,0)))[0]; bm=bmesh.new()
    if g:
        for sx,rz in((-.018,.25),(.018,-.25)): q=bmesh.ops.create_cube(bm,size=1)['verts']; bmesh.ops.scale(bm,vec=(.030,.012,.085),verts=q); bmesh.ops.rotate(bm,cent=(0,0,0),matrix=Matrix.Rotation(rz,3,'Y'),verts=q); bmesh.ops.translate(bm,vec=(sx,g.y-.012,zt-.072),verts=q)
        q=bmesh.ops.create_uvsphere(bm,u_segments=14,v_segments=8,radius=.018)['verts']; bmesh.ops.translate(bm,vec=(0,g.y-.016,zt-.036),verts=q); me=bpy.data.meshes.new('nutkhan'); bm.to_mesh(me); me.materials.append(kh); L.append(('nutkhan',me))
    # tạp dề: vòng quanh hông, vải thả xuống dưới gối
    VV=[];FF=[]
    for nm,m in L:
        if 'pants' in nm.lower() or ao(nm.lower()): k=len(VV); VV+=[v.co.copy() for v in m.vertices]; FF+=[tuple(k+i for i in p.vertices) for p in m.polygons if all(abs(m.vertices[i].co.x)<.215 and m.vertices[i].co.y>-.20 for i in p.vertices)]
    from mathutils.bvhtree import BVHTree
    TT_=BVHTree.FromPolygons(VV,FF); zw=z0+.605*h; zk=z0+.30*h; ys=[v.y for v in VV if abs(v.z-zw)<.03 and abs(v.x)<.2]; c=(0,(min(ys)+max(ys))/2); n=72; H=[]; tr=None; m_=26
    goc=[math.radians(-90-128+256*j/(n-1)) for j in range(n)]
    for i in range(m_+1):
        z=zw+(zk-zw)*i/m_; k=[]
        for j,a in enumerate(goc): q=vong(TT_,z,a,c); r_=((q.xy-Vector(c)).length if q else 0)+.012; k.append(r_)
        for _ in range(6): k=[max(k[j],(k[max(0,j-1)]+k[j]+k[min(n-1,j+1)])/3) for j in range(n)]
        if tr: k=[max(a,b-.0005) for a,b in zip(k,tr)]
        tr=k; H.append([Vector((c[0]+(r_+.005*i/m_*math.sin(j*.55))*math.cos(a),c[1]+(r_+.005*i/m_*math.sin(j*.55))*math.sin(a),z)) for j,(a,r_) in enumerate(zip(goc,k))])
    ong_('tapde',H,td,False); H=[]
    for z,e in((zw-.030,.016),(zw-.026,.021),(zw+.008,.021),(zw+.012,.012)):
        k=[((lambda q:(q.xy-Vector(c)).length if q else .15)(vong(TT_,zw,a,c)))+e for a in[j*2*math.pi/n for j in range(n)]]
        for _ in range(6): k=[max(k[j],(k[j-1]+k[j]+k[(j+1)%n])/3) for j in range(n)]
        H.append([Vector((c[0]+r_*math.cos(j*2*math.pi/n),c[1]+r_*math.sin(j*2*math.pi/n),z)) for j,r_ in enumerate(k)])
    ong_('dai',H,td)
    # mũ bếp cao, xếp nếp
    zd=max(v.z for v in V0); D_=[v for v in V0 if v.z>zd-.10]; c=((min(v.x for v in D_)+max(v.x for v in D_))/2,(min(v.y for v in D_)+max(v.y for v in D_))/2); zb=zd-.072; n=96; k=[]
    for j in range(n): a=j*2*math.pi/n; q=[vong(T0,zb+e,a,c,.4) for e in(-.0,.02,.04)]; k.append(max([(p.xy-Vector(c)).length for p in q if p] or [.09])+.005)
    for _ in range(12): k=[max(k[j],(k[j-1]+k[j]+k[(j+1)%n])/3) for j in range(n)]
    tb=sum(k)/n; H=[]
    for z,f,t,nep in((0,1,0,0),(.03,1,.2,0),(.075,1.0,.5,0),(.080,.985,.6,.0),(.10,1.02,.8,.004),(.15,1.10,1,.006),(.19,1.17,1,.007),(.215,1.17,1,.006),(.228,1.08,1,.005),(.232,.8,1,.004),(.230,.4,1,.001),(.229,.02,1,0)):
        H.append([Vector((c[0]+q*math.cos(a),c[1]+q*math.sin(a)+.02*z,zb+z+(.022*(-math.sin(a)) if z<.08 else .022*(-math.sin(a))*max(0,1-(z-.08)/.1)))) for j in range(n) for a in[j*2*math.pi/n] for q in[(k[j]*(1-t)+tb*t)*f+nep*math.cos(24*a)]])
    ong_('mu',H,trang)
def baoho(L,mu,ao_):      # mũ bảo hộ và áo phản quang bám theo dáng
    import bmesh
    mm=mt('bh_mu',mu,.28); ma_=mt('bh_ao',ao_,.75); mp=mt('bh_phan_quang',(.78,.80,.80),.25); den=mt('bh_den',(.02,.02,.022),.5)
    ao=lambda n:'t-shirt' in n; T,V=bvh_(L,ao); T0,V0=bvh_(L,lambda n:not any(k in n for k in('shoes','eye'))); zt=max(v.z for v in V); zd=max(v.z for v in V0); z0=min(v.co.z for _,m in L for v in m.vertices); h=zd-z0
    c=(0,sum(v.y for v in V if v.z>zt-.05)/len([v for v in V if v.z>zt-.05])); n=96; zb=z0+.565*h; bm=bmesh.new(); H=[]; m_=40
    for i in range(m_+1):      # thân áo: quét vòng quanh ngực, bỏ cánh tay bằng giới hạn bề ngang
        z=zb+(zt-.050-zb)*i/m_; k=[]
        for j in range(n):
            a=2*math.pi*j/n; u=Vector((math.cos(a),math.sin(a),0)); q=T.ray_cast(Vector((c[0],c[1],z)),u); d=.10
            while q[0] and T.ray_cast(q[0]+u*.004,u)[0] and T.ray_cast(q[0]+u*.004,u)[3]<.012: q=T.ray_cast(q[0]+u*.004,u)
            if q[0]: d=(q[0].xy-Vector(c)).length
            k.append(min(d,.205/max(.25,abs(math.cos(a))))+.013)
        for _ in range(5): k=[max(k[j],(k[j-1]+k[j]+k[(j+1)%n])/3) for j in range(n)]
        H.append([Vector((c[0]+k[j]*math.cos(2*math.pi*j/n),c[1]+k[j]*math.sin(2*math.pi*j/n),z)) for j in range(n)])
    R=[[bm.verts.new(p) for p in q] for q in H]
    for i in range(m_):
        t=(i+.5)/m_
        for j in range(n):
            a=(360*(j+.5)/n)%360; tr=min(abs(a-270),abs(a-90)); ben=min(a,360-a) if a<90 or a>270 else abs(a-180)
            if a>180 and tr<3+max(0,t-.62)*62: continue            # cổ chữ V, hở nẹp trước
            if ben<34 and t>.60: continue                                    # nách
            f=bm.faces.new((R[i][j],R[i][(j+1)%n],R[i+1][(j+1)%n],R[i+1][j])); f.smooth=True; f.material_index=1 if .14<t<.24 or .40<t<.50 or (t>=.50 and 17<tr<26) else 0
    bmesh.ops.solidify(bm,geom=bm.faces[:],thickness=.004); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('ao_bh'); bm.to_mesh(me); [me.materials.append(q) for q in(ma_,mp)]; L.append(('ao_bh',me))
    D_=[v for v in V0 if v.z>zd-.09]; c=((min(v.x for v in D_)+max(v.x for v in D_))/2,(min(v.y for v in D_)+max(v.y for v in D_))/2); rx=(max(v.x for v in D_)-min(v.x for v in D_))/2+.014; ry=(max(v.y for v in D_)-min(v.y for v in D_))/2+.014; zv=zd-.082; bm=bmesh.new(); H=[]; hv=.112
    for i in range(15):
        t=i/14*math.pi/2; H.append([Vector((c[0]+rx*math.cos(t)**.72*math.cos(a),c[1]+ry*math.cos(t)**.72*math.sin(a),zv+hv*math.sin(t)+(.007 if abs(math.cos(a))<.13 and i>2 else 0))) for a in[2*math.pi*j/72 for j in range(72)]])
    vien=[[Vector((c[0]+(rx+e+.004)*math.cos(a),c[1]+(ry+e+(.040 if e else 0)*max(0,-math.sin(a))**2+.004)*math.sin(a),zv+dz-(.012*max(0,-math.sin(a)) if e else 0))) for a in[2*math.pi*j/72 for j in range(72)]] for e,dz in((0,-.012),(.016,-.012),(.016,-.006),(0,.004))]
    for Q in(H,vien):
        R=[[bm.verts.new(p) for p in q] for q in Q]
        for a_,b_ in zip(R,R[1:]):
            for j in range(72): bm.faces.new((a_[j],a_[(j+1)%72],b_[(j+1)%72],b_[j])).smooth=True
        if Q is H: bm.faces.new(R[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('mu_bh'); bm.to_mesh(me); me.materials.append(mm); L.append(('mu_bh',me))
def vot(R,ma):      # vợt bóng bàn
    q=R.matrix_world@R.pose.bones['wrist.R'].tail; bpy.ops.mesh.primitive_cylinder_add(radius=.078,depth=.012,location=q+Vector((0,-.15,.06)),rotation=(1.2,0,0)); o=bpy.context.object; o.data.materials.append(mt('vot',(.5,.03,.02),.6)); o.name='vot'
def dung(ma):
    nam,tuoi,can,cao,da,toc,do,dang,buoc=NG[ma]
    mc=TS.get_default_macro_info_dict(); mc.update(gender=.98 if nam else .02,age=tuoi,muscle=.5,weight=can,height=cao,proportions=.62,cupsize=.42,firmness=.6); mc['race']={'asian':1.0,'caucasian':0,'african':0}
    B=H.create_human(macro_detail_dict=mc); H.set_character_skin(tim('skins',da,'.mhmat'),B,skin_type='ENHANCED_SSS')
    R=H.add_builtin_rig(B,'default')
    for t,w in(('mouth-corner-puller',.75),('mouth-elevation',.12),('eye-left-slit',.18),('eye-right-slit',.18)):      # nét cười nhẹ
        try: TS.load_target(B,glob.glob(f'{MB}/extensions/**/expression/units/asian/{t}.target.gz',recursive=True)[0],weight=w*(CUOI.get(ma,1)),name='bc_'+t)
        except Exception as e: print('NET CUOI LOI',t,repr(e)[:160])
    ds=[('eyes','low-poly','Eyes'),('eyebrows','eyebrow001' if nam else 'eyebrow010','Eyebrows'),('eyelashes','eyelashes01','Eyelashes'),('hair',toc,'Hair')]
    for d,n,k in ds:
        o=H.add_mhclo_asset(tim(d,n),B,asset_type=k,subdiv_levels=0)
        if k=='Hair': nhuom(o,(.30,.29,.28) if tuoi>.9 else (.016,.012,.010))
    for n,c in do:
        o=H.add_mhclo_asset(tim('clothes',n),B,asset_type='Clothes',subdiv_levels=1)
        if c: nhuom(o,c)
        if os.path.exists(f'{DP}/{n}.png'):      # đồng phục trường
            for t in [t for q in o.material_slots if q.material and q.material.use_nodes for t in q.material.node_tree.nodes if t.type=='TEX_IMAGE' and t.image and 'diffuse' in (t.image.filepath+t.image.name)]: t.image=bpy.data.images.load(f'{DP}/{n}.png'); t.image.pack()
    A.import_bvh_file_as_pose(R,tim('poses',dang,'.bvh')); bpy.context.view_layer.update()
    if buoc:
        X=Vector((1,0,0)); s=1 if ma in 'at' else -1
        for l,q in(('L',s),('R',-s)):
            quay(R,'upperleg01.'+l,X,-buoc*q); quay(R,'lowerleg01.'+l,X,(6 if q>0 else 26)); quay(R,'foot.'+l,X,(-8 if q>0 else 14)); quay(R,'upperarm01.'+l,X,buoc*.6*q); quay(R,'lowerarm01.'+l,X,-5)
    for l,q in(('L',1),('R',-1)):
        if KHEP.get(ma): quay(R,'upperarm01.'+l,Vector((0,1,0)),KHEP[ma]*q)
    for t,tr,d in CUCHI.get(ma,[]): quay(R,t,Vector(tr),d)
    if ma in 'lm': vot(R,ma)
    XB=set(R.pose.bones.keys()); NHOM=[g.name if g.name in XB else '' for g in B.vertex_groups]; XG={k:(R.matrix_world@R.pose.bones[k].head).z for k in('neck02','neck03','upperleg01.L','spine03')}
    dg=bpy.context.evaluated_depsgraph_get(); L=[]
    for o in [B]+[c for c in bpy.context.scene.objects if c.type=='MESH' and c!=B and not c.get('xong')]:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg); me.transform(o.matrix_world); L.append((o.name,me))
    if ma in 'abghio': dongphuc_hs(L,ma in 'agio')
    if ma in 'csy': aodai(L,NHOM,XG)
    if ma in BALO: balo(ma,L,BALO[ma])
    if ma in 'fjkpqrtu': cavat(L,ma in 'krt')
    if ma=='f': bia(L,R)
    if ma in BAOHO: baoho(L,*BAOHO[ma])
    if ma.startswith('hk'): tha_ao(L)
    if ma=='ks2': bia(L,R)
    if ma in 'dqz': dobep(L,{'d':(.42,.12,.03),'q':(.05,.16,.10),'z':(.02,.05,.16)}[ma]); print('TAY',ma,[[round(q,3) for q in R.matrix_world@R.pose.bones['wrist.'+k].tail] for k in 'LR'],flush=True)
    for o in list(bpy.context.scene.objects):
        if not o.get('xong'): bpy.data.objects.remove(o)
    z=min(v.co.z for _,m in L for v in m.vertices); OB=[]
    for n,m in L:
        m.transform(Matrix.Translation((0,0,-z))); q=bpy.data.objects.new(f'ng_{ma}_{len(OB)}',m); q['xong']=1; bpy.context.scene.collection.objects.link(q); OB.append(q)
    with bpy.context.temp_override(active_object=OB[0],selected_editable_objects=OB,object=OB[0]): bpy.ops.object.join()
    o=OB[0]; o.name=o.data.name='ng_'+ma; h=max(v.co.z for v in o.data.vertices); print('NGUOI',ma,'cao',round(h,2),'mặt',len(o.data.polygons),flush=True); return o
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
    if not a: raise SystemExit(__doc__)
    ds=a[0].split(',') if ',' in a[0] or a[0] in NG else list(a[0]); ra=os.path.abspath(a[1] if len(a)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','nguoi3d')); spp=int(a[2]) if len(a)>2 else 8; os.makedirs(ra,exist_ok=True); la=[m for m in ds if m not in NG]
    if la: raise SystemExit(f'Không có mã {la}. Có: {" ".join(NG)}')
    sc=bpy.context.scene; O=[]
    def anh_(t): return {n.image for n in t.nodes if n.type=='TEX_IMAGE' and n.image}|{i for n in t.nodes if n.type=='GROUP' and n.node_tree for i in anh_(n.node_tree)}
    for m in ds:
        o=dung(m); O.append(o)
        for i in {i for q in o.data.materials if q and q.use_nodes for i in anh_(q.node_tree)}:      # đóng kèm mọi ảnh, kể cả ảnh da trong nhóm nút con
            if max(i.size)>1024: k=1024/max(i.size); i.pixels[0]; i.scale(int(i.size[0]*k),int(i.size[1]*k)); i.pack()
            elif not i.packed_file: i.pack()
        o.vertex_groups.clear(); f=f'{ra}/{m}.blend'; bpy.data.libraries.write(f,{o},fake_user=True,compress=True); print('GHI',f,os.path.getsize(f)//1024,'KB',flush=True)
    for i,o in enumerate(O): o.location=(i*.95,0,0); o.rotation_euler[2]=.35
    me=bpy.data.meshes.new('san'); me.from_pydata([(-20,-20,0),(30,-20,0),(30,20,0),(-20,20,0)],[],[(0,1,2,3)]); sc.collection.objects.link(bpy.data.objects.new('san',me))
    l=bpy.data.lights.new('n','SUN'); l.energy=4; q=bpy.data.objects.new('n',l); q.rotation_euler=(.75,.1,-.5); sc.collection.objects.link(q); w=sc.world=bpy.data.worlds.new('w'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.7,1,1)
    c=bpy.data.cameras.new('c'); c.lens=50; q=bpy.data.objects.new('c',c); n=len(O); q.location=((n-1)*.475,-max(3.4,n*1.35),1.05); q.rotation_euler=(math.radians(90),0,0); sc.collection.objects.link(q); sc.camera=q
    sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=-.75; sc.render.resolution_x=1200; sc.render.resolution_y=800; sc.render.filepath=ra+'/xem-thu.png'; bpy.ops.render.render(write_still=True); print('XONG',ra+'/xem-thu.png')
