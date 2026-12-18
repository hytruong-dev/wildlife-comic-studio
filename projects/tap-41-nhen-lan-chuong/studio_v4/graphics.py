from pathlib import Path
import sys,os,cv2,numpy as np,subprocess as sp, json,math,re,time
import soundfile as sf
os.chdir(Path(__file__).resolve().parent)
sys.path.insert(0,str(Path('../whiteboard_v3').resolve()))
import build_board as old
sv,lv=old.sv,old.lv
root=old.root
cv2.setNumThreads(1)
def split_banners():
 for num in range(1,5):
  im=cv2.imread(f'banners/{num:02}.png')
  h,w=im.shape[:2]
  n=4 if num<4 else 1
  rows=(im.min(2)<155).sum(1)
  cuts=[0]
  for k in range(1,n):
   t=int(h*k/n); win=int(.075*h)
   cuts.append(t-win+int(np.argmin(rows[t-win:t+win]+.025*np.abs(np.arange(-win,win)))))
  cuts.append(h)
  for j,(a,b) in enumerate(zip(cuts,cuts[1:])):
   region=im[a:b]; y,x=np.where(region.min(2)<150)
   region=region[max(0,min(y)-7):max(y)+8,max(0,min(x)-7):max(x)+8]
   cv2.imwrite(f'banners/title{(num-1)*4+j:02}.png',region)
def loadbanner(n):
 im=cv2.imread(f'banners/title{n:02}.png')
 h,w=im.shape[:2]
 k=min(990/w,300/h) if n==12 else min(1050/w,181/h)
 return cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
main=old.main.copy()
main[10:32]='G11 G12 L12 G14 G15 G16 G17 G18 G19 G20 G21 G22 G23 G24 S05 L25 G31 G25 G26 G27 G27 L17'.split()
main[42:44]=['L50','G35']
extra=old.extra.copy()
extra[10:32]='G10 L08 G13 L41 L38 L13 L21 L48 S04 S05 L09 G21 L44 G23 G22 L16 G29 L15 G24 L39 L40 G01'.split()
cards=[row.split('|') for row in Path('cards.txt').read_text(encoding='utf8').splitlines()]
assert len(cards)==56
def still(pic,im,cx,cy):
 h,w=im.shape[:2];x=int(cx-w/2);y=int(cy-h/2)
 pic[y:y+h,x:x+w]=im
def art(k):return old.base/old.art(k)
def render_frame_setup(i,short):
 key=(old.small[i-48] if i>=48 else main[i])
 banner=loadbanner(12 if short else i//4)
 w,h=(1080,1920) if short else (1920,1080)
 bg=np.full((h,w,3),255,np.uint8)
 still(bg,banner,w//2,263 if short else 98)
 ill=sv.Illustration(art(key),790 if short else 990,710 if short else 644)
 cx,cy=(540,875) if short else (960,532)
 title,subtitle,frac,word=cards[i]
 x,y=map(float,frac.split())
 tx=int(cx+(x-.5)*ill.w);ty=int(cy+(y-.5)*ill.h)
 left=x<.5
 bx=(262 if left else 793) if short else (275 if left else 1645)
 by=1350 if short else (365 if ty<540 else 603)
 badge=sv.render_sticker(title,subtitle,(255,196,26),375 if short else 351,theme='blueprint',variant=i)
 lim=440 if short else 404
 if badge.shape[1]>lim:
  badge=cv2.resize(badge,(lim,round(badge.shape[0]*lim/badge.shape[1])),interpolation=cv2.INTER_AREA)
 def point(canvas,t):
  if t<0:return
  u=min(t/.37,1)
  zoom=max(.06,1-(1-u)**3+math.sin(u*math.pi)*.12)
  card=badge if u==1 else cv2.resize(badge,None,fx=zoom,fy=zoom)
  if t>.18:
   k=min(1,(t-.18)/.49)
   p0=(bx,by-badge.shape[0]//2+17) if short else (bx+(1 if left else -1)*(badge.shape[1]//2-20),by)
   dx,dy=tx-p0[0],ty-p0[1];r=max(1,math.hypot(dx,dy))
   p1=(int(tx-42*dx/r),int(ty-42*dy/r))
   sv.draw_target_arrow(canvas,p0,p1,k,(26,101,243),-.13 if left else .13,theme='blueprint',t=t)
   if k==1:sv.draw_target_ring(canvas,(tx,ty),t-.67,(25,147,255),theme='blueprint')
  sv.alpha_paste(canvas,card,bx-card.shape[1]//2,by-card.shape[0]//2,min(1,t*7))
 return bg,ill,cx,cy,point,word,left
def preview(i,short):
 bg,ill,x,y,point,_,_=render_frame_setup(i,short)
 old.stamp(bg,ill.color,x,y);point(bg,1.2)
 cv2.imwrite(f'sample{i}.jpg',cv2.resize(bg,(338,600) if short else (800,450),interpolation=cv2.INTER_AREA))
if __name__=='__main__':
 split_banners()
 for i in [0,48,19]:preview(i,i>=48)
