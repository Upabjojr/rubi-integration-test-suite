# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 4 Trig functions/4.1 Sine/4.1.13 (d+e x)^m sin(a+b x+c x^2)^n.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '4 Trig functions/4.1 Sine/4.1.13 (d+e x)^m sin(a+b x+c x^2)^n.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e = symbols('a b c d e')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=x**2*sin(a + b*x + c*x**2),
        variable=x,
        num_steps=8,
        integral=sqrt(2)*sqrt(pi)*b**2*sin(a - b**2/(4*c))*fresnelc(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(8*c**(sympy.S(5)/2)) + sqrt(2)*sqrt(pi)*b**2*cos(a - b**2/(4*c))*fresnels(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(8*c**(sympy.S(5)/2)) + b*cos(a + b*x + c*x**2)/(4*c**2) - x*cos(a + b*x + c*x**2)/(2*c) - sqrt(2)*sqrt(pi)*sin(a - b**2/(4*c))*fresnels(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(4*c**(sympy.S(3)/2)) + sqrt(2)*sqrt(pi)*cos(a - b**2/(4*c))*fresnelc(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(4*c**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x*sin(a + b*x + c*x**2),
        variable=x,
        num_steps=4,
        integral=-sqrt(2)*sqrt(pi)*b*sin(a - b**2/(4*c))*fresnelc(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(4*c**(sympy.S(3)/2)) - sqrt(2)*sqrt(pi)*b*cos(a - b**2/(4*c))*fresnels(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(4*c**(sympy.S(3)/2)) - cos(a + b*x + c*x**2)/(2*c),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x + c*x**2),
        variable=x,
        num_steps=3,
        integral=sqrt(2)*sqrt(pi)*sin(a - b**2/(4*c))*fresnelc(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(2*sqrt(c)) + sqrt(2)*sqrt(pi)*cos(a - b**2/(4*c))*fresnels(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(2*sqrt(c)),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x + c*x**2)/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sin(a + b*x + c*x**2)/x, x),
    ),
    RubiTestSuiteCase(
        integrand=-b*cos(a + b*x + c*x**2)/x + sin(a + b*x + c*x**2)/x**2,
        variable=x,
        num_steps=5,
        integral=-sqrt(2)*sqrt(pi)*sqrt(c)*sin(a - b**2/(4*c))*fresnels(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c))) + sqrt(2)*sqrt(pi)*sqrt(c)*cos(a - b**2/(4*c))*fresnelc(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c))) - sin(a + b*x + c*x**2)/x,
    ),
    RubiTestSuiteCase(
        integrand=x**2*sin(a + b*x - c*x**2),
        variable=x,
        num_steps=8,
        integral=-sqrt(2)*sqrt(pi)*b**2*sin(a + b**2/(4*c))*fresnelc(sqrt(2)*(b - 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(8*c**(sympy.S(5)/2)) + sqrt(2)*sqrt(pi)*b**2*cos(a + b**2/(4*c))*fresnels(sqrt(2)*(b - 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(8*c**(sympy.S(5)/2)) + b*cos(a + b*x - c*x**2)/(4*c**2) + x*cos(a + b*x - c*x**2)/(2*c) + sqrt(2)*sqrt(pi)*sin(a + b**2/(4*c))*fresnels(sqrt(2)*(b - 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(4*c**(sympy.S(3)/2)) + sqrt(2)*sqrt(pi)*cos(a + b**2/(4*c))*fresnelc(sqrt(2)*(b - 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(4*c**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x*sin(a + b*x - c*x**2),
        variable=x,
        num_steps=4,
        integral=-sqrt(2)*sqrt(pi)*b*sin(a + b**2/(4*c))*fresnelc(sqrt(2)*(b - 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(4*c**(sympy.S(3)/2)) + sqrt(2)*sqrt(pi)*b*cos(a + b**2/(4*c))*fresnels(sqrt(2)*(b - 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(4*c**(sympy.S(3)/2)) + cos(a + b*x - c*x**2)/(2*c),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x - c*x**2),
        variable=x,
        num_steps=3,
        integral=-sqrt(2)*sqrt(pi)*sin(a + b**2/(4*c))*fresnelc(sqrt(2)*(b - 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(2*sqrt(c)) + sqrt(2)*sqrt(pi)*cos(a + b**2/(4*c))*fresnels(sqrt(2)*(b - 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(2*sqrt(c)),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x - c*x**2)/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sin(a + b*x - c*x**2)/x, x),
    ),
    RubiTestSuiteCase(
        integrand=-b*cos(a + b*x - c*x**2)/x + sin(a + b*x - c*x**2)/x**2,
        variable=x,
        num_steps=5,
        integral=sqrt(2)*sqrt(pi)*sqrt(c)*sin(a + b**2/(4*c))*fresnels(sqrt(2)*(b - 2*c*x)/(2*sqrt(pi)*sqrt(c))) + sqrt(2)*sqrt(pi)*sqrt(c)*cos(a + b**2/(4*c))*fresnelc(sqrt(2)*(b - 2*c*x)/(2*sqrt(pi)*sqrt(c))) - sin(a + b*x - c*x**2)/x,
    ),
    RubiTestSuiteCase(
        integrand=x**2*sin(x**2 + x + sympy.S(1)/4),
        variable=x,
        num_steps=6,
        integral=-x*cos(x**2 + x + sympy.S(1)/4)/2 + cos(x**2 + x + sympy.S(1)/4)/4 + sqrt(2)*sqrt(pi)*fresnelc(sqrt(2)*(2*x + 1)/(2*sqrt(pi)))/4 + sqrt(2)*sqrt(pi)*fresnels(sqrt(2)*(2*x + 1)/(2*sqrt(pi)))/8,
    ),
    RubiTestSuiteCase(
        integrand=x*sin(x**2 + x + sympy.S(1)/4),
        variable=x,
        num_steps=3,
        integral=-cos(x**2 + x + sympy.S(1)/4)/2 - sqrt(2)*sqrt(pi)*fresnels(sqrt(2)*(2*x + 1)/(2*sqrt(pi)))/4,
    ),
    RubiTestSuiteCase(
        integrand=sin(x**2 + x + sympy.S(1)/4),
        variable=x,
        num_steps=2,
        integral=sqrt(2)*sqrt(pi)*fresnels(sqrt(2)*(2*x + 1)/(2*sqrt(pi)))/2,
    ),
    RubiTestSuiteCase(
        integrand=sin(x**2 + x + sympy.S(1)/4)/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sin(x**2 + x + sympy.S(1)/4)/x, x),
    ),
    RubiTestSuiteCase(
        integrand=sin(x**2 + x + sympy.S(1)/4)/x**2,
        variable=x,
        num_steps=3,
        integral=sympy.Function('Unintegrable')(cos(x**2 + x + sympy.S(1)/4)/x, x) + sqrt(2)*sqrt(pi)*fresnelc(sqrt(2)*(2*x + 1)/(2*sqrt(pi))) - sin(x**2 + x + sympy.S(1)/4)/x,
    ),
    RubiTestSuiteCase(
        integrand=x**2*sin(a + b*x + c*x**2)**2,
        variable=x,
        num_steps=10,
        integral=sqrt(pi)*b**2*sin(2*a - b**2/(2*c))*fresnels((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(16*c**(sympy.S(5)/2)) - sqrt(pi)*b**2*cos(2*a - b**2/(2*c))*fresnelc((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(16*c**(sympy.S(5)/2)) + b*sin(2*a + 2*b*x + 2*c*x**2)/(16*c**2) + x**3/6 - x*sin(2*a + 2*b*x + 2*c*x**2)/(8*c) + sqrt(pi)*sin(2*a - b**2/(2*c))*fresnelc((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(16*c**(sympy.S(3)/2)) + sqrt(pi)*cos(2*a - b**2/(2*c))*fresnels((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(16*c**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x*sin(a + b*x + c*x**2)**2,
        variable=x,
        num_steps=6,
        integral=-sqrt(pi)*b*sin(2*a - b**2/(2*c))*fresnels((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(8*c**(sympy.S(3)/2)) + sqrt(pi)*b*cos(2*a - b**2/(2*c))*fresnelc((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(8*c**(sympy.S(3)/2)) + x**2/4 - sin(2*a + 2*b*x + 2*c*x**2)/(8*c),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x + c*x**2)**2,
        variable=x,
        num_steps=5,
        integral=x/2 + sqrt(pi)*sin(2*a - b**2/(2*c))*fresnels((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(4*sqrt(c)) - sqrt(pi)*cos(2*a - b**2/(2*c))*fresnelc((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(4*sqrt(c)),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x + c*x**2)**2/x,
        variable=x,
        num_steps=2,
        integral=-sympy.Function('Unintegrable')(cos(2*a + 2*b*x + 2*c*x**2)/x, x)/2 + log(x)/2,
    ),
    RubiTestSuiteCase(
        integrand=x**2*sin(a + b*x - c*x**2)**2,
        variable=x,
        num_steps=10,
        integral=sqrt(pi)*b**2*sin(2*a + b**2/(2*c))*fresnels((b - 2*c*x)/(sqrt(pi)*sqrt(c)))/(16*c**(sympy.S(5)/2)) + sqrt(pi)*b**2*cos(2*a + b**2/(2*c))*fresnelc((b - 2*c*x)/(sqrt(pi)*sqrt(c)))/(16*c**(sympy.S(5)/2)) + b*sin(2*a + 2*b*x - 2*c*x**2)/(16*c**2) + x**3/6 + x*sin(2*a + 2*b*x - 2*c*x**2)/(8*c) + sqrt(pi)*sin(2*a + b**2/(2*c))*fresnelc((b - 2*c*x)/(sqrt(pi)*sqrt(c)))/(16*c**(sympy.S(3)/2)) - sqrt(pi)*cos(2*a + b**2/(2*c))*fresnels((b - 2*c*x)/(sqrt(pi)*sqrt(c)))/(16*c**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x*sin(a + b*x - c*x**2)**2,
        variable=x,
        num_steps=6,
        integral=sqrt(pi)*b*sin(2*a + b**2/(2*c))*fresnels((b - 2*c*x)/(sqrt(pi)*sqrt(c)))/(8*c**(sympy.S(3)/2)) + sqrt(pi)*b*cos(2*a + b**2/(2*c))*fresnelc((b - 2*c*x)/(sqrt(pi)*sqrt(c)))/(8*c**(sympy.S(3)/2)) + x**2/4 + sin(2*a + 2*b*x - 2*c*x**2)/(8*c),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x - c*x**2)**2,
        variable=x,
        num_steps=5,
        integral=x/2 + sqrt(pi)*sin(2*a + b**2/(2*c))*fresnels((b - 2*c*x)/(sqrt(pi)*sqrt(c)))/(4*sqrt(c)) + sqrt(pi)*cos(2*a + b**2/(2*c))*fresnelc((b - 2*c*x)/(sqrt(pi)*sqrt(c)))/(4*sqrt(c)),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x - c*x**2)**2/x,
        variable=x,
        num_steps=2,
        integral=-sympy.Function('Unintegrable')(cos(2*a + 2*b*x - 2*c*x**2)/x, x)/2 + log(x)/2,
    ),
    RubiTestSuiteCase(
        integrand=x**2*sin(x**2 + x + sympy.S(1)/4)**2,
        variable=x,
        num_steps=8,
        integral=x**3/6 - x*sin(2*x**2 + 2*x + sympy.S.Half)/8 + sin(2*x**2 + 2*x + sympy.S.Half)/16 - sqrt(pi)*fresnelc((2*x + 1)/sqrt(pi))/16 + sqrt(pi)*fresnels((2*x + 1)/sqrt(pi))/16,
    ),
    RubiTestSuiteCase(
        integrand=x*sin(x**2 + x + sympy.S(1)/4)**2,
        variable=x,
        num_steps=5,
        integral=x**2/4 - sin(2*x**2 + 2*x + sympy.S.Half)/8 + sqrt(pi)*fresnelc((2*x + 1)/sqrt(pi))/8,
    ),
    RubiTestSuiteCase(
        integrand=sin(x**2 + x + sympy.S(1)/4)**2,
        variable=x,
        num_steps=4,
        integral=x/2 - sqrt(pi)*fresnelc((2*x + 1)/sqrt(pi))/4,
    ),
    RubiTestSuiteCase(
        integrand=sin(x**2 + x + sympy.S(1)/4)**2/x,
        variable=x,
        num_steps=2,
        integral=-sympy.Function('Unintegrable')(cos(2*x**2 + 2*x + sympy.S.Half)/x, x)/2 + log(x)/2,
    ),
    RubiTestSuiteCase(
        integrand=sin(x**2 + x + sympy.S(1)/4)**2/x**2,
        variable=x,
        num_steps=5,
        integral=sympy.Function('Unintegrable')(sin(2*x**2 + 2*x + sympy.S.Half)/x, x) + sqrt(pi)*fresnels((2*x + 1)/sqrt(pi)) + cos(2*x**2 + 2*x + sympy.S.Half)/(2*x) - 1/(2*x),
    ),
    RubiTestSuiteCase(
        integrand=(d + e*x)**2*sin(a + b*x + c*x**2),
        variable=x,
        num_steps=8,
        integral=-e*(d + e*x)*cos(a + b*x + c*x**2)/(2*c) - e*(-b*e + 2*c*d)*cos(a + b*x + c*x**2)/(4*c**2) - sqrt(2)*sqrt(pi)*e**2*sin(a - b**2/(4*c))*fresnels(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(4*c**(sympy.S(3)/2)) + sqrt(2)*sqrt(pi)*e**2*cos(a - b**2/(4*c))*fresnelc(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(4*c**(sympy.S(3)/2)) + sqrt(2)*sqrt(pi)*(-b*e + 2*c*d)**2*sin(a - b**2/(4*c))*fresnelc(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(8*c**(sympy.S(5)/2)) + sqrt(2)*sqrt(pi)*(-b*e + 2*c*d)**2*cos(a - b**2/(4*c))*fresnels(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(8*c**(sympy.S(5)/2)),
    ),
    RubiTestSuiteCase(
        integrand=(d + e*x)*sin(a + b*x + c*x**2),
        variable=x,
        num_steps=4,
        integral=-e*cos(a + b*x + c*x**2)/(2*c) + sqrt(2)*sqrt(pi)*(-b*e + 2*c*d)*sin(a - b**2/(4*c))*fresnelc(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(4*c**(sympy.S(3)/2)) + sqrt(2)*sqrt(pi)*(-b*e + 2*c*d)*cos(a - b**2/(4*c))*fresnels(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(4*c**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x + c*x**2),
        variable=x,
        num_steps=3,
        integral=sqrt(2)*sqrt(pi)*sin(a - b**2/(4*c))*fresnelc(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(2*sqrt(c)) + sqrt(2)*sqrt(pi)*cos(a - b**2/(4*c))*fresnels(sqrt(2)*(b + 2*c*x)/(2*sqrt(pi)*sqrt(c)))/(2*sqrt(c)),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x + c*x**2)/(d + e*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sin(a + b*x + c*x**2)/(d + e*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(d + e*x)**2*sin(a + b*x + c*x**2)**2,
        variable=x,
        num_steps=10,
        integral=(d + e*x)**3/(6*e) - e*(d + e*x)*sin(2*a + 2*b*x + 2*c*x**2)/(8*c) - e*(-b*e + 2*c*d)*sin(2*a + 2*b*x + 2*c*x**2)/(16*c**2) + sqrt(pi)*e**2*sin(2*a - b**2/(2*c))*fresnelc((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(16*c**(sympy.S(3)/2)) + sqrt(pi)*e**2*cos(2*a - b**2/(2*c))*fresnels((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(16*c**(sympy.S(3)/2)) + sqrt(pi)*(-b*e + 2*c*d)**2*sin(2*a - b**2/(2*c))*fresnels((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(16*c**(sympy.S(5)/2)) - sqrt(pi)*(-b*e + 2*c*d)**2*cos(2*a - b**2/(2*c))*fresnelc((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(16*c**(sympy.S(5)/2)),
    ),
    RubiTestSuiteCase(
        integrand=(d + e*x)*sin(a + b*x + c*x**2)**2,
        variable=x,
        num_steps=6,
        integral=(d + e*x)**2/(4*e) - e*sin(2*a + 2*b*x + 2*c*x**2)/(8*c) + sqrt(pi)*(-b*e + 2*c*d)*sin(2*a - b**2/(2*c))*fresnels((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(8*c**(sympy.S(3)/2)) - sqrt(pi)*(-b*e + 2*c*d)*cos(2*a - b**2/(2*c))*fresnelc((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(8*c**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x + c*x**2)**2,
        variable=x,
        num_steps=5,
        integral=x/2 + sqrt(pi)*sin(2*a - b**2/(2*c))*fresnels((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(4*sqrt(c)) - sqrt(pi)*cos(2*a - b**2/(2*c))*fresnelc((b + 2*c*x)/(sqrt(pi)*sqrt(c)))/(4*sqrt(c)),
    ),
    RubiTestSuiteCase(
        integrand=sin(a + b*x + c*x**2)**2/(d + e*x),
        variable=x,
        num_steps=2,
        integral=-sympy.Function('Unintegrable')(cos(2*a + 2*b*x + 2*c*x**2)/(d + e*x), x)/2 + log(d + e*x)/(2*e),
    ),
]
