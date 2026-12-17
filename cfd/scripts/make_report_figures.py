import numpy as np, csv, re, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.optimize import brentq
B='#257de0'; O='#f47230'; A='#00b894'; G='#8a8a8a'; T='#191919'; S='#666666'; GOOD='#0aac23'; BAD='#dc3c3d'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
def style(ax):
    for s in ('top','right'): ax.spines[s].set_visible(False)
    for s in ('left','bottom'): ax.spines[s].set_color('#bbbbbb')
    ax.tick_params(colors=S); ax.grid(axis='y',color='#ececec',lw=0.8); ax.set_axisbelow(True)
g=1.24; PcAt=20e5*748.7244e-6
Gam=np.sqrt(g)*(2/(g+1))**((g+1)/(2*(g-1)))
def cf_mom(pr): return Gam*np.sqrt(2*g/(g-1)*(1-pr**((g-1)/g)))
def eps_of(pr): return Gam/(pr**(1/g)*np.sqrt(2*g/(g-1)*(1-pr**((g-1)/g))))
def pe_of(eps): return brentq(lambda p: eps_of(p)-eps,1e-6,0.5)
def cf_bell(eps,NPR): pe=pe_of(eps); return cf_mom(pe)+(pe-1/NPR)*eps, pe
# ---- Fig thrust curve
N=np.geomspace(8,110,300)
ideal=[cf_mom(1/n)*PcAt for n in N]
e11=11.0; e_sl=eps_of(1/19.74)
b11=[]; sep=[]
pe11=pe_of(e11)
for n in N:
    c,pe=cf_bell(e11,n); b11.append(c*PcAt); sep.append(pe< 0.4/n)
bsl=[cf_bell(e_sl,n)[0]*PcAt for n in N]
print('eps_sl',e_sl,'pe11',pe11,'bell11 SL',cf_bell(e11,19.74)[0]*PcAt,'bellSL SL',cf_bell(e_sl,19.74)[0]*PcAt,'ideal SL',cf_mom(1/19.74)*PcAt)
for n in (13.33,11.43,10): print(n,cf_bell(e11,n)[0]*PcAt,cf_bell(e_sl,n)[0]*PcAt,cf_mom(1/n)*PcAt)
fig,ax=plt.subplots(figsize=(10,5.6)); style(ax)
ax.plot(N,ideal,color=G,lw=1.6,ls=(0,(5,3)),label='Ideal adapted nozzle (perfect expansion, no losses)')
sep=np.array(sep); b11=np.array(b11)
ax.plot(N[~sep],b11[~sep],color=O,lw=2,label='Bell, area ratio 11, ideal')
ax.plot(N[sep],b11[sep],color=O,lw=2,ls=(0,(1.5,2)),label='  same bell where its flow would separate (attached-flow estimate)')
ax.plot(N,bsl,color=A,lw=2,label='Bell, area ratio %.2f (sea-level optimised), ideal'%e_sl)
ax.scatter([19.74],[1995.1],s=70,color=B,zorder=5,label='Aerospike CFD, sea level (verified)')
px=[13.33,11.43,10.0]; py=[1963.8,1910.7,1827.4]
ax.scatter(px,py,s=60,facecolors='white',edgecolors=B,linewidths=2,zorder=5,label='Aerospike CFD, off-design (provisional)')
ax.set_xscale('log'); ax.set_xticks([8,10,15,20,30,50,100]); ax.set_xticklabels(['8','10','15','20','30','50','100'])
ax.set_xlim(8,110); ax.set_ylim(800,2600)
ax.axvline(19.74,color='#dddddd',lw=1); ax.text(19.74,2560,' sea level',color=S,fontsize=8.5,va='top')
ax.axvline(100,color='#dddddd',lw=1); ax.text(100,2560,'plug design ',color=S,fontsize=8.5,va='top',ha='right')
ax.set_xlabel('Pressure ratio P_c / p_a (log scale)  →  higher altitude',color=S); ax.set_ylabel('Thrust (N), P_c = 20 bar, A_t = 748.7 mm²',color=S)
ax.set_title('The aerospike stays near the ideal curve at sea level, where a bell of the same expansion falls far below it',loc='left',fontsize=11.5,color=T)
ax.legend(frameon=False,fontsize=8.5,loc='lower right',labelcolor=T)
fig.text(0.01,0.01,'CFD: ANSYS Fluent 2D axisymmetric, γ = 1.24 ideal gas. Bell and ideal curves: 1D isentropic theory, γ = 1.24. Separation: Summerfield criterion p_e < 0.4 p_a.',fontsize=7.8,color=S)
fig.tight_layout(rect=(0,0.03,1,1)); fig.savefig('Fig 4 thrust vs pressure ratio.png',dpi=160); plt.close(fig)
# ---- Waterfall
steps=[('Inlet momentum',128.3),('Inlet pressure',4377.2),('Slot outer wall',-6477.4),('Slot inner wall',3543.8),('Plug',379.9),('Base',48.3),('Cowl',-4.9),('Body',-0.1)]
fig,ax=plt.subplots(figsize=(10,5.2)); style(ax)
run=0; xs=[]
for i,(n,v) in enumerate(steps):
    lo,hi=sorted([run,run+v]); c=GOOD if v>0 else BAD
    ax.bar(i,hi-lo,bottom=lo,color=c,alpha=0.75,width=0.62)
    ax.text(i,hi+40,f'{v:+,.1f}',ha='center',color=T,fontsize=8.5)
    if i<len(steps)-1: ax.plot([i+0.31,i+0.69],[run+v]*2,color='#bbbbbb',lw=0.8)
    run+=v
ax.bar(len(steps),run,color='#9a9a9a',width=0.62); ax.text(len(steps),run+40,f'{run:,.1f} N',ha='center',color=T,fontsize=9,fontweight='bold')
ax.plot([len(steps)-1+0.31,len(steps)-0.31],[run]*2,color='#bbbbbb',lw=0.8)
ax.set_xticks(range(len(steps)+1)); ax.set_xticklabels([s[0] for s in steps]+['Thrust'],rotation=20,ha='right',color=S)
ax.axhline(0,color='#999999',lw=0.8); ax.set_ylabel('Contribution to thrust (N)',color=S); ax.set_ylim(-2300,5000)
ax.set_title('Sea-level thrust 1,995 N: plug and base add 428 N, 21% of the total',loc='left',fontsize=11.5,color=T)
ax.text(0.99,0.97,'green adds thrust · red takes it away',transform=ax.transAxes,ha='right',va='top',color=S,fontsize=8.5)
fig.text(0.01,0.01,'Attempt 10, ANSYS Fluent force report (Total column, relative to 101,325 Pa) and inlet surface integrals. T = ṁ·u_x + (p_in − p_a)·A_x,in − F_x,walls.',fontsize=7.8,color=S)
fig.tight_layout(rect=(0,0.03,1,1)); fig.savefig('Fig 2 sea level thrust breakdown.png',dpi=160); plt.close(fig)
# ---- Plug pressure, Attempt 10 vs design
t=open('/home/claude/wallp/s1.xy').read()
body=re.search(r'"wall_plug"\)\n(.*?)\n\)',t,re.S).group(1)
a=np.array([[float(v) for v in l.split()] for l in body.strip().splitlines()]); a=a[np.argsort(a[:,0])]
dx=[];dp=[]
for row in csv.DictReader(open('/home/claude/plug/Aerospike plug contour full.csv')):
    x=float(row['x_mm (downstream from lip plane)'])
    if x<=45.31: dx.append(x); dp.append(float(row['p_over_pc'])*2000)
fig,ax=plt.subplots(figsize=(10,5.2)); style(ax)
ax.axhline(101.325,color=G,lw=1,ls=(0,(2,2))); ax.text(45.5,104,'ambient 101.3 kPa',color=S,fontsize=8.5,ha='right')
ax.plot(dx,dp,color=G,lw=1.6,ls=(0,(5,3)),label='Design pressure (pressure ratio 100)')
ax.plot(a[:,0]*1e3,a[:,1]/1e3,color=B,lw=2.2,label='CFD at sea level (Attempt 10)')
ax.fill_between(a[:,0]*1e3,np.interp(a[:,0]*1e3,dx,dp,left=np.nan),a[:,1]/1e3,where=a[:,0]*1e3>20,color=B,alpha=0.12,lw=0)
ax.annotate('slot exit and lip:\nexpansion fan starts',xy=(0,270),xytext=(5,300),color=S,fontsize=8.5,arrowprops=dict(arrowstyle='-',color='#bbbbbb'))
ax.annotate('follows the design\ncurve closely',xy=(12,130),xytext=(4,60),color=S,fontsize=8.5,arrowprops=dict(arrowstyle='-',color='#bbbbbb'))
ax.annotate('overexpands to 89 kPa,\nbelow ambient',xy=(19.8,89),xytext=(22,35),color=S,fontsize=8.5,arrowprops=dict(arrowstyle='-',color='#bbbbbb'))
ax.annotate('compression waves from the free\njet edge push pressure back up:\nthe shaded area is thrust a bell\'s wall could not recover',xy=(36,175),xytext=(25,265),color=S,fontsize=8.5,arrowprops=dict(arrowstyle='-',color='#bbbbbb'))
ax.set_xlim(-3.5,46); ax.set_ylim(0,340)
ax.set_xlabel('Axial position along the plug x (mm), lip at 0, base at 45.3',color=S); ax.set_ylabel('Plug wall static pressure (kPa)',color=S)
ax.set_title('At sea level the plug follows its design pressure, then the jet edge recompresses it',loc='left',fontsize=11.5,color=T)
ax.legend(frameon=False,fontsize=9,loc='upper right',labelcolor=T)
fig.text(0.01,0.01,'ANSYS Fluent wall static pressure on wall_plug (wallp_state1.xy, Attempt 10). Design curve: Angelino approximate method of characteristics, γ = 1.2356.',fontsize=7.8,color=S)
fig.tight_layout(rect=(0,0.03,1,1)); fig.savefig('Fig 3 plug wall pressure.png',dpi=160); plt.close(fig)
