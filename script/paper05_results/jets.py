"""A genuine coframe jet e^i=r(exp Q)^i_j sigma^j at Q=0.

S=dot Q and A=ddot Q are symmetric tracefree matrices. Spatial structure
coefficients are differentiated before restricting Q to zero. Their S-dependent
derivative is necessary for the LC curvature pair symmetry.
"""
from .geometry import *

sd=s.symbols('s1:6',real=True)
ad=s.symbols('a1:6',real=True)
def basis():
    return [s.diag(1,-1,0)/s.sqrt(2),s.diag(1,1,-2)/s.sqrt(6),
            s.Matrix([[0,1,0],[1,0,0],[0,0,0]])/s.sqrt(2),
            s.Matrix([[0,0,1],[0,0,0],[1,0,0]])/s.sqrt(2),
            s.Matrix([[0,0,0],[0,0,1],[0,1,0]])/s.sqrt(2)]

def koszul(C):
    out=s.MutableDenseNDimArray.zeros(4,4,4)
    for a,b,k in product(range(4),repeat=3):
        out[a,b,k]=simp(SIGN[a]*(SIGN[k]*C[k,b,a]-SIGN[b]*C[b,a,k]-SIGN[a]*C[a,k,b])/2)
    return out

def curvature_jet():
    S=sum((v*T for v,T in zip(sd,basis())),s.zeros(3))
    A=sum((v*T for v,T in zip(ad,basis())),s.zeros(3))
    C=s.MutableDenseNDimArray.zeros(4,4,4);Cd=s.MutableDenseNDimArray.zeros(4,4,4)
    H=rd/(N*r);Hd=dt(H)
    for i,j in product(range(3),repeat=2):
        val=H*int(i==j)+S[i,j]/N;vald=Hd*int(i==j)+A[i,j]/N-Nd*S[i,j]/N**2
        C[i+1,0,j+1]=val;C[i+1,j+1,0]=-val
        Cd[i+1,0,j+1]=vald;Cd[i+1,j+1,0]=-vald
    for i,j,k in product(range(3),repeat=3):
        C[i+1,j+1,k+1]=2*s.LeviCivita(i,j,k)/r
        Cd[i+1,j+1,k+1]=simp(-rd/r*C[i+1,j+1,k+1]+2/r*sum(
            S[i,a]*s.LeviCivita(a,j,k)-s.LeviCivita(i,a,k)*S[a,j]-s.LeviCivita(i,j,a)*S[a,k]
            for a in range(3)))
    G=koszul(C);Gd=koszul(Cd)
    for i in range(1,4):
        G[0,i,i]-=V/3;G[i,0,i]-=V/3
        Gd[0,i,i]-=Vd/3;Gd[i,0,i]-=Vd/3
    for i,j,k in permutations(range(1,4)):
        val=-eta*s.LeviCivita(i-1,j-1,k-1)/r
        G[i,j,k]+=val;Gd[i,j,k]+=dt(val)
    R=s.MutableDenseNDimArray.zeros(4,4,4,4)
    for a in range(4):
        for b in range(a+1,4):
            for i in range(4):
                for j in range(i+1,4):
                    val=(Gd[a,b,j]/N if i==0 else 0)-(Gd[a,b,i]/N if j==0 else 0)
                    val+=sum(G[a,e,i]*G[e,b,j]-G[a,e,j]*G[e,b,i]+G[a,b,e]*C[e,i,j] for e in range(4))
                    val=simp(SIGN[a]*val)
                    R[a,b,i,j]=val;R[a,b,j,i]=-val;R[b,a,i,j]=-val;R[b,a,j,i]=val
    return R,C,Cd

def quadratic_norm(W):
    eps=s.Symbol('eps')
    sub={q:eps*q for q in (*sd,*ad)}
    out=0
    for idx in INDICES:
        if W[idx]==0:continue
        p=s.Poly(s.expand(W[idx].subs(sub)),eps)
        u,v,w=(p.nth(i) for i in range(3))
        sign=s.prod(SIGN[i] for i in idx)
        out+=sign*(u*u+2*u*v+v*v+2*u*w)
    return simp(out)

def derive_jets():
    R,C,Cd=curvature_jet()
    lc=R.applyfunc(lambda x:simp(s.sympify(x).subs({eta:0,etad:0,V:0,Vd:0})))
    tensors={'LC':tracefree(lc),'EC_IRR':irreducible(R),'EC_TRACEFREE':tracefree(R)}
    invariants={name:quadratic_norm(W) for name,W in tensors.items()}
    results={}
    for name,I in invariants.items():
        L=alpha*V3*N*r**3*I
        results[name]={'invariant':I,'acceleration_hessian':s.hessian(L,ad).applyfunc(simp),
                       'torsion_velocity_hessian':s.hessian(L,[etad,Vd]).applyfunc(simp),
                       'acceleration_torsion_mixed':s.Matrix(5,2,lambda i,j:simp(s.diff(L,ad[i],[etad,Vd][j]))),
                       'acceleration_shape_velocity':s.Matrix(5,5,lambda i,j:simp(s.diff(L,ad[i],sd[j])))}
    return R,lc,tensors,results
