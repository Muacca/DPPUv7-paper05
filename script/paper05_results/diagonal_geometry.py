from .symbolic import *
from .jets import basis,koszul,sd,ad

def derive_diagonal():
    eps=s.Symbol('eps')
    u1,u2,d1,d2,a1,a2=s.symbols('u1 u2 d1 d2 a1 a2',real=True)
    U=[u1,u2,-u1-u2];D=[d1,d2,-d1-d2]
    chain=(*PAIRS,(u1,d1),(u2,d2),(d1,a1),(d2,a2))
    def tr(x):
        x=s.Poly(s.expand(x),eps)
        return sum(x.nth(i)*eps**i for i in range(3))
    def td(x):return sum(s.diff(x,q)*qd for q,qd in chain)
    def plus(*args):
        out={}
        for f in args:
            for k,v in f.items():out[k]=out.get(k,0)+v
        return {k:tr(v) for k,v in out.items() if tr(v)!=0}
    def times(a,f):return plus({k:a*v for k,v in f.items()})
    def wed(f,g):
        out={}
        for k,a in f.items():
            for l,b in g.items():
                kl=k+l
                if len(set(kl))<len(kl):continue
                sign=(-1)**sum(kl[i]>kl[j] for i in range(len(kl)) for j in range(i+1,len(kl)))
                key=tuple(sorted(kl));out[key]=out.get(key,0)+sign*a*b
        return plus(out)
    H=rd/(N*r)
    hh=[H+eps*v/N for v in D]
    cc=[2/r*(1+2*eps*u+2*eps**2*u*u) for u in U]
    de=[{}]+[plus(times(hh[i-1],wed(E[0],E[i])),times(cc[i-1],wed(E[j],E[k]))) for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]]
    def exterior(f):
        out={}
        for idx,val in f.items():
            out=plus(out,wed(times(td(val)/N,E[0]),{idx:1}))
            for j,k in enumerate(idx):out=plus(out,times((-1)**j*val,wed(wed({idx[:j]:1},de[k]),{idx[j+1:]:1})))
        return out
    om=[[{} for _ in range(4)] for _ in range(4)]
    for i in range(1,4):om[0][i]=om[i][0]=times(hh[i-1]-V/3,E[i])
    coeff=[(cc[(i+1)%3]+cc[(i+2)%3]-cc[i])/2-eta/r for i in range(3)]
    for i,j,k in permutations(range(1,4)):om[i][j]=times(s.LeviCivita(i-1,j-1,k-1)*coeff[k-1],E[k])
    forms=[[plus(exterior(om[a][b]),*[wed(om[a][z],om[z][b]) for z in range(4)]) for b in range(4)] for a in range(4)]
    Rfull=tensor_from_forms(forms)
    Rs=[Rfull.applyfunc(lambda x:simp(s.expand(x).coeff(eps,i))) for i in range(3)]
    tensors={}
    for name in ('LC','EC_IRR','EC_TRACEFREE'):
        tensors[name]=[(tracefree(R.applyfunc(lambda v:s.sympify(v).subs({eta:0,etad:0,V:0,Vd:0}))) if name=='LC' else (irreducible(R) if name=='EC_IRR' else tracefree(R))) for R in Rs]
    invariants={name:[inner(W[0],W[0]),2*inner(W[0],W[1]),simp(inner(W[1],W[1])+2*inner(W[0],W[2]))] for name,W in tensors.items()}
    Rcoeff=[scalar(R) for R in Rs]
    T=[plus(de[a],*[wed(om[a][b],E[b]) for b in range(4)]) for a in range(4)]
    Q=plus(*[times(SIGN[a],wed(E[a],T[a])) for a in range(4)])
    NY=exterior(Q);TT=plus(*[times(SIGN[a],wed(T[a],T[a])) for a in range(4)])
    REE=plus(*[times(SIGN[a],wed(wed(E[a],E[b]),forms[a][b])) for a,b in product(range(4),repeat=2)])
    checks=[]
    check(checks,'Cartan_T0',T[0]=={})
    for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]:
        wanted=plus(times(V/3,wed(E[0],E[i])),times(2*eta/r,wed(E[j],E[k])))
        check(checks,'Cartan_T'+str(i),plus(T[i],times(-1,wanted))=={})
    check(checks,'NY_identity',plus(NY,times(-1,TT),REE)=={})
    check(checks,'Q_shape_independent',Q=={(1,2,3):6*eta/r})
    check(checks,'NY_shape_independent',simp(NY[(0,1,2,3)]-6*(2*eta*rd+etad*r)/(N*r**2))==0)
    for name,terms in invariants.items():check(checks,name+':no_linear_term',terms[1]==0)
    check(checks,'scalar_no_linear_term',Rcoeff[1]==0)
    return result(checks,variables=[u1,u2,d1,d2,a1,a2],invariants=invariants,scalar=Rcoeff,
           curvature_by_order=[[R[idx] for idx in INDICES] for R in Rs],NY=form_json(NY),Q=form_json(Q),
           projected_curvature_by_order={name:[[W[idx] for idx in INDICES] for W in tensors[name]] for name in tensors},
           expansion='Q,dotQ,ddotQ scaled together; coefficients through epsilon^2, no factorial.')
