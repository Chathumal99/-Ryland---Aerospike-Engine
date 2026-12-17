import json, math, csv
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d=json.load(open('c.json')); xs=d['x']; rs=d['r']; x0=d['x0']; L=d['L']; Re=d['Re']
xt=x0+(L-x0)*0.25; j=min(range(len(xs)),key=lambda i:abs(xs[i]-xt))
fig,ax=plt.subplots(figsize=(11,5.2),dpi=150)
ax.plot(xs[j:],rs[j:],'--',color='#D85A30',lw=1.2,label='Removed by truncation (ideal full spike)')
ax.fill_between(xs[:j+1],0,rs[:j+1],color='#F5C4B3'); ax.plot(xs[:j+1],rs[:j+1],color='#993C1D',lw=2,label='Plug, truncated at 25% length')
ax.plot([xs[j],xs[j]],[0,rs[j]],color='#993C1D',lw=2)
ax.plot([0],[Re],'ko'); ax.annotate('Cell lip  (r = %.1f mm)'%Re,(0,Re),(8,Re+5),fontsize=9)
d_=math.radians(38.63); M=[2.080,2.4,2.8,3.2,3.455]
# Mach lines from lip to plug at a few Mach numbers
import bisect
g=1.2355986931818799;k=math.sqrt((g+1)/(g-1))
def nu(M):return k*math.atan(math.sqrt(M*M-1)/k)-math.atan(math.sqrt(M*M-1))
def eps(M):return (1/M)*((2/(g+1))*(1+(g-1)/2*M*M))**((g+1)/(2*(g-1)))
nuE=nu(3.4551667);
for m in M:
    th=nuE-nu(m);mu=math.asin(1/m);a=th+mu;e=eps(m)
    l=Re/math.sin(mu) if m>3.45 else Re/math.sin(a)*(1-math.sqrt(1-e*math.sin(a)/(11*math.sin(mu))))
    ax.plot([0,l*math.cos(a)],[Re,Re-l*math.sin(a)],color='#888780',lw=0.6)
ax.text(60,44,'Mach lines of the expansion fan\n(centred on the cell lip)',fontsize=8,color='#5F5E5A')
# annular-equivalent exit slot
ax.plot([0,xs[0]],[Re,rs[0]],color='#378ADD',lw=2.5,label='Annular-equivalent cell exit (gap 5.2 mm normal to flow)')
# round cell exit
w=15.44; ax.plot([0,-w*math.sin(d_)],[Re,Re-w*math.cos(d_)],color='#E24B4A',lw=2.5,label='Round 15.44 mm cell exit at 38.6° tilt')
ax.annotate('',xy=(14*math.cos(d_),Re-14*math.sin(d_)),xytext=(0,Re),arrowprops=dict(arrowstyle='->',color='#185FA5'))
ax.text(-38,38,'Round cell exit reaches\nr = 39.1 mm: it would cut\ninto the ideal plug surface',fontsize=8,color='#A32D2D')
ax.set_xlabel('x, downstream from lip plane (mm)'); ax.set_ylabel('r, radius (mm)'); ax.set_aspect('equal'); ax.set_xlim(-45,175); ax.set_ylim(0,62)
ax.grid(alpha=0.25); ax.legend(fontsize=8,loc='upper right'); ax.set_title('Plug contour, half cross-section (axis along bottom edge)',fontsize=11)
plt.tight_layout(); plt.savefig('Aerospike plug contour.png')
with open('Aerospike plug contour truncated.csv','w',newline='') as f:
    w_=csv.writer(f); w_.writerow(['x_mm','r_mm'])
    for i in range(0,j+1,2): w_.writerow(['%.4f'%xs[i],'%.4f'%rs[i]])
    if j%2: w_.writerow(['%.4f'%xs[j],'%.4f'%rs[j]])
    w_.writerow(['%.4f'%xs[j],'0.0000'])
print(j,xs[j],rs[j])
