# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 4 Trig functions/4.3 Tangent/4.3.11 (e x)^m (a+b tan(c+d x^n))^p.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '4 Trig functions/4.3 Tangent/4.3.11 (e x)^m (a+b tan(c+d x^n))^p.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d = symbols('a b c d')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=x**3*(a + b*tan(c + d*x**2)),
        variable=x,
        num_steps=7,
        integral=a*x**4/4 + I*b*x**4/4 - b*x**2*log(exp(2*I*(c + d*x**2)) + 1)/(2*d) + I*b*polylog(2, -exp(2*I*(c + d*x**2)))/(4*d**2),
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*tan(c + d*x**2)),
        variable=x,
        num_steps=2,
        integral=a*x**3/3 + b*sympy.Function('Unintegrable')(x**2*tan(c + d*x**2), x),
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*tan(c + d*x**2)),
        variable=x,
        num_steps=4,
        integral=a*x**2/2 - b*log(cos(c + d*x**2))/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=a + b*tan(c + d*x**2),
        variable=x,
        num_steps=1,
        integral=a*x + b*sympy.Function('Unintegrable')(tan(c + d*x**2), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*x**2))/x,
        variable=x,
        num_steps=2,
        integral=a*log(x) + b*sympy.Function('Unintegrable')(tan(c + d*x**2)/x, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*x**2))/x**2,
        variable=x,
        num_steps=2,
        integral=-a/x + b*sympy.Function('Unintegrable')(tan(c + d*x**2)/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**3*(a + b*tan(c + d*x**2))**2,
        variable=x,
        num_steps=10,
        integral=a**2*x**4/4 + I*a*b*x**4/2 - a*b*x**2*log(exp(2*I*(c + d*x**2)) + 1)/d + I*a*b*polylog(2, -exp(2*I*(c + d*x**2)))/(2*d**2) - b**2*x**4/4 + b**2*x**2*tan(c + d*x**2)/(2*d) + b**2*log(cos(c + d*x**2))/(2*d**2),
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*tan(c + d*x**2))**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(x**2*(a + b*tan(c + d*x**2))**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*tan(c + d*x**2))**2,
        variable=x,
        num_steps=3,
        integral=-a*b*log(cos(c + d*x**2))/d + b**2*tan(c + d*x**2)/(2*d) + x**2*(a**2 - b**2)/2,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*x**2))**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(c + d*x**2))**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*x**2))**2/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(c + d*x**2))**2/x, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*x**2))**2/x**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(c + d*x**2))**2/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**3/(a + b*tan(c + d*x**2)),
        variable=x,
        num_steps=5,
        integral=b*x**2*log(1 + (a**2 + b**2)*exp(2*I*(c + d*x**2))/(a + I*b)**2)/(d*(2*a**2 + 2*b**2)) - I*b*polylog(2, -(a**2 + b**2)*exp(2*I*(c + d*x**2))/(a + I*b)**2)/(d**2*(4*a**2 + 4*b**2)) + x**4/(4*a + 4*I*b),
    ),
    RubiTestSuiteCase(
        integrand=x**2/(a + b*tan(c + d*x**2)),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(x**2/(a + b*tan(c + d*x**2)), x),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*tan(c + d*x**2)),
        variable=x,
        num_steps=3,
        integral=a*x**2/(2*a**2 + 2*b**2) + b*log(a*cos(c + d*x**2) + b*sin(c + d*x**2))/(d*(2*a**2 + 2*b**2)),
    ),
    RubiTestSuiteCase(
        integrand=1/(a + b*tan(c + d*x**2)),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(a + b*tan(c + d*x**2)), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x*(a + b*tan(c + d*x**2))),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x*(a + b*tan(c + d*x**2))), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x**2*(a + b*tan(c + d*x**2))),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**2*(a + b*tan(c + d*x**2))), x),
    ),
    RubiTestSuiteCase(
        integrand=x**3/(a + b*tan(c + d*x**2))**2,
        variable=x,
        num_steps=6,
        integral=-I*a*b*polylog(2, -(a**2 + b**2)*exp(2*I*(c + d*x**2))/(a + I*b)**2)/(2*d**2*(a**2 + b**2)**2) - b*x**2/(d*(a + b*tan(c + d*x**2))*(2*a**2 + 2*b**2)) + b*(2*a*d*x**2 + b)*log(1 + (a**2 + b**2)*exp(2*I*(c + d*x**2))/(a + I*b)**2)/(2*d**2*(a**2 + b**2)**2) - x**4/(4*a**2 + 4*b**2) + (2*a*d*x**2 + b)**2/(8*a*d**2*(a + I*b)*(a**2 + b**2)),
    ),
    RubiTestSuiteCase(
        integrand=x**2/(a + b*tan(c + d*x**2))**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(x**2/(a + b*tan(c + d*x**2))**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*tan(c + d*x**2))**2,
        variable=x,
        num_steps=4,
        integral=a*b*log(a*cos(c + d*x**2) + b*sin(c + d*x**2))/(d*(a**2 + b**2)**2) - b/(d*(a + b*tan(c + d*x**2))*(2*a**2 + 2*b**2)) + x**2*(a**2 - b**2)/(2*(a**2 + b**2)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*x**2))**(-2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(c + d*x**2))**(-2), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x*(a + b*tan(c + d*x**2))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x*(a + b*tan(c + d*x**2))**2), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x**2*(a + b*tan(c + d*x**2))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**2*(a + b*tan(c + d*x**2))**2), x),
    ),
    RubiTestSuiteCase(
        integrand=x**3*(a + b*tan(c + d*sqrt(x))),
        variable=x,
        num_steps=13,
        integral=a*x**4/4 + I*b*x**4/4 - 2*b*x**(sympy.S(7)/2)*log(exp(2*I*(c + d*sqrt(x))) + 1)/d + 7*I*b*x**3*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**2 - 21*b*x**(sympy.S(5)/2)*polylog(3, -exp(2*I*(c + d*sqrt(x))))/d**3 - 105*I*b*x**2*polylog(4, -exp(2*I*(c + d*sqrt(x))))/(2*d**4) + 105*b*x**(sympy.S(3)/2)*polylog(5, -exp(2*I*(c + d*sqrt(x))))/d**5 + 315*I*b*x*polylog(6, -exp(2*I*(c + d*sqrt(x))))/(2*d**6) - 315*b*sqrt(x)*polylog(7, -exp(2*I*(c + d*sqrt(x))))/(2*d**7) - 315*I*b*polylog(8, -exp(2*I*(c + d*sqrt(x))))/(4*d**8),
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*tan(c + d*sqrt(x))),
        variable=x,
        num_steps=11,
        integral=a*x**3/3 + I*b*x**3/3 - 2*b*x**(sympy.S(5)/2)*log(exp(2*I*(c + d*sqrt(x))) + 1)/d + 5*I*b*x**2*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**2 - 10*b*x**(sympy.S(3)/2)*polylog(3, -exp(2*I*(c + d*sqrt(x))))/d**3 - 15*I*b*x*polylog(4, -exp(2*I*(c + d*sqrt(x))))/d**4 + 15*b*sqrt(x)*polylog(5, -exp(2*I*(c + d*sqrt(x))))/d**5 + 15*I*b*polylog(6, -exp(2*I*(c + d*sqrt(x))))/(2*d**6),
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*tan(c + d*sqrt(x))),
        variable=x,
        num_steps=9,
        integral=a*x**2/2 + I*b*x**2/2 - 2*b*x**(sympy.S(3)/2)*log(exp(2*I*(c + d*sqrt(x))) + 1)/d + 3*I*b*x*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**2 - 3*b*sqrt(x)*polylog(3, -exp(2*I*(c + d*sqrt(x))))/d**3 - 3*I*b*polylog(4, -exp(2*I*(c + d*sqrt(x))))/(2*d**4),
    ),
    RubiTestSuiteCase(
        integrand=a + b*tan(c + d*sqrt(x)),
        variable=x,
        num_steps=6,
        integral=a*x + I*b*x - 2*b*sqrt(x)*log(exp(2*I*(c + d*sqrt(x))) + 1)/d + I*b*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**2,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*sqrt(x)))/x,
        variable=x,
        num_steps=2,
        integral=a*log(x) + b*sympy.Function('Unintegrable')(tan(c + d*sqrt(x))/x, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*sqrt(x)))/x**2,
        variable=x,
        num_steps=2,
        integral=-a/x + b*sympy.Function('Unintegrable')(tan(c + d*sqrt(x))/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*tan(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=20,
        integral=a**2*x**3/3 + 2*I*a*b*x**3/3 - 4*a*b*x**(sympy.S(5)/2)*log(exp(2*I*(c + d*sqrt(x))) + 1)/d + 10*I*a*b*x**2*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**2 - 20*a*b*x**(sympy.S(3)/2)*polylog(3, -exp(2*I*(c + d*sqrt(x))))/d**3 - 30*I*a*b*x*polylog(4, -exp(2*I*(c + d*sqrt(x))))/d**4 + 30*a*b*sqrt(x)*polylog(5, -exp(2*I*(c + d*sqrt(x))))/d**5 + 15*I*a*b*polylog(6, -exp(2*I*(c + d*sqrt(x))))/d**6 - b**2*x**3/3 + 2*b**2*x**(sympy.S(5)/2)*tan(c + d*sqrt(x))/d - 2*I*b**2*x**(sympy.S(5)/2)/d + 10*b**2*x**2*log(exp(2*I*(c + d*sqrt(x))) + 1)/d**2 - 20*I*b**2*x**(sympy.S(3)/2)*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**3 + 30*b**2*x*polylog(3, -exp(2*I*(c + d*sqrt(x))))/d**4 + 30*I*b**2*sqrt(x)*polylog(4, -exp(2*I*(c + d*sqrt(x))))/d**5 - 15*b**2*polylog(5, -exp(2*I*(c + d*sqrt(x))))/d**6,
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*tan(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=16,
        integral=a**2*x**2/2 + I*a*b*x**2 - 4*a*b*x**(sympy.S(3)/2)*log(exp(2*I*(c + d*sqrt(x))) + 1)/d + 6*I*a*b*x*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**2 - 6*a*b*sqrt(x)*polylog(3, -exp(2*I*(c + d*sqrt(x))))/d**3 - 3*I*a*b*polylog(4, -exp(2*I*(c + d*sqrt(x))))/d**4 - b**2*x**2/2 + 2*b**2*x**(sympy.S(3)/2)*tan(c + d*sqrt(x))/d - 2*I*b**2*x**(sympy.S(3)/2)/d + 6*b**2*x*log(exp(2*I*(c + d*sqrt(x))) + 1)/d**2 - 6*I*b**2*sqrt(x)*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**3 + 3*b**2*polylog(3, -exp(2*I*(c + d*sqrt(x))))/d**4,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=10,
        integral=a**2*x + 2*I*a*b*x - 4*a*b*sqrt(x)*log(exp(2*I*(c + d*sqrt(x))) + 1)/d + 2*I*a*b*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**2 - b**2*x + 2*b**2*sqrt(x)*tan(c + d*sqrt(x))/d + 2*b**2*log(cos(c + d*sqrt(x)))/d**2,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*sqrt(x)))**2/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(c + d*sqrt(x)))**2/x, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*sqrt(x)))**2/x**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(c + d*sqrt(x)))**2/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**3/(a + b*tan(c + d*sqrt(x))),
        variable=x,
        num_steps=11,
        integral=2*b*x**(sympy.S(7)/2)*log(1 + (a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d*(a**2 + b**2)) - 7*I*b*x**3*polylog(2, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**2*(a**2 + b**2)) + 21*b*x**(sympy.S(5)/2)*polylog(3, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**3*(a**2 + b**2)) + 105*I*b*x**2*polylog(4, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**4*(2*a**2 + 2*b**2)) - 105*b*x**(sympy.S(3)/2)*polylog(5, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**5*(a**2 + b**2)) - 315*I*b*x*polylog(6, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**6*(2*a**2 + 2*b**2)) + 315*b*sqrt(x)*polylog(7, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**7*(2*a**2 + 2*b**2)) + 315*I*b*polylog(8, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**8*(4*a**2 + 4*b**2)) + x**4/(4*a + 4*I*b),
    ),
    RubiTestSuiteCase(
        integrand=x**2/(a + b*tan(c + d*sqrt(x))),
        variable=x,
        num_steps=9,
        integral=2*b*x**(sympy.S(5)/2)*log(1 + (a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d*(a**2 + b**2)) - 5*I*b*x**2*polylog(2, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**2*(a**2 + b**2)) + 10*b*x**(sympy.S(3)/2)*polylog(3, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**3*(a**2 + b**2)) + 15*I*b*x*polylog(4, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**4*(a**2 + b**2)) - 15*b*sqrt(x)*polylog(5, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**5*(a**2 + b**2)) - 15*I*b*polylog(6, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**6*(2*a**2 + 2*b**2)) + x**3/(3*a + 3*I*b),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*tan(c + d*sqrt(x))),
        variable=x,
        num_steps=7,
        integral=2*b*x**(sympy.S(3)/2)*log(1 + (a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d*(a**2 + b**2)) - 3*I*b*x*polylog(2, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**2*(a**2 + b**2)) + 3*b*sqrt(x)*polylog(3, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**3*(a**2 + b**2)) + 3*I*b*polylog(4, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**4*(2*a**2 + 2*b**2)) + x**2/(2*a + 2*I*b),
    ),
    RubiTestSuiteCase(
        integrand=1/(a + b*tan(c + d*sqrt(x))),
        variable=x,
        num_steps=5,
        integral=2*b*sqrt(x)*log(1 + (a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d*(a**2 + b**2)) - I*b*polylog(2, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**2*(a**2 + b**2)) + x/(a + I*b),
    ),
    RubiTestSuiteCase(
        integrand=1/(x*(a + b*tan(c + d*sqrt(x)))),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x*(a + b*tan(c + d*sqrt(x)))), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x**2*(a + b*tan(c + d*sqrt(x)))),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**2*(a + b*tan(c + d*sqrt(x)))), x),
    ),
    RubiTestSuiteCase(
        integrand=x**2/(a + b*tan(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=28,
        integral=-4*b**2*x**3/(3*(a**2 + b**2)**2) - 4*I*b**2*x**(sympy.S(5)/2)*log((a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b) + 1)/(d*(a**2 + b**2)**2) - 4*I*b**2*x**(sympy.S(5)/2)/(d*(a**2 + b**2)**2) + 4*b**2*x**(sympy.S(5)/2)/(d*(a + I*b)*(I*a + b)**2*(I*a - b + (I*a + b)*exp(2*I*(c + d*sqrt(x))))) + 10*b**2*x**2*log((a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b) + 1)/(d**2*(a**2 + b**2)**2) - 10*b**2*x**2*polylog(2, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**2*(a**2 + b**2)**2) - 20*I*b**2*x**(sympy.S(3)/2)*polylog(2, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**3*(a**2 + b**2)**2) - 20*I*b**2*x**(sympy.S(3)/2)*polylog(3, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**3*(a**2 + b**2)**2) + 30*b**2*x*polylog(3, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**4*(a**2 + b**2)**2) + 30*b**2*x*polylog(4, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**4*(a**2 + b**2)**2) + 30*I*b**2*sqrt(x)*polylog(4, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**5*(a**2 + b**2)**2) + 30*I*b**2*sqrt(x)*polylog(5, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**5*(a**2 + b**2)**2) - 15*b**2*polylog(5, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**6*(a**2 + b**2)**2) - 15*b**2*polylog(6, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**6*(a**2 + b**2)**2) + 4*b*x**3/((a - I*b)**2*(3*I*a - 3*b)) + 4*b*x**(sympy.S(5)/2)*log((a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b) + 1)/(d*(a - I*b)**2*(a + I*b)) + 10*b*x**2*polylog(2, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**2*(a - I*b)**2*(I*a - b)) + 20*b*x**(sympy.S(3)/2)*polylog(3, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**3*(a - I*b)**2*(a + I*b)) - 30*b*x*polylog(4, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**4*(a - I*b)**2*(I*a - b)) - 30*b*sqrt(x)*polylog(5, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**5*(a - I*b)**2*(a + I*b)) + 15*b*polylog(6, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**6*(a - I*b)**2*(I*a - b)) + x**3/(3*(a - I*b)**2),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*tan(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=22,
        integral=-2*b**2*x**2/(a**2 + b**2)**2 - 4*I*b**2*x**(sympy.S(3)/2)*log((a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b) + 1)/(d*(a**2 + b**2)**2) - 4*I*b**2*x**(sympy.S(3)/2)/(d*(a**2 + b**2)**2) + 4*b**2*x**(sympy.S(3)/2)/(d*(a + I*b)*(I*a + b)**2*(I*a - b + (I*a + b)*exp(2*I*(c + d*sqrt(x))))) + 6*b**2*x*log((a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b) + 1)/(d**2*(a**2 + b**2)**2) - 6*b**2*x*polylog(2, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**2*(a**2 + b**2)**2) - 6*I*b**2*sqrt(x)*polylog(2, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**3*(a**2 + b**2)**2) - 6*I*b**2*sqrt(x)*polylog(3, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**3*(a**2 + b**2)**2) + 3*b**2*polylog(3, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**4*(a**2 + b**2)**2) + 3*b**2*polylog(4, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**4*(a**2 + b**2)**2) + 2*b*x**2/((a - I*b)**2*(I*a - b)) + 4*b*x**(sympy.S(3)/2)*log((a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b) + 1)/(d*(a - I*b)**2*(a + I*b)) + 6*b*x*polylog(2, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**2*(a - I*b)**2*(I*a - b)) + 6*b*sqrt(x)*polylog(3, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**3*(a - I*b)**2*(a + I*b)) - 3*b*polylog(4, -(a - I*b)*exp(2*I*(c + d*sqrt(x)))/(a + I*b))/(d**4*(a - I*b)**2*(I*a - b)) + x**2/(2*(a - I*b)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*sqrt(x)))**(-2),
        variable=x,
        num_steps=6,
        integral=-2*I*a*b*polylog(2, -(a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**2*(a**2 + b**2)**2) - 2*b*sqrt(x)/(d*(a + b*tan(c + d*sqrt(x)))*(a**2 + b**2)) + 2*b*(2*a*d*sqrt(x) + b)*log(1 + (a**2 + b**2)*exp(2*I*(c + d*sqrt(x)))/(a + I*b)**2)/(d**2*(a**2 + b**2)**2) - x/(a**2 + b**2) + (2*a*d*sqrt(x) + b)**2/(2*a*d**2*(a + I*b)*(a**2 + b**2)),
    ),
    RubiTestSuiteCase(
        integrand=1/(x*(a + b*tan(c + d*sqrt(x)))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x*(a + b*tan(c + d*sqrt(x)))**2), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x**2*(a + b*tan(c + d*sqrt(x)))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**2*(a + b*tan(c + d*sqrt(x)))**2), x),
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*tan(c + d*x**(sympy.S(1)/3))),
        variable=x,
        num_steps=14,
        integral=a*x**3/3 + I*b*x**3/3 - 3*b*x**(sympy.S(8)/3)*log(exp(2*I*(c + d*x**(sympy.S(1)/3))) + 1)/d + 12*I*b*x**(sympy.S(7)/3)*polylog(2, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**2 - 42*b*x**2*polylog(3, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**3 - 126*I*b*x**(sympy.S(5)/3)*polylog(4, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**4 + 315*b*x**(sympy.S(4)/3)*polylog(5, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**5 + 630*I*b*x*polylog(6, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**6 - 945*b*x**(sympy.S(2)/3)*polylog(7, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**7 - 945*I*b*x**(sympy.S(1)/3)*polylog(8, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**8 + 945*b*polylog(9, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/(2*d**9),
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*tan(c + d*x**(sympy.S(1)/3))),
        variable=x,
        num_steps=11,
        integral=a*x**2/2 + I*b*x**2/2 - 3*b*x**(sympy.S(5)/3)*log(exp(2*I*(c + d*x**(sympy.S(1)/3))) + 1)/d + 15*I*b*x**(sympy.S(4)/3)*polylog(2, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/(2*d**2) - 15*b*x*polylog(3, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**3 - 45*I*b*x**(sympy.S(2)/3)*polylog(4, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/(2*d**4) + 45*b*x**(sympy.S(1)/3)*polylog(5, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/(2*d**5) + 45*I*b*polylog(6, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/(4*d**6),
    ),
    RubiTestSuiteCase(
        integrand=a + b*tan(c + d*x**(sympy.S(1)/3)),
        variable=x,
        num_steps=7,
        integral=a*x + I*b*x - 3*b*x**(sympy.S(2)/3)*log(exp(2*I*(c + d*x**(sympy.S(1)/3))) + 1)/d + 3*I*b*x**(sympy.S(1)/3)*polylog(2, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**2 - 3*b*polylog(3, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/(2*d**3),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*x**(sympy.S(1)/3)))/x,
        variable=x,
        num_steps=2,
        integral=a*log(x) + b*sympy.Function('Unintegrable')(tan(c + d*x**(sympy.S(1)/3))/x, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*x**(sympy.S(1)/3)))/x**2,
        variable=x,
        num_steps=2,
        integral=-a/x + b*sympy.Function('Unintegrable')(tan(c + d*x**(sympy.S(1)/3))/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*tan(c + d*x**(sympy.S(1)/3)))**2,
        variable=x,
        num_steps=26,
        integral=a**2*x**3/3 + 2*I*a*b*x**3/3 - 6*a*b*x**(sympy.S(8)/3)*log(exp(2*I*(c + d*x**(sympy.S(1)/3))) + 1)/d + 24*I*a*b*x**(sympy.S(7)/3)*polylog(2, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**2 - 84*a*b*x**2*polylog(3, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**3 - 252*I*a*b*x**(sympy.S(5)/3)*polylog(4, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**4 + 630*a*b*x**(sympy.S(4)/3)*polylog(5, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**5 + 1260*I*a*b*x*polylog(6, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**6 - 1890*a*b*x**(sympy.S(2)/3)*polylog(7, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**7 - 1890*I*a*b*x**(sympy.S(1)/3)*polylog(8, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**8 + 945*a*b*polylog(9, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**9 - b**2*x**3/3 + 3*b**2*x**(sympy.S(8)/3)*tan(c + d*x**(sympy.S(1)/3))/d - 3*I*b**2*x**(sympy.S(8)/3)/d + 24*b**2*x**(sympy.S(7)/3)*log(exp(2*I*(c + d*x**(sympy.S(1)/3))) + 1)/d**2 - 84*I*b**2*x**2*polylog(2, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**3 + 252*b**2*x**(sympy.S(5)/3)*polylog(3, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**4 + 630*I*b**2*x**(sympy.S(4)/3)*polylog(4, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**5 - 1260*b**2*x*polylog(5, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**6 - 1890*I*b**2*x**(sympy.S(2)/3)*polylog(6, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**7 + 1890*b**2*x**(sympy.S(1)/3)*polylog(7, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**8 + 945*I*b**2*polylog(8, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**9,
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*tan(c + d*x**(sympy.S(1)/3)))**2,
        variable=x,
        num_steps=20,
        integral=a**2*x**2/2 + I*a*b*x**2 - 6*a*b*x**(sympy.S(5)/3)*log(exp(2*I*(c + d*x**(sympy.S(1)/3))) + 1)/d + 15*I*a*b*x**(sympy.S(4)/3)*polylog(2, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**2 - 30*a*b*x*polylog(3, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**3 - 45*I*a*b*x**(sympy.S(2)/3)*polylog(4, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**4 + 45*a*b*x**(sympy.S(1)/3)*polylog(5, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**5 + 45*I*a*b*polylog(6, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/(2*d**6) - b**2*x**2/2 + 3*b**2*x**(sympy.S(5)/3)*tan(c + d*x**(sympy.S(1)/3))/d - 3*I*b**2*x**(sympy.S(5)/3)/d + 15*b**2*x**(sympy.S(4)/3)*log(exp(2*I*(c + d*x**(sympy.S(1)/3))) + 1)/d**2 - 30*I*b**2*x*polylog(2, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**3 + 45*b**2*x**(sympy.S(2)/3)*polylog(3, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**4 + 45*I*b**2*x**(sympy.S(1)/3)*polylog(4, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**5 - 45*b**2*polylog(5, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/(2*d**6),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*x**(sympy.S(1)/3)))**2,
        variable=x,
        num_steps=14,
        integral=a**2*x + 2*I*a*b*x - 6*a*b*x**(sympy.S(2)/3)*log(exp(2*I*(c + d*x**(sympy.S(1)/3))) + 1)/d + 6*I*a*b*x**(sympy.S(1)/3)*polylog(2, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**2 - 3*a*b*polylog(3, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**3 - b**2*x + 3*b**2*x**(sympy.S(2)/3)*tan(c + d*x**(sympy.S(1)/3))/d - 3*I*b**2*x**(sympy.S(2)/3)/d + 6*b**2*x**(sympy.S(1)/3)*log(exp(2*I*(c + d*x**(sympy.S(1)/3))) + 1)/d**2 - 3*I*b**2*polylog(2, -exp(2*I*(c + d*x**(sympy.S(1)/3))))/d**3,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*x**(sympy.S(1)/3)))**2/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(c + d*x**(sympy.S(1)/3)))**2/x, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*x**(sympy.S(1)/3)))**2/x**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(c + d*x**(sympy.S(1)/3)))**2/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**2/(a + b*tan(c + d*x**(sympy.S(1)/3))),
        variable=x,
        num_steps=12,
        integral=3*b*x**(sympy.S(8)/3)*log(1 + (a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d*(a**2 + b**2)) - 12*I*b*x**(sympy.S(7)/3)*polylog(2, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**2*(a**2 + b**2)) + 42*b*x**2*polylog(3, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**3*(a**2 + b**2)) + 126*I*b*x**(sympy.S(5)/3)*polylog(4, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**4*(a**2 + b**2)) - 315*b*x**(sympy.S(4)/3)*polylog(5, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**5*(a**2 + b**2)) - 630*I*b*x*polylog(6, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**6*(a**2 + b**2)) + 945*b*x**(sympy.S(2)/3)*polylog(7, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**7*(a**2 + b**2)) + 945*I*b*x**(sympy.S(1)/3)*polylog(8, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**8*(a**2 + b**2)) - 945*b*polylog(9, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**9*(2*a**2 + 2*b**2)) + x**3/(3*a + 3*I*b),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*tan(c + d*x**(sympy.S(1)/3))),
        variable=x,
        num_steps=9,
        integral=3*b*x**(sympy.S(5)/3)*log(1 + (a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d*(a**2 + b**2)) - 15*I*b*x**(sympy.S(4)/3)*polylog(2, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**2*(2*a**2 + 2*b**2)) + 15*b*x*polylog(3, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**3*(a**2 + b**2)) + 45*I*b*x**(sympy.S(2)/3)*polylog(4, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**4*(2*a**2 + 2*b**2)) - 45*b*x**(sympy.S(1)/3)*polylog(5, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**5*(2*a**2 + 2*b**2)) - 45*I*b*polylog(6, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**6*(4*a**2 + 4*b**2)) + x**2/(2*a + 2*I*b),
    ),
    RubiTestSuiteCase(
        integrand=1/(a + b*tan(c + d*x**(sympy.S(1)/3))),
        variable=x,
        num_steps=6,
        integral=3*b*x**(sympy.S(2)/3)*log(1 + (a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d*(a**2 + b**2)) - 3*I*b*x**(sympy.S(1)/3)*polylog(2, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**2*(a**2 + b**2)) + 3*b*polylog(3, -(a**2 + b**2)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b)**2)/(d**3*(2*a**2 + 2*b**2)) + x/(a + I*b),
    ),
    RubiTestSuiteCase(
        integrand=1/(x*(a + b*tan(c + d*x**(sympy.S(1)/3)))),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x*(a + b*tan(c + d*x**(sympy.S(1)/3)))), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x**2*(a + b*tan(c + d*x**(sympy.S(1)/3)))),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**2*(a + b*tan(c + d*x**(sympy.S(1)/3)))), x),
    ),
    RubiTestSuiteCase(
        integrand=x**2/(a + b*tan(c + d*x**(sympy.S(1)/3)))**2,
        variable=x,
        num_steps=37,
        integral=-4*b**2*x**3/(3*(a**2 + b**2)**2) - 6*I*b**2*x**(sympy.S(8)/3)*log((a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b) + 1)/(d*(a**2 + b**2)**2) - 6*I*b**2*x**(sympy.S(8)/3)/(d*(a**2 + b**2)**2) + 6*b**2*x**(sympy.S(8)/3)/(d*(a + I*b)*(I*a + b)**2*(I*a - b + (I*a + b)*exp(2*I*(c + d*x**(sympy.S(1)/3))))) + 24*b**2*x**(sympy.S(7)/3)*log((a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b) + 1)/(d**2*(a**2 + b**2)**2) - 24*b**2*x**(sympy.S(7)/3)*polylog(2, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**2*(a**2 + b**2)**2) - 84*I*b**2*x**2*polylog(2, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**3*(a**2 + b**2)**2) - 84*I*b**2*x**2*polylog(3, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**3*(a**2 + b**2)**2) + 252*b**2*x**(sympy.S(5)/3)*polylog(3, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**4*(a**2 + b**2)**2) + 252*b**2*x**(sympy.S(5)/3)*polylog(4, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**4*(a**2 + b**2)**2) + 630*I*b**2*x**(sympy.S(4)/3)*polylog(4, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**5*(a**2 + b**2)**2) + 630*I*b**2*x**(sympy.S(4)/3)*polylog(5, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**5*(a**2 + b**2)**2) - 1260*b**2*x*polylog(5, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**6*(a**2 + b**2)**2) - 1260*b**2*x*polylog(6, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**6*(a**2 + b**2)**2) - 1890*I*b**2*x**(sympy.S(2)/3)*polylog(6, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**7*(a**2 + b**2)**2) - 1890*I*b**2*x**(sympy.S(2)/3)*polylog(7, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**7*(a**2 + b**2)**2) + 1890*b**2*x**(sympy.S(1)/3)*polylog(7, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**8*(a**2 + b**2)**2) + 1890*b**2*x**(sympy.S(1)/3)*polylog(8, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**8*(a**2 + b**2)**2) + 945*I*b**2*polylog(8, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**9*(a**2 + b**2)**2) + 945*I*b**2*polylog(9, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**9*(a**2 + b**2)**2) + 4*b*x**3/((a - I*b)**2*(3*I*a - 3*b)) + 6*b*x**(sympy.S(8)/3)*log((a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b) + 1)/(d*(a - I*b)**2*(a + I*b)) + 24*b*x**(sympy.S(7)/3)*polylog(2, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**2*(a - I*b)**2*(I*a - b)) + 84*b*x**2*polylog(3, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**3*(a - I*b)**2*(a + I*b)) - 252*b*x**(sympy.S(5)/3)*polylog(4, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**4*(a - I*b)**2*(I*a - b)) - 630*b*x**(sympy.S(4)/3)*polylog(5, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**5*(a - I*b)**2*(a + I*b)) + 1260*b*x*polylog(6, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**6*(a - I*b)**2*(I*a - b)) + 1890*b*x**(sympy.S(2)/3)*polylog(7, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**7*(a - I*b)**2*(a + I*b)) - 1890*b*x**(sympy.S(1)/3)*polylog(8, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**8*(a - I*b)**2*(I*a - b)) - 945*b*polylog(9, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**9*(a - I*b)**2*(a + I*b)) + x**3/(3*(a - I*b)**2),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*tan(c + d*x**(sympy.S(1)/3)))**2,
        variable=x,
        num_steps=28,
        integral=-2*b**2*x**2/(a**2 + b**2)**2 - 6*I*b**2*x**(sympy.S(5)/3)*log((a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b) + 1)/(d*(a**2 + b**2)**2) - 6*I*b**2*x**(sympy.S(5)/3)/(d*(a**2 + b**2)**2) + 6*b**2*x**(sympy.S(5)/3)/(d*(a + I*b)*(I*a + b)**2*(I*a - b + (I*a + b)*exp(2*I*(c + d*x**(sympy.S(1)/3))))) + 15*b**2*x**(sympy.S(4)/3)*log((a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b) + 1)/(d**2*(a**2 + b**2)**2) - 15*b**2*x**(sympy.S(4)/3)*polylog(2, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**2*(a**2 + b**2)**2) - 30*I*b**2*x*polylog(2, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**3*(a**2 + b**2)**2) - 30*I*b**2*x*polylog(3, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**3*(a**2 + b**2)**2) + 45*b**2*x**(sympy.S(2)/3)*polylog(3, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**4*(a**2 + b**2)**2) + 45*b**2*x**(sympy.S(2)/3)*polylog(4, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**4*(a**2 + b**2)**2) + 45*I*b**2*x**(sympy.S(1)/3)*polylog(4, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**5*(a**2 + b**2)**2) + 45*I*b**2*x**(sympy.S(1)/3)*polylog(5, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**5*(a**2 + b**2)**2) - 45*b**2*polylog(5, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(2*d**6*(a**2 + b**2)**2) - 45*b**2*polylog(6, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(2*d**6*(a**2 + b**2)**2) + 2*b*x**2/((a - I*b)**2*(I*a - b)) + 6*b*x**(sympy.S(5)/3)*log((a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b) + 1)/(d*(a - I*b)**2*(a + I*b)) + 15*b*x**(sympy.S(4)/3)*polylog(2, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**2*(a - I*b)**2*(I*a - b)) + 30*b*x*polylog(3, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**3*(a - I*b)**2*(a + I*b)) - 45*b*x**(sympy.S(2)/3)*polylog(4, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**4*(a - I*b)**2*(I*a - b)) - 45*b*x**(sympy.S(1)/3)*polylog(5, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**5*(a - I*b)**2*(a + I*b)) + 45*b*polylog(6, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**6*(a - I*b)**2*(2*I*a - 2*b)) + x**2/(2*(a - I*b)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(c + d*x**(sympy.S(1)/3)))**(-2),
        variable=x,
        num_steps=19,
        integral=-4*b**2*x/(a**2 + b**2)**2 - 6*I*b**2*x**(sympy.S(2)/3)*log((a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b) + 1)/(d*(a**2 + b**2)**2) - 6*I*b**2*x**(sympy.S(2)/3)/(d*(a**2 + b**2)**2) + 6*b**2*x**(sympy.S(2)/3)/(d*(a + I*b)*(I*a + b)**2*(I*a - b + (I*a + b)*exp(2*I*(c + d*x**(sympy.S(1)/3))))) + 6*b**2*x**(sympy.S(1)/3)*log((a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b) + 1)/(d**2*(a**2 + b**2)**2) - 6*b**2*x**(sympy.S(1)/3)*polylog(2, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**2*(a**2 + b**2)**2) - 3*I*b**2*polylog(2, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**3*(a**2 + b**2)**2) - 3*I*b**2*polylog(3, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**3*(a**2 + b**2)**2) + 4*b*x/((a - I*b)**2*(I*a - b)) + 6*b*x**(sympy.S(2)/3)*log((a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b) + 1)/(d*(a - I*b)**2*(a + I*b)) + 6*b*x**(sympy.S(1)/3)*polylog(2, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**2*(a - I*b)**2*(I*a - b)) + 3*b*polylog(3, -(a - I*b)*exp(2*I*(c + d*x**(sympy.S(1)/3)))/(a + I*b))/(d**3*(a - I*b)**2*(a + I*b)) + x/(a - I*b)**2,
    ),
    RubiTestSuiteCase(
        integrand=1/(x*(a + b*tan(c + d*x**(sympy.S(1)/3)))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x*(a + b*tan(c + d*x**(sympy.S(1)/3)))**2), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x**2*(a + b*tan(c + d*x**(sympy.S(1)/3)))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**2*(a + b*tan(c + d*x**(sympy.S(1)/3)))**2), x),
    ),
]
