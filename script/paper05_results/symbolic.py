"""Exact symbolic differentiation and curvature construction utilities."""
from .geometry import *
def total_derivative(expr,pairs):
    expr=s.sympify(expr)
    return s.expand(sum(s.diff(expr,x)*y for x,y in pairs.items() if expr.has(x)))
def check(checks,key,value,detail=None):
    if not bool(value): raise ArithmeticError(key)
    checks.append(key)
def result(checks,**values):
    return dict(identities=checks,**values)
def curvature_from_connection(C,G,Gd):
    R=s.MutableDenseNDimArray.zeros(4,4,4,4)
    for a,b,c,d in INDICES:
        val=(Gd[a,b,d]/N if c==0 else 0)-(Gd[a,b,c]/N if d==0 else 0)
        val+=sum(G[a,e,c]*G[e,b,d]-G[a,e,d]*G[e,b,c]+G[a,b,e]*C[e,c,d] for e in range(4))
        R[a,b,c,d]=simp(SIGN[a]*val)
    return R
