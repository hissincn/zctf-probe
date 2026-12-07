from PIL import Image, ImageFont, ImageDraw
import numpy as np, sys
SS=4; W,H=50,24; BW,BH=W*SS,H*SS
PAD=round(W*0.06); CELL=(W-PAD*2)/4
FONT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'font.ttf')

def load_prob(path):
    im=Image.open(path).convert('RGBA'); a=np.array(im).astype(np.float32)
    rgb=a[:,:,:3]; al=a[:,:,3]/255.0
    b_r=rgb[:,:,2]-rgb[:,:,0]
    dark=1.0-np.clip((rgb.max(axis=2)-40)/70.0,0,1)
    neutral=1.0-np.clip((b_r-8)/20.0,0,1)
    return (al*dark*neutral).astype(np.float32)

def ncc(a,b):
    a=a-a.mean(); b=b-b.mean()
    d=np.sqrt((a*a).sum())*np.sqrt((b*b).sum())
    return float((a*b).sum()/d) if d>0 else -1

def shift(a,sx):
    o=np.zeros_like(a)
    if sx>=0: o[:,sx:]=a[:,:W-sx]
    else: o[:,:W+sx]=a[:,-sx:]
    return o

angles=list(range(-6,7,1)); offs=list(range(-4,5,1))
size=int(round(50/72*96))
cache={}
for d in '0123456789':
    arr=[]
    for ang in angles:
        for dy in offs:
            for dx in offs:
                img=Image.new('L',(BW,BH),0)
                dr=ImageDraw.Draw(img)
                f=ImageFont.truetype(FONT,size)
                x=PAD*SS+CELL*SS*0.12+dx*SS
                y=round(H*.76*SS)+dy*SS
                dr.text((x,y),d,font=f,fill=255,anchor='ls',angle=ang)
                sm=np.array(img.resize((W,H),Image.BILINEAR)).astype(np.float32)/255.
                arr.append((ang,dx,dy,sm))
    cache[d]=arr
    print('cache',d,len(arr),file=sys.stderr)

def read(path):
    p=load_prob(path); res=''; info=[]
    for i in range(4):
        x0=int(round(PAD+CELL*i-3)); x1=int(round(PAD+CELL*(i+1)+4))
        win=p[:,x0:x1]
        best=[]
        for d in '0123456789':
            bs=-2;bp=None
            for ang,dx,dy,base in cache[d]:
                t=shift(base,int(round(CELL*i)))
                s=ncc(win,t[:,x0:x1])
                if s>bs: bs,bp=s,(ang,dx,dy)
            best.append((bs,d,bp))
        best.sort(reverse=True)
        res+=best[0][1]; info.append([(round(s,2),d,bp) for s,d,bp in best[:2]])
    return res,info

if __name__=='__main__':
    r,i=read(sys.argv[1]); print(r, i)
