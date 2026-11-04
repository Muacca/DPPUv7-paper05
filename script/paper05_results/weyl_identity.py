from .symbolic import *
from .jets import basis,koszul,sd,ad

def derive_weyl_identity():
    g=lambda a,b:SIGN[a] if a==b else 0
    u=s.symbols('u0:4',real=True);a=s.symbols('ax0:4',real=True)
    U=s.Matrix(4,4,lambda i,j:s.Symbol(f'du{i}_{j}',real=True))
    A=s.Matrix(4,4,lambda i,j:s.Symbol(f'dax{i}_{j}',real=True))
    K=s.MutableDenseNDimArray([g(i,k)*u[j]-g(j,k)*u[i]+sum(s.LeviCivita(i,j,k,l)*a[l] for l in range(4)) for i,j,k in product(range(4),repeat=3)],(4,)*3)
    DKu=s.MutableDenseNDimArray([g(i,d)*U[j,c]-g(j,d)*U[i,c]-g(i,c)*U[j,d]+g(j,c)*U[i,d] for i,j,c,d in INDICES],(4,)*4)
    DKa=s.MutableDenseNDimArray([sum(s.LeviCivita(i,j,d,l)*A[l,c]-s.LeviCivita(i,j,c,l)*A[l,d] for l in range(4)) for i,j,c,d in INDICES],(4,)*4)
    KK=s.MutableDenseNDimArray([s.expand(sum(SIGN[e]*(K[i,e,c]*K[e,j,d]-K[i,e,d]*K[e,j,c]) for e in range(4))) for i,j,c,d in INDICES],(4,)*4)
    checks=[];out={}
    for name,T in [('covariant_vector',DKu),('covariant_axial',DKa),('quadratic_contortion',KK)]:
        W=irreducible(T)
        check(checks,name+':all_256_zero',all(W[idx]==0 for idx in INDICES))
        out[name]={'curvature':[T[idx] for idx in INDICES],'Weyl_projection':[W[idx] for idx in INDICES]}
    paper=K.applyfunc(lambda x:simp(x.subs({u[0]:-V/3,**{u[i]:0 for i in range(1,4)},a[0]:eta/r,**{a[i]:0 for i in range(1,4)}})))
    check(checks,'paper_boost',all(paper[0,i,i]==V/3 for i in range(1,4)))
    check(checks,'paper_axial',all(paper[i,j,k]==-eta*s.LeviCivita(i-1,j-1,k-1)/r for i,j,k in permutations(range(1,4))))
    h=s.symbols('h1:4',real=True);hd=s.symbols('hd1:4',real=True)
    cs=s.symbols('c1:4',positive=True);cd=s.symbols('cd1:4',real=True)
    av,bv,avd,bvd=s.symbols('axial vector axiald vectord',real=True)
    de=[{}]+[add(scale(h[i-1],wedge(E[0],E[i])),scale(cs[i-1],wedge(E[j],E[k]))) for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]]
    pairs=dict(zip((*h,*cs,av,bv),(*hd,*cd,avd,bvd)))
    def exterior(f):
        ans={}
        for idx,val in f.items():
            ans=add(ans,wedge(scale(total_derivative(val,pairs),E[0]),{idx:1}))
            for j,k in enumerate(idx):ans=add(ans,scale((-1)**j*val,wedge(wedge({idx[:j]:1},de[k]),{idx[j+1:]:1})))
        return ans
    om=[[{} for _ in range(4)] for _ in range(4)]
    for i in range(1,4):om[0][i]=om[i][0]=scale(h[i-1]-bv,E[i])
    cc=[(cs[(i+1)%3]+cs[(i+2)%3]-cs[i])/2-av for i in range(3)]
    for i,j,k in permutations(range(1,4)):om[i][j]=scale(s.LeviCivita(i-1,j-1,k-1)*cc[k-1],E[k])
    forms=[[add(exterior(om[i][j]),*[wedge(om[i][z],om[z][j]) for z in range(4)]) for j in range(4)] for i in range(4)]
    R=tensor_from_forms(forms);Rlc=R.applyfunc(lambda x:s.sympify(x).subs({av:0,bv:0,avd:0,bvd:0}))
    W=irreducible(R);Wlc=irreducible(Rlc)
    check(checks,'exact_finite_diagonal_tensor_match',all(simp(W[idx]-Wlc[idx])==0 for idx in INDICES))
    integrable={cd[i]:cs[i]*(2*h[i]-sum(h)) for i in range(3)}
    LCvalid=Rlc.applyfunc(lambda x:simp(x.subs(integrable,simultaneous=True)))
    check(checks,'integrable_finite_LC_pair',all(simp(LCvalid[a,b,c,d]-LCvalid[c,d,a,b])==0 for a,b,c,d in INDICES))
    check(checks,'integrable_finite_LC_cyclic',all(simp(LCvalid[a,b,c,d]+LCvalid[a,c,d,b]+LCvalid[a,d,b,c])==0 for a,b,c,d in INDICES))
    ordinary=tracefree(LCvalid);projected=irreducible(LCvalid)
    check(checks,'integrable_LC_projection_is_ordinary_Weyl',all(simp(ordinary[idx]-projected[idx])==0 for idx in INDICES))
    def algebraic(T):
        pair=s.MutableDenseNDimArray([s.Rational(1,2)*(T[i,j,k,l]+T[k,l,i,j]) for i,j,k,l in INDICES],(4,)*4)
        return s.MutableDenseNDimArray([simp(pair[i,j,k,l]-(pair[i,j,k,l]+pair[i,k,l,j]+pair[i,l,j,k])/3) for i,j,k,l in INDICES],(4,)*4)
    def metric_product(S):
        return s.MutableDenseNDimArray([simp(g(i,k)*S[j,l]-g(i,l)*S[j,k]-g(j,k)*S[i,l]+g(j,l)*S[i,k]) for i,j,k,l in INDICES],(4,)*4)
    u2=sum(SIGN[i]*u[i]**2 for i in range(4));a2=sum(SIGN[i]*a[i]**2 for i in range(4))
    Sv=-(U+U.T)/2
    Sq=s.Matrix(4,4,lambda i,j:u[i]*u[j]-u2*g(i,j)/2-SIGN[i]*SIGN[j]*a[i]*a[j]+a2*g(i,j)/2)
    for label,T,wanted in [('vector',DKu,metric_product(Sv)),('axial',DKa,s.MutableDenseNDimArray.zeros(4,4,4,4)),('square',KK,metric_product(Sq))]:
        difference=algebraic(T)-wanted
        check(checks,'algebraic_metric_product_'+label,all(simp(difference[idx])==0 for idx in INDICES))
    proof_coefficients={'derivative_Schouten':Sv,'quadratic_Schouten':Sq}
    return result(checks,proof_coefficients=proof_coefficients,contortion_definition='K_abc=g_ac u_b-g_bc u_a+epsilon_abcd ax^d, epsilon_0123=+1',
           results=out,paper_embedding={'u_0':-V/3,'ax^0':eta/r},finite_diagonal_integrability={str(k):v for k,v in integrable.items()},
           theorem='In four dimensions, the pair-symmetric cyclic tracefree curvature projection of vector-plus-axial contortion equals LC Weyl for arbitrary smooth metric and vector/axial fields.',
           limit='The statement is restricted to vector+axial contortion, not tensor torsion. It is a projection identity and does not equate variations in excluded connection directions.')
