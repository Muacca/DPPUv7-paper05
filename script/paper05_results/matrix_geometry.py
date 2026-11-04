"""Noncommuting homogeneous shape curvature through second order."""
from .geometry import *
from .jets import koszul

def curvature(Q,S,A):
    zero=s.zeros(3);eye=s.eye(3)
    H=rd/(N*r)
    time=[H*eye,S/N,(Q*S-S*Q)/(2*N)]
    timed=[dt(H)*eye,A/N-Nd*S/N**2,(Q*A-A*Q)/(2*N)-Nd*(Q*S-S*Q)/(2*N**2)]
    space=[eye,2*Q,2*Q*Q]
    spaced=[-rd/r*eye,2*S-2*rd/r*Q,2*(Q*S+S*Q)-2*rd/r*Q*Q]
    Cs=[];Cds=[]
    for order in range(3):
        C=s.MutableDenseNDimArray.zeros(4,4,4);Cd=s.MutableDenseNDimArray.zeros(4,4,4)
        for i,j in product(range(3),repeat=2):
            C[i+1,0,j+1]=time[order][i,j];C[i+1,j+1,0]=-time[order][i,j]
            Cd[i+1,0,j+1]=timed[order][i,j];Cd[i+1,j+1,0]=-timed[order][i,j]
        for i,j,k in product(range(3),repeat=3):
            C[i+1,j+1,k+1]=simp(2/r*sum(space[order][i,l]*s.LeviCivita(l,j,k) for l in range(3)))
            Cd[i+1,j+1,k+1]=simp(2/r*sum(spaced[order][i,l]*s.LeviCivita(l,j,k) for l in range(3)))
        Cs.append(C);Cds.append(Cd)
    G=[koszul(C) for C in Cs];Gd=[koszul(C) for C in Cds]
    for i in range(1,4):
        G[0][0,i,i]-=V/3;G[0][i,0,i]-=V/3
        Gd[0][0,i,i]-=Vd/3;Gd[0][i,0,i]-=Vd/3
    for i,j,k in permutations(range(1,4)):
        value=-eta*s.LeviCivita(i-1,j-1,k-1)/r
        G[0][i,j,k]+=value;Gd[0][i,j,k]+=dt(value)
    Rs=[]
    for order in range(3):
        R=s.MutableDenseNDimArray.zeros(4,4,4,4)
        for a in range(4):
            for b in range(a+1,4):
                for c in range(4):
                    for d in range(c+1,4):
                        val=(Gd[order][a,b,d]/N if c==0 else 0)-(Gd[order][a,b,c]/N if d==0 else 0)
                        val+=sum(G[n][a,z,c]*G[order-n][z,b,d]-G[n][a,z,d]*G[order-n][z,b,c]+G[n][a,b,z]*Cs[order-n][z,c,d] for z in range(4) for n in range(order+1))
                        val=simp(SIGN[a]*val)
                        R[a,b,c,d]=val;R[a,b,d,c]=-val;R[b,a,c,d]=-val;R[b,a,d,c]=val
        Rs.append(R)
    return Rs

def derive_matrix_example():
    """Independent noncommuting matrix evaluation, with arbitrary backgrounds."""
    Q=s.Matrix([[1,2,-1],[2,-2,3],[-1,3,1]])
    S=s.Matrix([[2,1,4],[1,1,-2],[4,-2,-3]])
    A=s.Matrix([[3,-1,2],[-1,-1,1],[2,1,-2]])
    Rs=curvature(Q,S,A)
    lc=[R.applyfunc(lambda x:simp(s.sympify(x).subs({eta:0,etad:0,V:0,Vd:0}))) for R in Rs]
    F=A/N**2-Nd*S/N**3+rd*S/(N**2*r)-8*Q/r**2
    common=2*s.trace(F*F)-72*s.trace(S*S)/(N**2*r**2)
    extra=-8*eta**2*s.trace(S*S)/(N**2*r**2)
    back=-12*etad**2/(N**2*r**2)-48*(rd/(N*r)-V/3)**2*eta**2/r**2
    invariants={};residuals={}
    for name in ['LC','EC_IRR','EC_TRACEFREE']:
        W=[tracefree(R) for R in lc] if name=='LC' else [(irreducible(R) if name=='EC_IRR' else tracefree(R)) for R in Rs]
        actual=[inner(W[0],W[0]),2*inner(W[0],W[1]),simp(inner(W[1],W[1])+2*inner(W[0],W[2]))]
        target=[back,0,common+extra] if name=='EC_TRACEFREE' else [0,0,common]
        residuals[name]=[simp(x-y) for x,y in zip(actual,target)]
        if any(residuals[name]):raise ArithmeticError('Noncommuting shape norm: '+name)
        invariants[name]=actual
    return dict(shape_matrices={'Q':Q,'S':S,'A':A},curvature_by_order=[[R[idx] for idx in INDICES] for R in Rs],invariants=invariants,residuals=residuals)
