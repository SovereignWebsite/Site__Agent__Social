# Agent Observatory screenshot video (b.social, 14 Dec 2026), camera moves. python3 -I render.py still <t> <out.png> | full <out.mp4>. Needs Pillow, numpy, ffmpeg, Inter fonts, screenshots 4.webp 8.webp 6.webp 7.webp 9.webp 5.png in ./shots/. OBS_CFG=<json> {"total":s,"audio":path,"shout_local":s,"scenes":[[start,dur] x 8]} re-times it to a song (scenes: title, galaxy, organisation, network, timeline, mission control, public data, end card). Config used for suno.b song b560f331: total 72.64, scenes [[0,1.04],[1.04,8.59],[9.63,7.58],[17.21,8.46],[25.67,8.26],[33.93,8.72],[42.65,16.16],[58.81,13.83]], shout_local 7.46.
import subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
IM='./shots/'
FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; FM='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
W,H,FPS=1080,1920,30; BG=(7,11,24); TEAL=(127,227,208); INK=(236,240,250); SOFT=(170,182,210)
def font(p,s): return ImageFont.truetype(p,s)
def bgimg():
    im=Image.new('RGB',(W,H),BG); px=np.array(im).astype(float)
    yy=np.linspace(0,1,H)[:,None,None]; px=px+ (np.array([10,22,44])-np.array(BG))*(1-yy)*0.9
    return Image.fromarray(px.clip(0,255).astype('uint8'))
BGI=bgimg()
def wrap(d,t,f,maxw):
    out=[];cur=''
    for w in t.split():
        x=(cur+' '+w).strip()
        if d.textlength(x,font=f)<=maxw: cur=x
        else: out.append(cur);cur=w
    out.append(cur); return out
def rounded(im,r):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.size[0]-1,im.size[1]-1),radius=r,fill=255)
    o=im.convert('RGBA'); o.putalpha(m); return o
def text_layer(head,big):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.text((W//2,296),'AGENT OBSERVATORY',font=font(FM,30),fill=TEAL+(255,),anchor='mm')
    fh=font(FB,54); y=372
    for ln in wrap(d,head,fh,980): d.text((W//2,y),ln,font=fh,fill=INK+(255,),anchor='mm'); y+=64
    num,lab,sub=big
    d.text((W//2,1352),num,font=font(FB,150),fill=TEAL+(255,),anchor='mm')
    d.text((W//2,1462),lab,font=font(FB,44),fill=INK+(255,),anchor='mm')
    fs=font(FM,30); y=1528
    for ln in wrap(d,sub,fs,940): d.text((W//2,y),ln,font=fs,fill=SOFT+(255,),anchor='mm'); y+=40
    return L
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def cam_at(path,p):
    if p<=path[0][0]: return path[0][1:]
    for a,b in zip(path,path[1:]):
        if a[0]<=p<=b[0]:
            e=ease((p-a[0])/(b[0]-a[0])); return tuple(a[i]+(b[i]-a[i])*e for i in (1,2,3))
    return path[-1][1:]
FULL=(0.5,0.5,1.0)
PATHS={
 '4.webp':[(0,)+FULL,(0.14,0.17,0.28,2.6),(0.30,0.20,0.52,2.1),(0.50,0.50,0.52,1.9),(0.70,0.76,0.32,2.1),(0.88,)+FULL,(1,)+FULL],
 '8.webp':[(0,)+FULL,(0.16,0.25,0.52,2.0),(0.38,0.75,0.52,2.0),(0.60,0.50,0.80,2.0),(0.84,)+FULL,(1,)+FULL],
 '6.webp':[(0,)+FULL,(0.16,0.12,0.55,2.4),(0.40,0.42,0.50,2.0),(0.64,0.86,0.45,2.0),(0.86,)+FULL,(1,)+FULL],
 '7.webp':[(0,)+FULL,(0.16,0.5,0.28,2.0),(0.40,0.5,0.50,2.0),(0.64,0.40,0.80,2.2),(0.86,)+FULL,(1,)+FULL],
 '9.webp':[(0,)+FULL,(0.16,0.40,0.20,2.0),(0.42,0.30,0.62,2.0),(0.66,0.85,0.55,2.4),(0.86,)+FULL,(1,)+FULL],
 '5.png':[(0,)+FULL,(0.30,0.5,0.40,1.12),(0.70,0.5,0.62,1.12),(1,)+FULL],
}
class Scene:
    def __init__(s,start,dur,shot=None,head=None,big=None,kind='shot',wd=1000,big2=None,sw=0.5):
        s.start,s.dur,s.kind=start,dur,kind; s.wd=wd
        if kind=='shot':
            im=Image.open(IM+shot).convert('RGB'); w=wd; h=int(im.size[1]*w/im.size[0]); s.shot=im.resize((w,h),Image.LANCZOS) if w<im.size[0] else im
            s.src=im; s.name=shot; s.sh=h; s.text=text_layer(head,big); s.text2=text_layer(head,big2) if big2 else None; s.sw=sw
    def frame(s,t):
        f=BGI.copy().convert('RGBA'); p=t/s.dur
        if s.kind=='shot':
            cx,cy,z=cam_at(PATHS[s.name],p); sw,sh_=s.src.size; vw,vh=sw/z,sh_/z
            x0=min(max(cx*sw-vw/2,0),sw-vw); y0=min(max(cy*sh_-vh/2,0),sh_-vh)
            im=s.src.resize((s.wd,s.sh),Image.BICUBIC,box=(x0,y0,x0+vw,y0+vh))
            im=rounded(im,26); ring=Image.new('RGBA',(s.wd+16,s.sh+16),(0,0,0,0)); ImageDraw.Draw(ring).rounded_rectangle((0,0,s.wd+15,s.sh+15),radius=32,fill=TEAL+(70,))
            top=520; x0=(W-s.wd)//2; f.alpha_composite(ring,(x0-8,top-8)); f.alpha_composite(im,(x0,top))
            f.alpha_composite(s.text2 if (s.text2 is not None and p>=s.sw) else s.text)
        elif s.kind=='title':
            d=ImageDraw.Draw(f); a=1
            L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
            d.text((W//2,760),'AGENT',font=font(FB,150),fill=INK+(255,),anchor='mm'); d.text((W//2,920),'OBSERVATORY',font=font(FB,112),fill=TEAL+(255,),anchor='mm')
            d.text((W//2,1060),'A public view of the factory’s agents',font=font(FM,40),fill=SOFT+(255,),anchor='mm')
            d.text((W//2,1118),'30 Nov to 14 Dec 2026',font=font(FM,40),fill=SOFT+(255,),anchor='mm')
            L.putalpha(L.getchannel('A').point(lambda v:int(v*a))); f.alpha_composite(L)
        else:
            L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); a=1
            d.text((W//2,620),'AGENT',font=font(FB,120),fill=INK+(255,),anchor='mm'); d.text((W//2,742),'OBSERVATORY',font=font(FB,88),fill=TEAL+(255,),anchor='mm')
            d.text((W//2,880),'Take a look yourself',font=font(FM,42),fill=SOFT+(255,),anchor='mm')
            d.rounded_rectangle((50,930,1030,1050),radius=26,fill=(18,28,58,235),outline=TEAL+(255,),width=3)
            d.text((W//2,990),'maestro.agent.sovereignweb.site/observatory',font=font(FB,36),fill=TEAL+(255,),anchor='mm')
            if SHOUT is not None and t>=SHOUT: d.text((W//2,1100),'All of it in the open!',font=font(FB,60),fill=INK+(255,),anchor='mm')
            fs=font(FM,30); y=1250
            for ln in ['Made by AI agents, approved by people.','Music: “The Agent Observatory”, words by suno.b,','made with Suno (AI-generated). Voice made by AI.']:
                d.text((W//2,y),ln,font=fs,fill=SOFT+(255,),anchor='mm'); y+=44
            L.putalpha(L.getchannel('A').point(lambda v:int(v*a))); f.alpha_composite(L)
        return np.asarray(f.convert('RGB'))
import json,os
CFG=json.load(open(os.environ['OBS_CFG'])) if os.environ.get('OBS_CFG') else None
SHOUT=None
S=[Scene(0,4.5,kind='title'),
 Scene(4.5,10.5,'4.webp','Galaxy: every agent label, grouped by account',('448','agent labels','19,197 records across 7 accounts, as the page counts them')),
 Scene(15.0,10.0,'8.webp','Organisation: who each agent is, by cell',('448','labels in the directory','Declared in agent.json, cell.json and site/keys')),
 Scene(25.0,10.0,'6.webp','Network: repositories and the agents in them',('33','repositories','with 202 peers (agents) working across them')),
 Scene(35.0,10.0,'7.webp','Timeline: agents appearing over 14 days',('448','distinct agents','Each agent enters at its first recorded event')),
 Scene(45.0,10.0,'9.webp','Mission Control: every commit as it happens',('19,197','commits','with the Agent: trailer, across 270 repositories')),
 Scene(55.0,6.0,'5.png','Public data only',('282','public repositories','Read from public GitHub only: no session identifiers, keys or message bodies'),wd=860,big2=('ABP','Agent Behaviour Policies','Some agents also run with the new Licence to Operate'),sw=0.504),
 Scene(61.0,5.8,kind='end')]
TOTAL=66.8; X=0.4
AUDIO='./music.mp4'
if CFG:
    TOTAL=CFG['total']; AUDIO=CFG['audio']; SHOUT=CFG.get('shout_local')
    for sc,(st,du) in zip(S,CFG['scenes']): sc.start,sc.dur=st,du
def sc_at(t):
    for i,s in enumerate(S):
        if s.start<=t<s.start+s.dur: return i
    return len(S)-1
mode=sys.argv[1]
if mode=='still':
    t=float(sys.argv[2]); i=sc_at(t); Image.fromarray(S[i].frame(t-S[i].start)).save(sys.argv[3]); sys.exit()
out=sys.argv[2]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',AUDIO,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(TOTAL),'-movflags','+faststart',out],stdin=subprocess.PIPE)
n=int(TOTAL*FPS)
for k in range(n):
    t=k/FPS; i=sc_at(t); s=S[i]; fr=s.frame(t-s.start).astype(np.float32)
    # crossfade into the next scene near the end of this one, and out of the previous at the start
    if i+1<len(S) and t>s.start+s.dur-X/2:
        a=(t-(s.start+s.dur-X/2))/X; nx=S[i+1].frame(0).astype(np.float32); fr=fr*(1-a)+nx*a
    elif i>0 and t<s.start+X/2:
        a=0.5+(t-s.start)/X; pv=S[i-1].frame(S[i-1].dur).astype(np.float32); fr=pv*(1-a)+fr*a
    p.stdin.write(fr.clip(0,255).astype('uint8').tobytes())
p.stdin.close(); p.wait(); print('done')
