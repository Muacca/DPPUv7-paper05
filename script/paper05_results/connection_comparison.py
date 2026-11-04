from .symbolic import *
from .jets import basis,koszul,sd,ad

def derive_connection_comparison(connection,elimination,variation):
    q=s.symbols('q1:6',real=True);q3=s.symbols('qthird1:6',real=True);q4=s.symbols('qfourth1:6',real=True)
    Ndd,N3,r3,etadd,eta3,Vdd=s.symbols('Ndd Nthird rthird etadd etathird Vdd',real=True)
    rp,rpp,np,npp,ep,epp=s.symbols('rp rpp np npp ep epp',real=True)
    x,x1,x2,x3=s.symbols('q qp qpp qppp',real=True)
    symbols={str(t):t for t in (r,N,kappa,V3,alpha,theta,rd,rdd,Nd,Ndd,N3,r3,eta,etad,etadd,eta3,V,Vd,Vdd,*q,*sd,*ad,*q3,*q4)}
    parse=lambda t:s.sympify(t,locals=symbols)
    pairs={r:rp,rp:rpp,N:np,np:npp,eta:ep,ep:epp,x:x1,x1:x2,x2:x3}
    D=lambda ex:total_derivative(ex,pairs)
    mapping={rd:N*rp/r,rdd:N*D(N*rp/r)/r,Nd:N*np/r,Ndd:N*D(N*np/r)/r,
             q[0]:x,sd[0]:N*x1/r,ad[0]:N*D(N*x1/r)/r,q3[0]:N*D(N*D(N*x1/r)/r)/r}
    data=connection
    checks=[];compact={}
    for name,item in data['results'].items():
        U=simp(parse(item['boost_STF_Euler'][0]).subs(mapping,simultaneous=True)/N)
        Z=simp(parse(item['rotation_STF_Euler'][0]).subs(mapping,simultaneous=True)/N)
        compact[name]={'E_u':U,'E_z':Z}
        check(checks,name+':conformal_lapse_cancels',not U.has(N,np,npp) and not Z.has(N,np,npp))
        all0={k:parse(v[0]) for k,v in item['all_24_equations'].items()}
        for k,v in all0.items():
            if k not in ('(0, 1, 1)','(0, 2, 2)','(0, 3, 3)','(1, 2, 3)','(1, 3, 2)','(2, 3, 1)'):
                check(checks,name+':background_excluded_'+k,v==0)
        check(checks,name+':background_boost_STF',simp(all0['(0, 1, 1)']-all0['(0, 2, 2)'])==0 and simp(all0['(0, 1, 1)']-all0['(0, 3, 3)'])==0)
        check(checks,name+':background_rotation_STF',simp(all0['(1, 2, 3)']+all0['(1, 3, 2)'])==0 and simp(all0['(1, 2, 3)']-all0['(2, 3, 1)'])==0)
        if name!='LC':check(checks,name+':independent_third_derivative',simp(s.diff(U,x3)+4*alpha*V3)==0)

    cross=elimination['crossing_jet']
    point={symbols[k]:parse(v) for k,v in cross.items()}
    point.update({x:0 for x in (*q,*sd,*ad,*q3,*q4)})
    point[q3[0]]=1
    retained=variation['results']['EC_TRACEFREE']['Euler']
    for key in ('r','N','eta','V'):
        check(checks,'retained_TF_crossing_'+key,simp(parse(retained[key]).subs(point))==0)
    for i,expr in enumerate(retained['shape']):check(checks,'retained_TF_crossing_shape_'+str(i),simp(parse(expr).subs(point))==0)
    residual=simp(parse(data['results']['EC_TRACEFREE']['boost_STF_Euler'][0]).subs(point))
    check(checks,'excluded_TF_equation_nonzero_on_retained_jet',residual==-512*s.sqrt(2))
    check(checks,'shape_equation_fourth_order_regular',simp(s.diff(parse(retained['shape'][0]),q4[0])-4*alpha*V3*r**3/N**3)==0)
    return result(checks,conformal_results=compact,
           conformal_convention='u_A=r U_A, z_A=r Z_A, so E_u=E_U/N and E_z=E_Z/N on fixed backgrounds.',
           retained_TF_jet={str(k):v for k,v in point.items()},excluded_TF_residual=residual,
           verdict={'LC':'Excluded spin-2 equations vanish identically.',
                    'EC_IRR':'Additional nonzero spin-2 equations of order <=3. The real source-free alpha=0-equivalent isotropic background constraint surface is empty; no physical on-shell mode interpretation is inferred.',
                    'EC_TRACEFREE':'Additional nonzero spin-2 equations of order <=3. The regular reduced TF background and free initial third shape derivative give a retained linear solution that violates an excluded equation at the initial point.'},
           proof='The retained linear shape equation has nonzero fourth-derivative coefficient, so its initial value, first, second and third derivatives are free on a smooth reduced background. The excluded boost equation has coefficient -4 alpha V3 of the third conformal derivative and is therefore an independent condition. The TF example also satisfies all retained background equations at the displayed jet.')
