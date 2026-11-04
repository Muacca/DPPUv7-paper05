from .symbolic import *
from .jets import basis,koszul,sd,ad

def derive_relative_pontryagin():
    geom=isotropic();de=geom['de'];omega=geom['omega'];R=geom['Rforms']
    lc=lambda f:{idx:simp(v.subs({eta:0,etad:0,V:0,Vd:0})) for idx,v in f.items() if simp(v.subs({eta:0,etad:0,V:0,Vd:0}))!=0}
    bar=[[lc(f) for f in row] for row in omega];Rb=[[lc(f) for f in row] for row in R]
    K=[[add(omega[a][b],scale(-1,bar[a][b])) for b in range(4)] for a in range(4)]
    DK=[[add(derivative(K[a][b],de),*[wedge(bar[a][e],K[e][b]) for e in range(4)],*[wedge(K[a][e],bar[e][b]) for e in range(4)]) for b in range(4)] for a in range(4)]
    def trace2(X,Y):return add(*[wedge(X[a][b],Y[b][a]) for a,b in product(range(4),repeat=2)])
    def trace3(X,Y,Z):return add(*[wedge(wedge(X[a][b],Y[b][e]),Z[e][a]) for a,b,e in product(range(4),repeat=3)])
    trans=add(scale(-2,trace2(K,Rb)),scale(-1,trace2(K,DK)),scale(-s.Rational(2,3),trace3(K,K,K)))
    Pfull=scale(-1,trace2(R,R));Pbar=scale(-1,trace2(Rb,Rb))
    checks=[]
    check(checks,'transgression_full_form',add(derivative(trans,de),scale(-1,Pfull),Pbar)=={})
    check(checks,'Pontryagin_convention',add(Pfull,scale(-1,geom['P']))=={})
    check(checks,'LC_Pontryagin_isotropic_zero',Pbar=={})
    CSbar=lc(geom['CS']);diff=add(geom['CS'],scale(-1,CSbar))
    check(checks,'CS_difference_equals_relative_form_in_chosen_frame',add(diff,scale(-1,trans))=={})
    check(checks,'CS_exact_correction_vanishes_here',trace2(bar,K)=={})
    relative=simp(r**3*trans[(1,2,3)])
    b=rd/(N*r)-V/3
    expected=-12*eta+4*eta**3-12*eta*r*r*b*b
    check(checks,'relative_slice_polynomial',simp(relative-expected)==0)
    check(checks,'relative_reference_zero',simp(relative.subs({eta:0,V:0}))==0)
    check(checks,'absolute_LC_reference_eight',simp(r**3*CSbar[(1,2,3)]-8)==0)
    check(checks,'relative_interval_density',simp(dt(relative)-N*r**3*Pfull[(0,1,2,3)])==0)
    boost=s.Matrix([[s.Rational(5,3),s.Rational(4,3),0,0],[s.Rational(4,3),s.Rational(5,3),0,0],[0,0,1,0],[0,0,0,1]])
    inverse=boost.inv()
    conjugate=lambda X:[[add(*[scale(boost[a,i]*inverse[j,b],X[i][j]) for i,j in product(range(4),repeat=2)]) for b in range(4)] for a in range(4)]
    Kg,Rg,Dg=map(conjugate,(K,Rb,DK))
    transg=add(scale(-2,trace2(Kg,Rg)),scale(-1,trace2(Kg,Dg)),scale(-s.Rational(2,3),trace3(Kg,Kg,Kg)))
    check(checks,'boost_is_Lorentz',boost.T*s.diag(*SIGN)*boost==s.diag(*SIGN))
    check(checks,'simultaneous_conjugation_control',add(transg,scale(-1,trans))=={})
    return result(checks,relative_form=form_json(trans),relative_slice=V3*relative,
           absolute_LC_slice=8*V3,Pontryagin=form_json(Pfull),relative_derivative=form_json(derivative(trans,de)),
           definition='T_P(omega,baromega)=-2 tr(K Rbar)-tr(K Dbar K)-(2/3)tr(K K K)',
           invariance_proof='Under a simultaneous local Lorentz transformation, K, Rbar, Dbar K transform by conjugation, so cyclicity makes this 3-form invariant. Independent endpoint frames do not define the same two-connection comparison without an identification.',
           scope='Isotropic family, smooth compatible reference and connection on the interval; no charge quantization or response claim.')
