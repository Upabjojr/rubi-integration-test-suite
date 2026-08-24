# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 4 Trig functions/4.7 Miscellaneous/4.7.4 x^m (a+b trig^n)^p.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '4 Trig functions/4.7 Miscellaneous/4.7.4 x^m (a+b trig^n)^p.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d = symbols('a b c d')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=x/(a + b*sin(x)**2),
        variable=x,
        num_steps=9,
        integral=-I*x*log(-b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(2*sqrt(a)*sqrt(a + b)) + I*x*log(-b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(2*sqrt(a)*sqrt(a + b)) - polylog(2, b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)) + polylog(2, b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)),
    ),
    RubiTestSuiteCase(
        integrand=x**2/(a + b*sin(x)**2),
        variable=x,
        num_steps=11,
        integral=-I*x**2*log(-b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(2*sqrt(a)*sqrt(a + b)) + I*x**2*log(-b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(2*sqrt(a)*sqrt(a + b)) - x*polylog(2, b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(2*sqrt(a)*sqrt(a + b)) + x*polylog(2, b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(2*sqrt(a)*sqrt(a + b)) - I*polylog(3, b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)) + I*polylog(3, b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)),
    ),
    RubiTestSuiteCase(
        integrand=x**3/(a + b*sin(x)**2),
        variable=x,
        num_steps=13,
        integral=-I*x**3*log(-b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(2*sqrt(a)*sqrt(a + b)) + I*x**3*log(-b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(2*sqrt(a)*sqrt(a + b)) - 3*x**2*polylog(2, b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)) + 3*x**2*polylog(2, b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)) - 3*I*x*polylog(3, b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)) + 3*I*x*polylog(3, b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)) + 3*polylog(4, b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(8*sqrt(a)*sqrt(a + b)) - 3*polylog(4, b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(8*sqrt(a)*sqrt(a + b)),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*sin(c + d*x)**2)**2,
        variable=x,
        num_steps=12,
        integral=b*x*sin(2*c + 2*d*x)/(2*a*d*(a + b)*(2*a - b*cos(2*c + 2*d*x) + b)) - log(2*a - b*cos(2*c + 2*d*x) + b)/(4*a*d**2*(a + b)) - I*x*(2*a + b)*log(-b*exp(2*I*(c + d*x))/(-2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(4*a**(sympy.S(3)/2)*d*(a + b)**(sympy.S(3)/2)) + I*x*(2*a + b)*log(-b*exp(2*I*(c + d*x))/(2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(4*a**(sympy.S(3)/2)*d*(a + b)**(sympy.S(3)/2)) - (2*a + b)*polylog(2, b*exp(2*I*(c + d*x))/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(8*a**(sympy.S(3)/2)*d**2*(a + b)**(sympy.S(3)/2)) + (2*a + b)*polylog(2, b*exp(2*I*(c + d*x))/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(8*a**(sympy.S(3)/2)*d**2*(a + b)**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x*sqrt(sin(x)**2),
        variable=x,
        num_steps=3,
        integral=-x*sqrt(sin(x)**2)*cot(x) + sqrt(sin(x)**2),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*cos(x)**2),
        variable=x,
        num_steps=9,
        integral=-I*x*log(b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(2*sqrt(a)*sqrt(a + b)) + I*x*log(b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(2*sqrt(a)*sqrt(a + b)) - polylog(2, -b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)) + polylog(2, -b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)),
    ),
    RubiTestSuiteCase(
        integrand=x**2/(a + b*cos(x)**2),
        variable=x,
        num_steps=11,
        integral=-I*x**2*log(b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(2*sqrt(a)*sqrt(a + b)) + I*x**2*log(b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(2*sqrt(a)*sqrt(a + b)) - x*polylog(2, -b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(2*sqrt(a)*sqrt(a + b)) + x*polylog(2, -b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(2*sqrt(a)*sqrt(a + b)) - I*polylog(3, -b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)) + I*polylog(3, -b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)),
    ),
    RubiTestSuiteCase(
        integrand=x**3/(a + b*cos(x)**2),
        variable=x,
        num_steps=13,
        integral=-I*x**3*log(b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(2*sqrt(a)*sqrt(a + b)) + I*x**3*log(b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(2*sqrt(a)*sqrt(a + b)) - 3*x**2*polylog(2, -b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)) + 3*x**2*polylog(2, -b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)) - 3*I*x*polylog(3, -b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)) + 3*I*x*polylog(3, -b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(4*sqrt(a)*sqrt(a + b)) + 3*polylog(4, -b*exp(2*I*x)/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(8*sqrt(a)*sqrt(a + b)) - 3*polylog(4, -b*exp(2*I*x)/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(8*sqrt(a)*sqrt(a + b)),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*cos(c + d*x)**2)**2,
        variable=x,
        num_steps=12,
        integral=-b*x*sin(2*c + 2*d*x)/(2*a*d*(a + b)*(2*a + b*cos(2*c + 2*d*x) + b)) - log(2*a + b*cos(2*c + 2*d*x) + b)/(4*a*d**2*(a + b)) - I*x*(2*a + b)*log(b*exp(2*I*(c + d*x))/(-2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(4*a**(sympy.S(3)/2)*d*(a + b)**(sympy.S(3)/2)) + I*x*(2*a + b)*log(b*exp(2*I*(c + d*x))/(2*sqrt(a)*sqrt(a + b) + 2*a + b) + 1)/(4*a**(sympy.S(3)/2)*d*(a + b)**(sympy.S(3)/2)) - (2*a + b)*polylog(2, -b*exp(2*I*(c + d*x))/(-2*sqrt(a)*sqrt(a + b) + 2*a + b))/(8*a**(sympy.S(3)/2)*d**2*(a + b)**(sympy.S(3)/2)) + (2*a + b)*polylog(2, -b*exp(2*I*(c + d*x))/(2*sqrt(a)*sqrt(a + b) + 2*a + b))/(8*a**(sympy.S(3)/2)*d**2*(a + b)**(sympy.S(3)/2)),
    ),
]
