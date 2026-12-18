import sys,cv2,numpy as np
sys.path.insert(0,'../whiteboard_v3')
import build_board as b
a=[]
for i,k in enumerate(b.main+b.small):
 p=cv2.imread(str(b.base/b.art(k)))
 y,x=np.where(cv2.cvtColor(p,cv2.COLOR_BGR2GRAY)<240)
 im=cv2.resize(p[y.min():y.max(),x.min():x.max()],(128,98),interpolation=cv2.INTER_AREA)
 cv2.putText(im,str(i),(0,15),0,.5,(30,20,255),1)
 a.append(im)
cv2.imwrite('key.jpg',np.vstack([np.hstack(a[i:i+7]) for i in range(0,len(a),7)]))
