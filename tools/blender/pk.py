import numpy as np,struct,json,gzip,base64,subprocess,sys,math,os
import nb,fl
G='/home/claude/flame';PUB=G+'/public/lm'
FT=np.dtype([('p','<i2',3),('l','<i2'),('o','<i2',2),('u','<i2',2),('c','u1',4)])
def flat(M):
    P=[np.array(M.P,np.float32)];N=[np.array(M.N,np.float32)];I=[np.array(M.I,np.int32)];k=len(M.P);rg=[]
    for (m,x,y,z,a,sx,sy,c) in M.inst:
        q=M.mlist[m];p=np.array(q.P,np.float32).reshape(-1,3);n=np.array(q.N,np.float32).reshape(-1,3);ca,sa=math.cos(a),math.sin(a);X=p[:,0]*sx
        P.append(np.stack([x+X*ca+p[:,2]*sa,y+p[:,1]*sy,z-X*sa+p[:,2]*ca],1));N.append(np.stack([n[:,0]*ca+n[:,2]*sa,n[:,1],-n[:,0]*sa+n[:,2]*ca],1));I.append(np.array(q.I,np.int32)+k);rg.append((k,len(p)));k+=len(p)
    return np.concatenate(P).astype(np.float32),np.concatenate(N).astype(np.float32),np.concatenate(I),rg
def ao(P,N,I,mx):
    open('/tmp/ao.in','wb').write(struct.pack('<iif',len(P),len(I)//3,mx)+P.tobytes()+N.tobytes()+I.astype(np.int32).tobytes());subprocess.run(['./ao','/tmp/ao.in','/tmp/ao.out'],check=True);return np.fromfile('/tmp/ao.out',np.float32)
def enc(m,a,s):
    n=len(m.P);f=np.zeros(n,FT);f['p']=np.round(np.array(m.P).reshape(-1,3)/s);f['l']=m.L;v=np.array(m.N,float).reshape(-1,3);v/=np.maximum(np.abs(v).sum(1),1e-6)[:,None];x,y,z=v.T
    f['o'][:,0]=np.round(np.where(y<0,(1-np.abs(z))*np.where(x>=0,1,-1),x)*32000);f['o'][:,1]=np.round(np.where(y<0,(1-np.abs(x))*np.where(z>=0,1,-1),z)*32000)
    u=np.array(m.U,float).reshape(-1,2);t=np.array(m.L);I=np.array(m.I).reshape(-1,3)
    # whole tiles dropped face by face
    g=np.arange(n)
    for _ in range(4):
        e=np.minimum.reduce([g[I[:,0]],g[I[:,1]],g[I[:,2]]])
        for k in range(3):np.minimum.at(g,I[:,k],e)
    for ax in(0,1):mn=np.full(n,1e9);np.minimum.at(mn,g,u[:,ax]);u[:,ax]-=np.where(t<16,np.floor(mn[g]),0)
    f['u']=np.clip(np.round(u*256),-32768,32767);f['c'][:,:3]=np.array(m.C).reshape(-1,3);f['c'][:,3]=np.clip(a*255,0,255);w=2 if n<65536 else 4;ib=I.astype('<u2' if w==2 else '<u4').tobytes();return f.tobytes()+ib+b'\0'*(-len(ib)%4),[n,int(I.size),w,round(s,8)]
def pack(M):
    P,N,I,rg=flat(M);A=ao(P,N,I,max(6,min(16,float(P[:,1].max())*.3)));nb_=len(M.P);ma=[np.zeros(len(m.P)) for m in M.mlist];mc=[0]*len(ma)
    for (k,n),q in zip(rg,M.inst):ma[q[0]]+=A[k:k+n];mc[q[0]]+=1
    ma=[a/max(1,c) for a,c in zip(ma,mc)];ia=[float(np.clip(A[k:k+n].mean()/max(.02,ma[q[0]].mean()),.3,1.4)) for (k,n),q in zip(rg,M.inst)]
    lo,hi=P.min(0),P.max(0);s=float(max(np.abs(lo).max(),np.abs(hi).max()))/32700;hd=dict(n=M.name,x=M.ax,z=M.az,lod=M.lod,s=s,lo=[round(float(v),1) for v in lo],hi=[round(float(v),1) for v in hi],sol=[],m=[]);B=[]
    for m,a,sc in [(M,A[:nb_],s)]+[(m,a,max(.001,float(np.abs(np.array(m.P)).max())/32700)) for m,a in zip(M.mlist,ma)]:b,h=enc(m,a,sc);B.append(b);hd['m'].append(h)
    ins=np.array([[q[1],q[2],q[3],q[4],q[5],q[6],q[0],a] for q,a in zip(M.inst,ia)],'<f4').reshape(-1,8);hd['i']=len(ins);j=json.dumps(hd,separators=(',',':')).encode();j+=b' '*(-len(j)%4);return hd,struct.pack('<4sI',b'ALOV',len(j))+j+b''.join(B)+ins.tobytes()
if __name__=='__main__':
    old=lambda f:json.loads(subprocess.check_output(['git','-C',G,'show','c90229b:public/lm/'+f]));L=old('list.json');L['L']=[e for e in L['L'] if e['n'] not in ('zaman',*fl.NAMES)];far=base64.b64decode(old('far.json')['far']);far=gzip.decompress(far) if far[:2]==b'\x1f\x8b' else far;keep=b''
    for e in sorted((e for e in L['L'] if 'q' not in e),key=lambda e:e['f'][0]):a,n=e['f'];keep+=b'\0'*(-len(keep)%4);e['f']=[len(keep),n];keep+=far[a:a+n]
    far=keep;near={};tot=0;Y=dict(orbita=77.6,lcw=77.9,mcdhouse=78.9,newyorker=80.4,kfcrow=78.6,miamoda=81.4,mescid=94.4,start=94.1,ev25=93.3,evA=92.4,evB=91.0,xaca=70.4,kontakt=74.7)
    for n in nb.NAMES:
        M=nb.make(n,0);hd,b=pack(M);z=gzip.compress(b,9,mtime=0);near[n]=base64.b64encode(z).decode();tot+=len(z);M1=nb.make(n,1);_,c=pack(M1);far+=b'\0'*(-len(far)%4);at=[len(far),len(c)];far+=c
        L['L'].append(dict(n=n,x=hd['x'],z=hd['z'],lo=hd['lo'],hi=hd['hi'],sol=[[round(v*10) for q in p for v in q] for p in M.sol],f=at,p=13,**({'y':Y[n]} if n in Y else {})));ids=nb.SPEC[n][3] if n in nb.SPEC else [nb.HS[n][1]];L['hid']+=ids
        if n in nb.HS:L['rl']+=ids
        print(n,hd['lo'],hd['hi'],len(z)//1000,'KB')
    # the Flame Towers and their podium: a parcel of their own
    n14={}
    for n in fl.NAMES:
        M=fl.make(n,0);hd,b=pack(M);z=gzip.compress(b,9,mtime=0);n14[n]=base64.b64encode(z).decode();_,c=pack(fl.make(n,1));far+=b'\0'*(-len(far)%4);at=[len(far),len(c)];far+=c
        L['L'].append(dict(n=n,x=hd['x'],z=hd['z'],lo=hd['lo'],hi=hd['hi'],sol=[[round(v*10) for q in p for v in q] for p in M.sol],f=at,p=14,y=fl.Y0[n]));print(n,hd['lo'],hd['hi'],len(z)//1000,'KB')
    L['hid'].append(7638);json.dump(n14,open(PUB+'/near14.json','w'),separators=(',',':'))
    for f in(0,1,5):
        o=old('near%d.json'%f);[o.pop(n,0) for n in fl.NAMES];json.dump(o,open(PUB+'/near%d.json'%f,'w'),separators=(',',':'))
    json.dump(near,open(PUB+'/near13.json','w'),separators=(',',':'));json.dump(dict(far=base64.b64encode(gzip.compress(far,9,mtime=0)).decode()),open(PUB+'/far.json','w'),separators=(',',':'));json.dump(L,open(PUB+'/list.json','w'),separators=(',',':'),ensure_ascii=False)
    print('near KB',tot//1000)
