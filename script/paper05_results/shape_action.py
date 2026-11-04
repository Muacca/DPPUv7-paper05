from .symbolic import *
from .jets import basis,koszul,sd,ad

def derive_shape_action(diagonal,jet,reduction):
    qd=s.symbols('q1:6',real=True)
    u1,u2,d1,d2,a1,a2=s.symbols('u1 u2 d1 d2 dd_u1 dd_u2',real=True)
    symbols={str(x):x for x in (r,N,kappa,V3,rd,rdd,Nd,eta,etad,V,Vd,alpha,theta,u1,u2,d1,d2,a1,a2,*sd,*ad,*qd)}
    data=diagonal
    parse=lambda x:s.sympify(x,locals=symbols)
    parse_diag=lambda x:s.sympify(x,locals=dict(symbols,a1=a1,a2=a2))
    sigma=s.Matrix(sd)/N
    F=s.Matrix([a/N**2-Nd*d/N**3+rd*d/(N**2*r)-8*q/r**2 for q,d,a in zip(qd,sd,ad)])
    q=s.Matrix(qd)
    LC2=2*(F.dot(F)-36*sigma.dot(sigma)/r**2)
    extra2=-8*eta**2*sigma.dot(sigma)/r**2
    TF0=-12*etad**2/(N**2*r**2)-48*(rd/(N*r)-V/3)**2*eta**2/r**2
    R2=sigma.dot(sigma)-8*q.dot(q)/r**2
    mapdiag={qd[0]:(u1-u2)/s.sqrt(2),qd[1]:s.sqrt(s.Rational(3,2))*(u1+u2),
             sd[0]:(d1-d2)/s.sqrt(2),sd[1]:s.sqrt(s.Rational(3,2))*(d1+d2),
             ad[0]:(a1-a2)/s.sqrt(2),ad[1]:s.sqrt(s.Rational(3,2))*(a1+a2),
             **{v:0 for v in (*qd[2:],*sd[2:],*ad[2:])}}
    checks=[]
    for name,wanted in [('LC',LC2),('EC_IRR',LC2),('EC_TRACEFREE',LC2+extra2)]:
        check(checks,name+'_diagonal_coefficient_match',simp(wanted.subs(mapdiag,simultaneous=True)-parse_diag(data['invariants'][name][2]))==0)
    check(checks,'scalar_diagonal_match',simp(R2.subs(mapdiag,simultaneous=True)-parse_diag(data['scalar'][2]))==0)
    saved=jet
    for name,I in [('LC',LC2),('EC_IRR',LC2),('EC_TRACEFREE',TF0+LC2+extra2)]:
        check(checks,name+'_round_jet',simp(I.subs({x:0 for x in qd})-parse(saved[name]['invariant']))==0)

    L0=parse(reduction['bulk']);common2=V3*N*r**3*R2/(2*kappa**2)
    BEH=parse(reduction['BEH']);BEC=parse(reduction['BEC']);BNY=parse(reduction['BNY'])
    results={}
    for name,I in [('LC',LC2),('EC_IRR',LC2),('EC_TRACEFREE',TF0+LC2+extra2)]:
        L=L0+common2+alpha*V3*N*r**3*I
        results[name]={'bulk_density_through_shape_order2':simp(L),'shape_quadratic_density':simp(common2+alpha*V3*N*r**3*(I-TF0 if name=='EC_TRACEFREE' else I)),
                       'curvature_square_through_order2':simp(I)}
    lam,ld=s.symbols('lambda lambdad',positive=True)
    trans={N:N/lam,Nd:Nd/lam**2-N*ld/lam**3,rd:rd/lam,etad:etad/lam,Vd:Vd/lam,
           **{v:v/lam for v in sd},**{a:a/lam**2-d*ld/lam**3 for a,d in zip(ad,sd)}}
    for name,item in results.items():check(checks,name+'_full_density_covariance',simp(lam*item['bulk_density_through_shape_order2'].subs(trans,simultaneous=True)-item['bulk_density_through_shape_order2'])==0)
    return result(checks,variables={'shape':qd,'velocity':sd,'acceleration':ad},
           proper_time_shape_velocity=list(sigma),curvature_acceleration=list(F),scalar_shape_quadratic=simp(R2),
           LC_IRR_shape_quadratic=simp(LC2),TF_extra_shape_quadratic=simp(extra2),TF_isotropic=simp(TF0),
           background_bulk=L0,common_shape_bulk=common2,results=results,unchanged_primitives={'BEH':BEH,'BEC':BEC,'BNY':BNY},
           lift='SO(3): symmetric tracefree 3x3 matrices form irreducible spin 2. Six independent quadratic bilinears tr(Q^2),tr(S^2),tr(A^2),tr(QS),tr(QA),tr(SA) exhaust rotational scalars. Diagonal matching fixes their coefficients; independent noncommuting controls are separate.',
           scope='Shape expansion through degree two with arbitrary background r,N,eta,V, without background equations.')
