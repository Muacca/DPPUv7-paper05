"""Derive the curvature identities, shape action and connection variations."""
from .diagonal_geometry import derive_diagonal
from .matrix_geometry import derive_matrix_example
from .shape_action import derive_shape_action
from .shape_variation import derive_shape_variation
from .conformal_operator import derive_conformal_operator
from .weyl_identity import derive_weyl_identity
from .palatini import derive_palatini
from .torsion_elimination import derive_torsion_elimination
from .relative_pontryagin import derive_relative_pontryagin
from .connection_variation import derive_connection_variation
from .connection_comparison import derive_connection_comparison

def derive_extended(jet,reduction,serialize):
    print('Derive diagonal curvature and quadratic shape action',flush=True)
    diagonal=derive_diagonal()
    action=derive_shape_action(serialize(diagonal),jet,reduction)
    print('Derive endpoint momenta, Euler equations and conformal operator',flush=True)
    variation=derive_shape_variation(action,serialize(diagonal))
    conformal=derive_conformal_operator(action,variation)
    print('Derive noncommuting shape curvature example',flush=True)
    matrix=derive_matrix_example()
    yield 'shape_action.json',dict(diagonal=diagonal,noncommuting=matrix,action=action,variation=variation,conformal=conformal)
    print('Derive vector-axial Weyl identity',flush=True)
    yield 'weyl_identity.json',derive_weyl_identity()
    print('Derive vector-amplitude elimination and local crossing',flush=True)
    elimination=derive_torsion_elimination(variation)
    yield 'torsion_elimination.json',elimination
    print('Derive relative Pontryagin form',flush=True)
    yield 'relative_pontryagin.json',derive_relative_pontryagin()
    print('Derive independent-connection equations',flush=True)
    palatini=derive_palatini();connection=derive_connection_variation()
    comparison=derive_connection_comparison(connection,elimination,variation)
    yield 'connection_variation.json',dict(palatini=palatini,connection=connection,comparison=comparison)
