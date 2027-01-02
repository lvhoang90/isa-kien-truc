# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
"""Dấu hiệu: ngôi nhà năm cạnh bị cắt bởi bốn đường chong chóng quanh ô cửa vuông xoay 24 độ."""
import math, numpy as np; from shapely.geometry import Polygon, LineString
from shapely import affinity
def dau(goc=24, a=13, khe=3.4, tam=(50,57), nha=((4,98),(4,38),(50,2),(96,38),(96,98))):
    H=Polygon(nha); c=np.array(tam); g=math.radians(goc); u=np.array([math.cos(g),math.sin(g)]); v=np.array([-u[1],u[0]])
    Q=[c+a*(s*u+t*v) for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))]; cat=Polygon(Q).buffer(0)
    for i in range(4):
        p,q=Q[i],Q[(i+1)%4]; d=(q-p)/np.linalg.norm(q-p); cat=cat.union(LineString([p,p+d*200]).buffer(khe/2,cap_style=2))
    R=[x for x in H.difference(cat).geoms]; R.sort(key=lambda r:math.atan2(r.centroid.y-c[1],r.centroid.x-c[0])); return R,Q
def d(r): return 'M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in list(r.exterior.coords)[:-1])+'Z'
if __name__=='__main__':
    o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 250" width="1680">'+'<rect width="560" height="125" fill="#f5f1e8"/><rect y="125" width="560" height="125" fill="#10233f"/>'
    V=[dict(),dict(a=17),dict(goc=-24),dict(a=15,khe=2.4,nha=((4,98),(4,46),(62,2),(96,30),(96,98))),dict(a=15,nha=((14,98),(2,42),(50,2),(98,42),(86,98)),tam=(50,54))]
    for i,k in enumerate(V):
        R,_=dau(**k); print([len(r.exterior.coords)-1 for r in R],[round(r.area) for r in R])
        for y,C in ((12,('#b9472c','#1f4e8c','#9db4c9','#c8963e')),(137,('#d9583a','#3f7fd0','#f3ecdc','#dcae57'))): o+=f'<g transform="translate({8+i*111} {y})">'+''.join(f'<path d="{d(r)}" fill="{c}"/>' for r,c in zip(R,(C[0],C[1],C[2],C[3])))+'</g>'
    open('thu.svg','w').write(o+'</svg>')
