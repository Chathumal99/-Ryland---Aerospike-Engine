import math, json, ezdxf
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d=json.load(open('/home/claude/plug/c.json')); xs=d['x']; rs=d['r']
dl=math.radians(38.6318); f=(math.cos(dl),-math.sin(dl)); n=(math.sin(dl),math.cos(dl))
At=748.7244; Ae=2*At; lip=(0.0,51.2015)
add=lambda a,b,s=1:(a[0]+s*b[0],a[1]+s*b[1])
# exit: centre Ce = lip - h/2 n, h = Ae/(2 pi rCe)
h=5.0
for _ in range(50):
    Ce=add(lip,n,-h/2); h=Ae/(2*math.pi*Ce[1])
eo=lip; ei=add(Ce,n,-h/2)
# throat
L=None; gt=3.0
for _ in range(50):
    L=(h-gt)/2/math.tan(math.radians(15)); Ct=add(Ce,f,-L); gt=At/(2*math.pi*Ct[1])
to=add(Ct,n,gt/2); ti=add(Ct,n,-gt/2)
Ci=add(Ct,f,-12.0); gi=4*At/(2*math.pi*Ci[1]); io=add(Ci,n,gi/2); ii=add(Ci,n,-gi/2)
print('exit h',h,'throat g',gt,'Ldiv',L,'inlet g',gi,'ei',ei,'ti',ti,'to',to,'io',io,'ii',ii)
# plug: from ei to angelino start then contour to base (truncated index 251)
j=251
plug=[ei]+[(xs[i],rs[i]) for i in range(0,j+1,3)]
if plug[-1]!=(xs[j],rs[j]): plug.append((xs[j],rs[j]))
xb=xs[j]; rb=rs[j]
X=1500.0; Rf=600.0; xl=-150.0; rbody=70.0
cowl_top=(-15.0,rbody)
loop=[]
loop.append([(xb,0.0),(X,0.0)])               # axis
loop.append([(X,0.0),(X,Rf)])                 # outlet
loop.append([(X,Rf),(xl,Rf)])                 # farfield top
loop.append([(xl,Rf),(xl,rbody)])             # farfield left
loop.append([(xl,rbody),cowl_top])            # body wall
loop.append([cowl_top,lip])                   # cowl outer wall
loop.append([lip,to,io])                      # slot outer wall
loop.append([io,ii])                          # inlet
loop.append([ii,ti,ei])                       # slot inner wall
loop.append(plug)                             # plug wall
loop.append([(xb,rb),(xb,0.0)])               # base
names=['axis','outlet','farfield_top','farfield_left','wall_body','wall_cowl','wall_slot_outer','inlet','wall_slot_inner','wall_plug','wall_base']
doc=ezdxf.new('R2010'); doc.units=ezdxf.units.MM; msp=doc.modelspace()
for nm,seg in zip(names,loop):
    doc.layers.add(nm)
    if nm=='wall_plug':
        msp.add_line(seg[0],seg[1],dxfattribs={'layer':nm})
        msp.add_spline([(p[0],p[1],0) for p in seg[1:]],dxfattribs={'layer':nm})
    else:
        for a,b in zip(seg,seg[1:]): msp.add_line(a,b,dxfattribs={'layer':nm})
doc.saveas('Aerospike 2D CFD domain.dxf')
# check closure
for a,b in zip(loop,loop[1:]+loop[:1]):
    assert math.dist(a[-1],b[0])<1e-9,(a[-1],b[0])
fig,axs=plt.subplots(1,2,figsize=(13,4.6),dpi=140,gridspec_kw={'width_ratios':[1.3,1]})
cols={'axis':'k','outlet':'#185FA5','farfield_top':'#185FA5','farfield_left':'#185FA5','inlet':'#E24B4A','wall_body':'#5F5E5A','wall_cowl':'#5F5E5A','wall_slot_outer':'#5F5E5A','wall_slot_inner':'#5F5E5A','wall_plug':'#D85A30','wall_base':'#993C1D'}
for ax,(xa,xb_,ya,yb) in zip(axs,[(-170,1520,-20,620),(-25,60,15,75)]):
    for nm,seg in zip(names,loop):
        ax.plot([p[0] for p in seg],[p[1] for p in seg],color=cols[nm],lw=1.6,ls='--' if nm=='axis' else '-')
    ax.set_xlim(xa,xb_);ax.set_ylim(ya,yb);ax.set_aspect('equal');ax.grid(alpha=0.2);ax.set_xlabel('x, axial (mm)');ax.set_ylabel('y, radius (mm)')
axs[0].set_title('Whole domain',fontsize=10);axs[1].set_title('Close-up: slot, lip and plug',fontsize=10)
for nm,(px,py) in {'inlet':(io[0]-9,io[1]+1),'wall_slot_outer':(-6,58),'wall_cowl':(-14,62),'wall_slot_inner':(-15,44.5),'wall_plug':(18,34),'wall_base':(46.5,18),'wall_body':(-24,71.5)}.items():
    axs[1].text(px,py,nm,fontsize=7,color=cols[nm])
for nm,(px,py) in {'farfield_top':(500,610),'farfield_left':(-160,300),'outlet':(1380,300),'axis':(600,8)}.items():
    axs[0].text(px,py,nm,fontsize=8,color=cols[nm])
plt.tight_layout();plt.savefig('Aerospike 2D CFD domain.png')
json.dump({'h':h,'gt':gt,'L':L,'gi':gi},open('dims.json','w'))
