import json,math,re,numpy as np
def rd(f):
    t=open(f).read(); out={}
    for name,body in re.findall(r'\(\(xy/key/label "(\w+)"\)\n(.*?)\n\)',t,re.S):
        a=np.array([[float(v) for v in l.split()] for l in body.strip().splitlines()])
        a=a[np.argsort(a[:,0])]; out[name]=(a[:,0]*1e3,a[:,1])
    return out
s1=rd('s1.xy'); s2=rd('s2.xy')
d=json.load(open('/home/claude/plug/c.json')); xs=np.array(d['x']); rs=np.array(d['r'])
ei=(-3.0172,47.4259) # from domain
px=np.concatenate([[ei[0]],xs[:252]]); pr=np.concatenate([[ei[1]],rs[:252]])
cx=np.array([-15.0,0.0]); cr=np.array([70.0,51.2015])
def dF(xa,pa,xb,pb,gx,gr):
    # force_x = -∫(p - pa) 2πr |dr| ; difference state2-state1
    x=np.linspace(max(xa.min(),gx.min()),min(xa.max(),gx.max()),4000)
    r=np.interp(x,gx,gr); dp=np.interp(x,xb,pb)-np.interp(x,xa,pa)
    dr=np.abs(np.gradient(r)); return -np.sum(dp*2*np.pi*r*1e-3*dr*1e-3)
print('cowl dF',dF(*s1['wall_cowl'],*s2['wall_cowl'],cx,cr))
print('plug dF',dF(*s1['wall_plug'],*s2['wall_plug'],px,pr))
# where do plug pressures differ
x1,p1=s1['wall_plug']; x2,p2=s2['wall_plug']
diff=np.interp(x1,x2,p2)-p1
for x,dd in zip(x1[::6],diff[::6]): print(round(x,2),round(dd))
print('cowl means',s1['wall_cowl'][1][1:-1].mean(),s2['wall_cowl'][1][1:-1].mean())
