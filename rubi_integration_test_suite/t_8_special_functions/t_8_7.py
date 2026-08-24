# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 8 Special functions/8.7 Zeta function.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '8 Special functions/8.7 Zeta function.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, s = symbols('a b s')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=x**2*zeta(2, a + b*x),
        variable=x,
        num_steps=4,
        integral=x**2*polygamma(0, a + b*x)/b - 2*x*loggamma(a + b*x)/b**2 + 2*polygamma(-2, a + b*x)/b**3,
    ),
    RubiTestSuiteCase(
        integrand=x*zeta(2, a + b*x),
        variable=x,
        num_steps=3,
        integral=x*polygamma(0, a + b*x)/b - loggamma(a + b*x)/b**2,
    ),
    RubiTestSuiteCase(
        integrand=zeta(2, a + b*x),
        variable=x,
        num_steps=2,
        integral=polygamma(0, a + b*x)/b,
    ),
    RubiTestSuiteCase(
        integrand=zeta(2, a + b*x)/x,
        variable=x,
        num_steps=1,
        integral=sympy.Function('Unintegrable')(polygamma(1, a + b*x)/x, x),
    ),
    RubiTestSuiteCase(
        integrand=zeta(2, a + b*x)/x**2,
        variable=x,
        num_steps=2,
        integral=b*sympy.Function('Unintegrable')(polygamma(2, a + b*x)/x, x) - polygamma(1, a + b*x)/x,
    ),
    RubiTestSuiteCase(
        integrand=zeta(2, a + b*x)/x**3,
        variable=x,
        num_steps=3,
        integral=b**2*sympy.Function('Unintegrable')(polygamma(3, a + b*x)/x, x)/2 - b*polygamma(2, a + b*x)/(2*x) - polygamma(1, a + b*x)/(2*x**2),
    ),
    RubiTestSuiteCase(
        integrand=-b*polygamma(2, a + b*x)/x + zeta(2, a + b*x)/x**2,
        variable=x,
        num_steps=3,
        integral=-polygamma(1, a + b*x)/x,
    ),
    RubiTestSuiteCase(
        integrand=x**2*zeta(s, a + b*x),
        variable=x,
        num_steps=3,
        integral=x**2*zeta(s - 1, a + b*x)/(b*(1 - s)) - 2*x*zeta(s - 2, a + b*x)/(b**2*(1 - s)*(2 - s)) + 2*zeta(s - 3, a + b*x)/(b**3*(1 - s)*(2 - s)*(3 - s)),
    ),
    RubiTestSuiteCase(
        integrand=x*zeta(s, a + b*x),
        variable=x,
        num_steps=2,
        integral=x*zeta(s - 1, a + b*x)/(b*(1 - s)) - zeta(s - 2, a + b*x)/(b**2*(1 - s)*(2 - s)),
    ),
    RubiTestSuiteCase(
        integrand=zeta(s, a + b*x),
        variable=x,
        num_steps=1,
        integral=zeta(s - 1, a + b*x)/(b*(1 - s)),
    ),
    RubiTestSuiteCase(
        integrand=zeta(s, a + b*x)/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('CannotIntegrate')(zeta(s, a + b*x)/x, x),
    ),
    RubiTestSuiteCase(
        integrand=zeta(s, a + b*x)/x**2,
        variable=x,
        num_steps=1,
        integral=-b*s*sympy.Function('CannotIntegrate')(zeta(s + 1, a + b*x)/x, x) - zeta(s, a + b*x)/x,
    ),
    RubiTestSuiteCase(
        integrand=zeta(s, a + b*x)/x**3,
        variable=x,
        num_steps=2,
        integral=b**2*s*(s + 1)*sympy.Function('CannotIntegrate')(zeta(s + 2, a + b*x)/x, x)/2 + b*s*zeta(s + 1, a + b*x)/(2*x) - zeta(s, a + b*x)/(2*x**2),
    ),
    RubiTestSuiteCase(
        integrand=b*s*zeta(s + 1, a + b*x)/x + zeta(s, a + b*x)/x**2,
        variable=x,
        num_steps=2,
        integral=-zeta(s, a + b*x)/x,
    ),
]
