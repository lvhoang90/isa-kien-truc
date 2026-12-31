# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. CC BY 4.0, xem LICENSE.txt
"""Tấm người sau ô cửa: 8 ô (4 ngồi làm việc, 4 đứng), nền trong suốt. Chạy thap_nguoi_o_cua.py <ô 0-7> <ra.png> cho từng ô, rồi ghép lưới 4 x 2 thành assets/thap/nguoi_o_cua.png."""
import sys,os,bpy
from nen3d import *; import nen3d as K, xep_nguoi as C, noi_that as N; moi(); i=int(sys.argv[1]); ma,g=(('r',-75),('h',150),('r',115),('i',-140),('e',20),('j',-30),('k',165),('p',60))[i]
M['ban']=vl('ban',(.42,.30,.19),.5); M['den_']=vl('den_',(.03,.03,.035),.4); M['man']=phat('man',(.55,.75,1),2.2); M['ghe_']=vl('ghe_',(.06,.08,.11),.8); M['giay']=vl('giay',(.8,.8,.78),.8)
if i<4:
    r=math.radians(g); e=Vector((math.sin(r),-math.cos(r))); v=Vector((e.y,-e.x)); T=lambda a,b,z:(e.x*a+v.x*b,e.y*a+v.y*b,z)
    def hx(a,b,l,w,z0,z1,m): khoi([T(a+s*l/2,b+t*w/2,z) for z in(z0,z1) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3),(4,5,6,7)]+[(k,(k+1)%4,4+(k+1)%4,4+k) for k in range(4)],m)
    hx(.62,0,.62,1.25,.70,.74,'ban'); [hx(.62+a*.27,b*.58,.04,.04,0,.70,'den_') for a in(-1,1) for b in(-1,1)]; hx(.78,.12,.03,.56,.84,1.18,'den_'); hx(.763,.12,.006,.53,.855,1.165,'man'); hx(.80,.12,.05,.05,.74,.86,'den_'); hx(.55,-.42,.22,.30,.74,.80,'giay'); hx(-.04,0,.46,.46,.40,.45,'ghe_'); hx(-.27,0,.05,.44,.50,1.02,'ghe_'); hx(-.04,0,.06,.06,0,.40,'den_')
chot(); C.nguoi(ma,0,0,g,z=0)
l=bpy.data.lights.new('a','AREA'); l.energy=95; l.size=3.2; o=bpy.data.objects.new('a',l); o.location=(0,-.5,2.75); K.sc.collection.objects.link(o)
w=K.sc.world or bpy.data.worlds.new('w'); K.sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=.45; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); K.sc.render.film_transparent=True
K.may((0,-12,1.0),(0,0,1.0),216); o=K.sc.camera; o.data.type='ORTHO'; o.data.ortho_scale=2.0; K.sc.view_settings.view_transform='Standard'; K.sc.render.image_settings.color_mode='RGBA'
K.chup(os.path.abspath(sys.argv[2]),24,512,(1,1)); print('XONG'); os._exit(0)
