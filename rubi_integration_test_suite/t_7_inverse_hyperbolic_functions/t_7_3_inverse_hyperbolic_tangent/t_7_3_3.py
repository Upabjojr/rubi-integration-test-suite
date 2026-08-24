# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 7 Inverse hyperbolic functions/7.3 Inverse hyperbolic tangent/7.3.3 (d+e x)^m (a+b arctanh(c x^n))^p.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '7 Inverse hyperbolic functions/7.3 Inverse hyperbolic tangent/7.3.3 (d+e x)^m (a+b arctanh(c x^n))^p.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e = symbols('a b c d e')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))*(d + e*x)**4,
        variable=x,
        num_steps=6,
        integral=b*d*e**3*x**3/(3*c) + b*e**4*x**4/(20*c) + b*d*e*x*(2*c**2*d**2 + e**2)/c**3 + b*e**2*x**2*(10*c**2*d**2 + e**2)/(10*c**3) - b*(c*d - e)**5*log(c*x + 1)/(10*c**5*e) + b*(c*d + e)**5*log(-c*x + 1)/(10*c**5*e) + (a + b*atanh(c*x))*(d + e*x)**5/(5*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))*(d + e*x)**3,
        variable=x,
        num_steps=6,
        integral=b*d*e**2*x**2/(2*c) + b*e**3*x**3/(12*c) + b*e*x*(6*c**2*d**2 + e**2)/(4*c**3) - b*(c*d - e)**4*log(c*x + 1)/(8*c**4*e) + b*(c*d + e)**4*log(-c*x + 1)/(8*c**4*e) + (a + b*atanh(c*x))*(d + e*x)**4/(4*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))*(d + e*x)**2,
        variable=x,
        num_steps=6,
        integral=b*d*e*x/c + b*e**2*x**2/(6*c) - b*(c*d - e)**3*log(c*x + 1)/(6*c**3*e) + b*(c*d + e)**3*log(-c*x + 1)/(6*c**3*e) + (a + b*atanh(c*x))*(d + e*x)**3/(3*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))*(d + e*x),
        variable=x,
        num_steps=6,
        integral=b*e*x/(2*c) - b*(c*d - e)**2*log(c*x + 1)/(4*c**2*e) + b*(c*d + e)**2*log(-c*x + 1)/(4*c**2*e) + (a + b*atanh(c*x))*(d + e*x)**2/(2*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))/(d + e*x),
        variable=x,
        num_steps=4,
        integral=b*polylog(2, 1 - 2/(c*x + 1))/(2*e) - b*polylog(2, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/(2*e) + (a + b*atanh(c*x))*log(2*c*(d + e*x)/((c*d + e)*(c*x + 1)))/e - (a + b*atanh(c*x))*log(2/(c*x + 1))/e,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))/(d + e*x)**2,
        variable=x,
        num_steps=6,
        integral=-b*c*log(d + e*x)/(c**2*d**2 - e**2) + b*c*log(c*x + 1)/(e*(2*c*d - 2*e)) - b*c*log(-c*x + 1)/(2*e*(c*d + e)) - (a + b*atanh(c*x))/(e*(d + e*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))/(d + e*x)**3,
        variable=x,
        num_steps=4,
        integral=-b*c**3*d*log(d + e*x)/(c**2*d**2 - e**2)**2 - b*c**2*log(-c*x + 1)/(4*e*(c*d + e)**2) + b*c**2*log(c*x + 1)/(4*e*(c*d - e)**2) + b*c/((d + e*x)*(2*c**2*d**2 - 2*e**2)) - (a + b*atanh(c*x))/(2*e*(d + e*x)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))/(d + e*x)**4,
        variable=x,
        num_steps=4,
        integral=2*b*c**3*d/(3*(d + e*x)*(c**2*d**2 - e**2)**2) - b*c**3*(3*c**2*d**2 + e**2)*log(d + e*x)/(3*(c*d - e)**3*(c*d + e)**3) - b*c**3*log(-c*x + 1)/(6*e*(c*d + e)**3) + b*c**3*log(c*x + 1)/(6*e*(c*d - e)**3) + b*c/((d + e*x)**2*(6*c**2*d**2 - 6*e**2)) - (a + b*atanh(c*x))/(3*e*(d + e*x)**3),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))**2*(d + e*x)**3,
        variable=x,
        num_steps=19,
        integral=a*b*e*x*(6*c**2*d**2 + e**2)/(2*c**3) + b**2*d*e**2*x/c**2 + b**2*e**3*x**2/(12*c**2) - b**2*d*e**2*atanh(c*x)/c**3 - b**2*d*(c**2*d**2 + e**2)*polylog(2, 1 - 2/(-c*x + 1))/c**3 + b**2*e*x*(6*c**2*d**2 + e**2)*atanh(c*x)/(2*c**3) + b**2*e**3*log(-c**2*x**2 + 1)/(12*c**4) + b**2*e*(6*c**2*d**2 + e**2)*log(-c**2*x**2 + 1)/(4*c**4) + b*d*e**2*x**2*(a + b*atanh(c*x))/c + b*e**3*x**3*(a + b*atanh(c*x))/(6*c) - 2*b*d*(a + b*atanh(c*x))*(c**2*d**2 + e**2)*log(2/(-c*x + 1))/c**3 + (a + b*atanh(c*x))**2*(d + e*x)**4/(4*e) + d*(a + b*atanh(c*x))**2*(c**2*d**2 + e**2)/c**3 - (a + b*atanh(c*x))**2*(c**4*d**4 + 6*c**2*d**2*e**2 + e**4)/(4*c**4*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))**2*(d + e*x)**2,
        variable=x,
        num_steps=15,
        integral=2*a*b*d*e*x/c + 2*b**2*d*e*x*atanh(c*x)/c + b**2*d*e*log(-c**2*x**2 + 1)/c**2 + b**2*e**2*x/(3*c**2) - b**2*e**2*atanh(c*x)/(3*c**3) - b**2*(3*c**2*d**2 + e**2)*polylog(2, 1 - 2/(-c*x + 1))/(3*c**3) + b*e**2*x**2*(a + b*atanh(c*x))/(3*c) - 2*b*(a + b*atanh(c*x))*(3*c**2*d**2 + e**2)*log(2/(-c*x + 1))/(3*c**3) - d*(a + b*atanh(c*x))**2*(d**2 + 3*e**2/c**2)/(3*e) + (a + b*atanh(c*x))**2*(d + e*x)**3/(3*e) + (a + b*atanh(c*x))**2*(3*c**2*d**2 + e**2)/(3*c**3),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))**2*(d + e*x),
        variable=x,
        num_steps=12,
        integral=a*b*e*x/c - b**2*d*polylog(2, 1 - 2/(-c*x + 1))/c + b**2*e*x*atanh(c*x)/c + b**2*e*log(-c**2*x**2 + 1)/(2*c**2) - 2*b*d*(a + b*atanh(c*x))*log(2/(-c*x + 1))/c + (a + b*atanh(c*x))**2*(d + e*x)**2/(2*e) - (a + b*atanh(c*x))**2*(d**2 + e**2/c**2)/(2*e) + d*(a + b*atanh(c*x))**2/c,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))**2/(d + e*x),
        variable=x,
        num_steps=1,
        integral=b**2*polylog(3, 1 - 2/(c*x + 1))/(2*e) - b**2*polylog(3, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/(2*e) + b*(a + b*atanh(c*x))*polylog(2, 1 - 2/(c*x + 1))/e - b*(a + b*atanh(c*x))*polylog(2, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/e + (a + b*atanh(c*x))**2*log(2*c*(d + e*x)/((c*d + e)*(c*x + 1)))/e - (a + b*atanh(c*x))**2*log(2/(c*x + 1))/e,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))**2/(d + e*x)**2,
        variable=x,
        num_steps=12,
        integral=-b**2*c*polylog(2, 1 - 2/(c*x + 1))/(c**2*d**2 - e**2) + b**2*c*polylog(2, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/(c**2*d**2 - e**2) + b**2*c*polylog(2, 1 - 2/(c*x + 1))/(e*(2*c*d - 2*e)) + b**2*c*polylog(2, 1 - 2/(-c*x + 1))/(2*e*(c*d + e)) - 2*b*c*(a + b*atanh(c*x))*log(2*c*(d + e*x)/((c*d + e)*(c*x + 1)))/(c**2*d**2 - e**2) + 2*b*c*(a + b*atanh(c*x))*log(2/(c*x + 1))/(c**2*d**2 - e**2) + b*c*(a + b*atanh(c*x))*log(2/(-c*x + 1))/(e*(c*d + e)) - b*c*(a + b*atanh(c*x))*log(2/(c*x + 1))/(e*(c*d - e)) - (a + b*atanh(c*x))**2/(e*(d + e*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))**2/(d + e*x)**3,
        variable=x,
        num_steps=18,
        integral=-b**2*c**3*d*polylog(2, 1 - 2/(c*x + 1))/((c*d - e)**2*(c*d + e)**2) + b**2*c**3*d*polylog(2, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/((c*d - e)**2*(c*d + e)**2) + b**2*c**2*e*log(d + e*x)/((c*d - e)**2*(c*d + e)**2) + b**2*c**2*log(-c*x + 1)/((c*d + e)**2*(2*c*d - 2*e)) - b**2*c**2*log(c*x + 1)/(2*(c*d - e)**2*(c*d + e)) + b**2*c**2*polylog(2, 1 - 2/(-c*x + 1))/(4*e*(c*d + e)**2) + b**2*c**2*polylog(2, 1 - 2/(c*x + 1))/(4*e*(c*d - e)**2) - 2*b*c**3*d*(a + b*atanh(c*x))*log(2*c*(d + e*x)/((c*d + e)*(c*x + 1)))/((c*d - e)**2*(c*d + e)**2) + 2*b*c**3*d*(a + b*atanh(c*x))*log(2/(c*x + 1))/((c*d - e)**2*(c*d + e)**2) + b*c**2*(a + b*atanh(c*x))*log(2/(-c*x + 1))/(2*e*(c*d + e)**2) - b*c**2*(a + b*atanh(c*x))*log(2/(c*x + 1))/(2*e*(c*d - e)**2) + b*c*(a + b*atanh(c*x))/((d + e*x)*(c**2*d**2 - e**2)) - (a + b*atanh(c*x))**2/(2*e*(d + e*x)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))**3*(d + e*x)**3,
        variable=x,
        num_steps=29,
        integral=3*a*b**2*d*e**2*x/c**2 + 3*b**3*d*e**2*x*atanh(c*x)/c**2 + 3*b**3*d*e**2*log(-c**2*x**2 + 1)/(2*c**3) + 3*b**3*d*(c**2*d**2 + e**2)*polylog(3, 1 - 2/(-c*x + 1))/(2*c**3) + b**3*e**3*x/(4*c**3) - b**3*e**3*atanh(c*x)/(4*c**4) - b**3*e**3*polylog(2, 1 - 2/(-c*x + 1))/(4*c**4) - 3*b**3*e*(6*c**2*d**2 + e**2)*polylog(2, 1 - 2/(-c*x + 1))/(4*c**4) + b**2*e**3*x**2*(a + b*atanh(c*x))/(4*c**2) - 3*b**2*d*(a + b*atanh(c*x))*(c**2*d**2 + e**2)*polylog(2, 1 - 2/(-c*x + 1))/c**3 - b**2*e**3*(a + b*atanh(c*x))*log(2/(-c*x + 1))/(2*c**4) - 3*b**2*e*(a + b*atanh(c*x))*(6*c**2*d**2 + e**2)*log(2/(-c*x + 1))/(2*c**4) + 3*b*d*e**2*x**2*(a + b*atanh(c*x))**2/(2*c) + b*e**3*x**3*(a + b*atanh(c*x))**2/(4*c) - 3*b*d*e**2*(a + b*atanh(c*x))**2/(2*c**3) - 3*b*d*(a + b*atanh(c*x))**2*(c**2*d**2 + e**2)*log(2/(-c*x + 1))/c**3 + 3*b*e*x*(a + b*atanh(c*x))**2*(6*c**2*d**2 + e**2)/(4*c**3) + b*e**3*(a + b*atanh(c*x))**2/(4*c**4) + 3*b*e*(a + b*atanh(c*x))**2*(6*c**2*d**2 + e**2)/(4*c**4) + (a + b*atanh(c*x))**3*(d + e*x)**4/(4*e) + d*(a + b*atanh(c*x))**3*(c**2*d**2 + e**2)/c**3 - (a + b*atanh(c*x))**3*(c**4*d**4 + 6*c**2*d**2*e**2 + e**4)/(4*c**4*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))**3*(d + e*x)**2,
        variable=x,
        num_steps=20,
        integral=a*b**2*e**2*x/c**2 - 3*b**3*d*e*polylog(2, 1 - 2/(-c*x + 1))/c**2 + b**3*e**2*x*atanh(c*x)/c**2 + b**3*e**2*log(-c**2*x**2 + 1)/(2*c**3) + b**3*(3*c**2*d**2 + e**2)*polylog(3, 1 - 2/(-c*x + 1))/(2*c**3) - 6*b**2*d*e*(a + b*atanh(c*x))*log(2/(-c*x + 1))/c**2 - b**2*(a + b*atanh(c*x))*(3*c**2*d**2 + e**2)*polylog(2, 1 - 2/(-c*x + 1))/c**3 + 3*b*d*e*x*(a + b*atanh(c*x))**2/c + b*e**2*x**2*(a + b*atanh(c*x))**2/(2*c) + 3*b*d*e*(a + b*atanh(c*x))**2/c**2 - b*e**2*(a + b*atanh(c*x))**2/(2*c**3) - b*(a + b*atanh(c*x))**2*(3*c**2*d**2 + e**2)*log(2/(-c*x + 1))/c**3 - d*(a + b*atanh(c*x))**3*(d**2 + 3*e**2/c**2)/(3*e) + (a + b*atanh(c*x))**3*(d + e*x)**3/(3*e) + (a + b*atanh(c*x))**3*(3*c**2*d**2 + e**2)/(3*c**3),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))**3*(d + e*x),
        variable=x,
        num_steps=14,
        integral=3*b**3*d*polylog(3, 1 - 2/(-c*x + 1))/(2*c) - 3*b**3*e*polylog(2, 1 - 2/(-c*x + 1))/(2*c**2) - 3*b**2*d*(a + b*atanh(c*x))*polylog(2, 1 - 2/(-c*x + 1))/c - 3*b**2*e*(a + b*atanh(c*x))*log(2/(-c*x + 1))/c**2 - 3*b*d*(a + b*atanh(c*x))**2*log(2/(-c*x + 1))/c + 3*b*e*x*(a + b*atanh(c*x))**2/(2*c) + 3*b*e*(a + b*atanh(c*x))**2/(2*c**2) + (a + b*atanh(c*x))**3*(d + e*x)**2/(2*e) - (a + b*atanh(c*x))**3*(d**2 + e**2/c**2)/(2*e) + d*(a + b*atanh(c*x))**3/c,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))**3/(d + e*x),
        variable=x,
        num_steps=1,
        integral=3*b**3*polylog(4, 1 - 2/(c*x + 1))/(4*e) - 3*b**3*polylog(4, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/(4*e) + 3*b**2*(a + b*atanh(c*x))*polylog(3, 1 - 2/(c*x + 1))/(2*e) - 3*b**2*(a + b*atanh(c*x))*polylog(3, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/(2*e) + 3*b*(a + b*atanh(c*x))**2*polylog(2, 1 - 2/(c*x + 1))/(2*e) - 3*b*(a + b*atanh(c*x))**2*polylog(2, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/(2*e) + (a + b*atanh(c*x))**3*log(2*c*(d + e*x)/((c*d + e)*(c*x + 1)))/e - (a + b*atanh(c*x))**3*log(2/(c*x + 1))/e,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))**3/(d + e*x)**2,
        variable=x,
        num_steps=9,
        integral=-3*b**3*c*polylog(3, 1 - 2/(c*x + 1))/(2*c**2*d**2 - 2*e**2) + 3*b**3*c*polylog(3, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/(2*c**2*d**2 - 2*e**2) + 3*b**3*c*polylog(3, 1 - 2/(c*x + 1))/(e*(4*c*d - 4*e)) - 3*b**3*c*polylog(3, 1 - 2/(-c*x + 1))/(4*e*(c*d + e)) - 3*b**2*c*(a + b*atanh(c*x))*polylog(2, 1 - 2/(c*x + 1))/(c**2*d**2 - e**2) + 3*b**2*c*(a + b*atanh(c*x))*polylog(2, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/(c**2*d**2 - e**2) + 3*b**2*c*(a + b*atanh(c*x))*polylog(2, 1 - 2/(c*x + 1))/(e*(2*c*d - 2*e)) + 3*b**2*c*(a + b*atanh(c*x))*polylog(2, 1 - 2/(-c*x + 1))/(2*e*(c*d + e)) - 3*b*c*(a + b*atanh(c*x))**2*log(2*c*(d + e*x)/((c*d + e)*(c*x + 1)))/(c**2*d**2 - e**2) + 3*b*c*(a + b*atanh(c*x))**2*log(2/(c*x + 1))/(c**2*d**2 - e**2) - 3*b*c*(a + b*atanh(c*x))**2*log(2/(c*x + 1))/(e*(2*c*d - 2*e)) + 3*b*c*(a + b*atanh(c*x))**2*log(2/(-c*x + 1))/(2*e*(c*d + e)) - (a + b*atanh(c*x))**3/(e*(d + e*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))**3/(d + e*x)**3,
        variable=x,
        num_steps=21,
        integral=-3*b**3*c**3*d*polylog(3, 1 - 2/(c*x + 1))/(2*(c*d - e)**2*(c*d + e)**2) + 3*b**3*c**3*d*polylog(3, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/(2*(c*d - e)**2*(c*d + e)**2) + 3*b**3*c**2*e*polylog(2, 1 - 2/(c*x + 1))/(2*(c*d - e)**2*(c*d + e)**2) - 3*b**3*c**2*e*polylog(2, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/(2*(c*d - e)**2*(c*d + e)**2) - 3*b**3*c**2*polylog(2, 1 - 2/(-c*x + 1))/((c*d + e)**2*(4*c*d - 4*e)) - 3*b**3*c**2*polylog(2, 1 - 2/(c*x + 1))/(4*(c*d - e)**2*(c*d + e)) - 3*b**3*c**2*polylog(3, 1 - 2/(-c*x + 1))/(8*e*(c*d + e)**2) + 3*b**3*c**2*polylog(3, 1 - 2/(c*x + 1))/(8*e*(c*d - e)**2) - 3*b**2*c**3*d*(a + b*atanh(c*x))*polylog(2, 1 - 2/(c*x + 1))/((c*d - e)**2*(c*d + e)**2) + 3*b**2*c**3*d*(a + b*atanh(c*x))*polylog(2, -2*c*(d + e*x)/((c*d + e)*(c*x + 1)) + 1)/((c*d - e)**2*(c*d + e)**2) + 3*b**2*c**2*e*(a + b*atanh(c*x))*log(2*c*(d + e*x)/((c*d + e)*(c*x + 1)))/((c*d - e)**2*(c*d + e)**2) - 3*b**2*c**2*e*(a + b*atanh(c*x))*log(2/(c*x + 1))/((c*d - e)**2*(c*d + e)**2) - 3*b**2*c**2*(a + b*atanh(c*x))*log(2/(-c*x + 1))/((c*d + e)**2*(2*c*d - 2*e)) + 3*b**2*c**2*(a + b*atanh(c*x))*log(2/(c*x + 1))/(2*(c*d - e)**2*(c*d + e)) + 3*b**2*c**2*(a + b*atanh(c*x))*polylog(2, 1 - 2/(-c*x + 1))/(4*e*(c*d + e)**2) + 3*b**2*c**2*(a + b*atanh(c*x))*polylog(2, 1 - 2/(c*x + 1))/(4*e*(c*d - e)**2) - 3*b*c**3*d*(a + b*atanh(c*x))**2*log(2*c*(d + e*x)/((c*d + e)*(c*x + 1)))/((c*d - e)**2*(c*d + e)**2) + 3*b*c**3*d*(a + b*atanh(c*x))**2*log(2/(c*x + 1))/((c*d - e)**2*(c*d + e)**2) + 3*b*c**2*(a + b*atanh(c*x))**2*log(2/(-c*x + 1))/(4*e*(c*d + e)**2) - 3*b*c**2*(a + b*atanh(c*x))**2*log(2/(c*x + 1))/(4*e*(c*d - e)**2) + 3*b*c*(a + b*atanh(c*x))**2/((d + e*x)*(2*c**2*d**2 - 2*e**2)) - (a + b*atanh(c*x))**3/(2*e*(d + e*x)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x))/(2*c*x + 1),
        variable=x,
        num_steps=4,
        integral=-b*polylog(2, -2*c*x - 1)/(4*c) + b*polylog(2, 2*c*x/3 + sympy.S(1)/3)/(4*c) + (a - b*atanh(sympy.S.Half))*log(-(2*c*x + 1)/(2*d))/(2*c),
        alternative_integral=-b*polylog(2, 1 - (4*c*x + 2)/(3*c*x + 3))/(4*c) + b*polylog(2, 1 - 2/(c*x + 1))/(4*c) + (a + b*atanh(c*x))*log((4*c*x + 2)/(3*c*x + 3))/(2*c) - (a + b*atanh(c*x))*log(2/(c*x + 1))/(2*c),
    ),
    RubiTestSuiteCase(
        integrand=atanh(x)/(-sqrt(2)*x + 1),
        variable=x,
        num_steps=4,
        integral=-sqrt(2)*log(-sqrt(2)*x + 1)*atanh(sqrt(2)/2)/2 - sqrt(2)*polylog(2, -(-2*x + sqrt(2))/(2 - sqrt(2)))/4 + sqrt(2)*polylog(2, (-2*x + sqrt(2))/(sqrt(2) + 2))/4,
        alternative_integral=-sqrt(2)*log(-(2 + 2*sqrt(2))*(-sqrt(2)*x + 1)/(x + 1))*atanh(x)/2 + sqrt(2)*log(2/(x + 1))*atanh(x)/2 + sqrt(2)*polylog(2, 1 + (2 + 2*sqrt(2))*(-sqrt(2)*x + 1)/(x + 1))/4 - sqrt(2)*polylog(2, 1 - 2/(x + 1))/4,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**2))*(d + e*x)**3,
        variable=x,
        num_steps=13,
        integral=2*b*d*e**2*x/c + b*e**3*x**2/(4*c) - b*(c**2*d**4 - 6*c*d**2*e**2 + e**4)*log(c*x**2 + 1)/(8*c**2*e) + b*(c**2*d**4 + 6*c*d**2*e**2 + e**4)*log(-c*x**2 + 1)/(8*c**2*e) + b*d*(c*d**2 - e**2)*atan(sqrt(c)*x)/c**(sympy.S(3)/2) - b*d*(c*d**2 + e**2)*atanh(sqrt(c)*x)/c**(sympy.S(3)/2) + (a + b*atanh(c*x**2))*(d + e*x)**4/(4*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**2))*(d + e*x)**2,
        variable=x,
        num_steps=11,
        integral=-b*d*(c*d**2 - 3*e**2)*log(c*x**2 + 1)/(6*c*e) + b*d*(c*d**2 + 3*e**2)*log(-c*x**2 + 1)/(6*c*e) + 2*b*e**2*x/(3*c) + b*(3*c*d**2 - e**2)*atan(sqrt(c)*x)/(3*c**(sympy.S(3)/2)) - b*(3*c*d**2 + e**2)*atanh(sqrt(c)*x)/(3*c**(sympy.S(3)/2)) + (a + b*atanh(c*x**2))*(d + e*x)**3/(3*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**2))*(d + e*x),
        variable=x,
        num_steps=10,
        integral=-b*(c*d**2 - e**2)*log(c*x**2 + 1)/(4*c*e) + b*(c*d**2 + e**2)*log(-c*x**2 + 1)/(4*c*e) + b*d*atan(sqrt(c)*x)/sqrt(c) - b*d*atanh(sqrt(c)*x)/sqrt(c) + (a + b*atanh(c*x**2))*(d + e*x)**2/(2*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**2))/(d + e*x),
        variable=x,
        num_steps=19,
        integral=b*log(-e*(sqrt(c)*x + 1)/(sqrt(c)*d - e))*log(d + e*x)/(2*e) + b*log(e*(-sqrt(c)*x + 1)/(sqrt(c)*d + e))*log(d + e*x)/(2*e) - b*log(-e*(x*sqrt(-c) + 1)/(d*sqrt(-c) - e))*log(d + e*x)/(2*e) - b*log(e*(-x*sqrt(-c) + 1)/(d*sqrt(-c) + e))*log(d + e*x)/(2*e) + b*polylog(2, sqrt(c)*(d + e*x)/(sqrt(c)*d - e))/(2*e) + b*polylog(2, sqrt(c)*(d + e*x)/(sqrt(c)*d + e))/(2*e) - b*polylog(2, sqrt(-c)*(d + e*x)/(d*sqrt(-c) - e))/(2*e) - b*polylog(2, sqrt(-c)*(d + e*x)/(d*sqrt(-c) + e))/(2*e) + (a + b*atanh(c*x**2))*log(d + e*x)/e,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**2))/(d + e*x)**2,
        variable=x,
        num_steps=9,
        integral=b*sqrt(c)*atan(sqrt(c)*x)/(c*d**2 + e**2) - b*sqrt(c)*atanh(sqrt(c)*x)/(c*d**2 - e**2) + 2*b*c*d*e*log(d + e*x)/(c**2*d**4 - e**4) + b*c*d*log(c*x**2 + 1)/(2*e*(c*d**2 + e**2)) - b*c*d*log(-c*x**2 + 1)/(2*e*(c*d**2 - e**2)) - (a + b*atanh(c*x**2))/(e*(d + e*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**2))/(d + e*x)**3,
        variable=x,
        num_steps=9,
        integral=b*c**(sympy.S(3)/2)*d*atan(sqrt(c)*x)/(c*d**2 + e**2)**2 - b*c**(sympy.S(3)/2)*d*atanh(sqrt(c)*x)/(c*d**2 - e**2)**2 - b*c*d*e/((d + e*x)*(c**2*d**4 - e**4)) + b*c*e*(3*c**2*d**4 + e**4)*log(d + e*x)/(c**2*d**4 - e**4)**2 + b*c*(c*d**2 - e**2)*log(c*x**2 + 1)/(4*e*(c*d**2 + e**2)**2) - b*c*(c*d**2 + e**2)*log(-c*x**2 + 1)/(4*e*(c*d**2 - e**2)**2) - (a + b*atanh(c*x**2))/(2*e*(d + e*x)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**2))**2*(d + e*x),
        variable=x,
        num_steps=77,
        integral=a**2*d*x - a*b*d*x*log(-c*x**2 + 1) + a*b*d*x*log(c*x**2 + 1) + 2*a*b*d*atan(sqrt(c)*x)/sqrt(c) - 2*a*b*d*atanh(sqrt(c)*x)/sqrt(c) + b**2*d*x*log(-c*x**2 + 1)**2/4 - b**2*d*x*log(-c*x**2 + 1)*log(c*x**2 + 1)/2 + b**2*d*x*log(c*x**2 + 1)**2/4 - b**2*e*polylog(2, 1 - 2/(-c*x**2 + 1))/(2*c) + b**2*d*log((1 - I)*(sqrt(c)*x + 1)/(-I*sqrt(c)*x + 1))*atan(sqrt(c)*x)/sqrt(c) + b**2*d*log((1 + I)*(-sqrt(c)*x + 1)/(-I*sqrt(c)*x + 1))*atan(sqrt(c)*x)/sqrt(c) + b**2*d*log(-2*sqrt(c)*(-x*sqrt(-c) + 1)/((-sqrt(c) + sqrt(-c))*(sqrt(c)*x + 1)))*atanh(sqrt(c)*x)/sqrt(c) + b**2*d*log(2*sqrt(c)*(x*sqrt(-c) + 1)/((sqrt(c) + sqrt(-c))*(sqrt(c)*x + 1)))*atanh(sqrt(c)*x)/sqrt(c) + 2*b**2*d*log(2/(-sqrt(c)*x + 1))*atanh(sqrt(c)*x)/sqrt(c) - 2*b**2*d*log(2/(sqrt(c)*x + 1))*atanh(sqrt(c)*x)/sqrt(c) - b**2*d*log(-c*x**2 + 1)*atan(sqrt(c)*x)/sqrt(c) + b**2*d*log(-c*x**2 + 1)*atanh(sqrt(c)*x)/sqrt(c) + b**2*d*log(c*x**2 + 1)*atan(sqrt(c)*x)/sqrt(c) - b**2*d*log(c*x**2 + 1)*atanh(sqrt(c)*x)/sqrt(c) - 2*b**2*d*log(2/(-I*sqrt(c)*x + 1))*atan(sqrt(c)*x)/sqrt(c) + 2*b**2*d*log(2/(I*sqrt(c)*x + 1))*atan(sqrt(c)*x)/sqrt(c) + I*b**2*d*atan(sqrt(c)*x)**2/sqrt(c) - b**2*d*atanh(sqrt(c)*x)**2/sqrt(c) + b**2*d*polylog(2, 1 - 2/(-sqrt(c)*x + 1))/sqrt(c) + b**2*d*polylog(2, 1 - 2/(sqrt(c)*x + 1))/sqrt(c) + I*b**2*d*polylog(2, 1 - 2/(-I*sqrt(c)*x + 1))/sqrt(c) + I*b**2*d*polylog(2, 1 - 2/(I*sqrt(c)*x + 1))/sqrt(c) - I*b**2*d*polylog(2, -(1 - I)*(sqrt(c)*x + 1)/(-I*sqrt(c)*x + 1) + 1)/(2*sqrt(c)) - I*b**2*d*polylog(2, -(1 + I)*(-sqrt(c)*x + 1)/(-I*sqrt(c)*x + 1) + 1)/(2*sqrt(c)) - b**2*d*polylog(2, 2*sqrt(c)*(-x*sqrt(-c) + 1)/((-sqrt(c) + sqrt(-c))*(sqrt(c)*x + 1)) + 1)/(2*sqrt(c)) - b**2*d*polylog(2, -2*sqrt(c)*(x*sqrt(-c) + 1)/((sqrt(c) + sqrt(-c))*(sqrt(c)*x + 1)) + 1)/(2*sqrt(c)) - b*e*(a + b*atanh(c*x**2))*log(2/(-c*x**2 + 1))/c + e*x**2*(a + b*atanh(c*x**2))**2/2 + e*(a + b*atanh(c*x**2))**2/(2*c),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**2))**2/(d + e*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*atanh(c*x**2))**2/(d + e*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**2))**2/(d + e*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*atanh(c*x**2))**2/(d + e*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**3))*(d + e*x)**2,
        variable=x,
        num_steps=24,
        integral=-b*(c*d**3 - e**3)*log(c*x**3 + 1)/(6*c*e) + b*(c*d**3 + e**3)*log(-c*x**3 + 1)/(6*c*e) + b*d**2*log(-c**(sympy.S(2)/3)*x**2 + 1)/(2*c**(sympy.S(1)/3)) - b*d**2*log(c**(sympy.S(4)/3)*x**4 + c**(sympy.S(2)/3)*x**2 + 1)/(4*c**(sympy.S(1)/3)) + sqrt(3)*b*d**2*atan(sqrt(3)*(2*c**(sympy.S(2)/3)*x**2 + 1)/3)/(2*c**(sympy.S(1)/3)) + b*d*e*log(c**(sympy.S(2)/3)*x**2 - c**(sympy.S(1)/3)*x + 1)/(4*c**(sympy.S(2)/3)) - b*d*e*log(c**(sympy.S(2)/3)*x**2 + c**(sympy.S(1)/3)*x + 1)/(4*c**(sympy.S(2)/3)) + sqrt(3)*b*d*e*atan(2*sqrt(3)*c**(sympy.S(1)/3)*x/3 - sqrt(3)/3)/(2*c**(sympy.S(2)/3)) + sqrt(3)*b*d*e*atan(2*sqrt(3)*c**(sympy.S(1)/3)*x/3 + sqrt(3)/3)/(2*c**(sympy.S(2)/3)) - b*d*e*atanh(c**(sympy.S(1)/3)*x)/c**(sympy.S(2)/3) + (a + b*atanh(c*x**3))*(d + e*x)**3/(3*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**3))*(d + e*x),
        variable=x,
        num_steps=22,
        integral=-b*d**2*atanh(c*x**3)/(2*e) + b*d*log(-c**(sympy.S(2)/3)*x**2 + 1)/(2*c**(sympy.S(1)/3)) - b*d*log(c**(sympy.S(4)/3)*x**4 + c**(sympy.S(2)/3)*x**2 + 1)/(4*c**(sympy.S(1)/3)) + sqrt(3)*b*d*atan(sqrt(3)*(2*c**(sympy.S(2)/3)*x**2 + 1)/3)/(2*c**(sympy.S(1)/3)) + b*e*log(c**(sympy.S(2)/3)*x**2 - c**(sympy.S(1)/3)*x + 1)/(8*c**(sympy.S(2)/3)) - b*e*log(c**(sympy.S(2)/3)*x**2 + c**(sympy.S(1)/3)*x + 1)/(8*c**(sympy.S(2)/3)) + sqrt(3)*b*e*atan(2*sqrt(3)*c**(sympy.S(1)/3)*x/3 - sqrt(3)/3)/(4*c**(sympy.S(2)/3)) + sqrt(3)*b*e*atan(2*sqrt(3)*c**(sympy.S(1)/3)*x/3 + sqrt(3)/3)/(4*c**(sympy.S(2)/3)) - b*e*atanh(c**(sympy.S(1)/3)*x)/(2*c**(sympy.S(2)/3)) + (a + b*atanh(c*x**3))*(d + e*x)**2/(2*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**3))/(d + e*x),
        variable=x,
        num_steps=25,
        integral=-b*log(-e*(c**(sympy.S(1)/3)*x + 1)/(c**(sympy.S(1)/3)*d - e))*log(d + e*x)/(2*e) + b*log(e*(-c**(sympy.S(1)/3)*x + 1)/(c**(sympy.S(1)/3)*d + e))*log(d + e*x)/(2*e) + b*log(-e*(c**(sympy.S(1)/3)*x + (-1)**(sympy.S(1)/3))/(c**(sympy.S(1)/3)*d - (-1)**(sympy.S(1)/3)*e))*log(d + e*x)/(2*e) - b*log(-e*(c**(sympy.S(1)/3)*x + (-1)**(sympy.S(2)/3))/(c**(sympy.S(1)/3)*d - (-1)**(sympy.S(2)/3)*e))*log(d + e*x)/(2*e) - b*log((-1)**(sympy.S(1)/3)*e*((-1)**(sympy.S(2)/3)*c**(sympy.S(1)/3)*x + 1)/(c**(sympy.S(1)/3)*d + (-1)**(sympy.S(1)/3)*e))*log(d + e*x)/(2*e) + b*log((-1)**(sympy.S(2)/3)*e*((-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3)*x + 1)/(c**(sympy.S(1)/3)*d + (-1)**(sympy.S(2)/3)*e))*log(d + e*x)/(2*e) - b*polylog(2, c**(sympy.S(1)/3)*(d + e*x)/(c**(sympy.S(1)/3)*d - e))/(2*e) + b*polylog(2, c**(sympy.S(1)/3)*(d + e*x)/(c**(sympy.S(1)/3)*d + e))/(2*e) + b*polylog(2, c**(sympy.S(1)/3)*(d + e*x)/(c**(sympy.S(1)/3)*d - (-1)**(sympy.S(1)/3)*e))/(2*e) - b*polylog(2, c**(sympy.S(1)/3)*(d + e*x)/(c**(sympy.S(1)/3)*d + (-1)**(sympy.S(1)/3)*e))/(2*e) - b*polylog(2, c**(sympy.S(1)/3)*(d + e*x)/(c**(sympy.S(1)/3)*d - (-1)**(sympy.S(2)/3)*e))/(2*e) + b*polylog(2, c**(sympy.S(1)/3)*(d + e*x)/(c**(sympy.S(1)/3)*d + (-1)**(sympy.S(2)/3)*e))/(2*e) + (a + b*atanh(c*x**3))*log(d + e*x)/e,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*x**3))/(d + e*x)**2,
        variable=x,
        num_steps=19,
        integral=-b*c**(sympy.S(1)/3)*(c**(sympy.S(1)/3)*d - e)*log(c**(sympy.S(2)/3)*x**2 + c**(sympy.S(1)/3)*x + 1)/(4*c*d**3 + 4*e**3) + b*c**(sympy.S(1)/3)*(c**(sympy.S(1)/3)*d - e)*log(-c**(sympy.S(1)/3)*x + 1)/(2*c*d**3 + 2*e**3) - b*c**(sympy.S(1)/3)*(c**(sympy.S(1)/3)*d + e)*log(c**(sympy.S(2)/3)*x**2 - c**(sympy.S(1)/3)*x + 1)/(4*c*d**3 - 4*e**3) - sqrt(3)*b*c**(sympy.S(1)/3)*(c**(sympy.S(1)/3)*d + e)*atan(sqrt(3)*(2*c**(sympy.S(1)/3)*x + 1)/3)/(2*c*d**3 + 2*e**3) + b*c**(sympy.S(1)/3)*(c**(sympy.S(1)/3)*d + e)*log(c**(sympy.S(1)/3)*x + 1)/(2*c*d**3 - 2*e**3) - sqrt(3)*b*c**(sympy.S(1)/3)*atan(sqrt(3)*(-2*c**(sympy.S(1)/3)*x + 1)/3)/(2*c**(sympy.S(2)/3)*d**2 + 2*c**(sympy.S(1)/3)*d*e + 2*e**2) - 3*b*c*d**2*e**2*log(d + e*x)/(c**2*d**6 - e**6) - b*c*d**2*log(-c*x**3 + 1)/(2*e*(c*d**3 + e**3)) + b*c*d**2*log(c*x**3 + 1)/(2*e*(c*d**3 - e**3)) - (a + b*atanh(c*x**3))/(e*(d + e*x)),
    ),
    RubiTestSuiteCase(
        integrand=x**3*(a + b*atanh(c*sqrt(x)))/(-c**2*x + 1),
        variable=x,
        num_steps=19,
        integral=-b*x**(sympy.S(5)/2)/(15*c**3) - 5*b*x**(sympy.S(3)/2)/(18*c**5) - 11*b*sqrt(x)/(6*c**7) + 11*b*atanh(c*sqrt(x))/(6*c**8) + b*polylog(2, 1 - 2/(-c*sqrt(x) + 1))/c**8 - x**3*(a + b*atanh(c*sqrt(x)))/(3*c**2) - x**2*(a + b*atanh(c*sqrt(x)))/(2*c**4) - x*(a + b*atanh(c*sqrt(x)))/c**6 + (2*a + 2*b*atanh(c*sqrt(x)))*log(2/(-c*sqrt(x) + 1))/c**8 - (a + b*atanh(c*sqrt(x)))**2/(b*c**8),
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*atanh(c*sqrt(x)))/(-c**2*x + 1),
        variable=x,
        num_steps=14,
        integral=-b*x**(sympy.S(3)/2)/(6*c**3) - 3*b*sqrt(x)/(2*c**5) + 3*b*atanh(c*sqrt(x))/(2*c**6) + b*polylog(2, 1 - 2/(-c*sqrt(x) + 1))/c**6 - x**2*(a + b*atanh(c*sqrt(x)))/(2*c**2) - x*(a + b*atanh(c*sqrt(x)))/c**4 + (2*a + 2*b*atanh(c*sqrt(x)))*log(2/(-c*sqrt(x) + 1))/c**6 - (a + b*atanh(c*sqrt(x)))**2/(b*c**6),
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*atanh(c*sqrt(x)))/(-c**2*x + 1),
        variable=x,
        num_steps=9,
        integral=-b*sqrt(x)/c**3 + b*atanh(c*sqrt(x))/c**4 + b*polylog(2, 1 - 2/(-c*sqrt(x) + 1))/c**4 - x*(a + b*atanh(c*sqrt(x)))/c**2 + (2*a + 2*b*atanh(c*sqrt(x)))*log(2/(-c*sqrt(x) + 1))/c**4 - (a + b*atanh(c*sqrt(x)))**2/(b*c**4),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*sqrt(x)))/(-c**2*x + 1),
        variable=x,
        num_steps=5,
        integral=b*polylog(2, 1 - 2/(-c*sqrt(x) + 1))/c**2 + (2*a + 2*b*atanh(c*sqrt(x)))*log(2/(-c*sqrt(x) + 1))/c**2 - (a + b*atanh(c*sqrt(x)))**2/(b*c**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*sqrt(x)))/(x*(-c**2*x + 1)),
        variable=x,
        num_steps=5,
        integral=-b*polylog(2, -1 + 2/(c*sqrt(x) + 1)) + (2*a + 2*b*atanh(c*sqrt(x)))*log(2 - 2/(c*sqrt(x) + 1)) + (a + b*atanh(c*sqrt(x)))**2/b,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*sqrt(x)))/(x**2*(-c**2*x + 1)),
        variable=x,
        num_steps=9,
        integral=b*c**2*atanh(c*sqrt(x)) - b*c**2*polylog(2, -1 + 2/(c*sqrt(x) + 1)) - b*c/sqrt(x) + 2*c**2*(a + b*atanh(c*sqrt(x)))*log(2 - 2/(c*sqrt(x) + 1)) - (a + b*atanh(c*sqrt(x)))/x + c**2*(a + b*atanh(c*sqrt(x)))**2/b,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*sqrt(x)))/(x**3*(-c**2*x + 1)),
        variable=x,
        num_steps=14,
        integral=3*b*c**4*atanh(c*sqrt(x))/2 - b*c**4*polylog(2, -1 + 2/(c*sqrt(x) + 1)) - 3*b*c**3/(2*sqrt(x)) - b*c/(6*x**(sympy.S(3)/2)) + 2*c**4*(a + b*atanh(c*sqrt(x)))*log(2 - 2/(c*sqrt(x) + 1)) - c**2*(a + b*atanh(c*sqrt(x)))/x - (a + b*atanh(c*sqrt(x)))/(2*x**2) + c**4*(a + b*atanh(c*sqrt(x)))**2/b,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*sqrt(x)))/(x**4*(-c**2*x + 1)),
        variable=x,
        num_steps=20,
        integral=11*b*c**6*atanh(c*sqrt(x))/6 - b*c**6*polylog(2, -1 + 2/(c*sqrt(x) + 1)) - 11*b*c**5/(6*sqrt(x)) - 5*b*c**3/(18*x**(sympy.S(3)/2)) - b*c/(15*x**(sympy.S(5)/2)) + 2*c**6*(a + b*atanh(c*sqrt(x)))*log(2 - 2/(c*sqrt(x) + 1)) - c**4*(a + b*atanh(c*sqrt(x)))/x - c**2*(a + b*atanh(c*sqrt(x)))/(2*x**2) - (a + b*atanh(c*sqrt(x)))/(3*x**3) + c**6*(a + b*atanh(c*sqrt(x)))**2/b,
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*atanh(c*sqrt(x)))/(d + e*x),
        variable=x,
        num_steps=20,
        integral=b*d**2*polylog(2, 1 - 2/(c*sqrt(x) + 1))/e**3 - b*d**2*polylog(2, -2*c*(-sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) - sqrt(e))) + 1)/(2*e**3) - b*d**2*polylog(2, -2*c*(sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) + sqrt(e))) + 1)/(2*e**3) - b*d*sqrt(x)/(c*e**2) + b*x**(sympy.S(3)/2)/(6*c*e) + b*d*atanh(c*sqrt(x))/(c**2*e**2) + b*sqrt(x)/(2*c**3*e) - b*atanh(c*sqrt(x))/(2*c**4*e) + d**2*(a + b*atanh(c*sqrt(x)))*log(2*c*(-sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) - sqrt(e))))/e**3 + d**2*(a + b*atanh(c*sqrt(x)))*log(2*c*(sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) + sqrt(e))))/e**3 - 2*d**2*(a + b*atanh(c*sqrt(x)))*log(2/(c*sqrt(x) + 1))/e**3 - d*x*(a + b*atanh(c*sqrt(x)))/e**2 + x**2*(a + b*atanh(c*sqrt(x)))/(2*e),
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*atanh(c*sqrt(x)))/(d + e*x),
        variable=x,
        num_steps=15,
        integral=-b*d*polylog(2, 1 - 2/(c*sqrt(x) + 1))/e**2 + b*d*polylog(2, -2*c*(-sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) - sqrt(e))) + 1)/(2*e**2) + b*d*polylog(2, -2*c*(sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) + sqrt(e))) + 1)/(2*e**2) + b*sqrt(x)/(c*e) - b*atanh(c*sqrt(x))/(c**2*e) - d*(a + b*atanh(c*sqrt(x)))*log(2*c*(-sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) - sqrt(e))))/e**2 - d*(a + b*atanh(c*sqrt(x)))*log(2*c*(sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) + sqrt(e))))/e**2 + 2*d*(a + b*atanh(c*sqrt(x)))*log(2/(c*sqrt(x) + 1))/e**2 + x*(a + b*atanh(c*sqrt(x)))/e,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*sqrt(x)))/(d + e*x),
        variable=x,
        num_steps=11,
        integral=b*polylog(2, 1 - 2/(c*sqrt(x) + 1))/e - b*polylog(2, -2*c*(-sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) - sqrt(e))) + 1)/(2*e) - b*polylog(2, -2*c*(sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) + sqrt(e))) + 1)/(2*e) + (a + b*atanh(c*sqrt(x)))*log(2*c*(-sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) - sqrt(e))))/e + (a + b*atanh(c*sqrt(x)))*log(2*c*(sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) + sqrt(e))))/e - (2*a + 2*b*atanh(c*sqrt(x)))*log(2/(c*sqrt(x) + 1))/e,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*sqrt(x)))/(x*(d + e*x)),
        variable=x,
        num_steps=15,
        integral=a*log(x)/d - b*polylog(2, -c*sqrt(x))/d + b*polylog(2, c*sqrt(x))/d - b*polylog(2, 1 - 2/(c*sqrt(x) + 1))/d + b*polylog(2, -2*c*(-sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) - sqrt(e))) + 1)/(2*d) + b*polylog(2, -2*c*(sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) + sqrt(e))) + 1)/(2*d) - (a + b*atanh(c*sqrt(x)))*log(2*c*(-sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) - sqrt(e))))/d - (a + b*atanh(c*sqrt(x)))*log(2*c*(sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) + sqrt(e))))/d + (2*a + 2*b*atanh(c*sqrt(x)))*log(2/(c*sqrt(x) + 1))/d,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*sqrt(x)))/(x**2*(d + e*x)),
        variable=x,
        num_steps=19,
        integral=-a*e*log(x)/d**2 + b*c**2*atanh(c*sqrt(x))/d - b*c/(d*sqrt(x)) + b*e*polylog(2, -c*sqrt(x))/d**2 - b*e*polylog(2, c*sqrt(x))/d**2 + b*e*polylog(2, 1 - 2/(c*sqrt(x) + 1))/d**2 - b*e*polylog(2, -2*c*(-sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) - sqrt(e))) + 1)/(2*d**2) - b*e*polylog(2, -2*c*(sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) + sqrt(e))) + 1)/(2*d**2) - (a + b*atanh(c*sqrt(x)))/(d*x) + e*(a + b*atanh(c*sqrt(x)))*log(2*c*(-sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) - sqrt(e))))/d**2 + e*(a + b*atanh(c*sqrt(x)))*log(2*c*(sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) + sqrt(e))))/d**2 - 2*e*(a + b*atanh(c*sqrt(x)))*log(2/(c*sqrt(x) + 1))/d**2,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atanh(c*sqrt(x)))/(x**3*(d + e*x)),
        variable=x,
        num_steps=24,
        integral=a*e**2*log(x)/d**3 + b*c**4*atanh(c*sqrt(x))/(2*d) - b*c**3/(2*d*sqrt(x)) - b*c**2*e*atanh(c*sqrt(x))/d**2 - b*c/(6*d*x**(sympy.S(3)/2)) + b*c*e/(d**2*sqrt(x)) - b*e**2*polylog(2, -c*sqrt(x))/d**3 + b*e**2*polylog(2, c*sqrt(x))/d**3 - b*e**2*polylog(2, 1 - 2/(c*sqrt(x) + 1))/d**3 + b*e**2*polylog(2, -2*c*(-sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) - sqrt(e))) + 1)/(2*d**3) + b*e**2*polylog(2, -2*c*(sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) + sqrt(e))) + 1)/(2*d**3) - (a + b*atanh(c*sqrt(x)))/(2*d*x**2) + e*(a + b*atanh(c*sqrt(x)))/(d**2*x) - e**2*(a + b*atanh(c*sqrt(x)))*log(2*c*(-sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) - sqrt(e))))/d**3 - e**2*(a + b*atanh(c*sqrt(x)))*log(2*c*(sqrt(e)*sqrt(x) + sqrt(-d))/((c*sqrt(x) + 1)*(c*sqrt(-d) + sqrt(e))))/d**3 + 2*e**2*(a + b*atanh(c*sqrt(x)))*log(2/(c*sqrt(x) + 1))/d**3,
    ),
]
