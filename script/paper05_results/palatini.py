from .symbolic import *
from .jets import basis,koszul,sd,ad

def derive_palatini():
    A,B,Ad,Bd,Add,Bdd=s.symbols('A B Ad Bd Add Bdd',real=True)
    C0=3*V3/kappa**2;H=rd/(N*r)
    pairs=dict(PAIRS);pairs.update({A:Ad,B:Bd,Ad:Add,Bd:Bdd})
    D=lambda x:total_derivative(x,pairs)
    de=[{}]+[add(scale(H,wedge(E[0],E[i])),scale(2/r,wedge(E[j],E[k]))) for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]]
    C=s.MutableDenseNDimArray.zeros(4,4,4)
    for a in range(4):
        for (i,j),v in de[a].items():C[a,i,j]=v;C[a,j,i]=-v
    G=s.MutableDenseNDimArray.zeros(4,4,4)
    for i in range(1,4):G[0,i,i]=G[i,0,i]=B/r
    for i,j,k in permutations(range(1,4)):G[i,j,k]=A*s.LeviCivita(i-1,j-1,k-1)/r
    Gd=G.applyfunc(D);R=curvature_from_connection(C,G,Gd)
    Rsc=scalar(R);Y=2*A-A*A+B*B
    L=C0*(r*r*Bd+N*r*Y)
    checks=[]
    check(checks,'independent_Palatini_density',simp(V3*N*r**3*Rsc/(2*kappa**2)-L)==0)
    EA=s.diff(L,A);EB=simp(s.diff(L,B)-D(s.diff(L,Bd)))
    EN=s.diff(L,N);Er=s.diff(L,r)
    conn={};j,jd=s.symbols('j jd',real=True)
    for a in range(4):
        for b in range(a+1,4):
            for k in range(4):
                J=s.MutableDenseNDimArray.zeros(4,4,4);Jd=s.MutableDenseNDimArray.zeros(4,4,4)
                J[a,b,k]=SIGN[a]*j;J[b,a,k]=-SIGN[b]*j
                Jd[a,b,k]=SIGN[a]*jd;Jd[b,a,k]=-SIGN[b]*jd
                dR=0
                for u,v in product(range(4),repeat=2):
                    val=(Jd[u,v,v]/N if u==0 else 0)-(Jd[u,v,u]/N if v==0 else 0)
                    val+=sum(J[u,e,u]*G[e,v,v]+G[u,e,u]*J[e,v,v]-J[u,e,v]*G[e,v,u]-G[u,e,v]*J[e,v,u]+J[u,v,e]*C[e,u,v] for e in range(4))
                    dR+=SIGN[v]*val
                dL=simp(V3*N*r**3*dR/(2*kappa**2))
                conn[(a,b,k)]=simp(s.diff(dL,j)-D(s.diff(dL,jd)))
    check(checks,'all_24_connection_components',len(conn)==24)
    check(checks,'boost_singlet',simp(-sum(conn[(0,i,i)] for i in range(1,4))/r-EB)==0)
    check(checks,'rotation_singlet',simp(sum(s.LeviCivita(a-1,b-1,k-1)*conn[(a,b,k)] for a in range(1,4) for b in range(a+1,4) for k in range(1,4))/r-EA)==0)
    nonzero={(0,1,1),(0,2,2),(0,3,3),(1,2,3),(1,3,2),(2,3,1)}
    check(checks,'excluded_connection_equations_zero',all(v==0 for key,v in conn.items() if key not in nonzero))
    check(checks,'boost_triplet_equal',conn[(0,1,1)]==conn[(0,2,2)]==conn[(0,3,3)])
    check(checks,'rotation_triplet_equal',conn[(1,2,3)]==-conn[(1,3,2)]==conn[(2,3,1)])
    Ric=ricci(R)
    coframe=s.Matrix(4,4,lambda p,q:simp(Rsc*int(p==q)-2*SIGN[q]*Ric[q,p]))
    check(checks,'coframe_lapse',simp(V3*r**3*coframe[0,0]/(2*kappa**2)-EN)==0)
    check(checks,'coframe_radius',simp(V3*N*r**2*sum(coframe[i,i] for i in range(1,4))/(2*kappa**2)-Er)==0)
    check(checks,'excluded_coframe_equations_zero',all(coframe[i,j]==0 for i,j in product(range(4),repeat=2) if i!=j) and coframe[1,1]==coframe[2,2]==coframe[3,3])

    mapping={A:1-eta,Ad:-etad,B:rd/N-r*V/3,Bd:rdd/N-rd*Nd/N**2-(rd*V+r*Vd)/3}
    pull=lambda x:simp(x.subs(mapping,simultaneous=True))
    L0=C0*r*(N*(1-eta**2+r*r*V*V/9)-rd*rd/N)
    BEH=C0*r*r*rd/N;BEC=-V3*r**3*V/kappa**2;BNY=6*theta*V3*r*r*eta
    check(checks,'raw_density_pullback',simp(pull(L)-L0-D(BEH+BEC))==0)
    EL0={str(x):simp(s.diff(L0,x)-D(s.diff(L0,d))) for x,d in [(r,rd),(N,Nd),(eta,etad),(V,Vd)]}
    chain={'r':pull(Er)-V*pull(EB)/3-D(pull(EB)/N),
           'N':pull(EN)-rd*pull(EB)/N**2,'eta':-pull(EA),'V':-r*pull(EB)/3}
    for key,val in chain.items():check(checks,'Euler_chain_'+key,simp(val-EL0[key])==0)
    dr,drd,dN,deta,dV=s.symbols('delta_r delta_rd delta_N delta_eta delta_V',real=True)
    variations={r:dr,rd:drd,N:dN,eta:deta,V:dV}
    delta=lambda f:sum(s.diff(f,x)*v for x,v in variations.items())
    theta_pull=C0*r*r*delta(mapping[B])+pull(EB)*dr/N-delta(BEH)+delta(BNY)
    theta_bulk=s.diff(L0,rd)*dr+delta(BEC+BNY)
    for key,var in variations.items():check(checks,'endpoint_'+str(key),simp(s.diff(theta_pull-theta_bulk,var))==0)
    check(checks,'connection_shell',simp(pull(EA)-6*V3*N*r*eta/kappa**2)==0 and simp(pull(EB)+2*V3*N*r*r*V/kappa**2)==0)
    check(checks,'lapse_shell_incompatible',simp(pull(EN).subs({eta:0,V:0})-C0*r*(1+rd*rd/N**2))==0)
    return result(checks,independent_variables={'spatial_rotation':'A=r a','boost':'B=r b'},
           raw_density=L,independent_Euler={'A':EA,'B':EB,'N':EN,'r':Er},
           coframe_equations=coframe.tolist(),connection_equations={str(k):v for k,v in conn.items()},
           pullback={str(k):v for k,v in mapping.items()},Euler_pullback={k:simp(v) for k,v in chain.items()},
           endpoint_pullback=simp(theta_pull),endpoint_bulk=simp(theta_bulk),
           boundary_chain_extra='(E_B/N) delta r must be included because B=rd/N-r V/3.',
           scope='All 16 coframe and 24 homogeneous connection equation components on the isotropic configuration; alpha=0, constant NY is exact.')
