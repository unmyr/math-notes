import sympy
from sympy import symbols
import sympy.diffgeom

# Define coordinates (theta, phi) on a 2-dimensional manifold
m = sympy.diffgeom.Manifold("M", 2)
patch = sympy.diffgeom.Patch("P", m)
spherical_coords = sympy.diffgeom.CoordSystem(
    "spherical", patch, symbols("theta phi", real=True)
)
spherical_oneforms = spherical_coords.base_oneforms()
dtheta: sympy.Expr = spherical_oneforms[0]
dphi: sympy.Expr = spherical_oneforms[1]

# Define X_S in spherical coordinates
theta, phi = symbols("theta phi", real=True)
X_S = sympy.cos(phi) * (1 + sympy.cos(theta)) / sympy.sin(theta)

# Calculate dX_S
dX_S_dtheta = sympy.simplify(sympy.diff(X_S, theta))
dX_S_dphi = sympy.simplify(sympy.diff(X_S, phi))
dX_S = dX_S_dtheta * dtheta + dX_S_dphi * dphi

# Verify the simplified coefficients in the document
expected_dX_S_dtheta = -sympy.cos(phi) / (1 - sympy.cos(theta))
expected_dX_S_dphi = -sympy.sin(phi) * (1 + sympy.cos(theta)) / sympy.sin(theta)

assert sympy.simplify(dX_S_dtheta - expected_dX_S_dtheta) == 0
assert sympy.simplify(dX_S_dphi - expected_dX_S_dphi) == 0

print(f"dX_S = ({expected_dX_S_dtheta}) dtheta + ({expected_dX_S_dphi}) dphi")

# Define Y_S in spherical coordinates
Y_S = sympy.sin(phi) * (1 + sympy.cos(theta)) / sympy.sin(theta)

# Calculate dY_S
dY_S_dtheta = sympy.simplify(sympy.diff(Y_S, theta))
dY_S_dphi = sympy.simplify(sympy.diff(Y_S, phi))
dY_S = dY_S_dtheta * dtheta + dY_S_dphi * dphi

# Verify the simplified coefficients in the document
expected_dY_S_dtheta = -sympy.sin(phi) / (1 - sympy.cos(theta))
expected_dY_S_dphi = sympy.cos(phi) * (1 + sympy.cos(theta)) / sympy.sin(theta)

assert sympy.simplify(dY_S_dtheta - expected_dY_S_dtheta) == 0
assert sympy.simplify(dY_S_dphi - expected_dY_S_dphi) == 0

print(f"dY_S = ({expected_dY_S_dtheta}) dtheta + ({expected_dY_S_dphi}) dphi")

# Calculate the coefficient of dtheta wedge dphi in dX_S wedge dY_S
dX_S_wedge_dY_S_coefficient = sympy.simplify(
    dX_S_dtheta * dY_S_dphi - dX_S_dphi * dY_S_dtheta
)
expected_dX_S_wedge_dY_S_coefficient = -(
    1 + sympy.cos(theta)
) / (sympy.sin(theta) * (1 - sympy.cos(theta)))

assert (
    sympy.simplify(
        dX_S_wedge_dY_S_coefficient
        - expected_dX_S_wedge_dY_S_coefficient
    )
    == 0
)

print(
    "dX_S wedge dY_S = "
    f"({expected_dX_S_wedge_dY_S_coefficient}) dtheta wedge dphi"
)
