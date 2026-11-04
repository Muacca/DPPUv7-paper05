from .symbolic import *
from .jets import basis,koszul,sd,ad

def derive_conformal_operator(action,variation):
    qold=s.symbols('q1:6',real=True);qthird=s.symbols('qthird1:6',real=True)
    Ndd=s.Symbol('Ndd',real=True)
    q,q1,q2,q3,q4,q5=s.symbols('q qp qpp qppp qpppp qppppp',real=True)
    rp,rpp,np,npp,ep,epp=s.symbols('rp rpp np npp ep epp',real=True)
    pairs={r:rp,rp:rpp,N:np,np:npp,eta:ep,ep:epp,q:q1,q1:q2,q2:q3,q3:q4,q4:q5}
    D=lambda x:total_derivative(x,pairs)
    symbols={str(x):x for x in (r,N,kappa,V3,alpha,theta,eta,etad,V,Vd,rd,rdd,Nd,Ndd,*qold,*sd,*ad,*qthird)}
    parse=lambda x:s.sympify(x,locals=symbols)
    source=action

    mapping={rd:N*rp/r,rdd:N*D(N*rp/r)/r,Nd:N*np/r,Ndd:N*D(N*np/r)/r,etad:N*ep/r,
             **{x:0 for x in (*qold[1:],*sd[1:],*ad[1:],*qthird[1:])},
             qold[0]:q,sd[0]:N*q1/r,ad[0]:N*D(N*q1/r)/r,qthird[0]:N*D(N*D(N*q1/r)/r)/r}
    checks=[];results={}
    u=s.symbols('u0:5',real=True);v=s.symbols('v0:5',real=True)
    pairs.update(dict(zip(u,u[1:])));pairs.update(dict(zip(v,v[1:])))
    for name in ('LC','EC_IRR','EC_TRACEFREE'):
        chi=int(name=='EC_TRACEFREE')
        L=simp(r/N*parse(source['results'][name]['shape_quadratic_density']).subs(mapping,simultaneous=True))
        expected=V3*r*r*(q1*q1-8*q*q)/(2*kappa*kappa)+2*alpha*V3*((q2-8*q)**2-36*q1*q1)-8*chi*alpha*V3*eta*eta*q1*q1
        check(checks,name+':density_transform',simp(L-expected)==0)
        check(checks,name+':lapse_cancels',not L.has(N,np,npp))
        Pq=simp(s.diff(L,q2));pq=simp(s.diff(L,q1)-D(Pq));Eq=simp(s.diff(L,q)-D(pq))
        coefficient=V3*r*r/kappa**2-16*chi*alpha*V3*eta*eta
        expectedE=4*alpha*V3*(q4+20*q2+64*q)-D(coefficient*q1)-8*V3*r*r*q/kappa**2
        check(checks,name+':operator',simp(Eq-expectedE)==0)
        check(checks,name+':P',simp(Pq-4*alpha*V3*(q2-8*q))==0)
        check(checks,name+':p',simp(pq-((coefficient-112*alpha*V3)*q1-4*alpha*V3*q3))==0)
        previousp=parse(variation['results'][name]['p_shape'][0]).subs(mapping,simultaneous=True)
        check(checks,name+':proper_time_momentum_transform',simp(pq-previousp)==0)
        previousP=parse(variation['results'][name]['P_shape'][0]).subs(mapping,simultaneous=True)
        check(checks,name+':proper_time_high_momentum_transform',simp(Pq-N*previousP/r)==0)
        op=lambda z:simp(Eq.subs(dict(zip((q,q1,q2,q3,q4),z)),simultaneous=True))
        pcoef=coefficient-80*alpha*V3
        green=4*alpha*V3*(u[0]*v[3]-u[1]*v[2]+u[2]*v[1]-u[3]*v[0])-pcoef*(u[0]*v[1]-u[1]*v[0])
        check(checks,name+':Green_identity',simp(u[0]*op(v)-v[0]*op(u)-D(green))==0)
        mom=lambda f,z:f.subs(dict(zip((q,q1,q2,q3,q4),z)),simultaneous=True)
        skew=v[0]*mom(pq,u)+v[1]*mom(Pq,u)-u[0]*mom(pq,v)-u[1]*mom(Pq,v)
        check(checks,name+':Green_from_endpoint_momenta',simp(green-skew)==0)
        check(checks,name+':clamped_endpoint',simp(green.subs({u[0]:0,u[1]:0,v[0]:0,v[1]:0}))==0)
        check(checks,name+':fixed_q_P_endpoint',simp(green.subs({u[0]:0,v[0]:0,u[2]:0,v[2]:0}))==0)
        dq,dqp,dP=s.symbols('deltaq deltaqp deltaP',real=True)
        check(checks,name+':endpoint_Legendre',s.expand(pq*dq+Pq*dqp-(dP*q1+Pq*dqp)-(pq*dq-q1*dP))==0)
        check(checks,name+':alpha0_second_order',simp(Eq.subs(alpha,0)+V3*(D(r*r*q1)+8*r*r*q)/kappa**2)==0)
        results[name]={'density':L,'Euler_operator':Eq,'P':Pq,'p':pq,'Green_form':simp(green),'endpoint_Legendre_term':-Pq*q1}
    z=s.Symbol('z')
    check(checks,'pure_curvature_operator_factorization',s.expand((z*z+4)*(z*z+16)-(z**4+20*z*z+64))==0)
    return result(checks,results=results,change_of_time='d tau=N dt/r',
           factorization='Pure LC/IRR curvature-square shape operator: 4 alpha V3 (d_tau^2+4)(d_tau^2+16).',
           boundary_data='On fixed backgrounds, fixing q and sigma is equivalent to q and qprime. After adding -[P qprime], fixing q and P is another sufficient endpoint condition.',
           scope='Five identical shape operators on arbitrary fixed backgrounds; formal Green symmetry, not physical spectrum or existence/uniqueness of a boundary-value solution.')
