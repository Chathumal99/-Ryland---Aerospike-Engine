import math, csv
from scipy.optimize import brentq
from scipy.integrate import trapezoid
g=1.2355986931818799; At=748.72436; eps_e=11.0; Mc=2.0797399696519334
k=math.sqrt((g+1)/(g-1))
def eps(M):return (1/M)*((2/(g+1))*(1+(g-1)/2*M*M))**((g+1)/(2*(g-1)))
def nu(M):return k*math.atan(math.sqrt((M*M-1))/k)-math.atan(math.sqrt(M*M-1))
def pr(M):return (1+(g-1)/2*M*M)**(-g/(g-1))
Me=brentq(lambda M:eps(M)-eps_e,1.01,10)
Ae=eps_e*At; Re=math.sqrt(Ae/math.pi)
print("Me",Me,"Re",Re,"nuE deg",math.degrees(nu(Me)),"tilt",math.degrees(nu(Me)-nu(Mc)))
pts=[]
n=400
for i in range(n+1):
    M=Mc+(Me-Mc)*i/n
    th=nu(Me)-nu(M); mu=math.asin(1/M); a=th+mu; e=eps(M)
    if i==n: l=Re/math.sin(mu)
    else: l=Re/math.sin(a)*(1-math.sqrt(1-e*math.sin(a)/(eps_e*math.sin(mu))))
    x=l*math.cos(a); r=Re-l*math.sin(a)
    pts.append((M,math.degrees(th),math.degrees(mu),e,l,x,r,pr(M)))
L=pts[-1][5]; x0=pts[0][5]
print("start point x,r",pts[0][5],pts[0][6],"tip x",L,"full plug length from lip",L,"from start",L-x0)
for p in pts[::40]: print("M %.3f th %.2f mu %.2f eps %.3f l %.2f x %.2f r %.2f p/pc %.4f"%p)
# truncation analysis: force (p - pe)*dA over segments, design condition, base at ambient
Pc=20e5; pe=pr(Me)*Pc
xs=[p[5] for p in pts]; rs=[p[6] for p in pts]; ps=[p[7]*Pc for p in pts]
# total ideal thrust at design ambient pe: F = Cf*Pc*At
Cf=math.sqrt(2*g*g/(g-1)*(2/(g+1))**((g+1)/(g-1))*(1-pr(Me)**((g-1)/g)))
Ftot=Cf*Pc*At*1e-6
print("Cf design",Cf,"Ftot ideal design N",Ftot,"pe bar",pe/1e5)
def plugforce(i0,i1):
    s=0
    for i in range(i0,i1):
        pm=(ps[i]+ps[i+1])/2-pe; dA=math.pi*(rs[i]**2-rs[i+1]**2)*1e-6
        s+=pm*dA
    return s
Fplug=plugforce(0,n); print("plug pressure force above ambient N",Fplug,"frac",Fplug/Ftot)
rows=[]
for frac in [1.0,0.5,0.4,0.3,0.25,0.2,0.15]:
    xt=x0+(L-x0)*frac
    j=min(range(n+1),key=lambda i:abs(xs[i]-xt))
    lost=plugforce(j,n)
    rows.append((frac,xs[j],xs[j]-x0,rs[j],2*rs[j],ps[j]/1e5,lost,lost/Ftot*100))
    print("trunc keep %.2f x %.2f len %.2f rb %.2f Db %.2f p %.3f bar lost %.2f N %.2f%%"%rows[-1])
with open('/home/claude/plug/plug_contour_full.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(["x_mm (downstream from lip plane)","r_mm (radius)","Mach","flow_angle_deg","p_over_pc"])
    for p in pts[::4]+[pts[-1]] if pts[-1] not in pts[::4] else pts[::4]: w.writerow(["%.4f"%p[5],"%.4f"%p[6],"%.4f"%p[0],"%.3f"%p[1],"%.5f"%p[7]])
import json; json.dump({"x":xs,"r":rs,"x0":x0,"L":L,"Re":Re},open('/home/claude/plug/c.json','w'))
