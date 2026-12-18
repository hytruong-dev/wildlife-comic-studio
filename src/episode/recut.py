"""Build alternate cuts from existing 30 fps stage renders without touching uploads."""
import argparse,json,subprocess,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def run(*args):
    subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-xerror','-y',*map(str,args)],check=True)
def stamp(t):
    ms=round(t*1000)
    return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'

def captions(words,start,end,offset,short):
    selected=[w for w in words if start<=w['s']<end]
    groups=[]
    group=[]
    for w in selected:
        if group and (len(' '.join(x['w'] for x in group+[w]))>(20 if short else 36) or
                      w['s']-group[-1]['e']>.37 or group[-1]['w'].endswith(('.','!','?'))):
            groups.append(group)
            group=[]
        group.append(w)
    if group:groups.append(group)
    for j,g in enumerate(groups):
        a=g[0]['s']-start
        b=min(groups[j+1][0]['s']-start if j+1<len(groups) else end-start,
              max(a+.48,g[-1]['e']-start+.18))
        if b>a:
            yield offset+a,offset+b,' '.join(i['w'] for i in g)

def srt(lines):
    return ''.join(f'{n}\n{stamp(a)} --> {stamp(b)}\n{t}\n\n' for n,(a,b,t) in enumerate(lines,1))

def render(p,mode,profile=None):
    if profile is None:
        profile='full' if (p/'specs/full.json').is_file() else 'recut'
    short=mode=='short'
    config=json.loads((p/'specs'/(profile+'.json')).read_text(encoding='utf-8-sig'))
    plan=config[mode]
    target=config.get('targets',{}).get(mode)
    if target and sum(round(r[-1]*30)-round(r[-2]*30) for r in plan)!=target*30:
        raise ValueError('Timeline does not match target duration')
    out=p/'renders'/profile
    out.mkdir(exist_ok=True,parents=True)
    words=json.loads((p/'audio'/('shorts_words.json' if short else 'long_words_fixed.json')).read_text(encoding='utf-8-sig'))
    if short: words=[dict(s=i['start'],e=i['end'],w=i['word']) for i in words]
    lines=[]
    series=config['series']
    with tempfile.TemporaryDirectory(dir=out) as folder:
        tmp=Path(folder)
        total=0
        chapters=[]
        files=[]
        for n,(title,*scene,start,end) in enumerate(plan):
            start,stop=round(start*30),round(end*30)
            if not 0<=start<stop: raise ValueError(plan[n])
            quiz=isinstance(title,dict)
            if quiz:
                label=title['question']
            elif title:
                chapter_label=label=title
                sec=round(total/30)
                chapters.append(f'{sec//60:02}:{sec%60:02} {label}')
            elif not quiz:
                label=chapter_label
            src=p/'renders'/f'{p.name}_shorts.mp4' if short else p/'renders/long_v2'/f'scene{scene[0]:02}.mkv'
            dur=(stop-start)/30
            file=tmp/f'{n}.mkv'
            files.append(f"file '{file.name}'\nduration {dur:.8f}\n")
            args=['-ss',start/30,'-t',dur,'-i',src]
            if short:
                args+=['-ss',start/30,'-t',dur,'-i',p/'audio/shorts.wav']
                vf="drawbox=0:0:iw:416:0x082e41:t=fill,drawbox=0:410:iw:6:0x23b7b2:t=fill,drawtext=fontfile=seguibl.ttf:text='NHỆN LẶN CHUÔNG':fontsize=39:fontcolor=0x80efde:x=(w-tw)/2:y=164,drawtext=fontfile=seguibl.ttf:text='"+label+"':fontsize=74:fontcolor=white:x=(w-tw)/2:y=244"
            else:
                vf="drawbox=0:0:iw:148:0x082e41:t=fill,drawbox=0:142:iw:6:0x23b7b2:t=fill,drawtext=fontfile=seguibl.ttf:text='NHỆN LẶN CHUÔNG   /   41':fontsize=31:fontcolor=0x80efde:x=65:y=55,drawtext=fontfile=seguibl.ttf:text='"+label+"':fontsize=57:fontcolor=white:x=w-tw-65:y=39"
            vf=vf.replace('fontfile=seguibl.ttf',"fontfile='C\\:/Windows/Fonts/seguibl.ttf'")
            vf=vf.replace('NHỆN LẶN CHUÔNG   /   41',series).replace('NHỆN LẶN CHUÔNG',series.split(' / ')[0])
            part=list(captions(words if short else words[f'scene{scene[0]:02}'],start/30,stop/30,0,short))
            override=p/'specs'/f'{profile}_{mode}_captions.json'
            if not quiz and override.exists():
                cues=json.loads(override.read_text(encoding='utf-8-sig'))[n]
                part=[(a,cues[i+1][0] if i+1<len(cues) else dur,t) for i,(a,t) in enumerate(cues)]
                if not all(0<=a<b<=dur for a,b,t in part): raise ValueError(cues)
            if quiz:
                cut=round(dur*.57,3)
                part=[(0,cut,'Bạn đoán xem…'),(cut,dur,title['answer'])]
                vf+=f",drawbox=x=0:y={405 if short else 135}:w=iw:h=10:color=0xffc34b:t=fill,drawtext=fontfile='C\\:/Windows/Fonts/seguibl.ttf':text='●':fontsize=40:fontcolor=0xffc34b:x=(w-44)*t/{dur}:y={372 if short else 102}"
                args=args[:6]
                args+=['-f','lavfi','-i',f'aevalsrc=0.09*sin(2*PI*880*t)*exp(-8*t)+0.14*sin(2*PI*1175*t)*exp(-8*abs(t-{cut})):s=48000:d={dur}']
            lines.extend((a+total/30,b+total/30,t) for a,b,t in part)
            sub=tmp/f'{n}.srt'
            sub.write_text(srt(part),encoding='utf8')
            path=sub.as_posix().replace(':',r'\:')
            panel='drawbox=0:1300:iw:230:0x082e41:t=fill' if short else 'drawbox=0:893:iw:187:0x082e41:t=fill'
            style='FontName=Segoe UI Black,FontSize=12,PrimaryColour=&H00FFFFFF,Outline=0,Shadow=0,MarginV=70' if short else 'FontName=Segoe UI Black,FontSize=17,PrimaryColour=&H00FFFFFF,Outline=0,Shadow=0,MarginV=15'
            vf+=f",{panel},subtitles=filename='{path}':force_style='{style}'"
            vf+=f',tpad=stop_mode=clone:stop=2,trim=end_frame={stop-start},setpts=N/(30*TB)'
            af=f'aresample=48000,apad,atrim=end_sample={(stop-start)*1600},afade=t=in:d=0.009,afade=t=out:st={dur-.018}:d=0.018'
            print(mode,n,round(total/30,2),label,flush=True)
            run(*args,'-map','0:v','-map','1:a' if short or quiz else '0:a','-vf',vf,'-af',af,'-ac',2,'-c:a','pcm_s16le','-c:v','libx264','-preset','veryfast','-threads',10,'-crf',17,'-pix_fmt','yuv420p',file)
            total+=stop-start
        listing=tmp/'playlist.txt'
        listing.write_text(''.join(files))
        mix=f'[1:a]volume=0.37,afade=t=out:st={total/30-1.1}:d=1[a];[0:a][a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.88:level=false:latency=1[m]'
        dest=tmp/'video.mp4'
        run('-f','concat','-safe',0,'-i',listing,'-stream_loop',-1,'-i',ROOT/'assets/bgm/calm-acoustic.wav','-filter_complex',mix,'-map','0:v','-map','[m]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',dest)
        duration=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',dest]))
        if abs(duration-total/30)>.15: raise ValueError((duration,total/30))
        if target:
            frames=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',dest]))
            if frames!=target*30:
                raise ValueError(f'Unexpected frame count {frames}, expected {target*30}')
        (out/(mode+'.srt')).write_text(srt(lines),encoding='utf8')
        dest.replace(out/(mode+'.mp4'))
        (out/(mode+'.txt')).write_text('\n'.join(chapters),encoding='utf8')
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('project',type=Path)
    a.add_argument('--mode',choices=['long','short','both'],default='both')
    a.add_argument('--profile',choices=['recut','full'])
    opts=a.parse_args()
    for mode in (['short','long'] if opts.mode=='both' else [opts.mode]):
        render(opts.project.resolve(),mode,opts.profile)
