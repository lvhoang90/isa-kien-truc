# Bản quyền (c) 2026 Lương Việt Hoàng, Viện ISA. CC BY 4.0, có thể dùng lại theo GPL-3.0. Xem LICENSE.txt
"""Tô lại vải ba bộ đồ CC0 thành đồng phục: sơ mi xanh, chân váy hoặc quần đen, vest. Cần opencv-python, numpy.
    python dong_phuc.py <thư mục MPFB>    -> ghi vào dong_phuc/*.png, tao_nguoi.py tự dùng. Màu viết theo thứ tự B, G, R."""
import os,sys
import cv2,numpy as np
D=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'mpfb')+'/extensions/.user/user_default/mpfb/data/clothes/%s/%s_diffuse.png'
def doc(n):
    I=cv2.imread(D%(n,n),-1); 
    return I if I.shape[2]==4 else np.dstack([I,np.full(I.shape[:2],255,np.uint8)])
def ghi(n,I): cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)),'dong_phuc',n+'.png'),np.clip(I,0,255).astype(np.uint8))
g=lambda I:I[...,:3].astype(float).mean(2)
def somi(I,nen,soc,k):      # nền sáng, sọc trắng (BGR)
    t=np.clip((I[...,2].astype(float)-45)/110,0,1)[...,None]*k; return np.array(nen)*(1-t)+np.array(soc)*t
# cô: sơ mi xanh kẻ sọc, chân váy đen
I=doc('female_elegantsuit01'); H,W=I.shape[:2]; y,x=np.mgrid[:H,:W]; y=y*640/H; x=x*640/W; vay=(x<508)&(y<350)&~((x<100)&(y>332))
O=I.astype(float); O[...,:3]=somi(I,(232,178,128),(250,240,228),.95); l=g(I)[...,None]; O[vay,:3]=(np.array((30,26,25))*l/70)[vay]; ghi('female_elegantsuit01',O)
# thầy: sơ mi xanh trơn, quần tây đen
I=doc('male_casualsuit03'); m=(g(I)>14).astype(np.uint8); n,lb,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)))
O=I.astype(float); O[...,:3]=somi(I,(238,196,152),(245,208,170),.6); quan=np.zeros(m.shape,bool)
for i in range(1,n):
    if st[i,4]>200000 and st[i,1]<H*.2 and I[lb==i][:,0].mean()>I[lb==i][:,2].mean()+20: quan|=cv2.dilate((lb==i).astype(np.uint8),np.ones((9,9)))>0
O[quan,:3]=(np.array((34,29,27))*(.8+.25*g(I)[...,None]/120))[quan]; print('quần',quan.mean()); ghi('male_casualsuit03',O)
# lãnh đạo: vest đen, sơ mi xanh, cà vạt xanh đậm
I=doc('male_elegantsuit01'); O=I.astype(float); s=g(I); hop=(x>215)&(x<320)&(y<125); trang=(s>110); b=I[...,0].astype(float)-I[...,2]
cv=hop&(b>14)|hop&(x>228)&(x<266)&(y>54)&(y<122)&(s>50); O[trang&~cv,:3]*=np.array((1.02,.90,.76)); O[cv,:3]=(np.array((96,40,18))*(.55+s[...,None]/210))[cv]; ghi('male_elegantsuit01',O)
