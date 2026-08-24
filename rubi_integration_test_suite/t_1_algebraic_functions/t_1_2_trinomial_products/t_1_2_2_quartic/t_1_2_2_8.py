# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 1 Algebraic functions/1.2 Trinomial products/1.2.2 Quartic/1.2.2.8 P(x) (d+e x)^q (a+b x^2+c x^4)^p.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '1 Algebraic functions/1.2 Trinomial products/1.2.2 Quartic/1.2.2.8 P(x) (d+e x)^q (a+b x^2+c x^4)^p.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e = symbols('a b c d e')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=1/(sqrt(a + c*x**4)*(d + e*x)),
        variable=x,
        num_steps=7,
        integral=-e*atanh((a*e**2 + c*d**2*x**2)/(sqrt(a + c*x**4)*sqrt(a*e**4 + c*d**4)))/(2*sqrt(a*e**4 + c*d**4)) + e*atan(x*sqrt(-a*e**4 - c*d**4)/(d*e*sqrt(a + c*x**4)))/(2*sqrt(-a*e**4 - c*d**4)) + c**(sympy.S(1)/4)*d*sqrt((a + c*x**4)/(sqrt(a) + sqrt(c)*x**2)**2)*(sqrt(a) + sqrt(c)*x**2)*elliptic_f(2*atan(c**(sympy.S(1)/4)*x/a**(sympy.S(1)/4)), sympy.S.Half)/(2*a**(sympy.S(1)/4)*sqrt(a + c*x**4)*(sqrt(a)*e**2 + sqrt(c)*d**2)) - sqrt((a + c*x**4)/(sqrt(a) + sqrt(c)*x**2)**2)*(sqrt(a) + sqrt(c)*x**2)*(-sqrt(a)*e**2 + sqrt(c)*d**2)*elliptic_pi((sqrt(a)*e**2 + sqrt(c)*d**2)**2/(4*sqrt(a)*sqrt(c)*d**2*e**2), 2*atan(c**(sympy.S(1)/4)*x/a**(sympy.S(1)/4)), sympy.S.Half)/(4*a**(sympy.S(1)/4)*c**(sympy.S(1)/4)*d*sqrt(a + c*x**4)*(sqrt(a)*e**2 + sqrt(c)*d**2)),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(a + c*x**4)*(d + e*x)**2),
        variable=x,
        num_steps=11,
        integral=-a**(sympy.S(1)/4)*c**(sympy.S(1)/4)*e**2*sqrt((a + c*x**4)/(sqrt(a) + sqrt(c)*x**2)**2)*(sqrt(a) + sqrt(c)*x**2)*elliptic_e(2*atan(c**(sympy.S(1)/4)*x/a**(sympy.S(1)/4)), sympy.S.Half)/(sqrt(a + c*x**4)*(a*e**4 + c*d**4)) + sqrt(c)*e**2*x*sqrt(a + c*x**4)/((sqrt(a) + sqrt(c)*x**2)*(a*e**4 + c*d**4)) - c*d**3*e*atanh((a*e**2 + c*d**2*x**2)/(sqrt(a + c*x**4)*sqrt(a*e**4 + c*d**4)))/(a*e**4 + c*d**4)**(sympy.S(3)/2) - c*d**3*e*atan(x*sqrt(-a*e**4 - c*d**4)/(d*e*sqrt(a + c*x**4)))/(-a*e**4 - c*d**4)**(sympy.S(3)/2) - e**3*sqrt(a + c*x**4)/((d + e*x)*(a*e**4 + c*d**4)) - c**(sympy.S(3)/4)*d**2*sqrt((a + c*x**4)/(sqrt(a) + sqrt(c)*x**2)**2)*(sqrt(a) + sqrt(c)*x**2)*(-sqrt(a)*e**2 + sqrt(c)*d**2)*elliptic_pi((sqrt(a)*e**2 + sqrt(c)*d**2)**2/(4*sqrt(a)*sqrt(c)*d**2*e**2), 2*atan(c**(sympy.S(1)/4)*x/a**(sympy.S(1)/4)), sympy.S.Half)/(2*a**(sympy.S(1)/4)*sqrt(a + c*x**4)*(sqrt(a)*e**2 + sqrt(c)*d**2)*(a*e**4 + c*d**4)) + c**(sympy.S(1)/4)*sqrt((a + c*x**4)/(sqrt(a) + sqrt(c)*x**2)**2)*(sqrt(a) + sqrt(c)*x**2)*elliptic_f(2*atan(c**(sympy.S(1)/4)*x/a**(sympy.S(1)/4)), sympy.S.Half)/(2*a**(sympy.S(1)/4)*sqrt(a + c*x**4)*(sqrt(a)*e**2 + sqrt(c)*d**2)),
    ),
    RubiTestSuiteCase(
        integrand=1/((d + e*x)*sqrt(a + b*x**2 + c*x**4)),
        variable=x,
        num_steps=7,
        integral=-e*atanh((2*a*e**2 + b*d**2 + x**2*(b*e**2 + 2*c*d**2))/(2*sqrt(a + b*x**2 + c*x**4)*sqrt(a*e**4 + b*d**2*e**2 + c*d**4)))/(2*sqrt(a*e**4 + b*d**2*e**2 + c*d**4)) + e*atan(x*sqrt(-a*e**4 - b*d**2*e**2 - c*d**4)/(d*e*sqrt(a + b*x**2 + c*x**4)))/(2*sqrt(-a*e**4 - b*d**2*e**2 - c*d**4)) + c**(sympy.S(1)/4)*d*sqrt((a + b*x**2 + c*x**4)/(sqrt(a) + sqrt(c)*x**2)**2)*(sqrt(a) + sqrt(c)*x**2)*elliptic_f(2*atan(c**(sympy.S(1)/4)*x/a**(sympy.S(1)/4)), sympy.S.Half - b/(4*sqrt(a)*sqrt(c)))/(2*a**(sympy.S(1)/4)*(sqrt(a)*e**2 + sqrt(c)*d**2)*sqrt(a + b*x**2 + c*x**4)) - sqrt((a + b*x**2 + c*x**4)/(sqrt(a) + sqrt(c)*x**2)**2)*(sqrt(a) + sqrt(c)*x**2)*(-sqrt(a)*e**2 + sqrt(c)*d**2)*elliptic_pi((sqrt(a)*e**2 + sqrt(c)*d**2)**2/(4*sqrt(a)*sqrt(c)*d**2*e**2), 2*atan(c**(sympy.S(1)/4)*x/a**(sympy.S(1)/4)), sympy.S.Half - b/(4*sqrt(a)*sqrt(c)))/(4*a**(sympy.S(1)/4)*c**(sympy.S(1)/4)*d*(sqrt(a)*e**2 + sqrt(c)*d**2)*sqrt(a + b*x**2 + c*x**4)),
    ),
    RubiTestSuiteCase(
        integrand=1/((d + e*x)**2*sqrt(a + b*x**2 + c*x**4)),
        variable=x,
        num_steps=11,
        integral=-a**(sympy.S(1)/4)*c**(sympy.S(1)/4)*e**2*sqrt((a + b*x**2 + c*x**4)/(sqrt(a) + sqrt(c)*x**2)**2)*(sqrt(a) + sqrt(c)*x**2)*elliptic_e(2*atan(c**(sympy.S(1)/4)*x/a**(sympy.S(1)/4)), sympy.S.Half - b/(4*sqrt(a)*sqrt(c)))/(sqrt(a + b*x**2 + c*x**4)*(a*e**4 + b*d**2*e**2 + c*d**4)) + sqrt(c)*e**2*x*sqrt(a + b*x**2 + c*x**4)/((sqrt(a) + sqrt(c)*x**2)*(a*e**4 + b*d**2*e**2 + c*d**4)) - d*e*(b*e**2 + 2*c*d**2)*atanh((2*a*e**2 + b*d**2 + x**2*(b*e**2 + 2*c*d**2))/(2*sqrt(a + b*x**2 + c*x**4)*sqrt(a*e**4 + b*d**2*e**2 + c*d**4)))/(2*(a*e**4 + b*d**2*e**2 + c*d**4)**(sympy.S(3)/2)) - d*e*(b*e**2 + 2*c*d**2)*atan(x*sqrt(-a*e**4 - b*d**2*e**2 - c*d**4)/(d*e*sqrt(a + b*x**2 + c*x**4)))/(2*(-a*e**4 - b*d**2*e**2 - c*d**4)**(sympy.S(3)/2)) - e**3*sqrt(a + b*x**2 + c*x**4)/((d + e*x)*(a*e**4 + b*d**2*e**2 + c*d**4)) + c**(sympy.S(1)/4)*sqrt((a + b*x**2 + c*x**4)/(sqrt(a) + sqrt(c)*x**2)**2)*(sqrt(a) + sqrt(c)*x**2)*elliptic_f(2*atan(c**(sympy.S(1)/4)*x/a**(sympy.S(1)/4)), sympy.S.Half - b/(4*sqrt(a)*sqrt(c)))/(2*a**(sympy.S(1)/4)*(sqrt(a)*e**2 + sqrt(c)*d**2)*sqrt(a + b*x**2 + c*x**4)) - sqrt((a + b*x**2 + c*x**4)/(sqrt(a) + sqrt(c)*x**2)**2)*(sqrt(a) + sqrt(c)*x**2)*(-sqrt(a)*e**2 + sqrt(c)*d**2)*(b*e**2 + 2*c*d**2)*elliptic_pi((sqrt(a)*e**2 + sqrt(c)*d**2)**2/(4*sqrt(a)*sqrt(c)*d**2*e**2), 2*atan(c**(sympy.S(1)/4)*x/a**(sympy.S(1)/4)), sympy.S.Half - b/(4*sqrt(a)*sqrt(c)))/(4*a**(sympy.S(1)/4)*c**(sympy.S(1)/4)*(sqrt(a)*e**2 + sqrt(c)*d**2)*sqrt(a + b*x**2 + c*x**4)*(a*e**4 + b*d**2*e**2 + c*d**4)),
    ),
]
