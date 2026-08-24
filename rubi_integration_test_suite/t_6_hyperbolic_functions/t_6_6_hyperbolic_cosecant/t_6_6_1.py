# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 6 Hyperbolic functions/6.6 Hyperbolic cosecant/6.6.1 (c+d x)^m (a+b csch)^n.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '6 Hyperbolic functions/6.6 Hyperbolic cosecant/6.6.1 (c+d x)^m (a+b csch)^n.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e, f = symbols('a b c d e f')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=(c + d*x)**3*csch(a + b*x),
        variable=x,
        num_steps=9,
        integral=-2*(c + d*x)**3*atanh(exp(a + b*x))/b - 3*d*(c + d*x)**2*polylog(2, -exp(a + b*x))/b**2 + 3*d*(c + d*x)**2*polylog(2, exp(a + b*x))/b**2 + 6*d**2*(c + d*x)*polylog(3, -exp(a + b*x))/b**3 - 6*d**2*(c + d*x)*polylog(3, exp(a + b*x))/b**3 - 6*d**3*polylog(4, -exp(a + b*x))/b**4 + 6*d**3*polylog(4, exp(a + b*x))/b**4,
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2*csch(a + b*x),
        variable=x,
        num_steps=7,
        integral=-2*(c + d*x)**2*atanh(exp(a + b*x))/b - 2*d*(c + d*x)*polylog(2, -exp(a + b*x))/b**2 + 2*d*(c + d*x)*polylog(2, exp(a + b*x))/b**2 + 2*d**2*polylog(3, -exp(a + b*x))/b**3 - 2*d**2*polylog(3, exp(a + b*x))/b**3,
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)*csch(a + b*x),
        variable=x,
        num_steps=5,
        integral=-(2*c + 2*d*x)*atanh(exp(a + b*x))/b - d*polylog(2, -exp(a + b*x))/b**2 + d*polylog(2, exp(a + b*x))/b**2,
    ),
    RubiTestSuiteCase(
        integrand=csch(a + b*x)/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(csch(a + b*x)/x, x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3*csch(a + b*x)**2,
        variable=x,
        num_steps=6,
        integral=-(c + d*x)**3*coth(a + b*x)/b - (c + d*x)**3/b + 3*d*(c + d*x)**2*log(1 - exp(2*a + 2*b*x))/b**2 + 3*d**2*(c + d*x)*polylog(2, exp(2*a + 2*b*x))/b**3 - 3*d**3*polylog(3, exp(2*a + 2*b*x))/(2*b**4),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2*csch(a + b*x)**2,
        variable=x,
        num_steps=5,
        integral=-(c + d*x)**2*coth(a + b*x)/b - (c + d*x)**2/b + 2*d*(c + d*x)*log(1 - exp(2*a + 2*b*x))/b**2 + d**2*polylog(2, exp(2*a + 2*b*x))/b**3,
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)*csch(a + b*x)**2,
        variable=x,
        num_steps=2,
        integral=-(c + d*x)*coth(a + b*x)/b + d*log(sinh(a + b*x))/b**2,
    ),
    RubiTestSuiteCase(
        integrand=csch(a + b*x)**2/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(csch(a + b*x)**2/x, x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3*csch(a + b*x)**3,
        variable=x,
        num_steps=15,
        integral=-(c + d*x)**3*coth(a + b*x)*csch(a + b*x)/(2*b) + (c + d*x)**3*atanh(exp(a + b*x))/b - 3*d*(c + d*x)**2*csch(a + b*x)/(2*b**2) + 3*d*(c + d*x)**2*polylog(2, -exp(a + b*x))/(2*b**2) - 3*d*(c + d*x)**2*polylog(2, exp(a + b*x))/(2*b**2) - 6*d**2*(c + d*x)*atanh(exp(a + b*x))/b**3 - 3*d**2*(c + d*x)*polylog(3, -exp(a + b*x))/b**3 + 3*d**2*(c + d*x)*polylog(3, exp(a + b*x))/b**3 - 3*d**3*polylog(2, -exp(a + b*x))/b**4 + 3*d**3*polylog(2, exp(a + b*x))/b**4 + 3*d**3*polylog(4, -exp(a + b*x))/b**4 - 3*d**3*polylog(4, exp(a + b*x))/b**4,
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2*csch(a + b*x)**3,
        variable=x,
        num_steps=9,
        integral=-(c + d*x)**2*coth(a + b*x)*csch(a + b*x)/(2*b) + (c + d*x)**2*atanh(exp(a + b*x))/b - d*(c + d*x)*csch(a + b*x)/b**2 + d*(c + d*x)*polylog(2, -exp(a + b*x))/b**2 - d*(c + d*x)*polylog(2, exp(a + b*x))/b**2 - d**2*atanh(cosh(a + b*x))/b**3 - d**2*polylog(3, -exp(a + b*x))/b**3 + d**2*polylog(3, exp(a + b*x))/b**3,
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)*csch(a + b*x)**3,
        variable=x,
        num_steps=6,
        integral=-(c + d*x)*coth(a + b*x)*csch(a + b*x)/(2*b) + (c + d*x)*atanh(exp(a + b*x))/b - d*csch(a + b*x)/(2*b**2) + d*polylog(2, -exp(a + b*x))/(2*b**2) - d*polylog(2, exp(a + b*x))/(2*b**2),
    ),
    RubiTestSuiteCase(
        integrand=csch(a + b*x)**3/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(csch(a + b*x)**3/x, x),
    ),
    RubiTestSuiteCase(
        integrand=x*sqrt(csch(x))/3 + x/csch(x)**(sympy.S(3)/2),
        variable=x,
        num_steps=4,
        integral=2*x*cosh(x)/(3*sqrt(csch(x))) - 4/(9*csch(x)**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=3*x/(5*sqrt(csch(x))) + x/csch(x)**(sympy.S(5)/2),
        variable=x,
        num_steps=4,
        integral=2*x*cosh(x)/(5*csch(x)**(sympy.S(3)/2)) - 4/(25*csch(x)**(sympy.S(5)/2)),
    ),
    RubiTestSuiteCase(
        integrand=-5*x*sqrt(csch(x))/21 + x/csch(x)**(sympy.S(7)/2),
        variable=x,
        num_steps=5,
        integral=-10*x*cosh(x)/(21*sqrt(csch(x))) + 2*x*cosh(x)/(7*csch(x)**(sympy.S(5)/2)) + 20/(63*csch(x)**(sympy.S(3)/2)) - 4/(49*csch(x)**(sympy.S(7)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x**2*sqrt(csch(x))/3 + x**2/csch(x)**(sympy.S(3)/2),
        variable=x,
        num_steps=7,
        integral=2*x**2*cosh(x)/(3*sqrt(csch(x))) - 8*x/(9*csch(x)**(sympy.S(3)/2)) + 16*I*sqrt(I*sinh(x))*sqrt(csch(x))*elliptic_f(I*x/2 - pi/4, 2)/27 + 16*cosh(x)/(27*sqrt(csch(x))),
    ),
    RubiTestSuiteCase(
        integrand=(e + f*x)**3*cosh(c + d*x)/(a + b*csch(c + d*x)),
        variable=x,
        num_steps=17,
        integral=(e + f*x)**3*sinh(c + d*x)/(a*d) - 3*f*(e + f*x)**2*cosh(c + d*x)/(a*d**2) + 6*f**2*(e + f*x)*sinh(c + d*x)/(a*d**3) - 6*f**3*cosh(c + d*x)/(a*d**4) + b*(e + f*x)**4/(4*a**2*f) - b*(e + f*x)**3*log(a*exp(c + d*x)/(b - sqrt(a**2 + b**2)) + 1)/(a**2*d) - b*(e + f*x)**3*log(a*exp(c + d*x)/(b + sqrt(a**2 + b**2)) + 1)/(a**2*d) - 3*b*f*(e + f*x)**2*polylog(2, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**2*d**2) - 3*b*f*(e + f*x)**2*polylog(2, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**2*d**2) + 6*b*f**2*(e + f*x)*polylog(3, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**2*d**3) + 6*b*f**2*(e + f*x)*polylog(3, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**2*d**3) - 6*b*f**3*polylog(4, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**2*d**4) - 6*b*f**3*polylog(4, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**2*d**4),
    ),
    RubiTestSuiteCase(
        integrand=(e + f*x)**2*cosh(c + d*x)/(a + b*csch(c + d*x)),
        variable=x,
        num_steps=14,
        integral=(e + f*x)**2*sinh(c + d*x)/(a*d) - 2*f*(e + f*x)*cosh(c + d*x)/(a*d**2) + 2*f**2*sinh(c + d*x)/(a*d**3) + b*(e + f*x)**3/(3*a**2*f) - b*(e + f*x)**2*log(a*exp(c + d*x)/(b - sqrt(a**2 + b**2)) + 1)/(a**2*d) - b*(e + f*x)**2*log(a*exp(c + d*x)/(b + sqrt(a**2 + b**2)) + 1)/(a**2*d) - 2*b*f*(e + f*x)*polylog(2, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**2*d**2) - 2*b*f*(e + f*x)*polylog(2, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**2*d**2) + 2*b*f**2*polylog(3, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**2*d**3) + 2*b*f**2*polylog(3, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**2*d**3),
    ),
    RubiTestSuiteCase(
        integrand=(e + f*x)*cosh(c + d*x)/(a + b*csch(c + d*x)),
        variable=x,
        num_steps=11,
        integral=(e + f*x)*sinh(c + d*x)/(a*d) - f*cosh(c + d*x)/(a*d**2) + b*(e + f*x)**2/(2*a**2*f) - b*(e + f*x)*log(a*exp(c + d*x)/(b - sqrt(a**2 + b**2)) + 1)/(a**2*d) - b*(e + f*x)*log(a*exp(c + d*x)/(b + sqrt(a**2 + b**2)) + 1)/(a**2*d) - b*f*polylog(2, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**2*d**2) - b*f*polylog(2, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**2*d**2),
    ),
    RubiTestSuiteCase(
        integrand=cosh(c + d*x)/(a + b*csch(c + d*x)),
        variable=x,
        num_steps=5,
        integral=sinh(c + d*x)/(a*d) - b*log(a*sinh(c + d*x) + b)/(a**2*d),
    ),
    RubiTestSuiteCase(
        integrand=cosh(c + d*x)/((a + b*csch(c + d*x))*(e + f*x)),
        variable=x,
        num_steps=1,
        integral=sympy.Function('Unintegrable')(sinh(c + d*x)*cosh(c + d*x)/((e + f*x)*(a*sinh(c + d*x) + b)), x),
    ),
    RubiTestSuiteCase(
        integrand=(e + f*x)**3*cosh(c + d*x)**2/(a + b*csch(c + d*x)),
        variable=x,
        num_steps=24,
        integral=(e + f*x)**4/(8*a*f) + (e + f*x)**3*sinh(c + d*x)*cosh(c + d*x)/(2*a*d) + 3*e*f**2*x/(4*a*d**2) + 3*f**3*x**2/(8*a*d**2) - 3*f*(e + f*x)**2*cosh(c + d*x)**2/(4*a*d**2) + 3*f**2*(e + f*x)*sinh(c + d*x)*cosh(c + d*x)/(4*a*d**3) - 3*f**3*cosh(c + d*x)**2/(8*a*d**4) - b*(e + f*x)**3*cosh(c + d*x)/(a**2*d) + 3*b*f*(e + f*x)**2*sinh(c + d*x)/(a**2*d**2) - 6*b*f**2*(e + f*x)*cosh(c + d*x)/(a**2*d**3) + 6*b*f**3*sinh(c + d*x)/(a**2*d**4) + b**2*(e + f*x)**4/(4*a**3*f) - b*sqrt(a**2 + b**2)*(e + f*x)**3*log(a*exp(c + d*x)/(b - sqrt(a**2 + b**2)) + 1)/(a**3*d) + b*sqrt(a**2 + b**2)*(e + f*x)**3*log(a*exp(c + d*x)/(b + sqrt(a**2 + b**2)) + 1)/(a**3*d) - 3*b*f*sqrt(a**2 + b**2)*(e + f*x)**2*polylog(2, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**3*d**2) + 3*b*f*sqrt(a**2 + b**2)*(e + f*x)**2*polylog(2, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**3*d**2) + 6*b*f**2*sqrt(a**2 + b**2)*(e + f*x)*polylog(3, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**3*d**3) - 6*b*f**2*sqrt(a**2 + b**2)*(e + f*x)*polylog(3, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**3*d**3) - 6*b*f**3*sqrt(a**2 + b**2)*polylog(4, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**3*d**4) + 6*b*f**3*sqrt(a**2 + b**2)*polylog(4, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**3*d**4),
    ),
    RubiTestSuiteCase(
        integrand=(e + f*x)**2*cosh(c + d*x)**2/(a + b*csch(c + d*x)),
        variable=x,
        num_steps=21,
        integral=(e + f*x)**3/(6*a*f) + (e + f*x)**2*sinh(c + d*x)*cosh(c + d*x)/(2*a*d) + f**2*x/(4*a*d**2) - f*(e + f*x)*cosh(c + d*x)**2/(2*a*d**2) + f**2*sinh(c + d*x)*cosh(c + d*x)/(4*a*d**3) - b*(e + f*x)**2*cosh(c + d*x)/(a**2*d) + 2*b*f*(e + f*x)*sinh(c + d*x)/(a**2*d**2) - 2*b*f**2*cosh(c + d*x)/(a**2*d**3) + b**2*(e + f*x)**3/(3*a**3*f) - b*sqrt(a**2 + b**2)*(e + f*x)**2*log(a*exp(c + d*x)/(b - sqrt(a**2 + b**2)) + 1)/(a**3*d) + b*sqrt(a**2 + b**2)*(e + f*x)**2*log(a*exp(c + d*x)/(b + sqrt(a**2 + b**2)) + 1)/(a**3*d) - 2*b*f*sqrt(a**2 + b**2)*(e + f*x)*polylog(2, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**3*d**2) + 2*b*f*sqrt(a**2 + b**2)*(e + f*x)*polylog(2, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**3*d**2) + 2*b*f**2*sqrt(a**2 + b**2)*polylog(3, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**3*d**3) - 2*b*f**2*sqrt(a**2 + b**2)*polylog(3, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**3*d**3),
    ),
    RubiTestSuiteCase(
        integrand=(e + f*x)*cosh(c + d*x)**2/(a + b*csch(c + d*x)),
        variable=x,
        num_steps=16,
        integral=e*x/(2*a) + f*x**2/(4*a) + (e + f*x)*sinh(c + d*x)*cosh(c + d*x)/(2*a*d) - f*cosh(c + d*x)**2/(4*a*d**2) - b*(e + f*x)*cosh(c + d*x)/(a**2*d) + b*f*sinh(c + d*x)/(a**2*d**2) + b**2*e*x/a**3 + b**2*f*x**2/(2*a**3) - b*sqrt(a**2 + b**2)*(e + f*x)*log(a*exp(c + d*x)/(b - sqrt(a**2 + b**2)) + 1)/(a**3*d) + b*sqrt(a**2 + b**2)*(e + f*x)*log(a*exp(c + d*x)/(b + sqrt(a**2 + b**2)) + 1)/(a**3*d) - b*f*sqrt(a**2 + b**2)*polylog(2, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**3*d**2) + b*f*sqrt(a**2 + b**2)*polylog(2, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**3*d**2),
    ),
    RubiTestSuiteCase(
        integrand=cosh(c + d*x)**2/(a + b*csch(c + d*x)),
        variable=x,
        num_steps=6,
        integral=-(-a*sinh(c + d*x) + 2*b)*cosh(c + d*x)/(2*a**2*d) + 2*b*sqrt(a**2 + b**2)*atanh((a - b*tanh(c/2 + d*x/2))/sqrt(a**2 + b**2))/(a**3*d) + x*(a**2 + 2*b**2)/(2*a**3),
    ),
    RubiTestSuiteCase(
        integrand=(e + f*x)**3*cosh(c + d*x)**3/(a + b*csch(c + d*x)),
        variable=x,
        num_steps=31,
        integral=(e + f*x)**3*sinh(c + d*x)*cosh(c + d*x)**2/(3*a*d) + 2*(e + f*x)**3*sinh(c + d*x)/(3*a*d) - f*(e + f*x)**2*cosh(c + d*x)**3/(3*a*d**2) - 2*f*(e + f*x)**2*cosh(c + d*x)/(a*d**2) + 2*f**2*(e + f*x)*sinh(c + d*x)*cosh(c + d*x)**2/(9*a*d**3) + 40*f**2*(e + f*x)*sinh(c + d*x)/(9*a*d**3) - 2*f**3*cosh(c + d*x)**3/(27*a*d**4) - 40*f**3*cosh(c + d*x)/(9*a*d**4) - b*(e + f*x)**3*sinh(c + d*x)**2/(2*a**2*d) - b*(e + f*x)**3/(4*a**2*d) + 3*b*f*(e + f*x)**2*sinh(c + d*x)*cosh(c + d*x)/(4*a**2*d**2) - 3*b*f**3*x/(8*a**2*d**3) - 3*b*f**2*(e + f*x)*sinh(c + d*x)**2/(4*a**2*d**3) + 3*b*f**3*sinh(c + d*x)*cosh(c + d*x)/(8*a**2*d**4) + b**2*(e + f*x)**3*sinh(c + d*x)/(a**3*d) - 3*b**2*f*(e + f*x)**2*cosh(c + d*x)/(a**3*d**2) + 6*b**2*f**2*(e + f*x)*sinh(c + d*x)/(a**3*d**3) - 6*b**2*f**3*cosh(c + d*x)/(a**3*d**4) + b*(a**2 + b**2)*(e + f*x)**4/(4*a**4*f) - b*(a**2 + b**2)*(e + f*x)**3*log(a*exp(c + d*x)/(b - sqrt(a**2 + b**2)) + 1)/(a**4*d) - b*(a**2 + b**2)*(e + f*x)**3*log(a*exp(c + d*x)/(b + sqrt(a**2 + b**2)) + 1)/(a**4*d) - 3*b*f*(a**2 + b**2)*(e + f*x)**2*polylog(2, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**4*d**2) - 3*b*f*(a**2 + b**2)*(e + f*x)**2*polylog(2, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**4*d**2) + 6*b*f**2*(a**2 + b**2)*(e + f*x)*polylog(3, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**4*d**3) + 6*b*f**2*(a**2 + b**2)*(e + f*x)*polylog(3, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**4*d**3) - 6*b*f**3*(a**2 + b**2)*polylog(4, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**4*d**4) - 6*b*f**3*(a**2 + b**2)*polylog(4, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**4*d**4),
    ),
    RubiTestSuiteCase(
        integrand=(e + f*x)**2*cosh(c + d*x)**3/(a + b*csch(c + d*x)),
        variable=x,
        num_steps=24,
        integral=(e + f*x)**2*sinh(c + d*x)*cosh(c + d*x)**2/(3*a*d) + 2*(e + f*x)**2*sinh(c + d*x)/(3*a*d) - 2*f*(e + f*x)*cosh(c + d*x)**3/(9*a*d**2) - 4*f*(e + f*x)*cosh(c + d*x)/(3*a*d**2) + 2*f**2*sinh(c + d*x)**3/(27*a*d**3) + 14*f**2*sinh(c + d*x)/(9*a*d**3) - b*e*f*x/(2*a**2*d) - b*f**2*x**2/(4*a**2*d) - b*(e + f*x)**2*sinh(c + d*x)**2/(2*a**2*d) + b*f*(e + f*x)*sinh(c + d*x)*cosh(c + d*x)/(2*a**2*d**2) - b*f**2*sinh(c + d*x)**2/(4*a**2*d**3) + b**2*(e + f*x)**2*sinh(c + d*x)/(a**3*d) - 2*b**2*f*(e + f*x)*cosh(c + d*x)/(a**3*d**2) + 2*b**2*f**2*sinh(c + d*x)/(a**3*d**3) + b*(a**2 + b**2)*(e + f*x)**3/(3*a**4*f) - b*(a**2 + b**2)*(e + f*x)**2*log(a*exp(c + d*x)/(b - sqrt(a**2 + b**2)) + 1)/(a**4*d) - b*(a**2 + b**2)*(e + f*x)**2*log(a*exp(c + d*x)/(b + sqrt(a**2 + b**2)) + 1)/(a**4*d) - 2*b*f*(a**2 + b**2)*(e + f*x)*polylog(2, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**4*d**2) - 2*b*f*(a**2 + b**2)*(e + f*x)*polylog(2, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**4*d**2) + 2*b*f**2*(a**2 + b**2)*polylog(3, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**4*d**3) + 2*b*f**2*(a**2 + b**2)*polylog(3, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**4*d**3),
    ),
    RubiTestSuiteCase(
        integrand=(e + f*x)*cosh(c + d*x)**3/(a + b*csch(c + d*x)),
        variable=x,
        num_steps=18,
        integral=(e + f*x)*sinh(c + d*x)*cosh(c + d*x)**2/(3*a*d) + (2*e + 2*f*x)*sinh(c + d*x)/(3*a*d) - f*cosh(c + d*x)**3/(9*a*d**2) - 2*f*cosh(c + d*x)/(3*a*d**2) - b*f*x/(4*a**2*d) - b*(e + f*x)*sinh(c + d*x)**2/(2*a**2*d) + b*f*sinh(c + d*x)*cosh(c + d*x)/(4*a**2*d**2) + b**2*(e + f*x)*sinh(c + d*x)/(a**3*d) - b**2*f*cosh(c + d*x)/(a**3*d**2) + b*(a**2 + b**2)*(e + f*x)**2/(2*a**4*f) - b*(a**2 + b**2)*(e + f*x)*log(a*exp(c + d*x)/(b - sqrt(a**2 + b**2)) + 1)/(a**4*d) - b*(a**2 + b**2)*(e + f*x)*log(a*exp(c + d*x)/(b + sqrt(a**2 + b**2)) + 1)/(a**4*d) - b*f*(a**2 + b**2)*polylog(2, -a*exp(c + d*x)/(b - sqrt(a**2 + b**2)))/(a**4*d**2) - b*f*(a**2 + b**2)*polylog(2, -a*exp(c + d*x)/(b + sqrt(a**2 + b**2)))/(a**4*d**2),
    ),
    RubiTestSuiteCase(
        integrand=cosh(c + d*x)**3/(a + b*csch(c + d*x)),
        variable=x,
        num_steps=5,
        integral=sinh(c + d*x)**3/(3*a*d) - b*sinh(c + d*x)**2/(2*a**2*d) + (a**2 + b**2)*sinh(c + d*x)/(a**3*d) - b*(a**2 + b**2)*log(a*sinh(c + d*x) + b)/(a**4*d),
    ),
]
