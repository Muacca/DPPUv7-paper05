"""Bulk reduction, signed endpoint terms and canonical constraints."""
from .geometry import *

def derive_reduction():
    geom=isotropic();R=scalar(geom['R'])
    L=V3*N*r**3*R/(2*kappa**2)+theta*V3*N*r**3*geom['NY'][(0,1,2,3)]
    BEH=3*V3*r**2*rd/(kappa**2*N)
    BEC=-V3*r**3*V/kappa**2
    BNY=6*theta*V3*r**2*eta
    bulk=simp(L-dt(BEH+BEC+BNY))
    A=3*V3/kappa**2
    F=simp((bulk+A*r*rd**2/N)/(A*r*N))
    p=s.Symbol('p',real=True)
    mom=s.diff(bulk,rd)
    hamiltonian=simp((p*rd-bulk).subs(rd,-N*p/(2*A*r)))
    C=simp(hamiltonian/N)
    Er=simp(s.diff(bulk,r)-dt(s.diff(bulk,rd)))
    EN=simp(s.diff(bulk,N));Eeta=simp(s.diff(bulk,eta));EV=simp(s.diff(bulk,V))
    lcR=R.subs({eta:0,etad:0,V:0,Vd:0})
    LEH=V3*N*r**3*lcR/(2*kappa**2)
    endpoint={
       'delta_rd':simp(s.diff(LEH,rdd)-s.diff(BEH,rd)),
       'delta_N':simp(s.diff(LEH,Nd)-s.diff(BEH,N)),
       'delta_r':simp(s.diff(LEH,rd)-dt(s.diff(LEH,rdd))-s.diff(BEH,r))}
    return dict(full_density=simp(L),R_EC=R,BEH=BEH,BEC=BEC,BNY=BNY,bulk=bulk,F=F,
                auxiliary_hessian=s.hessian(F,[eta,V]),auxiliary_determinant=simp(s.hessian(F,[eta,V]).det()),
                p_r=mom,H=hamiltonian,C=C,Er=Er,EN=EN,Eeta=Eeta,EV=EV,
                noether=simp(rd*Er+etad*Eeta+Vd*EV-N*dt(EN)),
                EH_endpoint=endpoint,canonical_shift={str(q):s.diff(BEC+BNY,q) for q in (r,eta,V,N)},
                shell_F=simp(F.subs({eta:0,V:0})),shell_C=simp(C.subs({eta:0,V:0})))
