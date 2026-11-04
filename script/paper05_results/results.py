"""Recompute the manuscript's exact formulas and figure datasets."""
import csv,hashlib,json,math
from pathlib import Path
from .geometry import *
from .reduction import derive_reduction
from .jets import derive_jets,sd,ad

def serial(value):
    if isinstance(value,dict):return {str(k):serial(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):return [serial(v) for v in value]
    if isinstance(value,s.MatrixBase):return [[str(v) for v in row] for row in value.tolist()]
    return str(value)

def exact_results():
    g=isotropic();R=g['R'];H=rd/(N*r);b=H-V/3
    x=simp(dt(b)/N+H*b);y=simp(b*b+(1-eta**2)/r**2);z=-etad/(N*r);w=2*b*eta/r
    xx,yy,zz,ww=s.symbols('x y z w',real=True);blocks=compact_tensor(xx,yy,zz,ww)
    lc=R.applyfunc(lambda value:simp(s.sympify(value).subs({eta:0,etad:0,V:0,Vd:0})))
    lc_weyl=tracefree(lc)
    scalar_data={
        'convention':'geometric torsion; unit round sphere; signature (-,+,+,+); e0123 positive',
        'connection':{'a':(1-eta)/r,'b':b},'blocks':dict(x=x,y=y,z=z,w=w),
        'R_EC':scalar(R),'NY':g['NY'][(0,1,2,3)],'TT':g['TT'][(0,1,2,3)],
        'REE':g['EER'][(0,1,2,3)],'Q_integral':simp(V3*r**3*g['Q'][(1,2,3)]),
        'Pontryagin':g['P'][(0,1,2,3)],'CS_primitive':simp(r**3*g['CS'][(1,2,3)]),
        'internal_covariant':internal_contraction(R),'legacy_frame_sum':internal_contraction(R,False),
        'internal_covariant_blocks':internal_contraction(blocks),
        'legacy_frame_sum_blocks':internal_contraction(blocks,False),
        'I_LC':inner(lc_weyl,lc_weyl),'I_EC_IRR':inner(irreducible(R),irreducible(R)),
        'I_EC_TRACEFREE':inner(tracefree(R),tracefree(R))}
    reduction=derive_reduction()
    _,_,_,jet=derive_jets()
    return scalar_data,reduction,jet

def recompute(output):
    output=Path(output);output.mkdir(parents=True,exist_ok=False)
    iso,red,jet=exact_results()
    for name,obj in [('isotropic.json',iso),('reduction.json',red),('jets.json',jet)]:
        (output/name).write_text(json.dumps(serial(obj),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    from .extended_results import derive_extended
    for name,obj in derive_extended(jet,red,serial):
        (output/name).write_text(json.dumps(serial(obj),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    t=s.Symbol('t',real=True)
    profile=s.Rational(2,5)*s.exp(-t*t)
    values={r:1,N:1,rd:0,rdd:0,Nd:0,V:0,Vd:0,eta:profile,etad:s.diff(profile,t),V3:1}
    formulas={'eta':profile,'NY':iso['NY'].subs(values),'Pontryagin':iso['Pontryagin'].subs(values),
              'Q_over_V3':iso['Q_integral'].subs(values),'CS_over_V3':iso['CS_primitive'].subs(values)}
    funcs={k:s.lambdify(t,v,'math') for k,v in formulas.items()}
    with (output/'pulse.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=['t',*funcs]);writer.writeheader()
        for i in range(161):
            tv=-2+i/40
            writer.writerow({'t':format(tv,'.16g'),**{k:format(fn(tv),'.16g') for k,fn in funcs.items()}})
    with (output/'principal_blocks.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=['model','alpha','block','row','col','value']);writer.writeheader()
        for name,row in jet.items():
            for coupling in (-1,0,1):
                for block in ['acceleration_hessian','torsion_velocity_hessian','acceleration_torsion_mixed']:
                    matrix=row[block].subs({r:1,N:1,V3:1,alpha:coupling})
                    for i in range(matrix.rows):
                        for j in range(matrix.cols):writer.writerow(dict(model=name,alpha=coupling,block=block,row=i,col=j,value=str(matrix[i,j])))
    meta={'schema':'paper05-v2','geometry':'S3 x time interval; physical round radius r',
          'pulse':{'r':1,'N':1,'V':0,'eta':'(2/5)*exp(-t**2)','interval':[-2,2],
                   'interpretation':'Off-shell profile; equal endpoint primitives and nonzero local densities.'},
          'principal_blocks':{'r':1,'N':1,'V3':1,'alpha':[-1,0,1],
                              'interpretation':'Coordinate Hessian coefficients of the restricted curvature-squared jet, not physical degrees of freedom.'},
          'symbolic_runtime':{'sympy':s.__version__},
          'files':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir())}}
    (output/'manifest.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='utf-8')
    return meta
