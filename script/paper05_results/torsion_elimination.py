from .symbolic import *
from .jets import basis,koszul,sd,ad

def derive_torsion_elimination(variation):
    q=s.symbols('q1:6',real=True);q3=s.symbols('qthird1:6',real=True);q4=s.symbols('qfourth1:6',real=True)
    Ndd,N3,r3,etadd,eta3,Vdd=s.symbols('Ndd Nthird rthird etadd etathird Vdd',real=True)
    chains=[(r,rd,rdd,r3),(N,Nd,Ndd,N3),(eta,etad,etadd,eta3),(V,Vd,Vdd),*zip(q,sd,ad,q3,q4)]
    pairs={x:y for chain in chains for x,y in zip(chain,chain[1:])}
    D=lambda x:total_derivative(x,pairs)
    symbols={str(x):x for x in (kappa,V3,alpha,theta,*pairs,*pairs.values())}
    parse=lambda x:s.sympify(x,locals=symbols)
    prev=variation
    tf=prev['results']['EC_TRACEFREE'];L=parse(tf['density'])
    Delta=r*r-16*alpha*kappa*kappa*eta*eta
    f=-48*alpha*kappa*kappa*eta*eta*rd/(N*r*Delta)
    sub={V:f,Vd:D(f)}
    EV=parse(tf['Euler']['V']);checks=[]
    qzero={x:0 for x in (*q,*sd,*ad,*q3,*q4)}
    Liso=simp(L.subs(qzero));shape=simp(L-Liso)
    effiso=3*V3*N*r*(1-eta*eta)/kappa**2-3*V3*r**3*rd**2/(kappa**2*N*Delta)-12*alpha*V3*r*etad**2/N
    Leff=effiso+shape
    check(checks,'V_equation_factor',simp(EV-2*N*V3*r*(Delta*V+48*alpha*kappa*kappa*eta*eta*rd/(N*r))/(3*kappa*kappa))==0)
    check(checks,'V_regular_solution',simp(EV.subs(V,f))==0)
    check(checks,'complete_square',simp(Liso-effiso-V3*N*r*Delta*(V-f)**2/(3*kappa*kappa))==0)
    check(checks,'effective_isotropic_density',simp(Liso.subs(V,f)-effiso)==0)
    check(checks,'shape_density_unchanged',not shape.has(V,Vd))
    for key,x,xd in [('r',r,rd),('N',N,Nd),('eta',eta,etad)]:
        derived=simp(s.diff(effiso,x)-D(s.diff(effiso,xd)))
        original=parse(tf['Euler'][key]).subs(qzero).subs(sub,simultaneous=True)
        check(checks,'effective_Euler_'+key,simp(derived-original)==0)
        check(checks,'effective_momentum_'+key,simp(s.diff(effiso,xd)-parse(tf['pi_'+key]).subs(qzero).subs(V,f))==0)
    B0=-V3*r**3*V/kappa**2+6*theta*V3*r*r*eta;Beff=simp(B0.subs(V,f))
    dr,drd,dN,deta=s.symbols('delta_r delta_rd delta_N delta_eta',real=True)
    delta=lambda ex:sum(s.diff(ex,x)*v for x,v in [(r,dr),(rd,drd),(N,dN),(eta,deta)])
    dBoriginal=sum(s.diff(B0,x).subs(V,f)*v for x,v in [(r,dr),(N,dN),(eta,deta)])+s.diff(B0,V)*delta(f)
    check(checks,'endpoint_pullback',simp(delta(Beff)-dBoriginal)==0)
    sing={rd:0,rdd:0,etad:0,etadd:0,alpha:r*r/(16*kappa*kappa*eta*eta)}
    Eeta=parse(tf['Euler']['eta'])
    staying=simp(Eeta.subs(sing,simultaneous=True))
    sigma2=sum(x*x for x in sd)/N**2
    wanted=-2*V3*N*r*eta/(3*kappa**2)*(9+16*alpha*kappa**2*V*V+24*alpha*kappa**2*sigma2)
    check(checks,'singular_staying_axial_obstruction',simp(staying-wanted.subs(alpha,sing[alpha]))==0)
    singEV=simp(EV.subs(alpha,sing[alpha]))
    check(checks,'singular_requires_rd_zero',simp(singEV-2*V3*r*r*rd/kappa**2)==0)
    EVreduced=Delta*V+48*alpha*kappa**2*eta*eta*rd/(N*r)
    cross={rd:0,alpha:r*r/(16*kappa*kappa*eta*eta)}
    crossdiff=simp(D(EVreduced).subs(cross,simultaneous=True))
    check(checks,'crossing_derivative_relation',simp(crossdiff-(3*r*rdd/N-2*r*r*V*etad/eta))==0)
    ENiso=simp(parse(tf['Euler']['N']).subs(qzero))
    crossEN=simp(ENiso.subs(cross,simultaneous=True))
    check(checks,'crossing_isotropic_lapse',simp(crossEN-3*V3*r/kappa**2*(1-eta**2+r*r*etad*etad/(4*N*N*eta*eta)))==0)
    fr=-r*Delta*V/(48*alpha*kappa**2*eta*eta)
    gauge={N:1,Nd:0,Ndd:0}
    Eriso=simp(parse(tf['Euler']['r']).subs(qzero).subs(gauge))
    Eeiso=simp(Eeta.subs(qzero).subs(gauge))
    Erchart=simp(Eriso.subs({rd:fr,rdd:D(fr).subs(rd,fr)},simultaneous=True))
    Eechart=simp(Eeiso.subs({rd:fr,rdd:D(fr).subs(rd,fr)},simultaneous=True))
    mat=s.Matrix([[s.diff(ex,v) for v in (Vd,etadd)] for ex in (Erchart,Eechart)])
    det=simp(mat.det());detcross=simp(det.subs(alpha,cross[alpha]))
    check(checks,'local_ODE_chart_nonsingular_at_crossing',detcross!=0)
    solution=s.solve([Erchart,Eechart],[Vd,etadd],dict=True)[0]
    point={alpha:1,kappa:1,V3:1,N:1,Nd:0,Ndd:0,r:4*s.sqrt(2),eta:s.sqrt(2),rd:0,etad:s.Rational(1,2),V:0,Vd:-s.Rational(3,32),rdd:0,etadd:s.sqrt(2)/4}
    for key in ('r','N','eta','V'):
        check(checks,'crossing_jet_Euler_'+key,simp(parse(tf['Euler'][key]).subs(qzero).subs(point))==0)
    check(checks,'crossing_jet_derivative_EV',simp(D(EVreduced).subs(point))==0)
    check(checks,'crossing_is_transverse',simp(D(Delta).subs(point))==-16*s.sqrt(2))
    for var,value in solution.items():check(checks,'ODE_chart_matches_'+str(var),simp(value.subs(point)-point[var])==0)
    check(checks,'ODE_chart_rd_matches',simp(fr.subs(point))==0)
    ENchart=simp(ENiso.subs(gauge).subs(rd,fr))
    flow={rd:fr,Vd:solution[Vd],etadd:solution[etadd]}
    check(checks,'lapse_constraint_propagation',simp(D(ENchart).subs(flow,simultaneous=True))==0)
    return result(checks,Delta=Delta,V_regular=f,effective_density=Leff,effective_isotropic=effiso,
           effective_endpoint=Beff,endpoint_delta_V=delta(f),singular_staying_Eeta=staying,
           crossing_differentiated_EV=crossdiff,crossing_lapse=crossEN,
           crossing_jet={str(k):v for k,v in point.items()},local_ODE={'rd':fr,'Vd':solution[Vd],'etadd':solution[etadd],'matrix_determinant':det,'determinant_at_crossing':detcross},
           verdict='Regular V elimination requires Delta!=0. No real stationary interval can remain on Delta=0 in the quadratic shape action. A regular isotropic ODE chart and compatible transverse initial data establish local crossings in the reduced TF model.',
           scope='Crossing existence is local in the isotropic reduced TF equations, not an assertion of a solution of all independent-connection equations or a global trajectory classification.')
