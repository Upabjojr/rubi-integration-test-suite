# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 6 Hyperbolic functions/6.5 Hyperbolic secant/6.5.1 (c+d x)^m (a+b sech)^n.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '6 Hyperbolic functions/6.5 Hyperbolic secant/6.5.1 (c+d x)^m (a+b sech)^n.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d = symbols('a b c d')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=(c + d*x)**3*sech(a + b*x),
        variable=x,
        num_steps=9,
        integral=2*(c + d*x)**3*atan(exp(a + b*x))/b - 3*I*d*(c + d*x)**2*polylog(2, -I*exp(a + b*x))/b**2 + 3*I*d*(c + d*x)**2*polylog(2, I*exp(a + b*x))/b**2 + 6*I*d**2*(c + d*x)*polylog(3, -I*exp(a + b*x))/b**3 - 6*I*d**2*(c + d*x)*polylog(3, I*exp(a + b*x))/b**3 - 6*I*d**3*polylog(4, -I*exp(a + b*x))/b**4 + 6*I*d**3*polylog(4, I*exp(a + b*x))/b**4,
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2*sech(a + b*x),
        variable=x,
        num_steps=7,
        integral=2*(c + d*x)**2*atan(exp(a + b*x))/b - 2*I*d*(c + d*x)*polylog(2, -I*exp(a + b*x))/b**2 + 2*I*d*(c + d*x)*polylog(2, I*exp(a + b*x))/b**2 + 2*I*d**2*polylog(3, -I*exp(a + b*x))/b**3 - 2*I*d**2*polylog(3, I*exp(a + b*x))/b**3,
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)*sech(a + b*x),
        variable=x,
        num_steps=5,
        integral=(2*c + 2*d*x)*atan(exp(a + b*x))/b - I*d*polylog(2, -I*exp(a + b*x))/b**2 + I*d*polylog(2, I*exp(a + b*x))/b**2,
    ),
    RubiTestSuiteCase(
        integrand=sech(a + b*x)/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sech(a + b*x)/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3*sech(a + b*x)**2,
        variable=x,
        num_steps=6,
        integral=(c + d*x)**3*tanh(a + b*x)/b + (c + d*x)**3/b - 3*d*(c + d*x)**2*log(exp(2*a + 2*b*x) + 1)/b**2 - 3*d**2*(c + d*x)*polylog(2, -exp(2*a + 2*b*x))/b**3 + 3*d**3*polylog(3, -exp(2*a + 2*b*x))/(2*b**4),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2*sech(a + b*x)**2,
        variable=x,
        num_steps=5,
        integral=(c + d*x)**2*tanh(a + b*x)/b + (c + d*x)**2/b - 2*d*(c + d*x)*log(exp(2*a + 2*b*x) + 1)/b**2 - d**2*polylog(2, -exp(2*a + 2*b*x))/b**3,
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)*sech(a + b*x)**2,
        variable=x,
        num_steps=2,
        integral=(c + d*x)*tanh(a + b*x)/b - d*log(cosh(a + b*x))/b**2,
    ),
    RubiTestSuiteCase(
        integrand=sech(a + b*x)**2/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sech(a + b*x)**2/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3*sech(a + b*x)**3,
        variable=x,
        num_steps=15,
        integral=(c + d*x)**3*tanh(a + b*x)*sech(a + b*x)/(2*b) + (c + d*x)**3*atan(exp(a + b*x))/b - 3*I*d*(c + d*x)**2*polylog(2, -I*exp(a + b*x))/(2*b**2) + 3*I*d*(c + d*x)**2*polylog(2, I*exp(a + b*x))/(2*b**2) + 3*d*(c + d*x)**2*sech(a + b*x)/(2*b**2) - 6*d**2*(c + d*x)*atan(exp(a + b*x))/b**3 + 3*I*d**2*(c + d*x)*polylog(3, -I*exp(a + b*x))/b**3 - 3*I*d**2*(c + d*x)*polylog(3, I*exp(a + b*x))/b**3 + 3*I*d**3*polylog(2, -I*exp(a + b*x))/b**4 - 3*I*d**3*polylog(2, I*exp(a + b*x))/b**4 - 3*I*d**3*polylog(4, -I*exp(a + b*x))/b**4 + 3*I*d**3*polylog(4, I*exp(a + b*x))/b**4,
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2*sech(a + b*x)**3,
        variable=x,
        num_steps=9,
        integral=(c + d*x)**2*tanh(a + b*x)*sech(a + b*x)/(2*b) + (c + d*x)**2*atan(exp(a + b*x))/b - I*d*(c + d*x)*polylog(2, -I*exp(a + b*x))/b**2 + I*d*(c + d*x)*polylog(2, I*exp(a + b*x))/b**2 + d*(c + d*x)*sech(a + b*x)/b**2 - d**2*atan(sinh(a + b*x))/b**3 + I*d**2*polylog(3, -I*exp(a + b*x))/b**3 - I*d**2*polylog(3, I*exp(a + b*x))/b**3,
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)*sech(a + b*x)**3,
        variable=x,
        num_steps=6,
        integral=(c + d*x)*tanh(a + b*x)*sech(a + b*x)/(2*b) + (c + d*x)*atan(exp(a + b*x))/b - I*d*polylog(2, -I*exp(a + b*x))/(2*b**2) + I*d*polylog(2, I*exp(a + b*x))/(2*b**2) + d*sech(a + b*x)/(2*b**2),
    ),
    RubiTestSuiteCase(
        integrand=sech(a + b*x)**3/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sech(a + b*x)**3/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=-x*sqrt(sech(x))/3 + x/sech(x)**(sympy.S(3)/2),
        variable=x,
        num_steps=4,
        integral=2*x*sinh(x)/(3*sqrt(sech(x))) - 4/(9*sech(x)**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=-3*x/(5*sqrt(sech(x))) + x/sech(x)**(sympy.S(5)/2),
        variable=x,
        num_steps=4,
        integral=2*x*sinh(x)/(5*sech(x)**(sympy.S(3)/2)) - 4/(25*sech(x)**(sympy.S(5)/2)),
    ),
    RubiTestSuiteCase(
        integrand=-5*x*sqrt(sech(x))/21 + x/sech(x)**(sympy.S(7)/2),
        variable=x,
        num_steps=5,
        integral=10*x*sinh(x)/(21*sqrt(sech(x))) + 2*x*sinh(x)/(7*sech(x)**(sympy.S(5)/2)) - 20/(63*sech(x)**(sympy.S(3)/2)) - 4/(49*sech(x)**(sympy.S(7)/2)),
    ),
    RubiTestSuiteCase(
        integrand=-x**2*sqrt(sech(x))/3 + x**2/sech(x)**(sympy.S(3)/2),
        variable=x,
        num_steps=7,
        integral=2*x**2*sinh(x)/(3*sqrt(sech(x))) - 8*x/(9*sech(x)**(sympy.S(3)/2)) + 16*sinh(x)/(27*sqrt(sech(x))) - 16*I*sqrt(cosh(x))*elliptic_f(I*x/2, 2)*sqrt(sech(x))/27,
    ),
]
