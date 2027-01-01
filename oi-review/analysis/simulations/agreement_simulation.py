"""Simulation behind README.md in this folder. Made-up ratings only; no study data.
Run: python agreement_simulation.py   (writes two CSV files to the current folder)"""
import numpy as np, pandas as pd
# made-up ratings; codes 0,1,2 scores, 3 = NA, 4 = UNCLEAR
cut=np.array([-.43,.43]); I=7
D3=np.abs(np.subtract.outer(np.arange(3),np.arange(3))).astype(float)
D5=np.full((5,5),2.); D5[:3,:3]=D3; np.fill_diagonal(D5,0)
def kap(T,D):
    n=T.sum((-1,-2)); o=(T*D).sum((-1,-2)); a=T.sum(-1); b=T.sum(-2)
    e=np.einsum('...i,...j,ij->...',a,b,D)/n
    with np.errstate(all='ignore'): return 1-o/e
def tab(x,y): 
    P=x.shape[0]; t=np.zeros((P,25)); np.add.at(t,(np.repeat(np.arange(P),x.shape[1]),(x*5+y).ravel()),1); return t.reshape(P,5,5)
def gen(rng,P,sh,sa,q=0.,dodge=0.,to=4,unc=0.,guess=False):
    z=np.sqrt(.3)*rng.normal(size=(P,1))+np.sqrt(.7)*rng.normal(size=(P,I))
    f=lambda s:np.digitize((z+s*rng.normal(size=z.shape))/np.sqrt(1+s*s),cut)
    h1,h2=f(sh),f(sh); a=rng.integers(0,3,size=z.shape) if guess else f(sa)
    truth=np.digitize(z,cut); na=rng.random(z.shape)<.12
    def addna(x): return np.where(na,np.where(rng.random(z.shape)<.9,3,x),np.where(rng.random(z.shape)<.03,3,x))
    h1,h2,a=addna(h1),addna(h2),addna(a)
    wrong=(a<3)&(a!=truth)&~na
    a=np.where(wrong&(rng.random(z.shape)<dodge),to,a)
    a=np.where((a<3)&(rng.random(z.shape)<unc),4,a)
    return h1,h2,a
def decide(rng,P,sims,**k):
    r=[]
    for _ in range(sims):
        h1,h2,a=gen(rng,P,**k); T=np.stack([tab(h1,h2),tab(h1,a),tab(h2,a)]); 
        w=rng.multinomial(P,np.ones(P)/P,size=800).astype(float); S=np.einsum('bp,kpij->kbij',w,T); F=T.sum(1)
        out=[]
        for D,s in((D3,slice(0,3)),(D5,slice(0,5))):
            K=kap(S[...,s,s],D); out+= [np.nanpercentile((K[1]+K[2])/2-K[0],2.5)>-.15]
        K=kap(S[...,:3,:3],D3); hh=kap(F[0,:3,:3],D3); lowai=np.nanpercentile((K[1]+K[2])/2,2.5)
        both=(h1<3)&(h2<3); cov=(a[both]<3).mean()
        r.append((*out,cov>=.9,hh,lowai))
    return np.array(r,float)
def trued(**k):
    rng=np.random.default_rng(5); h1,h2,a=gen(rng,40000,**k); T=[tab(h1,h2).sum(0),tab(h1,a).sum(0),tab(h2,a).sum(0)]
    f=lambda D,s:(lambda K:(K[0],(K[1]+K[2])/2-K[0]))([kap(t[s,s],D) for t in T]); return f(D3,slice(0,3)),f(D5,slice(0,5))
def solve(sh,target):
    lo,hi=sh,12.
    for _ in range(14):
        m=(lo+hi)/2; lo,hi=(m,hi) if trued(sh=sh,sa=m)[0][1]>target else (lo,m)
    return m
rng=np.random.default_rng(20270101); rows=[]
for sh in(.6,1.05):
    bad=solve(sh,-.25)
    for lab,k in(('as good as a person',dict(sa=sh)),('as good, 5% UNCLEAR at random',dict(sa=sh,unc=.05)),('as good, 15% UNCLEAR at random',dict(sa=sh,unc=.15)),
                 ('clearly worse (delta -0.25), always answers',dict(sa=bad)),('same, half of its errors become UNCLEAR',dict(sa=bad,dodge=.5)),('same, all its errors become UNCLEAR',dict(sa=bad,dodge=1.)),('same, half of its errors become NA',dict(sa=bad,dodge=.5,to=3))):
        (k3,d3),(k5,d5)=trued(sh=sh,**k)
        for P in(20,36):
            r=decide(rng,P,300,sh=sh,**k)
            rows.append((round(k3,2),lab,P,round(d3,2),round(d5,2),r[:,0].mean(),r[:,1].mean(),(r[:,0]*r[:,2]).mean(),(r[:,0]*r[:,1]).mean()))
A=pd.DataFrame(rows,columns=['hh_kappa','AI','papers','delta_now','delta_counted','pass_now','pass_counted','pass_now_cov90','pass_both'])
A.to_csv('agreement_nonanswer_simulation_2027-01-01.csv',index=False); print(A.round(3).to_string())
rows=[]
for sh in(.6,1.05,1.7,2.5,4.):
    hh=trued(sh=sh,sa=sh)[0][0]
    for lab,k in(('guessing at random',dict(sa=1,guess=True)),('as good as a person',dict(sa=sh))):
        for P in(20,36):
            r=decide(rng,P,300,sh=sh,**k); q=r[:,0]
            rows.append((round(hh,2),lab,P,q.mean(),(q*(r[:,3]>=.2)).mean(),(q*(r[:,3]>=.3)).mean(),(q*(r[:,3]>=.4)).mean(),(q*(r[:,4]>0)).mean(),(q*(r[:,4]>.2)).mean()))
B=pd.DataFrame(rows,columns=['hh_kappa','AI','papers','pass_now','floor_hh_0.2','floor_hh_0.3','floor_hh_0.4','ai_kappa_lower>0','ai_kappa_lower>0.2'])
B.to_csv('agreement_floor_simulation_2027-01-01.csv',index=False); print(B.round(3).to_string())
