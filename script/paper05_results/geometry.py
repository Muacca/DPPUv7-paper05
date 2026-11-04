"""Cartan forms in signature (-,+,+,+), with geometric torsion and unit sphere.

Forms use increasing index tuples and coefficients in the orthonormal coframe.
The tensor R[a,b,c,d] is all lowered and R_ab = (1/2) R_abcd e^c wedge e^d.
"""
from itertools import permutations, product
import sympy as s

SIGN=(-1,1,1,1)
INDICES=list(product(range(4),repeat=4))
r,N,kappa,V3=s.symbols('r N kappa V3',positive=True)
rd,rdd,Nd,eta,etad,V,Vd=s.symbols('rd rdd Nd eta etad V Vd',real=True)
alpha,theta=s.symbols('alpha theta',real=True)
c=s.Symbol('c',positive=True)
PAIRS=((r,rd),(rd,rdd),(N,Nd),(eta,etad),(V,Vd))

def simp(x):return s.factor(s.cancel(x))
def clean(f):return {k:simp(v) for k,v in f.items() if s.cancel(v)!=0}
def add(*forms):
    out={}
    for f in forms:
        for k,v in f.items():out[k]=out.get(k,0)+v
    return clean(out)
def scale(a,f):return clean({k:a*v for k,v in f.items()})
def wedge(f,g):
    out={}
    for k,a in f.items():
        for l,b in g.items():
            kl=k+l
            if len(set(kl))!=len(kl):continue
            sign=(-1)**sum(kl[i]>kl[j] for i in range(len(kl)) for j in range(i+1,len(kl)))
            key=tuple(sorted(kl));out[key]=out.get(key,0)+sign*a*b
    return clean(out)
def dt(x):return sum(s.diff(x,q)*qd for q,qd in PAIRS)
E=[{(i,):s.S.One} for i in range(4)]

def derivative(f,de):
    out={}
    for idx,val in f.items():
        out=add(out,wedge(scale(dt(val)/N,E[0]),{idx:1}))
        for j,a in enumerate(idx):
            out=add(out,scale((-1)**j*val,wedge(wedge({idx[:j]:1},de[a]),{idx[j+1:]:1})))
    return out

def tensor_from_forms(R):
    out=s.MutableDenseNDimArray.zeros(4,4,4,4)
    for a,b in product(range(4),repeat=2):
        for (i,j),v in R[a][b].items():
            out[a,b,i,j]=SIGN[a]*v;out[a,b,j,i]=-SIGN[a]*v
    return out

def isotropic(norm=2):
    """Generate the connection and all curvatures before imposing profiles."""
    H=rd/(N*r);a=(s.Rational(1,2)*norm-eta)/r;b=H-V/3
    de=[{}]+[add(scale(H,wedge(E[0],E[i])),scale(norm/r,wedge(E[j],E[k])))
             for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]]
    om=[[{} for _ in range(4)] for _ in range(4)]
    for i in range(1,4):om[0][i]=om[i][0]=scale(b,E[i])
    for i,j,k in permutations(range(1,4)):om[i][j]=scale(s.LeviCivita(i-1,j-1,k-1)*a,E[k])
    dom=[[derivative(om[a][b],de) for b in range(4)] for a in range(4)]
    T=[add(de[a],*[wedge(om[a][b],E[b]) for b in range(4)]) for a in range(4)]
    R=[[add(dom[a][b],*[wedge(om[a][z],om[z][b]) for z in range(4)]) for b in range(4)] for a in range(4)]
    Q=add(*[scale(SIGN[a],wedge(E[a],T[a])) for a in range(4)])
    TT=add(*[scale(SIGN[a],wedge(T[a],T[a])) for a in range(4)])
    EER=add(*[scale(SIGN[a],wedge(wedge(E[a],E[b]),R[a][b])) for a,b in product(range(4),repeat=2)])
    P=add(*[scale(SIGN[a]*SIGN[b],wedge(R[a][b],R[a][b])) for a,b in product(range(4),repeat=2)])
    # -tr(omega d omega + 2/3 omega^3) differentiates to R_ab wedge R^ab.
    CS=add(*[scale(-1,wedge(om[a][b],dom[b][a])) for a,b in product(range(4),repeat=2)],
           *[scale(-s.Rational(2,3),wedge(wedge(om[a][b],om[b][z]),om[z][a])) for a,b,z in product(range(4),repeat=3)])
    return dict(de=de,omega=om,T=T,Rforms=R,R=tensor_from_forms(R),Q=Q,TT=TT,EER=EER,
                NY=derivative(Q,de),P=P,CS=CS)

def compact_tensor(x,y,z,w):
    """Independent isotropic curvature-block representation."""
    R=[[{} for _ in range(4)] for _ in range(4)]
    for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]:
        R[0][i]=R[i][0]=add(scale(x,wedge(E[0],E[i])),scale(w,wedge(E[j],E[k])))
        R[j][k]=add(scale(z,wedge(E[0],E[i])),scale(y,wedge(E[j],E[k])))
        R[k][j]=scale(-1,R[j][k])
    return tensor_from_forms(R)

def ricci(R):return s.Matrix(4,4,lambda b,d:simp(sum(SIGN[a]*R[a,b,a,d] for a in range(4))))
def scalar(R):
    rc=ricci(R);return simp(sum(SIGN[a]*rc[a,a] for a in range(4)))
def tracefree(R):
    rc=ricci(R);sc=sum(SIGN[a]*rc[a,a] for a in range(4))
    g=lambda a,b:SIGN[a] if a==b else 0
    return s.MutableDenseNDimArray([simp(R[a,b,c,d]-s.Rational(1,2)*(g(a,c)*rc[b,d]-g(a,d)*rc[b,c]-g(b,c)*rc[a,d]+g(b,d)*rc[a,c])
          +sc*(g(a,c)*g(b,d)-g(a,d)*g(b,c))/6) for a,b,c,d in INDICES],(4,)*4)
def irreducible(R):
    pair=s.MutableDenseNDimArray([s.Rational(1,2)*(R[a,b,c,d]+R[c,d,a,b]) for a,b,c,d in INDICES],(4,)*4)
    alg=s.MutableDenseNDimArray([simp(pair[a,b,c,d]-(pair[a,b,c,d]+pair[a,c,d,b]+pair[a,d,b,c])/3)
                               for a,b,c,d in INDICES],(4,)*4)
    return tracefree(alg)
def inner(A,B):return simp(sum(SIGN[a]*SIGN[b]*SIGN[c]*SIGN[d]*A[a,b,c,d]*B[a,b,c,d] for a,b,c,d in INDICES))
def internal_contraction(R,lorentzian=True):
    """1/16 epsilon^abef R_abcd R_ef^cd; legacy option omits form metric."""
    out=0
    for c in range(4):
        for d in range(c+1,4):
            weight=SIGN[c]*SIGN[d] if lorentzian else 1
            for a,b,e,f in permutations(range(4)):
                out-=s.LeviCivita(a,b,e,f)*weight*R[a,b,c,d]*R[e,f,c,d]/8
    return simp(out)

def form_json(f):return {','.join(map(str,k)):str(v) for k,v in f.items()}
