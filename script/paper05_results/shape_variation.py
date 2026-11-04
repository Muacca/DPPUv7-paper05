from .symbolic import *
from .jets import basis,koszul,sd,ad

def derive_highest_hessian(L,tf):
    """H-01 before auxiliary elimination, with real coupling and r,N>0."""
    checks=[]
    z=[*ad,rd,Nd,etad,Vd]
    u=s.Matrix(sd)/r;v=s.Matrix(sd)/N
    h=4*alpha*V3*r**3/N**3;d=-24*alpha*V3*r/N
    Delta_plus=r**2+16*alpha*kappa**2*eta**2
    c=-6*V3*r/(kappa**2*N)-tf*96*alpha*V3*eta**2/(N*r)
    T=s.eye(9);T[:5,5]=u;T[:5,6]=-v
    diagonal=s.diag(*([h]*5),c,0,tf*d,0)
    W=s.hessian(L,z).applyfunc(simp)
    check(checks,'congruence_invertible',T.det()==1)
    check(checks,'completed_Hessian_congruence',(W-T.T*diagonal*T).applyfunc(simp)==s.zeros(9))
    check(checks,'shape_acceleration_radius_velocity_mixed',(W[:5,5]-h*u).applyfunc(simp)==s.zeros(5,1))
    check(checks,'shape_radius_minor',simp(W[:6,:6].det()-h**5*c)==0)
    kN=s.Matrix([*v,0,1,0,0]);kr=s.Matrix([*-u,1,0,0,0])
    eeta=s.eye(9)[:,7];eV=s.eye(9)[:,8]
    kernel=[kN,eV] if tf else [kN,eeta,eV]
    check(checks,'generic_kernel',all((W*k).applyfunc(simp)==s.zeros(9,1) for k in kernel))
    check(checks,'generic_kernel_independent',s.Matrix.hstack(*kernel).rank()==len(kernel))
    cases=[dict(condition='alpha != 0 and Delta_plus != 0' if tf else 'alpha != 0',
                rank=7 if tf else 6,kernel=[list(k) for k in kernel])]
    if tf:
        check(checks,'radius_coefficient_Delta_plus',simp(c+6*V3*Delta_plus/(kappa**2*N*r))==0)
        indices=[0,1,2,3,4,5,7]
        check(checks,'shape_radius_axial_minor',simp(W.extract(indices,indices).det()-h**5*c*d)==0)
        locus={alpha:-r**2/(16*kappa**2*eta**2)}
        check(checks,'exceptional_radial_kernel',(W*kr).subs(locus).applyfunc(simp)==s.zeros(9,1))
        indices=[0,1,2,3,4,7]
        check(checks,'exceptional_nonzero_minor',simp(W.extract(indices,indices).det()-h**5*d)==0)
        check(checks,'exceptional_kernel_independent',s.Matrix.hstack(*kernel,kr).rank()==3)
        cases.append(dict(condition='alpha != 0 and Delta_plus == 0 (necessarily alpha < 0 and eta != 0)',
                          rank=6,kernel=[list(k) for k in [*kernel,kr]]))
    Wzero=W.subs(alpha,0)
    check(checks,'zero_coupling_fixed_coordinates',Wzero==s.diag(0,0,0,0,0,-6*V3*r/(kappa**2*N),0,0,0))
    cases.append(dict(condition='alpha == 0; fixed coordinates z',rank=1,
                      kernel=[list(s.eye(9)[:,i]) for i in range(9) if i!=5]))
    velocities=[*sd,rd,Nd,etad,Vd]
    Wfirst=s.hessian(L.subs(alpha,0),velocities)
    check(checks,'zero_coupling_first_order_velocity_Hessian',
          Wfirst==s.diag(*([V3*r**3/(kappa**2*N)]*5),-6*V3*r/(kappa**2*N),0,0,0))
    Wsquare=s.hessian(L-L.subs(alpha,0),z).applyfunc(simp)
    csquare=-tf*96*alpha*V3*eta**2/(N*r)
    check(checks,'square_only_congruence',
          (Wsquare-T.T*s.diag(*([h]*5),csquare,0,tf*d,0)*T).applyfunc(simp)==s.zeros(9))
    square_cases=([dict(condition='alpha != 0 and eta != 0',rank=7),
                   dict(condition='alpha != 0 and eta == 0',rank=6)] if tf else
                  [dict(condition='alpha != 0',rank=5)])
    square_cases.append(dict(condition='alpha == 0',rank=0))
    return W,result(checks,coordinates=z,congruence_transform=T,congruence_diagonal=diagonal,
                    radial_coefficient=c,Delta_plus=Delta_plus,rank_cases=cases,
                    zero_coupling_first_order=dict(coordinates=velocities,Hessian=Wfirst,rank=6),
                    curvature_square_only=dict(Hessian=Wsquare,radial_coefficient=csquare,rank_cases=square_cases),
                    scope='Fixed coordinate Hessian of the completed quadratic bulk action before gauge, constraint or auxiliary-field reduction. At zero coupling the shape differential order drops; ranks are not physical degrees of freedom.')

def derive_shape_variation(action,diagonal):
    q=s.symbols('q1:6',real=True)
    q3=s.symbols('qthird1:6',real=True)
    q4=s.symbols('qfourth1:6',real=True)
    Ndd,N3,r3,etadd,eta3,Vdd=s.symbols('Ndd Nthird rthird etadd etathird Vdd',real=True)
    symbols={str(x):x for x in (r,N,kappa,V3,rd,rdd,Nd,eta,etad,V,Vd,alpha,theta,*q,*sd,*ad)}
    data=action
    parse=lambda x:s.sympify(x,locals=symbols)
    chains=[(r,rd,rdd,r3),(N,Nd,Ndd,N3),(eta,etad,etadd,eta3),(V,Vd,Vdd)]
    chains += list(zip(q,sd,ad,q3,q4))
    pairs={x:y for chain in chains for x,y in zip(chain,chain[1:])}
    def D(f):return s.expand(sum(s.diff(f,x)*pairs[x] for x in f.free_symbols if x in pairs))

    sigma=s.Matrix(sd)/N
    F=s.Matrix([a/N**2-Nd*d/N**3+rd*d/(N**2*r)-8*x/r**2 for x,d,a in zip(q,sd,ad)])
    H=rd/(N*r);b=H-V/3
    B=parse(data['unchanged_primitives']['BEC'])+parse(data['unchanged_primitives']['BNY'])
    BEH=parse(data['unchanged_primitives']['BEH'])
    checks=[];results={}

    for name,item in data['results'].items():
        L=s.expand(parse(item['bulk_density_through_shape_order2']))
        tf=int(name=='EC_TRACEFREE')
        Pvec=s.Matrix([simp(s.diff(L,a)) for a in ad])
        pvec=s.Matrix([simp(s.diff(L,d)-D(p)) for d,p in zip(sd,Pvec)])
        pir=simp(s.diff(L,rd));piN=simp(s.diff(L,Nd));pieta=simp(s.diff(L,etad));piV=simp(s.diff(L,Vd))
        expectedP=4*alpha*V3*r**3*F/N
        expectedr=-6*V3*r*rd/(kappa**2*N)+4*alpha*V3*r**2*F.dot(sigma)-tf*96*alpha*V3*b*eta**2
        check(checks,name+':shape_high_momentum',(Pvec-expectedP).applyfunc(simp)==s.zeros(5,1))
        check(checks,name+':radius_momentum',simp(pir-expectedr)==0)
        check(checks,name+':lapse_endpoint_cancellation',simp(piN+Pvec.dot(sigma))==0)
        check(checks,name+':axial_momentum',simp(pieta+tf*24*alpha*V3*r*etad/N)==0)
        check(checks,name+':vector_momentum',piV==0)
        W,hessian_analysis=derive_highest_hessian(L,tf)

        Eq=[simp(s.diff(L,x)-D(p)) for x,p in zip(q,pvec)]
        Er=simp(s.diff(L,r)-D(pir));EN=simp(s.diff(L,N)-D(piN))
        Eeta=simp(s.diff(L,eta)-D(pieta));EV=simp(s.diff(L,V)-D(piV))
        coeff0=[simp(s.diff(L,x)-e-D(p)) for x,e,p in zip(q,Eq,pvec)]
        coeff1=[simp(s.diff(L,d)-p-D(Pa)) for d,p,Pa in zip(sd,pvec,Pvec)]
        coeff2=[simp(s.diff(L,a)-Pa) for a,Pa in zip(ad,Pvec)]
        other=[]
        for x,d,e,pi in [(r,rd,Er,pir),(N,Nd,EN,piN),(eta,etad,Eeta,pieta),(V,Vd,EV,piV)]:
            other += [simp(s.diff(L,x)-e-D(pi)),simp(s.diff(L,d)-pi)]
        check(checks,name+':variation_identity_all_23_coefficients',all(x==0 for x in coeff0+coeff1+coeff2+other))
        noether=simp(sum(d*e for d,e in zip(sd,Eq))+rd*Er+etad*Eeta+Vd*EV-N*D(EN))
        check(checks,name+':off_shell_time_reparam_Noether',noether==0)

        w=s.symbols('w1:6',real=True);wd=s.symbols('wd1:6',real=True)
        tofirst={**dict(zip(sd,[N*x for x in w])),
                 **dict(zip(ad,[N*x+Nd*y for x,y in zip(wd,w)]))}
        Lfirst=simp(L.subs(tofirst,simultaneous=True))
        check(checks,name+':proper_velocity_density_has_no_lapse_derivative',not Lfirst.has(Nd))
        firstpairs=dict(pairs);firstpairs.update(dict(zip(w,wd)))
        def Dfirst(f):return s.expand(sum(s.diff(f,x)*firstpairs[x] for x in f.free_symbols if x in firstpairs))
        back={**dict(zip(w,list(sigma))),**dict(zip(wd,[a/N-Nd*d/N**2 for a,d in zip(ad,sd)]))}
        Pw=s.Matrix([s.diff(Lfirst,x) for x in wd])
        wdd=s.symbols('wdd1:6',real=True);firstpairs.update(dict(zip(wd,wdd)))
        back.update({x:D(a/N-Nd*d/N**2) for x,a,d in zip(wdd,ad,sd)})
        lambda_from_w=s.Matrix([(s.diff(Lfirst,x)-Dfirst(p))/N for x,p in zip(w,Pw)])
        check(checks,name+':first_order_shape_momentum',(Pw.subs(back,simultaneous=True)-N*Pvec).applyfunc(simp)==s.zeros(5,1))
        check(checks,name+':first_order_multiplier_equals_p',(lambda_from_w.subs(back,simultaneous=True)-pvec).applyfunc(simp)==s.zeros(5,1))
        check(checks,name+':alpha0_no_extra_endpoint_velocity',all(simp(x.subs(alpha,0))==0 for x in [*Pvec,piN,pieta]))
        results[name]={'density':simp(L),'P_shape':list(Pvec),'p_shape':list(pvec),
                       'pi_r':pir,'pi_N':piN,'pi_eta':pieta,'pi_V':piV,
                       'Euler':{'shape':Eq,'r':Er,'N':EN,'eta':Eeta,'V':EV},
                       'Hessian':W,'Hessian_analysis':hessian_analysis,
                       'Noether_residual':noether,'proper_velocity_density':Lfirst,
                       'integration_by_parts_residuals':coeff0+coeff1+coeff2+other}

    diag=diagonal
    u1,u2,d1,d2,au1,au2=s.symbols('u1 u2 d1 d2 au1 au2',real=True)
    diag_symbols=dict(symbols,u1=u1,u2=u2,d1=d1,d2=d2,a1=au1,a2=au2)
    R0=s.sympify(diag['scalar'][0],locals=diag_symbols)
    L0=parse(data['background_bulk'])
    check(checks,'scalar_background_integration_by_parts',simp(V3*N*r**3*R0/(2*kappa**2)-L0-D(BEH+parse(data['unchanged_primitives']['BEC'])))==0)
    check(checks,'endpoint_primitive_shape_independent',not any(B.has(x) for x in (*q,*sd,*ad)))
    check(checks,'endpoint_primitive_lapse_independent',not B.has(N,Nd))

    Q=sum((x*T for x,T in zip(q,basis())),s.zeros(3));S=sum((x*T for x,T in zip(sd,basis())),s.zeros(3))
    check(checks,'spatial_volume_degree1',s.trace(Q)==0)
    check(checks,'spatial_volume_degree2',simp((s.trace(Q)**2-s.trace(Q*Q))/2+s.trace(Q*Q)/2)==0)
    check(checks,'expQ_extrinsic_trace_degree1',s.trace(S)==0)
    check(checks,'expQ_extrinsic_trace_degree2',s.trace(Q*S-S*Q)==0)
    return result(checks,results=results,endpoint_primitive=B,
           endpoint_primitive_derivatives={str(x):s.diff(B,x) for x in (r,N,eta,V)},
           boundary_form='[pi_r delta r + sum_A(p_A delta q_A + N P_A delta sigma_A) + pi_eta delta eta + delta(BEC+BNY)]',
           sufficient_endpoint_data=['r','eta','V','q_A','sigma_A=dot(q_A)/N'],
           lapse_endpoint='Free lapse endpoint variation cancels when delta sigma_A=0.',
           scope='Completed shape-quadratic reduced action only; arbitrary backgrounds, no background equations or physical spectrum count.')
