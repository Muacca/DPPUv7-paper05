from .symbolic import *
from .jets import basis,koszul,sd,ad

def derive_connection_variation():
    q=s.symbols('q1:6',real=True);q3=s.symbols('qthird1:6',real=True)
    Ndd,etadd,Vdd,r3=s.symbols('Ndd etadd Vdd rthird',real=True)
    pairs=dict(PAIRS);pairs.update({Nd:Ndd,etad:etadd,Vd:Vdd,rdd:r3})
    pairs.update(dict(zip(q,sd)));pairs.update(dict(zip(sd,ad)));pairs.update(dict(zip(ad,q3)))
    D=lambda x:total_derivative(x,pairs)
    Q=sum((x*T for x,T in zip(q,basis())),s.zeros(3));S=sum((x*T for x,T in zip(sd,basis())),s.zeros(3))
    H=rd/(N*r)
    C0=s.MutableDenseNDimArray.zeros(4,4,4);C1=s.MutableDenseNDimArray.zeros(4,4,4)
    for i,j in product(range(3),repeat=2):
        C0[i+1,0,j+1]=H*int(i==j);C0[i+1,j+1,0]=-H*int(i==j)
        C1[i+1,0,j+1]=S[i,j]/N;C1[i+1,j+1,0]=-S[i,j]/N
    for i,j,k in product(range(3),repeat=3):
        C0[i+1,j+1,k+1]=2*s.LeviCivita(i,j,k)/r
        C1[i+1,j+1,k+1]=4*sum(Q[i,l]*s.LeviCivita(l,j,k) for l in range(3))/r
    G0=koszul(C0);G1=koszul(C1)
    for i in range(1,4):G0[0,i,i]-=V/3;G0[i,0,i]-=V/3
    for i,j,k in permutations(range(1,4)):G0[i,j,k]-=eta*s.LeviCivita(i-1,j-1,k-1)/r
    R0=curvature_from_connection(C0,G0,G0.applyfunc(D));G1d=G1.applyfunc(D)
    R1=s.MutableDenseNDimArray.zeros(4,4,4,4)
    for a,b,c,d in INDICES:
        val=(G1d[a,b,d]/N if c==0 else 0)-(G1d[a,b,c]/N if d==0 else 0)
        val+=sum(G0[a,e,c]*G1[e,b,d]+G1[a,e,c]*G0[e,b,d]-G0[a,e,d]*G1[e,b,c]-G1[a,e,d]*G0[e,b,c]+G0[a,b,e]*C1[e,c,d]+G1[a,b,e]*C0[e,c,d] for e in range(4))
        R1[a,b,c,d]=simp(SIGN[a]*val)
    biv=[(a,b) for a in range(4) for b in range(a+1,4)]
    inds=[(*ab,*cd) for ab in biv for cd in biv]
    metric=s.diag(*[4*s.prod(SIGN[x] for x in idx) for idx in inds])
    rv=[s.Matrix([R[idx] for idx in inds]) for R in (R0,R1)]
    projection={};checks=[]
    for name,func in [('EC_IRR',irreducible),('EC_TRACEFREE',tracefree)]:
        columns=[]
        for a,b,c,d in inds:
            T=s.MutableDenseNDimArray.zeros(4,4,4,4)
            T[a,b,c,d]=1;T[b,a,c,d]=-1;T[a,b,d,c]=-1;T[b,a,d,c]=1
            projected=func(T.applyfunc(s.sympify));columns.append(s.Matrix([projected[idx] for idx in inds]))
        projection[name]=s.Matrix.hstack(*columns)
        for n,R in enumerate((R0,R1)):
            direct=func(R)
            check(checks,name+':projection_order_'+str(n),(projection[name]*rv[n]-s.Matrix([direct[idx] for idx in inds])).applyfunc(simp)==s.zeros(36,1))
    grad={name:[(2*Pj.T*metric*Pj*x).applyfunc(simp) for x in rv] for name,Pj in projection.items()}
    scgrad=s.Matrix([2*SIGN[a]*SIGN[b] if (a,b)==(c,d) else 0 for a,b,c,d in inds])
    all_eq={name:{} for name in ('LC','EC_IRR','EC_TRACEFREE')}
    j,jd=s.symbols('j jd',real=True)
    for a,b in biv:
        for k in range(4):
            J=s.MutableDenseNDimArray.zeros(4,4,4);Jd=s.MutableDenseNDimArray.zeros(4,4,4)
            J[a,b,k]=SIGN[a]*j;J[b,a,k]=-SIGN[b]*j;Jd[a,b,k]=SIGN[a]*jd;Jd[b,a,k]=-SIGN[b]*jd
            delta=[]
            for n,(G,C) in enumerate(((G0,C0),(G1,C1))):
                vals=[]
                for u,v,c,d in inds:
                    val=((Jd[u,v,d]/N if c==0 else 0)-(Jd[u,v,c]/N if d==0 else 0)) if n==0 else 0
                    val+=sum(J[u,e,c]*G[e,v,d]+G[u,e,c]*J[e,v,d]-J[u,e,d]*G[e,v,c]-G[u,e,d]*J[e,v,c]+J[u,v,e]*C[e,c,d] for e in range(4))
                    vals.append(simp(SIGN[u]*val))
                delta.append(s.Matrix(vals))
            for name in all_eq:
                lin0=scgrad.dot(delta[0])/(2*kappa**2)
                lin1=scgrad.dot(delta[1])/(2*kappa**2)
                if name!='LC':
                    lin0+=alpha*grad[name][0].dot(delta[0])
                    lin1+=alpha*(grad[name][1].dot(delta[0])+grad[name][0].dot(delta[1]))
                equation=[]
                for val in (lin0,lin1):
                    density=s.expand(V3*N*r**3*val)
                    equation.append(simp(s.diff(density,j)-D(s.diff(density,jd))))
                all_eq[name][(a,b,k)]=equation
    results={}
    for name,eq in all_eq.items():
        boost=s.Matrix(3,3,lambda i,k:-eq[(0,i+1,k+1)][1])
        rot=s.Matrix(3,3,lambda i,k:sum(s.LeviCivita(a-1,b-1,i)*eq[(a,b,k+1)][1] for a,b in biv if a>0))
        check(checks,name+':spin1_time_components_zero',all(eq[(a,b,0)][1]==0 for a,b in biv))
        check(checks,name+':spin1_antisymmetric_matrices_zero',boost==boost.T and rot==rot.T)
        check(checks,name+':spin0_linear_trace_zero',simp(s.trace(boost))==0 and simp(s.trace(rot))==0)
        eu=[simp(s.trace(T*boost)) for T in basis()];ez=[simp(s.trace(T*rot)) for T in basis()]
        replace_first=lambda ex,n:ex.subs({q[0]:q[n],sd[0]:sd[n],ad[0]:ad[n],q3[0]:q3[n]},simultaneous=True)
        check(checks,name+':all_five_spin2_same_operator',all(simp(eu[n]-replace_first(eu[0],n))==0 and simp(ez[n]-replace_first(ez[0],n))==0 for n in range(5)))
        if name=='LC':check(checks,'LC_excluded_spin2_zero',all(x==0 for x in eu+ez))
        else:check(checks,name+':excluded_spin2_nonzero',any(x!=0 for x in eu+ez))
        results[name]={'boost_STF_Euler':eu,'rotation_STF_Euler':ez,'all_24_equations':{str(k):v for k,v in eq.items()}}
    return result(checks,results=results,projection_matrices=projection,curvature_by_order=[[R[idx] for idx in INDICES] for R in (R0,R1)],
           convention='delta K^0_i=delta K^i_0=U_ij e^j; delta K^i_j=epsilon_ijk Z_kl e^l. U,Z symmetric tracefree; tr(T_A T_B)=delta_AB.',
           representation='24 homogeneous connection components = two scalars + four vectors + two spin-2 matrices. All non-scalar equations vanish at shape order zero; four-vector equations vanish at shape order one.',
           scope='All connection components computed through first shape order on arbitrary backgrounds. Classification against retained equations is a separate calculation.')
