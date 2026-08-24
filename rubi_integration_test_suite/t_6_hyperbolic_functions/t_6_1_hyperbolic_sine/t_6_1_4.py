# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 6 Hyperbolic functions/6.1 Hyperbolic sine/6.1.4 (d+e x)^m sinh(a+b x+c x^2)^n.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '6 Hyperbolic functions/6.1 Hyperbolic sine/6.1.4 (d+e x)^m sinh(a+b x+c x^2)^n.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e = symbols('a b c d e')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=x**2*sinh(a + b*x + c*x**2),
        variable=x,
        num_steps=12,
        integral=-sqrt(pi)*b**2*exp(-a + b**2/(4*c))*erf((b + 2*c*x)/(2*sqrt(c)))/(16*c**(sympy.S(5)/2)) + sqrt(pi)*b**2*exp(a - b**2/(4*c))*erfi((b + 2*c*x)/(2*sqrt(c)))/(16*c**(sympy.S(5)/2)) - b*cosh(a + b*x + c*x**2)/(4*c**2) + x*cosh(a + b*x + c*x**2)/(2*c) - sqrt(pi)*exp(-a + b**2/(4*c))*erf((b + 2*c*x)/(2*sqrt(c)))/(8*c**(sympy.S(3)/2)) - sqrt(pi)*exp(a - b**2/(4*c))*erfi((b + 2*c*x)/(2*sqrt(c)))/(8*c**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x*sinh(a + b*x + c*x**2),
        variable=x,
        num_steps=6,
        integral=sqrt(pi)*b*exp(-a + b**2/(4*c))*erf((b + 2*c*x)/(2*sqrt(c)))/(8*c**(sympy.S(3)/2)) - sqrt(pi)*b*exp(a - b**2/(4*c))*erfi((b + 2*c*x)/(2*sqrt(c)))/(8*c**(sympy.S(3)/2)) + cosh(a + b*x + c*x**2)/(2*c),
    ),
    RubiTestSuiteCase(
        integrand=sinh(a + b*x + c*x**2),
        variable=x,
        num_steps=5,
        integral=-sqrt(pi)*exp(-a + b**2/(4*c))*erf((b + 2*c*x)/(2*sqrt(c)))/(4*sqrt(c)) + sqrt(pi)*exp(a - b**2/(4*c))*erfi((b + 2*c*x)/(2*sqrt(c)))/(4*sqrt(c)),
    ),
    RubiTestSuiteCase(
        integrand=sinh(a + b*x + c*x**2)/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sinh(a + b*x + c*x**2)/x, x),
    ),
    RubiTestSuiteCase(
        integrand=-b*cosh(a + b*x + c*x**2)/x + sinh(a + b*x + c*x**2)/x**2,
        variable=x,
        num_steps=7,
        integral=sqrt(pi)*sqrt(c)*exp(-a + b**2/(4*c))*erf((b + 2*c*x)/(2*sqrt(c)))/2 + sqrt(pi)*sqrt(c)*exp(a - b**2/(4*c))*erfi((b + 2*c*x)/(2*sqrt(c)))/2 - sinh(a + b*x + c*x**2)/x,
    ),
    RubiTestSuiteCase(
        integrand=x**2*sinh(a + b*x - c*x**2),
        variable=x,
        num_steps=12,
        integral=sqrt(pi)*b**2*exp(-a - b**2/(4*c))*erfi((b - 2*c*x)/(2*sqrt(c)))/(16*c**(sympy.S(5)/2)) - sqrt(pi)*b**2*exp(a + b**2/(4*c))*erf((b - 2*c*x)/(2*sqrt(c)))/(16*c**(sympy.S(5)/2)) - b*cosh(a + b*x - c*x**2)/(4*c**2) - x*cosh(a + b*x - c*x**2)/(2*c) - sqrt(pi)*exp(-a - b**2/(4*c))*erfi((b - 2*c*x)/(2*sqrt(c)))/(8*c**(sympy.S(3)/2)) - sqrt(pi)*exp(a + b**2/(4*c))*erf((b - 2*c*x)/(2*sqrt(c)))/(8*c**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x*sinh(a + b*x - c*x**2),
        variable=x,
        num_steps=6,
        integral=sqrt(pi)*b*exp(-a - b**2/(4*c))*erfi((b - 2*c*x)/(2*sqrt(c)))/(8*c**(sympy.S(3)/2)) - sqrt(pi)*b*exp(a + b**2/(4*c))*erf((b - 2*c*x)/(2*sqrt(c)))/(8*c**(sympy.S(3)/2)) - cosh(a + b*x - c*x**2)/(2*c),
    ),
    RubiTestSuiteCase(
        integrand=sinh(a + b*x - c*x**2),
        variable=x,
        num_steps=5,
        integral=sqrt(pi)*exp(-a - b**2/(4*c))*erfi((b - 2*c*x)/(2*sqrt(c)))/(4*sqrt(c)) - sqrt(pi)*exp(a + b**2/(4*c))*erf((b - 2*c*x)/(2*sqrt(c)))/(4*sqrt(c)),
    ),
    RubiTestSuiteCase(
        integrand=sinh(a + b*x - c*x**2)/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sinh(a + b*x - c*x**2)/x, x),
    ),
    RubiTestSuiteCase(
        integrand=-b*cosh(a + b*x - c*x**2)/x + sinh(a + b*x - c*x**2)/x**2,
        variable=x,
        num_steps=7,
        integral=sqrt(pi)*sqrt(c)*exp(-a - b**2/(4*c))*erfi((b - 2*c*x)/(2*sqrt(c)))/2 + sqrt(pi)*sqrt(c)*exp(a + b**2/(4*c))*erf((b - 2*c*x)/(2*sqrt(c)))/2 - sinh(a + b*x - c*x**2)/x,
    ),
    RubiTestSuiteCase(
        integrand=x**2*sinh(x**2 + x + sympy.S(1)/4),
        variable=x,
        num_steps=12,
        integral=x*cosh(x**2 + x + sympy.S(1)/4)/2 - cosh(x**2 + x + sympy.S(1)/4)/4 - 3*sqrt(pi)*erf(x + sympy.S.Half)/16 - sqrt(pi)*erfi(x + sympy.S.Half)/16,
    ),
    RubiTestSuiteCase(
        integrand=x*sinh(x**2 + x + sympy.S(1)/4),
        variable=x,
        num_steps=6,
        integral=cosh(x**2 + x + sympy.S(1)/4)/2 + sqrt(pi)*erf(x + sympy.S.Half)/8 - sqrt(pi)*erfi(x + sympy.S.Half)/8,
    ),
    RubiTestSuiteCase(
        integrand=sinh(x**2 + x + sympy.S(1)/4),
        variable=x,
        num_steps=5,
        integral=-sqrt(pi)*erf(x + sympy.S.Half)/4 + sqrt(pi)*erfi(x + sympy.S.Half)/4,
    ),
    RubiTestSuiteCase(
        integrand=sinh(x**2 + x + sympy.S(1)/4)/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sinh(x**2 + x + sympy.S(1)/4)/x, x),
    ),
    RubiTestSuiteCase(
        integrand=sinh(x**2 + x + sympy.S(1)/4)/x**2,
        variable=x,
        num_steps=6,
        integral=sympy.Function('Unintegrable')(cosh(x**2 + x + sympy.S(1)/4)/x, x) + sqrt(pi)*erf(x + sympy.S.Half)/2 + sqrt(pi)*erfi(x + sympy.S.Half)/2 - sinh(x**2 + x + sympy.S(1)/4)/x,
    ),
    RubiTestSuiteCase(
        integrand=x**2*sinh(a + b*x + c*x**2)**2,
        variable=x,
        num_steps=14,
        integral=sqrt(2)*sqrt(pi)*b**2*exp(-2*a + b**2/(2*c))*erf(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(64*c**(sympy.S(5)/2)) + sqrt(2)*sqrt(pi)*b**2*exp(2*a - b**2/(2*c))*erfi(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(64*c**(sympy.S(5)/2)) - b*sinh(2*a + 2*b*x + 2*c*x**2)/(16*c**2) - x**3/6 + x*sinh(2*a + 2*b*x + 2*c*x**2)/(8*c) + sqrt(2)*sqrt(pi)*exp(-2*a + b**2/(2*c))*erf(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(64*c**(sympy.S(3)/2)) - sqrt(2)*sqrt(pi)*exp(2*a - b**2/(2*c))*erfi(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(64*c**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x*sinh(a + b*x + c*x**2)**2,
        variable=x,
        num_steps=8,
        integral=-sqrt(2)*sqrt(pi)*b*exp(-2*a + b**2/(2*c))*erf(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(32*c**(sympy.S(3)/2)) - sqrt(2)*sqrt(pi)*b*exp(2*a - b**2/(2*c))*erfi(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(32*c**(sympy.S(3)/2)) - x**2/4 + sinh(2*a + 2*b*x + 2*c*x**2)/(8*c),
    ),
    RubiTestSuiteCase(
        integrand=sinh(a + b*x + c*x**2)**2,
        variable=x,
        num_steps=7,
        integral=-x/2 + sqrt(2)*sqrt(pi)*exp(-2*a + b**2/(2*c))*erf(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(16*sqrt(c)) + sqrt(2)*sqrt(pi)*exp(2*a - b**2/(2*c))*erfi(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(16*sqrt(c)),
    ),
    RubiTestSuiteCase(
        integrand=sinh(a + b*x + c*x**2)**2/x,
        variable=x,
        num_steps=2,
        integral=sympy.Function('Unintegrable')(cosh(2*a + 2*b*x + 2*c*x**2)/x, x)/2 - log(x)/2,
    ),
    RubiTestSuiteCase(
        integrand=x**2*sinh(a + b*x - c*x**2)**2,
        variable=x,
        num_steps=14,
        integral=-sqrt(2)*sqrt(pi)*b**2*exp(-2*a - b**2/(2*c))*erfi(sqrt(2)*(b - 2*c*x)/(2*sqrt(c)))/(64*c**(sympy.S(5)/2)) - sqrt(2)*sqrt(pi)*b**2*exp(2*a + b**2/(2*c))*erf(sqrt(2)*(b - 2*c*x)/(2*sqrt(c)))/(64*c**(sympy.S(5)/2)) - b*sinh(2*a + 2*b*x - 2*c*x**2)/(16*c**2) - x**3/6 - x*sinh(2*a + 2*b*x - 2*c*x**2)/(8*c) + sqrt(2)*sqrt(pi)*exp(-2*a - b**2/(2*c))*erfi(sqrt(2)*(b - 2*c*x)/(2*sqrt(c)))/(64*c**(sympy.S(3)/2)) - sqrt(2)*sqrt(pi)*exp(2*a + b**2/(2*c))*erf(sqrt(2)*(b - 2*c*x)/(2*sqrt(c)))/(64*c**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x*sinh(a + b*x - c*x**2)**2,
        variable=x,
        num_steps=8,
        integral=-sqrt(2)*sqrt(pi)*b*exp(-2*a - b**2/(2*c))*erfi(sqrt(2)*(b - 2*c*x)/(2*sqrt(c)))/(32*c**(sympy.S(3)/2)) - sqrt(2)*sqrt(pi)*b*exp(2*a + b**2/(2*c))*erf(sqrt(2)*(b - 2*c*x)/(2*sqrt(c)))/(32*c**(sympy.S(3)/2)) - x**2/4 - sinh(2*a + 2*b*x - 2*c*x**2)/(8*c),
    ),
    RubiTestSuiteCase(
        integrand=sinh(a + b*x - c*x**2)**2,
        variable=x,
        num_steps=7,
        integral=-x/2 - sqrt(2)*sqrt(pi)*exp(-2*a - b**2/(2*c))*erfi(sqrt(2)*(b - 2*c*x)/(2*sqrt(c)))/(16*sqrt(c)) - sqrt(2)*sqrt(pi)*exp(2*a + b**2/(2*c))*erf(sqrt(2)*(b - 2*c*x)/(2*sqrt(c)))/(16*sqrt(c)),
    ),
    RubiTestSuiteCase(
        integrand=sinh(a + b*x - c*x**2)**2/x,
        variable=x,
        num_steps=2,
        integral=sympy.Function('Unintegrable')(cosh(2*a + 2*b*x - 2*c*x**2)/x, x)/2 - log(x)/2,
    ),
    RubiTestSuiteCase(
        integrand=x**2*sinh(x**2 + x + sympy.S(1)/4)**2,
        variable=x,
        num_steps=14,
        integral=-x**3/6 + x*sinh(2*x**2 + 2*x + sympy.S.Half)/8 - sinh(2*x**2 + 2*x + sympy.S.Half)/16 + sqrt(2)*sqrt(pi)*erf(sqrt(2)*(2*x + 1)/2)/32,
    ),
    RubiTestSuiteCase(
        integrand=x*sinh(x**2 + x + sympy.S(1)/4)**2,
        variable=x,
        num_steps=8,
        integral=-x**2/4 + sinh(2*x**2 + 2*x + sympy.S.Half)/8 - sqrt(2)*sqrt(pi)*erf(sqrt(2)*(2*x + 1)/2)/32 - sqrt(2)*sqrt(pi)*erfi(sqrt(2)*(2*x + 1)/2)/32,
    ),
    RubiTestSuiteCase(
        integrand=sinh(x**2 + x + sympy.S(1)/4)**2,
        variable=x,
        num_steps=7,
        integral=-x/2 + sqrt(2)*sqrt(pi)*erf(sqrt(2)*(2*x + 1)/2)/16 + sqrt(2)*sqrt(pi)*erfi(sqrt(2)*(2*x + 1)/2)/16,
    ),
    RubiTestSuiteCase(
        integrand=sinh(x**2 + x + sympy.S(1)/4)**2/x,
        variable=x,
        num_steps=2,
        integral=sympy.Function('Unintegrable')(cosh(2*x**2 + 2*x + sympy.S.Half)/x, x)/2 - log(x)/2,
    ),
    RubiTestSuiteCase(
        integrand=(d + e*x)**2*sinh(a + b*x + c*x**2),
        variable=x,
        num_steps=12,
        integral=e*(d + e*x)*cosh(a + b*x + c*x**2)/(2*c) + e*(-b*e + 2*c*d)*cosh(a + b*x + c*x**2)/(4*c**2) - sqrt(pi)*e**2*exp(-a + b**2/(4*c))*erf((b + 2*c*x)/(2*sqrt(c)))/(8*c**(sympy.S(3)/2)) - sqrt(pi)*e**2*exp(a - b**2/(4*c))*erfi((b + 2*c*x)/(2*sqrt(c)))/(8*c**(sympy.S(3)/2)) - sqrt(pi)*(-b*e + 2*c*d)**2*exp(-a + b**2/(4*c))*erf((b + 2*c*x)/(2*sqrt(c)))/(16*c**(sympy.S(5)/2)) + sqrt(pi)*(-b*e + 2*c*d)**2*exp(a - b**2/(4*c))*erfi((b + 2*c*x)/(2*sqrt(c)))/(16*c**(sympy.S(5)/2)),
    ),
    RubiTestSuiteCase(
        integrand=(d + e*x)*sinh(a + b*x + c*x**2),
        variable=x,
        num_steps=6,
        integral=e*cosh(a + b*x + c*x**2)/(2*c) - sqrt(pi)*(-b*e + 2*c*d)*exp(-a + b**2/(4*c))*erf((b + 2*c*x)/(2*sqrt(c)))/(8*c**(sympy.S(3)/2)) + sqrt(pi)*(-b*e + 2*c*d)*exp(a - b**2/(4*c))*erfi((b + 2*c*x)/(2*sqrt(c)))/(8*c**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=sinh(a + b*x + c*x**2)/(d + e*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sinh(a + b*x + c*x**2)/(d + e*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(d + e*x)**2*sinh(a + b*x + c*x**2)**2,
        variable=x,
        num_steps=14,
        integral=-(d + e*x)**3/(6*e) + e*(d + e*x)*sinh(2*a + 2*b*x + 2*c*x**2)/(8*c) + e*(-b*e + 2*c*d)*sinh(2*a + 2*b*x + 2*c*x**2)/(16*c**2) + sqrt(2)*sqrt(pi)*e**2*exp(-2*a + b**2/(2*c))*erf(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(64*c**(sympy.S(3)/2)) - sqrt(2)*sqrt(pi)*e**2*exp(2*a - b**2/(2*c))*erfi(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(64*c**(sympy.S(3)/2)) + sqrt(2)*sqrt(pi)*(-b*e + 2*c*d)**2*exp(-2*a + b**2/(2*c))*erf(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(64*c**(sympy.S(5)/2)) + sqrt(2)*sqrt(pi)*(-b*e + 2*c*d)**2*exp(2*a - b**2/(2*c))*erfi(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(64*c**(sympy.S(5)/2)),
    ),
    RubiTestSuiteCase(
        integrand=(d + e*x)*sinh(a + b*x + c*x**2)**2,
        variable=x,
        num_steps=8,
        integral=-(d + e*x)**2/(4*e) + e*sinh(2*a + 2*b*x + 2*c*x**2)/(8*c) + sqrt(2)*sqrt(pi)*(-b*e + 2*c*d)*exp(-2*a + b**2/(2*c))*erf(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(32*c**(sympy.S(3)/2)) + sqrt(2)*sqrt(pi)*(-b*e + 2*c*d)*exp(2*a - b**2/(2*c))*erfi(sqrt(2)*(b + 2*c*x)/(2*sqrt(c)))/(32*c**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=sinh(a + b*x + c*x**2)**2/(d + e*x),
        variable=x,
        num_steps=2,
        integral=sympy.Function('Unintegrable')(cosh(2*a + 2*b*x + 2*c*x**2)/(d + e*x), x)/2 - log(d + e*x)/(2*e),
    ),
]
