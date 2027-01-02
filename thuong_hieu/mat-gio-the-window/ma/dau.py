# Bản quyền (c) 2027 Lương Việt Hoàng, Viện ISA. Giấy phép CC BY 4.0, xem LICENSE.txt
import math, numpy as np
TA=(50,59)      # tâm mắt, hơi thấp và ở giữa như tòa nhà
def vien(t,n=2.7,a=37,b=57,c=(50,60)):      # dáng tòa nhà: siêu elip thuôn đỉnh
    x,y=math.cos(t),math.sin(t); r=(abs(x)**n+abs(y)**n)**(-1/n); X,Y=x*r,y*r; w=1-.20*max(0,-Y)**1.6; return np.array([c[0]+a*X*w,c[1]+b*Y])
def mat(t,a=12.5,b=17,c=TA): return np.array([c[0]+a*math.cos(t),c[1]+b*math.sin(t)])
def canh(N=14,xoay=.55,mo=.62,khe=.0,cong=.5):
    """N cánh gió: đáy nằm trên viền, mũi chạm mi mắt, cong theo chiều gió."""
    o=[]
    for i in range(N):
        t0=2*math.pi*i/N-math.pi/2; t1=t0+2*math.pi/N*mo; p,q=vien(t0),vien(t1); e=mat(t0+xoay+.0); e2=mat(t1+xoay*.55)
        tm=(t0+t1)/2; arc=[vien(t0+(t1-t0)*k/6) for k in range(7)]
        m1=vien(t0+xoay*.5)*(1-cong)+mat(t0+xoay*.5)*cong; m2=vien(t1+xoay*.5)*(1-cong)+mat(t1+xoay*.5)*cong
        o.append((tm,'M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in arc)+f'Q{m2[0]:.2f} {m2[1]:.2f} {e[0]:.2f} {e[1]:.2f}Q{m1[0]:.2f} {m1[1]:.2f} {p[0]:.2f} {p[1]:.2f}Z'))
    return o
def mau(t,nen='s'):
    y=math.sin(t); x=math.cos(t)
    L=dict(s=('#0E3B43','#2F7F86','#B8643A','#C2255C'),t=('#F4EFE6','#9ED3D0','#E39A6B','#F0568A'))[nen]
    return L[3] if y>.80 else L[2] if y>.25 else L[1] if y>-.45 else L[0]
def svgm(nen='s',**k): return ''.join(f'<path d="{d}" fill="{mau(t,nen)}"/>' for t,d in canh(**k))
if __name__=='__main__':
    K=[dict(),dict(N=18,xoay=.8,mo=.66),dict(N=11,xoay=.9,mo=.74,cong=.6),dict(N=9,xoay=1.1,mo=.8,cong=.6),dict(N=12,xoay=1.3,mo=.8,cong=.45)]
    o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 270" width="1680"><rect width="620" height="135" fill="#F6F2EA"/><rect y="135" width="620" height="135" fill="#0B2A30"/>'
    for i,k in enumerate(K): o+=f'<g transform="translate({10+i*120} 8)">{svgm("s",**k)}</g><g transform="translate({10+i*120} 143)">{svgm("t",**k)}</g>'
    open('thu.svg','w').write(o+'</svg>')
