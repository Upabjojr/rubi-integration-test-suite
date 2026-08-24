# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 5 Inverse trig functions/5.3 Inverse tangent/5.3.3 (d+e x)^m (a+b arctan(c x^n))^p.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '5 Inverse trig functions/5.3 Inverse tangent/5.3.3 (d+e x)^m (a+b arctan(c x^n))^p.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e = symbols('a b c d e')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))*(d + e*x)**4,
        variable=x,
        num_steps=6,
        integral=-b*d*e**3*x**3/(3*c) - b*e**4*x**4/(20*c) - b*d*e*x*(2*c**2*d**2 - e**2)/c**3 - b*e**2*x**2*(10*c**2*d**2 - e**2)/(10*c**3) - b*d*(c**4*d**4 - 10*c**2*d**2*e**2 + 5*e**4)*atan(c*x)/(5*c**4*e) - b*(5*c**4*d**4 - 10*c**2*d**2*e**2 + e**4)*log(c**2*x**2 + 1)/(10*c**5) + (a + b*atan(c*x))*(d + e*x)**5/(5*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))*(d + e*x)**3,
        variable=x,
        num_steps=6,
        integral=-b*d*e**2*x**2/(2*c) - b*e**3*x**3/(12*c) - b*d*(c*d - e)*(c*d + e)*log(c**2*x**2 + 1)/(2*c**3) - b*e*x*(6*c**2*d**2 - e**2)/(4*c**3) - b*(c**4*d**4 - 6*c**2*d**2*e**2 + e**4)*atan(c*x)/(4*c**4*e) + (a + b*atan(c*x))*(d + e*x)**4/(4*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))*(d + e*x)**2,
        variable=x,
        num_steps=6,
        integral=-b*d*(d**2 - 3*e**2/c**2)*atan(c*x)/(3*e) - b*d*e*x/c - b*e**2*x**2/(6*c) - b*(3*c**2*d**2 - e**2)*log(c**2*x**2 + 1)/(6*c**3) + (a + b*atan(c*x))*(d + e*x)**3/(3*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))*(d + e*x),
        variable=x,
        num_steps=6,
        integral=-b*(d**2 - e**2/c**2)*atan(c*x)/(2*e) - b*d*log(c**2*x**2 + 1)/(2*c) - b*e*x/(2*c) + (a + b*atan(c*x))*(d + e*x)**2/(2*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))/(d + e*x),
        variable=x,
        num_steps=4,
        integral=I*b*polylog(2, 1 - 2/(-I*c*x + 1))/(2*e) - I*b*polylog(2, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/(2*e) + (a + b*atan(c*x))*log(2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)))/e - (a + b*atan(c*x))*log(2/(-I*c*x + 1))/e,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))/(d + e*x)**2,
        variable=x,
        num_steps=6,
        integral=b*c**2*d*atan(c*x)/(e*(c**2*d**2 + e**2)) - b*c*log(c**2*x**2 + 1)/(2*c**2*d**2 + 2*e**2) + b*c*log(d + e*x)/(c**2*d**2 + e**2) - (a + b*atan(c*x))/(e*(d + e*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))/(d + e*x)**3,
        variable=x,
        num_steps=7,
        integral=b*c**3*d*log(d + e*x)/(c**2*d**2 + e**2)**2 - b*c**3*d*log(c**2*x**2 + 1)/(2*(c**2*d**2 + e**2)**2) + b*c**2*(c*d - e)*(c*d + e)*atan(c*x)/(2*e*(c**2*d**2 + e**2)**2) - b*c/((d + e*x)*(2*c**2*d**2 + 2*e**2)) - (a + b*atan(c*x))/(2*e*(d + e*x)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))/(d + e*x)**4,
        variable=x,
        num_steps=7,
        integral=b*c**4*d*(c**2*d**2 - 3*e**2)*atan(c*x)/(3*e*(c**2*d**2 + e**2)**3) - 2*b*c**3*d/(3*(d + e*x)*(c**2*d**2 + e**2)**2) + b*c**3*(3*c**2*d**2 - e**2)*log(d + e*x)/(3*(c**2*d**2 + e**2)**3) - b*c**3*(3*c**2*d**2 - e**2)*log(c**2*x**2 + 1)/(6*(c**2*d**2 + e**2)**3) - b*c/((d + e*x)**2*(6*c**2*d**2 + 6*e**2)) - (a + b*atan(c*x))/(3*e*(d + e*x)**3),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))**2*(d + e*x)**3,
        variable=x,
        num_steps=19,
        integral=-a*b*e*x*(6*c**2*d**2 - e**2)/(2*c**3) + b**2*d*e**2*x/c**2 + b**2*e**3*x**2/(12*c**2) - b**2*d*e**2*atan(c*x)/c**3 + I*b**2*d*(c*d - e)*(c*d + e)*polylog(2, 1 - 2/(I*c*x + 1))/c**3 - b**2*e*x*(6*c**2*d**2 - e**2)*atan(c*x)/(2*c**3) - b**2*e**3*log(c**2*x**2 + 1)/(12*c**4) + b**2*e*(6*c**2*d**2 - e**2)*log(c**2*x**2 + 1)/(4*c**4) - b*d*e**2*x**2*(a + b*atan(c*x))/c - b*e**3*x**3*(a + b*atan(c*x))/(6*c) + 2*b*d*(a + b*atan(c*x))*(c*d - e)*(c*d + e)*log(2/(I*c*x + 1))/c**3 + (a + b*atan(c*x))**2*(d + e*x)**4/(4*e) + I*d*(a + b*atan(c*x))**2*(c*d - e)*(c*d + e)/c**3 - (a + b*atan(c*x))**2*(c**4*d**4 - 6*c**2*d**2*e**2 + e**4)/(4*c**4*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))**2*(d + e*x)**2,
        variable=x,
        num_steps=15,
        integral=-2*a*b*d*e*x/c - 2*b**2*d*e*x*atan(c*x)/c + b**2*d*e*log(c**2*x**2 + 1)/c**2 + b**2*e**2*x/(3*c**2) - b**2*e**2*atan(c*x)/(3*c**3) + I*b**2*(3*c**2*d**2 - e**2)*polylog(2, 1 - 2/(I*c*x + 1))/(3*c**3) - b*e**2*x**2*(a + b*atan(c*x))/(3*c) + 2*b*(a + b*atan(c*x))*(3*c**2*d**2 - e**2)*log(2/(I*c*x + 1))/(3*c**3) - d*(a + b*atan(c*x))**2*(d**2 - 3*e**2/c**2)/(3*e) + (a + b*atan(c*x))**2*(d + e*x)**3/(3*e) + I*(a + b*atan(c*x))**2*(3*c**2*d**2 - e**2)/(3*c**3),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))**2*(d + e*x),
        variable=x,
        num_steps=12,
        integral=-a*b*e*x/c + I*b**2*d*polylog(2, 1 - 2/(I*c*x + 1))/c - b**2*e*x*atan(c*x)/c + b**2*e*log(c**2*x**2 + 1)/(2*c**2) + 2*b*d*(a + b*atan(c*x))*log(2/(I*c*x + 1))/c + (a + b*atan(c*x))**2*(d + e*x)**2/(2*e) - (a + b*atan(c*x))**2*(d**2 - e**2/c**2)/(2*e) + I*d*(a + b*atan(c*x))**2/c,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))**2/(d + e*x),
        variable=x,
        num_steps=1,
        integral=-b**2*polylog(3, 1 - 2/(-I*c*x + 1))/(2*e) + b**2*polylog(3, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/(2*e) + I*b*(a + b*atan(c*x))*polylog(2, 1 - 2/(-I*c*x + 1))/e - I*b*(a + b*atan(c*x))*polylog(2, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/e + (a + b*atan(c*x))**2*log(2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)))/e - (a + b*atan(c*x))**2*log(2/(-I*c*x + 1))/e,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))**2/(d + e*x)**2,
        variable=x,
        num_steps=13,
        integral=I*b**2*c*polylog(2, 1 - 2/(-I*c*x + 1))/(c**2*d**2 + e**2) + I*b**2*c*polylog(2, 1 - 2/(I*c*x + 1))/(c**2*d**2 + e**2) - I*b**2*c*polylog(2, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/(c**2*d**2 + e**2) + 2*b*c*(a + b*atan(c*x))*log(2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)))/(c**2*d**2 + e**2) - 2*b*c*(a + b*atan(c*x))*log(2/(-I*c*x + 1))/(c**2*d**2 + e**2) + 2*b*c*(a + b*atan(c*x))*log(2/(I*c*x + 1))/(c**2*d**2 + e**2) + c**2*d*(a + b*atan(c*x))**2/(e*(c**2*d**2 + e**2)) + I*c*(a + b*atan(c*x))**2/(c**2*d**2 + e**2) - (a + b*atan(c*x))**2/(e*(d + e*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))**2/(d + e*x)**3,
        variable=x,
        num_steps=19,
        integral=b**2*c**3*d*atan(c*x)/(c**2*d**2 + e**2)**2 + I*b**2*c**3*d*polylog(2, 1 - 2/(-I*c*x + 1))/(c**2*d**2 + e**2)**2 + I*b**2*c**3*d*polylog(2, 1 - 2/(I*c*x + 1))/(c**2*d**2 + e**2)**2 - I*b**2*c**3*d*polylog(2, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/(c**2*d**2 + e**2)**2 + b**2*c**2*e*log(d + e*x)/(c**2*d**2 + e**2)**2 - b**2*c**2*e*log(c**2*x**2 + 1)/(2*(c**2*d**2 + e**2)**2) + 2*b*c**3*d*(a + b*atan(c*x))*log(2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)))/(c**2*d**2 + e**2)**2 - 2*b*c**3*d*(a + b*atan(c*x))*log(2/(-I*c*x + 1))/(c**2*d**2 + e**2)**2 + 2*b*c**3*d*(a + b*atan(c*x))*log(2/(I*c*x + 1))/(c**2*d**2 + e**2)**2 - b*c*(a + b*atan(c*x))/((d + e*x)*(c**2*d**2 + e**2)) + I*c**3*d*(a + b*atan(c*x))**2/(c**2*d**2 + e**2)**2 + c**2*(a + b*atan(c*x))**2*(c*d - e)*(c*d + e)/(2*e*(c**2*d**2 + e**2)**2) - (a + b*atan(c*x))**2/(2*e*(d + e*x)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))**3*(d + e*x)**3,
        variable=x,
        num_steps=29,
        integral=3*a*b**2*d*e**2*x/c**2 + 3*b**3*d*e**2*x*atan(c*x)/c**2 - 3*b**3*d*e**2*log(c**2*x**2 + 1)/(2*c**3) + 3*b**3*d*(c*d - e)*(c*d + e)*polylog(3, 1 - 2/(I*c*x + 1))/(2*c**3) - b**3*e**3*x/(4*c**3) + b**3*e**3*atan(c*x)/(4*c**4) + I*b**3*e**3*polylog(2, 1 - 2/(I*c*x + 1))/(4*c**4) - 3*I*b**3*e*(6*c**2*d**2 - e**2)*polylog(2, 1 - 2/(I*c*x + 1))/(4*c**4) + b**2*e**3*x**2*(a + b*atan(c*x))/(4*c**2) + 3*I*b**2*d*(a + b*atan(c*x))*(c*d - e)*(c*d + e)*polylog(2, 1 - 2/(I*c*x + 1))/c**3 + b**2*e**3*(a + b*atan(c*x))*log(2/(I*c*x + 1))/(2*c**4) - 3*b**2*e*(a + b*atan(c*x))*(6*c**2*d**2 - e**2)*log(2/(I*c*x + 1))/(2*c**4) - 3*b*d*e**2*x**2*(a + b*atan(c*x))**2/(2*c) - b*e**3*x**3*(a + b*atan(c*x))**2/(4*c) - 3*b*d*e**2*(a + b*atan(c*x))**2/(2*c**3) + 3*b*d*(a + b*atan(c*x))**2*(c*d - e)*(c*d + e)*log(2/(I*c*x + 1))/c**3 - 3*b*e*x*(a + b*atan(c*x))**2*(6*c**2*d**2 - e**2)/(4*c**3) + I*b*e**3*(a + b*atan(c*x))**2/(4*c**4) - 3*I*b*e*(a + b*atan(c*x))**2*(6*c**2*d**2 - e**2)/(4*c**4) + (a + b*atan(c*x))**3*(d + e*x)**4/(4*e) + I*d*(a + b*atan(c*x))**3*(c*d - e)*(c*d + e)/c**3 - (a + b*atan(c*x))**3*(c**4*d**4 - 6*c**2*d**2*e**2 + e**4)/(4*c**4*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))**3*(d + e*x)**2,
        variable=x,
        num_steps=20,
        integral=a*b**2*e**2*x/c**2 - 3*I*b**3*d*e*polylog(2, 1 - 2/(I*c*x + 1))/c**2 + b**3*e**2*x*atan(c*x)/c**2 - b**3*e**2*log(c**2*x**2 + 1)/(2*c**3) + b**3*(3*c**2*d**2 - e**2)*polylog(3, 1 - 2/(I*c*x + 1))/(2*c**3) - 6*b**2*d*e*(a + b*atan(c*x))*log(2/(I*c*x + 1))/c**2 + I*b**2*(a + b*atan(c*x))*(3*c**2*d**2 - e**2)*polylog(2, 1 - 2/(I*c*x + 1))/c**3 - 3*b*d*e*x*(a + b*atan(c*x))**2/c - b*e**2*x**2*(a + b*atan(c*x))**2/(2*c) - 3*I*b*d*e*(a + b*atan(c*x))**2/c**2 - b*e**2*(a + b*atan(c*x))**2/(2*c**3) + b*(a + b*atan(c*x))**2*(3*c**2*d**2 - e**2)*log(2/(I*c*x + 1))/c**3 - d*(a + b*atan(c*x))**3*(d**2 - 3*e**2/c**2)/(3*e) + (a + b*atan(c*x))**3*(d + e*x)**3/(3*e) + I*(a + b*atan(c*x))**3*(3*c**2*d**2 - e**2)/(3*c**3),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))**3*(d + e*x),
        variable=x,
        num_steps=14,
        integral=3*b**3*d*polylog(3, 1 - 2/(I*c*x + 1))/(2*c) - 3*I*b**3*e*polylog(2, 1 - 2/(I*c*x + 1))/(2*c**2) + 3*I*b**2*d*(a + b*atan(c*x))*polylog(2, 1 - 2/(I*c*x + 1))/c - 3*b**2*e*(a + b*atan(c*x))*log(2/(I*c*x + 1))/c**2 + 3*b*d*(a + b*atan(c*x))**2*log(2/(I*c*x + 1))/c - 3*b*e*x*(a + b*atan(c*x))**2/(2*c) - 3*I*b*e*(a + b*atan(c*x))**2/(2*c**2) + (a + b*atan(c*x))**3*(d + e*x)**2/(2*e) - (a + b*atan(c*x))**3*(d**2 - e**2/c**2)/(2*e) + I*d*(a + b*atan(c*x))**3/c,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))**3/(d + e*x),
        variable=x,
        num_steps=1,
        integral=-3*I*b**3*polylog(4, 1 - 2/(-I*c*x + 1))/(4*e) + 3*I*b**3*polylog(4, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/(4*e) - 3*b**2*(a + b*atan(c*x))*polylog(3, 1 - 2/(-I*c*x + 1))/(2*e) + 3*b**2*(a + b*atan(c*x))*polylog(3, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/(2*e) + 3*I*b*(a + b*atan(c*x))**2*polylog(2, 1 - 2/(-I*c*x + 1))/(2*e) - 3*I*b*(a + b*atan(c*x))**2*polylog(2, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/(2*e) + (a + b*atan(c*x))**3*log(2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)))/e - (a + b*atan(c*x))**3*log(2/(-I*c*x + 1))/e,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))**3/(d + e*x)**2,
        variable=x,
        num_steps=10,
        integral=-3*b**3*c*polylog(3, 1 - 2/(-I*c*x + 1))/(2*c**2*d**2 + 2*e**2) + 3*b**3*c*polylog(3, 1 - 2/(I*c*x + 1))/(2*c**2*d**2 + 2*e**2) + 3*b**3*c*polylog(3, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/(2*c**2*d**2 + 2*e**2) + 3*I*b**2*c*(a + b*atan(c*x))*polylog(2, 1 - 2/(-I*c*x + 1))/(c**2*d**2 + e**2) + 3*I*b**2*c*(a + b*atan(c*x))*polylog(2, 1 - 2/(I*c*x + 1))/(c**2*d**2 + e**2) - 3*I*b**2*c*(a + b*atan(c*x))*polylog(2, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/(c**2*d**2 + e**2) + 3*b*c*(a + b*atan(c*x))**2*log(2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)))/(c**2*d**2 + e**2) - 3*b*c*(a + b*atan(c*x))**2*log(2/(-I*c*x + 1))/(c**2*d**2 + e**2) + 3*b*c*(a + b*atan(c*x))**2*log(2/(I*c*x + 1))/(c**2*d**2 + e**2) + c**2*d*(a + b*atan(c*x))**3/(e*(c**2*d**2 + e**2)) + I*c*(a + b*atan(c*x))**3/(c**2*d**2 + e**2) - (a + b*atan(c*x))**3/(e*(d + e*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x))**3/(d + e*x)**3,
        variable=x,
        num_steps=23,
        integral=-3*b**3*c**3*d*polylog(3, 1 - 2/(-I*c*x + 1))/(2*(c**2*d**2 + e**2)**2) + 3*b**3*c**3*d*polylog(3, 1 - 2/(I*c*x + 1))/(2*(c**2*d**2 + e**2)**2) + 3*b**3*c**3*d*polylog(3, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/(2*(c**2*d**2 + e**2)**2) + 3*I*b**3*c**2*e*polylog(2, 1 - 2/(-I*c*x + 1))/(2*(c**2*d**2 + e**2)**2) + 3*I*b**3*c**2*e*polylog(2, 1 - 2/(I*c*x + 1))/(2*(c**2*d**2 + e**2)**2) - 3*I*b**3*c**2*e*polylog(2, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/(2*(c**2*d**2 + e**2)**2) + 3*I*b**2*c**3*d*(a + b*atan(c*x))*polylog(2, 1 - 2/(-I*c*x + 1))/(c**2*d**2 + e**2)**2 + 3*I*b**2*c**3*d*(a + b*atan(c*x))*polylog(2, 1 - 2/(I*c*x + 1))/(c**2*d**2 + e**2)**2 - 3*I*b**2*c**3*d*(a + b*atan(c*x))*polylog(2, -2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)) + 1)/(c**2*d**2 + e**2)**2 + 3*b**2*c**2*e*(a + b*atan(c*x))*log(2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)))/(c**2*d**2 + e**2)**2 - 3*b**2*c**2*e*(a + b*atan(c*x))*log(2/(-I*c*x + 1))/(c**2*d**2 + e**2)**2 + 3*b**2*c**2*e*(a + b*atan(c*x))*log(2/(I*c*x + 1))/(c**2*d**2 + e**2)**2 + 3*b*c**3*d*(a + b*atan(c*x))**2*log(2*c*(d + e*x)/((c*d + I*e)*(-I*c*x + 1)))/(c**2*d**2 + e**2)**2 - 3*b*c**3*d*(a + b*atan(c*x))**2*log(2/(-I*c*x + 1))/(c**2*d**2 + e**2)**2 + 3*b*c**3*d*(a + b*atan(c*x))**2*log(2/(I*c*x + 1))/(c**2*d**2 + e**2)**2 + 3*b*c**3*d*(a + b*atan(c*x))**2/(2*(c**2*d**2 + e**2)**2) + 3*I*b*c**2*e*(a + b*atan(c*x))**2/(2*(c**2*d**2 + e**2)**2) - 3*b*c*(a + b*atan(c*x))**2/((d + e*x)*(2*c**2*d**2 + 2*e**2)) + I*c**3*d*(a + b*atan(c*x))**3/(c**2*d**2 + e**2)**2 + c**2*(a + b*atan(c*x))**3*(c*d - e)*(c*d + e)/(2*e*(c**2*d**2 + e**2)**2) - (a + b*atan(c*x))**3/(2*e*(d + e*x)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x**2))*(d + e*x)**2,
        variable=x,
        num_steps=17,
        integral=-b*d**3*atan(c*x**2)/(3*e) - b*d*e*log(c**2*x**4 + 1)/(2*c) - 2*b*e**2*x/(3*c) - sqrt(2)*b*(3*c*d**2 - e**2)*atan(sqrt(2)*sqrt(c)*x - 1)/(6*c**(sympy.S(3)/2)) - sqrt(2)*b*(3*c*d**2 - e**2)*atan(sqrt(2)*sqrt(c)*x + 1)/(6*c**(sympy.S(3)/2)) - sqrt(2)*b*(3*c*d**2 + e**2)*log(-sqrt(2)*sqrt(c)*x + c*x**2 + 1)/(12*c**(sympy.S(3)/2)) + sqrt(2)*b*(3*c*d**2 + e**2)*log(sqrt(2)*sqrt(c)*x + c*x**2 + 1)/(12*c**(sympy.S(3)/2)) + (a + b*atan(c*x**2))*(d + e*x)**3/(3*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x**2))*(d + e*x),
        variable=x,
        num_steps=16,
        integral=-b*d**2*atan(c*x**2)/(2*e) - b*e*log(c**2*x**4 + 1)/(4*c) - sqrt(2)*b*d*log(-sqrt(2)*sqrt(c)*x + c*x**2 + 1)/(4*sqrt(c)) + sqrt(2)*b*d*log(sqrt(2)*sqrt(c)*x + c*x**2 + 1)/(4*sqrt(c)) - sqrt(2)*b*d*atan(sqrt(2)*sqrt(c)*x - 1)/(2*sqrt(c)) - sqrt(2)*b*d*atan(sqrt(2)*sqrt(c)*x + 1)/(2*sqrt(c)) + (a + b*atan(c*x**2))*(d + e*x)**2/(2*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x**2))/(d + e*x),
        variable=x,
        num_steps=19,
        integral=b*c*log(-e*(x*(-c**2)**(sympy.S(1)/4) + 1)/(d*(-c**2)**(sympy.S(1)/4) - e))*log(d + e*x)/(2*e*sqrt(-c**2)) + b*c*log(e*(-x*(-c**2)**(sympy.S(1)/4) + 1)/(d*(-c**2)**(sympy.S(1)/4) + e))*log(d + e*x)/(2*e*sqrt(-c**2)) - b*c*log(-e*(x*sqrt(-sqrt(-c**2)) + 1)/(d*sqrt(-sqrt(-c**2)) - e))*log(d + e*x)/(2*e*sqrt(-c**2)) - b*c*log(e*(-x*sqrt(-sqrt(-c**2)) + 1)/(d*sqrt(-sqrt(-c**2)) + e))*log(d + e*x)/(2*e*sqrt(-c**2)) + b*c*polylog(2, (-c**2)**(sympy.S(1)/4)*(d + e*x)/(d*(-c**2)**(sympy.S(1)/4) - e))/(2*e*sqrt(-c**2)) + b*c*polylog(2, (-c**2)**(sympy.S(1)/4)*(d + e*x)/(d*(-c**2)**(sympy.S(1)/4) + e))/(2*e*sqrt(-c**2)) - b*c*polylog(2, sqrt(-sqrt(-c**2))*(d + e*x)/(d*sqrt(-sqrt(-c**2)) - e))/(2*e*sqrt(-c**2)) - b*c*polylog(2, sqrt(-sqrt(-c**2))*(d + e*x)/(d*sqrt(-sqrt(-c**2)) + e))/(2*e*sqrt(-c**2)) + (a + b*atan(c*x**2))*log(d + e*x)/e,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x**2))/(d + e*x)**2,
        variable=x,
        num_steps=18,
        integral=-sqrt(2)*b*sqrt(c)*(c*d**2 - e**2)*atan(sqrt(2)*sqrt(c)*x - 1)/(2*(c**2*d**4 + e**4)) - sqrt(2)*b*sqrt(c)*(c*d**2 - e**2)*atan(sqrt(2)*sqrt(c)*x + 1)/(2*(c**2*d**4 + e**4)) - sqrt(2)*b*sqrt(c)*(c*d**2 + e**2)*log(-sqrt(2)*sqrt(c)*x + c*x**2 + 1)/(4*(c**2*d**4 + e**4)) + sqrt(2)*b*sqrt(c)*(c*d**2 + e**2)*log(sqrt(2)*sqrt(c)*x + c*x**2 + 1)/(4*(c**2*d**4 + e**4)) + b*c**2*d**3*atan(c*x**2)/(e*(c**2*d**4 + e**4)) + b*c*d*e*log(c**2*x**4 + 1)/(2*c**2*d**4 + 2*e**4) - 2*b*c*d*e*log(d + e*x)/(c**2*d**4 + e**4) - (a + b*atan(c*x**2))/(e*(d + e*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x**2))**2*(d + e*x),
        variable=x,
        num_steps=77,
        integral=a**2*d*x + I*a*b*d*x*log(-I*c*x**2 + 1) - I*a*b*d*x*log(I*c*x**2 + 1) - 2*(-1)**(sympy.S(1)/4)*a*b*d*atan((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) + 2*(-1)**(sympy.S(1)/4)*a*b*d*atanh((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) - b**2*d*x*log(-I*c*x**2 + 1)**2/4 + b**2*d*x*log(-I*c*x**2 + 1)*log(I*c*x**2 + 1)/2 - b**2*d*x*log(I*c*x**2 + 1)**2/4 + I*b**2*e*polylog(2, 1 - 2/(I*c*x**2 + 1))/(2*c) + (-1)**(sympy.S(3)/4)*b**2*d*log(sqrt(2)*(sqrt(c)*x + (-1)**(sympy.S(1)/4))/((-1)**(sympy.S(1)/4)*sqrt(c)*x + 1))*atanh((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) + (-1)**(sympy.S(3)/4)*b**2*d*log(-sqrt(2)*(sqrt(c)*x + (-1)**(sympy.S(3)/4))/((-1)**(sympy.S(3)/4)*sqrt(c)*x + 1))*atan((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) + (-1)**(sympy.S(3)/4)*b**2*d*log((1 - I)*((-1)**(sympy.S(3)/4)*sqrt(c)*x + 1)/((-1)**(sympy.S(1)/4)*sqrt(c)*x + 1))*atanh((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) + (-1)**(sympy.S(3)/4)*b**2*d*log((1 + I)*((-1)**(sympy.S(1)/4)*sqrt(c)*x + 1)/((-1)**(sympy.S(3)/4)*sqrt(c)*x + 1))*atan((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) + 2*(-1)**(sympy.S(3)/4)*b**2*d*log(2/(-(-1)**(sympy.S(1)/4)*sqrt(c)*x + 1))*atanh((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) - 2*(-1)**(sympy.S(3)/4)*b**2*d*log(2/((-1)**(sympy.S(1)/4)*sqrt(c)*x + 1))*atanh((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) + 2*(-1)**(sympy.S(3)/4)*b**2*d*log(2/(-(-1)**(sympy.S(3)/4)*sqrt(c)*x + 1))*atan((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) - 2*(-1)**(sympy.S(3)/4)*b**2*d*log(2/((-1)**(sympy.S(3)/4)*sqrt(c)*x + 1))*atan((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) - (-1)**(sympy.S(3)/4)*b**2*d*log(-I*c*x**2 + 1)*atan((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) + (-1)**(sympy.S(3)/4)*b**2*d*log(-I*c*x**2 + 1)*atanh((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) + (-1)**(sympy.S(3)/4)*b**2*d*log(I*c*x**2 + 1)*atan((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) - (-1)**(sympy.S(3)/4)*b**2*d*log(I*c*x**2 + 1)*atanh((-1)**(sympy.S(1)/4)*sqrt(c)*x)/sqrt(c) + (-1)**(sympy.S(1)/4)*b**2*d*atan((-1)**(sympy.S(1)/4)*sqrt(c)*x)**2/sqrt(c) - (-1)**(sympy.S(3)/4)*b**2*d*atanh((-1)**(sympy.S(1)/4)*sqrt(c)*x)**2/sqrt(c) - (-1)**(sympy.S(3)/4)*b**2*d*polylog(2, 1 - (1 - I)*((-1)**(sympy.S(3)/4)*sqrt(c)*x + 1)/((-1)**(sympy.S(1)/4)*sqrt(c)*x + 1))/(2*sqrt(c)) + (-1)**(sympy.S(3)/4)*b**2*d*polylog(2, 1 - 2/(-(-1)**(sympy.S(1)/4)*sqrt(c)*x + 1))/sqrt(c) + (-1)**(sympy.S(3)/4)*b**2*d*polylog(2, 1 - 2/((-1)**(sympy.S(1)/4)*sqrt(c)*x + 1))/sqrt(c) + (-1)**(sympy.S(1)/4)*b**2*d*polylog(2, 1 - 2/(-(-1)**(sympy.S(3)/4)*sqrt(c)*x + 1))/sqrt(c) + (-1)**(sympy.S(1)/4)*b**2*d*polylog(2, 1 - 2/((-1)**(sympy.S(3)/4)*sqrt(c)*x + 1))/sqrt(c) - (-1)**(sympy.S(3)/4)*b**2*d*polylog(2, -sqrt(2)*(sqrt(c)*x + (-1)**(sympy.S(1)/4))/((-1)**(sympy.S(1)/4)*sqrt(c)*x + 1) + 1)/(2*sqrt(c)) - (-1)**(sympy.S(1)/4)*b**2*d*polylog(2, sqrt(2)*(sqrt(c)*x + (-1)**(sympy.S(3)/4))/((-1)**(sympy.S(3)/4)*sqrt(c)*x + 1) + 1)/(2*sqrt(c)) - (-1)**(sympy.S(1)/4)*b**2*d*polylog(2, -(1 + I)*((-1)**(sympy.S(1)/4)*sqrt(c)*x + 1)/((-1)**(sympy.S(3)/4)*sqrt(c)*x + 1) + 1)/(2*sqrt(c)) + b*e*(a + b*atan(c*x**2))*log(2/(I*c*x**2 + 1))/c + e*x**2*(a + b*atan(c*x**2))**2/2 + I*e*(a + b*atan(c*x**2))**2/(2*c),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x**2))**2/(d + e*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*atan(c*x**2))**2/(d + e*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x**2))**2/(d + e*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*atan(c*x**2))**2/(d + e*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x**3))*(d + e*x)**2,
        variable=x,
        num_steps=24,
        integral=-b*d**3*atan(c*x**3)/(3*e) - b*e**2*log(c**2*x**6 + 1)/(6*c) + b*d**2*log(c**(sympy.S(2)/3)*x**2 + 1)/(2*c**(sympy.S(1)/3)) - b*d**2*log(c**(sympy.S(4)/3)*x**4 - c**(sympy.S(2)/3)*x**2 + 1)/(4*c**(sympy.S(1)/3)) + sqrt(3)*b*d**2*atan(sqrt(3)*(-2*c**(sympy.S(2)/3)*x**2 + 1)/3)/(2*c**(sympy.S(1)/3)) - sqrt(3)*b*d*e*log(c**(sympy.S(2)/3)*x**2 - sqrt(3)*c**(sympy.S(1)/3)*x + 1)/(4*c**(sympy.S(2)/3)) + sqrt(3)*b*d*e*log(c**(sympy.S(2)/3)*x**2 + sqrt(3)*c**(sympy.S(1)/3)*x + 1)/(4*c**(sympy.S(2)/3)) - b*d*e*atan(c**(sympy.S(1)/3)*x)/c**(sympy.S(2)/3) - b*d*e*atan(2*c**(sympy.S(1)/3)*x - sqrt(3))/(2*c**(sympy.S(2)/3)) - b*d*e*atan(2*c**(sympy.S(1)/3)*x + sqrt(3))/(2*c**(sympy.S(2)/3)) + (a + b*atan(c*x**3))*(d + e*x)**3/(3*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x**3))*(d + e*x),
        variable=x,
        num_steps=22,
        integral=-b*d**2*atan(c*x**3)/(2*e) + b*d*log(c**(sympy.S(2)/3)*x**2 + 1)/(2*c**(sympy.S(1)/3)) - b*d*log(c**(sympy.S(4)/3)*x**4 - c**(sympy.S(2)/3)*x**2 + 1)/(4*c**(sympy.S(1)/3)) + sqrt(3)*b*d*atan(sqrt(3)*(-2*c**(sympy.S(2)/3)*x**2 + 1)/3)/(2*c**(sympy.S(1)/3)) - sqrt(3)*b*e*log(c**(sympy.S(2)/3)*x**2 - sqrt(3)*c**(sympy.S(1)/3)*x + 1)/(8*c**(sympy.S(2)/3)) + sqrt(3)*b*e*log(c**(sympy.S(2)/3)*x**2 + sqrt(3)*c**(sympy.S(1)/3)*x + 1)/(8*c**(sympy.S(2)/3)) - b*e*atan(c**(sympy.S(1)/3)*x)/(2*c**(sympy.S(2)/3)) - b*e*atan(2*c**(sympy.S(1)/3)*x - sqrt(3))/(4*c**(sympy.S(2)/3)) - b*e*atan(2*c**(sympy.S(1)/3)*x + sqrt(3))/(4*c**(sympy.S(2)/3)) + (a + b*atan(c*x**3))*(d + e*x)**2/(2*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x**3))/(d + e*x),
        variable=x,
        num_steps=25,
        integral=-b*c*log(-e*(x*(-c**2)**(sympy.S(1)/6) + 1)/(d*(-c**2)**(sympy.S(1)/6) - e))*log(d + e*x)/(2*e*sqrt(-c**2)) + b*c*log(e*(-x*(-c**2)**(sympy.S(1)/6) + 1)/(d*(-c**2)**(sympy.S(1)/6) + e))*log(d + e*x)/(2*e*sqrt(-c**2)) + b*c*log(-e*(x*(-c**2)**(sympy.S(1)/6) + (-1)**(sympy.S(1)/3))/(d*(-c**2)**(sympy.S(1)/6) - (-1)**(sympy.S(1)/3)*e))*log(d + e*x)/(2*e*sqrt(-c**2)) - b*c*log(-e*(x*(-c**2)**(sympy.S(1)/6) + (-1)**(sympy.S(2)/3))/(d*(-c**2)**(sympy.S(1)/6) - (-1)**(sympy.S(2)/3)*e))*log(d + e*x)/(2*e*sqrt(-c**2)) - b*c*log((-1)**(sympy.S(1)/3)*e*((-1)**(sympy.S(2)/3)*x*(-c**2)**(sympy.S(1)/6) + 1)/(d*(-c**2)**(sympy.S(1)/6) + (-1)**(sympy.S(1)/3)*e))*log(d + e*x)/(2*e*sqrt(-c**2)) + b*c*log((-1)**(sympy.S(2)/3)*e*((-1)**(sympy.S(1)/3)*x*(-c**2)**(sympy.S(1)/6) + 1)/(d*(-c**2)**(sympy.S(1)/6) + (-1)**(sympy.S(2)/3)*e))*log(d + e*x)/(2*e*sqrt(-c**2)) - b*c*polylog(2, (-c**2)**(sympy.S(1)/6)*(d + e*x)/(d*(-c**2)**(sympy.S(1)/6) - e))/(2*e*sqrt(-c**2)) + b*c*polylog(2, (-c**2)**(sympy.S(1)/6)*(d + e*x)/(d*(-c**2)**(sympy.S(1)/6) + e))/(2*e*sqrt(-c**2)) + b*c*polylog(2, (-c**2)**(sympy.S(1)/6)*(d + e*x)/(d*(-c**2)**(sympy.S(1)/6) - (-1)**(sympy.S(1)/3)*e))/(2*e*sqrt(-c**2)) - b*c*polylog(2, (-c**2)**(sympy.S(1)/6)*(d + e*x)/(d*(-c**2)**(sympy.S(1)/6) + (-1)**(sympy.S(1)/3)*e))/(2*e*sqrt(-c**2)) - b*c*polylog(2, (-c**2)**(sympy.S(1)/6)*(d + e*x)/(d*(-c**2)**(sympy.S(1)/6) - (-1)**(sympy.S(2)/3)*e))/(2*e*sqrt(-c**2)) + b*c*polylog(2, (-c**2)**(sympy.S(1)/6)*(d + e*x)/(d*(-c**2)**(sympy.S(1)/6) + (-1)**(sympy.S(2)/3)*e))/(2*e*sqrt(-c**2)) + (a + b*atan(c*x**3))*log(d + e*x)/e,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c*x**3))/(d + e*x)**2,
        variable=x,
        num_steps=34,
        integral=b*c**(sympy.S(5)/3)*d**4*log(c**(sympy.S(2)/3)*x**2 + 1)/(2*c**2*d**6 + 2*e**6) - b*c**(sympy.S(5)/3)*e*(d**3*sqrt(-c**2) - e**3)*log(c**(sympy.S(2)/3)*x + (-c**2)**(sympy.S(1)/6))/(2*(-c**2)**(sympy.S(2)/3)*(c**2*d**6 + e**6)) + b*c**(sympy.S(5)/3)*e*(d**3*sqrt(-c**2) - e**3)*log(c**(sympy.S(4)/3)*x**2 - c**(sympy.S(2)/3)*x*(-c**2)**(sympy.S(1)/6) + (-c**2)**(sympy.S(1)/3))/(4*(-c**2)**(sympy.S(2)/3)*(c**2*d**6 + e**6)) - sqrt(3)*b*c**(sympy.S(5)/3)*e*(d**3*sqrt(-c**2) - e**3)*atan(sqrt(3)*(c**(sympy.S(4)/3) + 2*x*(-c**2)**(sympy.S(5)/6))/(3*c**(sympy.S(4)/3)))/(2*(-c**2)**(sympy.S(2)/3)*(c**2*d**6 + e**6)) + b*c**(sympy.S(5)/3)*e*(d**3*sqrt(-c**2) + e**3)*log(-c**(sympy.S(2)/3)*x + (-c**2)**(sympy.S(1)/6))/(2*(-c**2)**(sympy.S(2)/3)*(c**2*d**6 + e**6)) - b*c**(sympy.S(5)/3)*e*(d**3*sqrt(-c**2) + e**3)*log(c**(sympy.S(4)/3)*x**2 + c**(sympy.S(2)/3)*x*(-c**2)**(sympy.S(1)/6) + (-c**2)**(sympy.S(1)/3))/(4*(-c**2)**(sympy.S(2)/3)*(c**2*d**6 + e**6)) + sqrt(3)*b*c**(sympy.S(5)/3)*e*(d**3*sqrt(-c**2) + e**3)*atan(sqrt(3)*(2*c**(sympy.S(2)/3)*x/(-c**2)**(sympy.S(1)/6) + 1)/3)/(2*(-c**2)**(sympy.S(2)/3)*(c**2*d**6 + e**6)) - b*c**(sympy.S(2)/3)*d*e**3*atan(c**(sympy.S(1)/3)*x)/(c**2*d**6 + e**6) - b*c**(sympy.S(2)/3)*d*(c*d**3 - sqrt(3)*e**3)*log(c**(sympy.S(2)/3)*x**2 - sqrt(3)*c**(sympy.S(1)/3)*x + 1)/(4*c**2*d**6 + 4*e**6) - b*c**(sympy.S(2)/3)*d*(c*d**3 + sqrt(3)*e**3)*log(c**(sympy.S(2)/3)*x**2 + sqrt(3)*c**(sympy.S(1)/3)*x + 1)/(4*c**2*d**6 + 4*e**6) + b*c**(sympy.S(2)/3)*d*(sqrt(3)*c*d**3 - e**3)*atan(2*c**(sympy.S(1)/3)*x + sqrt(3))/(2*c**2*d**6 + 2*e**6) - b*c**(sympy.S(2)/3)*d*(sqrt(3)*c*d**3 + e**3)*atan(2*c**(sympy.S(1)/3)*x - sqrt(3))/(2*c**2*d**6 + 2*e**6) + b*c**2*d**5*atan(c*x**3)/(e*(c**2*d**6 + e**6)) - b*c*d**2*e**2*log(c**2*x**6 + 1)/(2*c**2*d**6 + 2*e**6) + 3*b*c*d**2*e**2*log(d + e*x)/(c**2*d**6 + e**6) - (a + b*atan(c*x**3))/(e*(d + e*x)),
    ),
]
