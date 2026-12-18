from pathlib import Path
import cv2,numpy as np,sys,subprocess as sp,re,time,shutil,wave
base=Path(__file__).resolve().parent
project=base.parent
root=project.parents[1]
sys.path.insert(0,str(root/'src/render'))
import longform_v2_renderer as lv
sv=lv.sv
cv2.setNumThreads(2)
src=project/'gemini_v2'
theme,palette=sv.te.resolve_theme(project)
def split_sheet(i):
    im=cv2.imread(f'{i:02}.png')
    h,w=im.shape[:2]
    def cuts(d,axis):
        gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
        dark=(gray<220).sum(axis=axis)
        out=[0]
        for frac in [1/3,2/3]:
            c=int(d*frac);r=int(d*.05)
            out.append(c-r+np.argmin(dark[c-r:c+r]+np.abs(np.arange(-r,r))*.05))
        return out+[d]
    ys=cuts(h,1);xs=cuts(w,0)
    for r in range(3):
        for c in range(3):
            num=(i-1)*9+r*3+c+1
            pic=im[ys[r]+3:ys[r+1]-3,xs[c]+3:xs[c+1]-3]
            cv2.imwrite(f'G{num:02}.png',pic)
def art(key):
    if key[0]=='G':return Path(key+'.png')
    return project/'assets'/('long' if key[0]=='L' else 'shorts')/(key+'.png')
main='G01 G02 G03 S04 G04 G05 G06 G07 G08 G09 G10 G11 G12 L12 G13 G14 G15 G16 G17 G18 G19 G20 G21 G22 G23 G24 S05 L15 G25 G26 G27 L17 G28 G29 G30 G31 G32 L52 G33 S03 G34 L23 G35 G36 L29 G21 G01 L57'.split()
extra='S01 L09 G01 G21 G02 L37 G02 L06 G09 G10 G11 G12 L08 G13 L41 L38 L13 L21 L48 S04 S05 G21 L09 G22 L44 L16 G31 L36 G26 L39 L40 G01 L25 G30 G28 L26 L27 G02 G01 G17 L24 G34 L50 G08 L44 G02 G25 S07'.split()
tags=['BỌT KHÍ','TÁM CHÂN','BÌNH KHÍ','Ô XY','CỐC RỖNG?','KHÔNG KHÍ','NGHIÊNG CỐC','LỰC NỔI','CỘT NHÀ','NEO TƠ','MẮC LƯỚI','MÁI VÒM','BƠI LÊN','ĐẦU NÀO?','CHÂN SAU','KỴ NƯỚC','ÁO BẠC','NGƯỢC DÒNG','GIAO HÀNG','ĐÁY MỞ','GỘP BỌT','HẾT KHÍ?','HÒA TAN','KHUẾCH TÁN','MANG NGOÀI','NƯỚC HỒ','NGHỈ NGƠI','CẢM BIẾN','CO LẠI?','NITƠ','MẤT KHÍ','NẠP THÊM','DÂY TƠ','ẤU TRÙNG','RUNG ĐỘNG','PHÓNG RA','MANG VỀ','BỮA TỐI','ẨN NẤP','ÁO KHÍ','NHỆN MẸ','TÚI TRỨNG','BẢO VỆ','NHỆN CON','TỔNG KẾT','ĐỐ BẠN','CHỦ NHÀ','TẬP SAU']
small='G01 S03 S04 G19 G23 L44 G27 S01'.split()
def ts(t):
    h,m,s=map(float,t.replace(',','.').split(':'));return h*3600+m*60+s
def cues(name):
    result={}
    for block in (src/(name+'.srt')).read_text(encoding='utf8').strip().split('\n\n'):
        _,t,line=block.splitlines()
        a,b=map(ts,t.split(' --> '))
        words=line.split()
        per=4 if name=='short' else 5
        count=int(np.ceil(len(words)/per))
        for group in np.array_split(np.arange(len(words)),count):
            for k in group:
                start=round((a+(b-a)*k/len(words))*30)
                stop=round((a+(b-a)*(k+1)/len(words))*30)
                entry=(tuple(words[z] for z in group),k-group[0])
                for f in range(start,stop):result[f]=entry
    return result
def bounds(name):
    dur=[float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src/f'v{i:02}.mp3']))+.25 for i in (range(48) if name=='long' else range(48,52))]
    v=np.rint(np.cumsum([0]+dur)/sum(dur)*(16320 if name=='long' else 1260)).astype(int)
    if name=='short':v=np.array(sorted(list(v)+[(a+b)//2 for a,b in zip(v,v[1:])]))
    return v
def stamp(pic,obj,x,y):
    x0,y0=int(x-obj.shape[1]/2),int(y-obj.shape[0]/2)
    if x0>=0 and y0>=0 and x0+obj.shape[1]<=pic.shape[1] and y0+obj.shape[0]<=pic.shape[0]:
        cv2.copyTo(obj[:,:,:3].copy(),obj[:,:,3].copy(),pic[y0:y0+obj.shape[0],x0:x0+obj.shape[1]])
    else:sv.alpha_paste(pic,obj,x0,y0)
def video(name,preview=False):
    short=name=='short'
    mod=sv if short else lv
    width,height=mod.W,mod.H
    paper=sv.te.decorate_paper(mod.make_paper(),theme)
    hand=sv.Hand(.85 if short else 1.)
    titles=[s[6:] for s in (src/'long.txt').read_text(encoding='utf8').splitlines()]
    table=cues(name);edges=bounds(name)
    cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{width}x{height}','-r','30','-i','-','-an','-c:v','libx264','-threads','8','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',name+'_silent.mp4']
    resume=not short and '--resume' in sys.argv
    if resume:
        frames=int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0','long_silent.mp4']))
        assert frames==edges[26]
        cmd[-1]='tail.mp4'
    if not preview:pipe=sp.Popen(cmd,stdin=sp.PIPE)
    scribble=np.zeros(edges[-1]*1600,np.float32)
    sfx=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',root/'assets/sfx/marker-scribble-loop.wav','-ar','48000','-ac','1','-f','f32le','-']),np.float32)
    for i,(start,stop) in enumerate(zip(edges,edges[1:])):
        if resume and i<26:
            for offset,n in [(0,74 if i else 0),(int((stop-start)*.51),46)]:
                if n:
                    buf=sfx[:n*1600].copy()*.38
                    buf[-2000:]*=np.linspace(1,0,2000)
                    scribble[(start+offset)*1600:(start+offset+n)*1600]=buf
            continue
        if preview and i>1:break
        canvas=paper.copy()
        header=sv.render_title(['NHỆN LẶN CHUÔNG','THỞ KIỂU GÌ?'])[0] if short else lv.render_header(i//4+1,12,titles[i//4].upper(),f'HỒ SƠ {i//4+1:02}')
        stamp(canvas,header,width//2,255 if short else 66)
        key=small[i] if short else main[i]
        print(name,i,key,flush=True)
        for k in [key]+([] if short else [extra[i]]):
            if k.startswith('G') and not art(k).exists():
                sheet=(int(k[1:])-1)//9+1
                for retry in range(150):
                    if Path(f'{sheet:02}.png').exists():break
                    time.sleep(2)
                split_sheet(sheet)
        ill=sv.Illustration(art(key),810 if short else 1020,790 if short else 665)
        cx,cy=(540,865) if short else (960,508)
        basepic=canvas.copy()
        stamp(basepic,ill.color,cx,cy)
        if not short:
            side=sv.Illustration(art(extra[i]),342,312)
            sticker=sv.render_sticker(tags[i],'',palette[i%4],325,theme=theme,variant=i)
        cache={};previous=None;progress={}
        draw=round((1.38 if short else 2.48)*30)
        if i==0:draw=0
        motions=[(0,draw,ill,cx,cy)]
        if not short:motions.append((int((stop-start)*.51),46,side,1655 if i%2 else 265,505))
        for a,n,obj,x,y in motions:
            if n:
                buf=sfx[:n*1600].copy()*.38
                buf[-2000:]*=np.linspace(1,0,2000)
                scribble[(start+a)*1600:(start+a+n)*1600]=buf
        for f in range(stop-start):
            pic=basepic
            for a,n,obj,x,y in motions:
                if not n or f<a:continue
                k=f-a
                if k<n:
                    pic=canvas.copy() if not a else basepic.copy()
                    pt=max(1,int((k+1)/n*len(obj.path)))
                    if a not in progress:progress[a]=[np.zeros((obj.h,obj.w),np.uint8),0]
                    mask,prev=progress[a]
                    for px,py in obj.path[prev:pt]:cv2.circle(mask,(int(px),int(py)),obj.reveal_r,255,-1)
                    progress[a][1]=pt
                    part=pic[y-obj.h//2:y-obj.h//2+obj.h,x-obj.w//2:x-obj.w//2+obj.w]
                    part[cv2.bitwise_and(obj.ink_mask,mask)>0]=(41,42,44)
                    px,py=obj.path[pt-1]
                    hand.stamp(pic,x-obj.w//2+px,y-obj.h//2+py)
                elif k<n+9:
                    pic=canvas.copy() if not a else basepic.copy()
                    stamp(pic,obj.ink_reveal(len(obj.path)),x,y)
                    sv.alpha_paste(pic,obj.color,x-obj.w//2,y-obj.h//2,sv.ease_out_cubic((k-n+1)/9))
                elif k==n+9 and a:
                    stamp(basepic,obj.color,x,y)
            if not short and f==104:
                stamp(basepic,sticker,265 if i%2 else 1655,388)
            cap=table.get(f+start)
            identity=(cap,f if pic is not basepic or f in [104,draw+9,motions[-1][0]+motions[-1][1]+9] else -1)
            if identity!=previous:
                final=pic.copy()
                if cap:
                    if cap not in cache:cache[cap]=mod.render_caption(list(cap[0]),int(cap[1]),1.)
                    stamp(final,cache[cap],width//2,1370 if short else 951)
                previous=identity
            if preview:
                if f in (25,124,240):cv2.imwrite(f'{name}{i}_{f}.jpg',cv2.resize(final,(270,480) if short else (640,360),interpolation=cv2.INTER_AREA))
            else:pipe.stdin.write(memoryview(final))
    if preview:return
    pipe.stdin.close()
    if pipe.wait():raise RuntimeError('video')
    silent=name+'_silent.mp4'
    if resume:
        Path('join.txt').write_text("file 'long_silent.mp4'\nfile 'tail.mp4'\n")
        silent='assembled.mp4'
        sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','join.txt','-c','copy',silent],check=True)
    with wave.open(name+'_pen.wav','wb') as w:
        w.setparams((1,2,48000,0,'NONE','NONE'));w.writeframes((scribble*32767).astype('<i2').tobytes())
    sp.run(['ffmpeg','-v','error','-y','-i',silent,'-i',src/(name+'.mp4'),'-i',name+'_pen.wav','-filter_complex','[1:a]volume=0.84[v];[v][2:a]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.88:latency=1:level=false[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',name+'.mp4'],check=True)
    shutil.copy2(src/(name+'.srt'),name+'.srt')
if __name__=='__main__':
    for p in sorted(Path('.').glob('0?.png')):split_sheet(int(p.stem))
    for name in ([x for x in sys.argv[1:] if x in ('short','long')] or ['short','long']):video(name)
