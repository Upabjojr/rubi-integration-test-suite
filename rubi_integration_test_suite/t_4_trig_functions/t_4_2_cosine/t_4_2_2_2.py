# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 4 Trig functions/4.2 Cosine/4.2.2.2 (g sin)^p (a+b cos)^m (c+d cos)^n.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '4 Trig functions/4.2 Cosine/4.2.2.2 (g sin)^p (a+b cos)^m (c+d cos)^n.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, d, e, f, g = symbols('a b d e f g')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=sqrt(d*cos(e + f*x))*sqrt(g*sin(e + f*x))/(a + b*cos(e + f*x)),
        variable=x,
        num_steps=16,
        integral=2*sqrt(2)*a*d*sqrt(g)*sqrt(cos(e + f*x))*elliptic_pi(-sqrt(-a + b)/sqrt(a + b), asin(sqrt(g*sin(e + f*x))/(sqrt(g)*sqrt(cos(e + f*x) + 1))), -1)/(b*f*sqrt(d*cos(e + f*x))*sqrt(-a + b)*sqrt(a + b)) - 2*sqrt(2)*a*d*sqrt(g)*sqrt(cos(e + f*x))*elliptic_pi(sqrt(-a + b)/sqrt(a + b), asin(sqrt(g*sin(e + f*x))/(sqrt(g)*sqrt(cos(e + f*x) + 1))), -1)/(b*f*sqrt(d*cos(e + f*x))*sqrt(-a + b)*sqrt(a + b)) + sqrt(2)*sqrt(d)*sqrt(g)*log(-sqrt(2)*sqrt(d)*sqrt(g*sin(e + f*x))/sqrt(d*cos(e + f*x)) + sqrt(g)*tan(e + f*x) + sqrt(g))/(4*b*f) - sqrt(2)*sqrt(d)*sqrt(g)*log(sqrt(2)*sqrt(d)*sqrt(g*sin(e + f*x))/sqrt(d*cos(e + f*x)) + sqrt(g)*tan(e + f*x) + sqrt(g))/(4*b*f) + sqrt(2)*sqrt(d)*sqrt(g)*atan(sqrt(2)*sqrt(d)*sqrt(g*sin(e + f*x))/(sqrt(g)*sqrt(d*cos(e + f*x))) - 1)/(2*b*f) + sqrt(2)*sqrt(d)*sqrt(g)*atan(sqrt(2)*sqrt(d)*sqrt(g*sin(e + f*x))/(sqrt(g)*sqrt(d*cos(e + f*x))) + 1)/(2*b*f),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(d*cos(e + f*x))/(sqrt(g*sin(e + f*x))*(a + b*cos(e + f*x))),
        variable=x,
        num_steps=4,
        integral=2*sqrt(2)*sqrt(d)*sqrt(sin(e + f*x))*elliptic_pi(-a/(b - sqrt(-a**2 + b**2)), asin(sqrt(d*cos(e + f*x))/(sqrt(d)*sqrt(sin(e + f*x) + 1))), -1)/(f*sqrt(g*sin(e + f*x))*sqrt(-a**2 + b**2)) - 2*sqrt(2)*sqrt(d)*sqrt(sin(e + f*x))*elliptic_pi(-a/(b + sqrt(-a**2 + b**2)), asin(sqrt(d*cos(e + f*x))/(sqrt(d)*sqrt(sin(e + f*x) + 1))), -1)/(f*sqrt(g*sin(e + f*x))*sqrt(-a**2 + b**2)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(g*sin(e + f*x))/(sqrt(d*cos(e + f*x))*(a + b*cos(e + f*x))),
        variable=x,
        num_steps=5,
        integral=-2*sqrt(2)*sqrt(g)*sqrt(cos(e + f*x))*elliptic_pi(-sqrt(-a + b)/sqrt(a + b), asin(sqrt(g*sin(e + f*x))/(sqrt(g)*sqrt(cos(e + f*x) + 1))), -1)/(f*sqrt(d*cos(e + f*x))*sqrt(-a + b)*sqrt(a + b)) + 2*sqrt(2)*sqrt(g)*sqrt(cos(e + f*x))*elliptic_pi(sqrt(-a + b)/sqrt(a + b), asin(sqrt(g*sin(e + f*x))/(sqrt(g)*sqrt(cos(e + f*x) + 1))), -1)/(f*sqrt(d*cos(e + f*x))*sqrt(-a + b)*sqrt(a + b)),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(d*cos(e + f*x))*sqrt(g*sin(e + f*x))*(a + b*cos(e + f*x))),
        variable=x,
        num_steps=7,
        integral=-2*sqrt(2)*b*sqrt(sin(e + f*x))*elliptic_pi(-a/(b - sqrt(-a**2 + b**2)), asin(sqrt(d*cos(e + f*x))/(sqrt(d)*sqrt(sin(e + f*x) + 1))), -1)/(a*sqrt(d)*f*sqrt(g*sin(e + f*x))*sqrt(-a**2 + b**2)) + 2*sqrt(2)*b*sqrt(sin(e + f*x))*elliptic_pi(-a/(b + sqrt(-a**2 + b**2)), asin(sqrt(d*cos(e + f*x))/(sqrt(d)*sqrt(sin(e + f*x) + 1))), -1)/(a*sqrt(d)*f*sqrt(g*sin(e + f*x))*sqrt(-a**2 + b**2)) + sqrt(sin(2*e + 2*f*x))*elliptic_f(e + f*x - pi/4, 2)/(a*f*sqrt(d*cos(e + f*x))*sqrt(g*sin(e + f*x))),
    ),
]
