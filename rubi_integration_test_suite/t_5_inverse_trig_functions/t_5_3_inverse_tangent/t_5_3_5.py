# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 5 Inverse trig functions/5.3 Inverse tangent/5.3.5 u (a+b arctan(c+d x))^p.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '5 Inverse trig functions/5.3 Inverse tangent/5.3.5 u (a+b arctan(c+d x))^p.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e, f, m = symbols('a b c d e f m')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))*(c*e + d*e*x)**3,
        variable=x,
        num_steps=6,
        integral=b*e**3*x/4 - b*e**3*(c + d*x)**3/(12*d) - b*e**3*atan(c + d*x)/(4*d) + e**3*(a + b*atan(c + d*x))*(c + d*x)**4/(4*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))*(c*e + d*e*x)**2,
        variable=x,
        num_steps=6,
        integral=-b*e**2*(c + d*x)**2/(6*d) + b*e**2*log((c + d*x)**2 + 1)/(6*d) + e**2*(a + b*atan(c + d*x))*(c + d*x)**3/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))*(c*e + d*e*x),
        variable=x,
        num_steps=5,
        integral=-b*e*x/2 + b*e*atan(c + d*x)/(2*d) + e*(a + b*atan(c + d*x))*(c + d*x)**2/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))/(c*e + d*e*x),
        variable=x,
        num_steps=5,
        integral=a*log(c + d*x)/(d*e) + I*b*polylog(2, -I*(c + d*x))/(2*d*e) - I*b*polylog(2, I*(c + d*x))/(2*d*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))/(c*e + d*e*x)**2,
        variable=x,
        num_steps=7,
        integral=b*log(c + d*x)/(d*e**2) - b*log((c + d*x)**2 + 1)/(2*d*e**2) - (a + b*atan(c + d*x))/(d*e**2*(c + d*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))/(c*e + d*e*x)**3,
        variable=x,
        num_steps=5,
        integral=-b*atan(c + d*x)/(2*d*e**3) - b/(2*d*e**3*(c + d*x)) - (a + b*atan(c + d*x))/(2*d*e**3*(c + d*x)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2*(c*e + d*e*x)**3,
        variable=x,
        num_steps=13,
        integral=a*b*e**3*x/2 + b**2*e**3*(c + d*x)**2/(12*d) + b**2*e**3*(c + d*x)*atan(c + d*x)/(2*d) - b**2*e**3*log((c + d*x)**2 + 1)/(3*d) - b*e**3*(a + b*atan(c + d*x))*(c + d*x)**3/(6*d) + e**3*(a + b*atan(c + d*x))**2*(c + d*x)**4/(4*d) - e**3*(a + b*atan(c + d*x))**2/(4*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2*(c*e + d*e*x)**2,
        variable=x,
        num_steps=11,
        integral=b**2*e**2*x/3 - b**2*e**2*atan(c + d*x)/(3*d) - I*b**2*e**2*polylog(2, 1 - 2/(I*(c + d*x) + 1))/(3*d) - b*e**2*(a + b*atan(c + d*x))*(c + d*x)**2/(3*d) - 2*b*e**2*(a + b*atan(c + d*x))*log(2/(I*(c + d*x) + 1))/(3*d) + e**2*(a + b*atan(c + d*x))**2*(c + d*x)**3/(3*d) - I*e**2*(a + b*atan(c + d*x))**2/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2*(c*e + d*e*x),
        variable=x,
        num_steps=8,
        integral=-a*b*e*x - b**2*e*(c + d*x)*atan(c + d*x)/d + b**2*e*log((c + d*x)**2 + 1)/(2*d) + e*(a + b*atan(c + d*x))**2*(c + d*x)**2/(2*d) + e*(a + b*atan(c + d*x))**2/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2/(c*e + d*e*x),
        variable=x,
        num_steps=8,
        integral=b**2*polylog(3, -1 + 2/(I*(c + d*x) + 1))/(2*d*e) - b**2*polylog(3, 1 - 2/(I*(c + d*x) + 1))/(2*d*e) + I*b*(a + b*atan(c + d*x))*polylog(2, -1 + 2/(I*(c + d*x) + 1))/(d*e) - I*b*(a + b*atan(c + d*x))*polylog(2, 1 - 2/(I*(c + d*x) + 1))/(d*e) + 2*(a + b*atan(c + d*x))**2*atanh(1 - 2/(I*(c + d*x) + 1))/(d*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2/(c*e + d*e*x)**2,
        variable=x,
        num_steps=6,
        integral=-I*b**2*polylog(2, -1 + 2/(-I*(c + d*x) + 1))/(d*e**2) + 2*b*(a + b*atan(c + d*x))*log(2 - 2/(-I*(c + d*x) + 1))/(d*e**2) - I*(a + b*atan(c + d*x))**2/(d*e**2) - (a + b*atan(c + d*x))**2/(d*e**2*(c + d*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2/(c*e + d*e*x)**3,
        variable=x,
        num_steps=10,
        integral=b**2*log(c + d*x)/(d*e**3) - b**2*log((c + d*x)**2 + 1)/(2*d*e**3) - b*(a + b*atan(c + d*x))/(d*e**3*(c + d*x)) - (a + b*atan(c + d*x))**2/(2*d*e**3) - (a + b*atan(c + d*x))**2/(2*d*e**3*(c + d*x)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2/(c*e + d*e*x)**4,
        variable=x,
        num_steps=10,
        integral=-b**2*atan(c + d*x)/(3*d*e**4) + I*b**2*polylog(2, -1 + 2/(-I*(c + d*x) + 1))/(3*d*e**4) - b**2/(3*d*e**4*(c + d*x)) - 2*b*(a + b*atan(c + d*x))*log(2 - 2/(-I*(c + d*x) + 1))/(3*d*e**4) - b*(a + b*atan(c + d*x))/(3*d*e**4*(c + d*x)**2) + I*(a + b*atan(c + d*x))**2/(3*d*e**4) - (a + b*atan(c + d*x))**2/(3*d*e**4*(c + d*x)**3),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2/(c*e + d*e*x)**5,
        variable=x,
        num_steps=15,
        integral=-2*b**2*log(c + d*x)/(3*d*e**5) + b**2*log((c + d*x)**2 + 1)/(3*d*e**5) - b**2/(12*d*e**5*(c + d*x)**2) + b*(a + b*atan(c + d*x))/(2*d*e**5*(c + d*x)) - b*(a + b*atan(c + d*x))/(6*d*e**5*(c + d*x)**3) + (a + b*atan(c + d*x))**2/(4*d*e**5) - (a + b*atan(c + d*x))**2/(4*d*e**5*(c + d*x)**4),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**3*(c*e + d*e*x)**2,
        variable=x,
        num_steps=14,
        integral=a*b**2*e**2*x + b**3*e**2*(c + d*x)*atan(c + d*x)/d - b**3*e**2*log((c + d*x)**2 + 1)/(2*d) - b**3*e**2*polylog(3, 1 - 2/(I*(c + d*x) + 1))/(2*d) - I*b**2*e**2*(a + b*atan(c + d*x))*polylog(2, 1 - 2/(I*(c + d*x) + 1))/d - b*e**2*(a + b*atan(c + d*x))**2*(c + d*x)**2/(2*d) - b*e**2*(a + b*atan(c + d*x))**2*log(2/(I*(c + d*x) + 1))/d - b*e**2*(a + b*atan(c + d*x))**2/(2*d) + e**2*(a + b*atan(c + d*x))**3*(c + d*x)**3/(3*d) - I*e**2*(a + b*atan(c + d*x))**3/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**3*(c*e + d*e*x),
        variable=x,
        num_steps=10,
        integral=-3*I*b**3*e*polylog(2, 1 - 2/(I*(c + d*x) + 1))/(2*d) - 3*b**2*e*(a + b*atan(c + d*x))*log(2/(I*(c + d*x) + 1))/d - 3*b*e*(a + b*atan(c + d*x))**2*(c + d*x)/(2*d) - 3*I*b*e*(a + b*atan(c + d*x))**2/(2*d) + e*(a + b*atan(c + d*x))**3*(c + d*x)**2/(2*d) + e*(a + b*atan(c + d*x))**3/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**3/(c*e + d*e*x),
        variable=x,
        num_steps=10,
        integral=-3*I*b**3*polylog(4, -1 + 2/(I*(c + d*x) + 1))/(4*d*e) + 3*I*b**3*polylog(4, 1 - 2/(I*(c + d*x) + 1))/(4*d*e) + 3*b**2*(a + b*atan(c + d*x))*polylog(3, -1 + 2/(I*(c + d*x) + 1))/(2*d*e) - 3*b**2*(a + b*atan(c + d*x))*polylog(3, 1 - 2/(I*(c + d*x) + 1))/(2*d*e) + 3*I*b*(a + b*atan(c + d*x))**2*polylog(2, -1 + 2/(I*(c + d*x) + 1))/(2*d*e) - 3*I*b*(a + b*atan(c + d*x))**2*polylog(2, 1 - 2/(I*(c + d*x) + 1))/(2*d*e) + 2*(a + b*atan(c + d*x))**3*atanh(1 - 2/(I*(c + d*x) + 1))/(d*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**3/(c*e + d*e*x)**2,
        variable=x,
        num_steps=7,
        integral=3*b**3*polylog(3, -1 + 2/(-I*(c + d*x) + 1))/(2*d*e**2) - 3*I*b**2*(a + b*atan(c + d*x))*polylog(2, -1 + 2/(-I*(c + d*x) + 1))/(d*e**2) + 3*b*(a + b*atan(c + d*x))**2*log(2 - 2/(-I*(c + d*x) + 1))/(d*e**2) - I*(a + b*atan(c + d*x))**3/(d*e**2) - (a + b*atan(c + d*x))**3/(d*e**2*(c + d*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**3/(c*e + d*e*x)**3,
        variable=x,
        num_steps=9,
        integral=-3*I*b**3*polylog(2, -1 + 2/(-I*(c + d*x) + 1))/(2*d*e**3) + 3*b**2*(a + b*atan(c + d*x))*log(2 - 2/(-I*(c + d*x) + 1))/(d*e**3) - 3*I*b*(a + b*atan(c + d*x))**2/(2*d*e**3) - 3*b*(a + b*atan(c + d*x))**2/(2*d*e**3*(c + d*x)) - (a + b*atan(c + d*x))**3/(2*d*e**3) - (a + b*atan(c + d*x))**3/(2*d*e**3*(c + d*x)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**3/(c*e + d*e*x)**4,
        variable=x,
        num_steps=16,
        integral=b**3*log(c + d*x)/(d*e**4) - b**3*log((c + d*x)**2 + 1)/(2*d*e**4) - b**3*polylog(3, -1 + 2/(-I*(c + d*x) + 1))/(2*d*e**4) + I*b**2*(a + b*atan(c + d*x))*polylog(2, -1 + 2/(-I*(c + d*x) + 1))/(d*e**4) - b**2*(a + b*atan(c + d*x))/(d*e**4*(c + d*x)) - b*(a + b*atan(c + d*x))**2*log(2 - 2/(-I*(c + d*x) + 1))/(d*e**4) - b*(a + b*atan(c + d*x))**2/(2*d*e**4) - b*(a + b*atan(c + d*x))**2/(2*d*e**4*(c + d*x)**2) + I*(a + b*atan(c + d*x))**3/(3*d*e**4) - (a + b*atan(c + d*x))**3/(3*d*e**4*(c + d*x)**3),
    ),
    RubiTestSuiteCase(
        integrand=atan(x + 1)/(2*x + 2),
        variable=x,
        num_steps=5,
        integral=I*polylog(2, -I*(x + 1))/4 - I*polylog(2, I*(x + 1))/4,
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/(a*d/b + d*x),
        variable=x,
        num_steps=5,
        integral=I*polylog(2, -I*(a + b*x))/(2*d) - I*polylog(2, I*(a + b*x))/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*x)**2*sqrt(atan(a + b*x)),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*x)**2*sqrt(atan(a + b*x)), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))*(e + f*x)**3,
        variable=x,
        num_steps=7,
        integral=-b*f*x*(-12*c*d*e*f + 6*d**2*e**2 - f**2*(1 - 6*c**2))/(4*d**3) - b*f**3*(c + d*x)**3/(12*d**4) - b*f**2*(c + d*x)**2*(-c*f + d*e)/(2*d**4) - b*(-c*f + d*e)*(d*e - f*(c + 1))*(-c*f + d*e + f)*log((c + d*x)**2 + 1)/(2*d**4) - b*(-4*c*d**3*e**3*f + 4*c*d*e*f**3*(3 - c**2) + d**4*e**4 - d**2*e**2*f**2*(6 - 6*c**2) + f**4*(c**4 - 6*c**2 + 1))*atan(c + d*x)/(4*d**4*f) + (a + b*atan(c + d*x))*(e + f*x)**4/(4*f),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))*(e + f*x)**2,
        variable=x,
        num_steps=7,
        integral=-b*f*x*(-c*f + d*e)/d**2 - b*f**2*(c + d*x)**2/(6*d**3) - b*(-6*c*d*e*f + 3*d**2*e**2 - f**2*(1 - 3*c**2))*log((c + d*x)**2 + 1)/(6*d**3) - b*(-c*f + d*e)*(-2*c*d*e*f + d**2*e**2 - f**2*(3 - c**2))*atan(c + d*x)/(3*d**3*f) + (a + b*atan(c + d*x))*(e + f*x)**3/(3*f),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))*(e + f*x),
        variable=x,
        num_steps=7,
        integral=-b*f*x/(2*d) - b*(-c*f + d*e)*log((c + d*x)**2 + 1)/(2*d**2) - b*(d*e - f*(c + 1))*(-c*f + d*e + f)*atan(c + d*x)/(2*d**2*f) + (a + b*atan(c + d*x))*(e + f*x)**2/(2*f),
    ),
    RubiTestSuiteCase(
        integrand=a + b*atan(c + d*x),
        variable=x,
        num_steps=4,
        integral=a*x + b*(c + d*x)*atan(c + d*x)/d - b*log((c + d*x)**2 + 1)/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))/(e + f*x),
        variable=x,
        num_steps=5,
        integral=I*b*polylog(2, 1 - 2/(-I*(c + d*x) + 1))/(2*f) - I*b*polylog(2, -2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)) + 1)/(2*f) + (a + b*atan(c + d*x))*log(2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)))/f - (a + b*atan(c + d*x))*log(2/(-I*(c + d*x) + 1))/f,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))/(e + f*x)**2,
        variable=x,
        num_steps=8,
        integral=b*d*log(e + f*x)/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) - b*d*log(c**2 + 2*c*d*x + d**2*x**2 + 1)/(-4*c*d*e*f + 2*d**2*e**2 + 2*f**2*(c**2 + 1)) + b*d*(-c*f + d*e)*atan(c + d*x)/(f*(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) - (a + b*atan(c + d*x))/(f*(e + f*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))/(e + f*x)**3,
        variable=x,
        num_steps=9,
        integral=b*d**2*(-c*f + d*e)*log(e + f*x)/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))**2 - b*d**2*(-c*f + d*e)*log(c**2 + 2*c*d*x + d**2*x**2 + 1)/(2*(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))**2) + b*d**2*(d*e - f*(c + 1))*(-c*f + d*e + f)*atan(c + d*x)/(2*f*(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))**2) - b*d/((e + f*x)*(-4*c*d*e*f + 2*d**2*e**2 + 2*f**2*(c**2 + 1))) - (a + b*atan(c + d*x))/(2*f*(e + f*x)**2),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2*(e + f*x)**2,
        variable=x,
        num_steps=16,
        integral=-2*a*b*f*x*(-c*f + d*e)/d**2 + b**2*f**2*x/(3*d**2) - b**2*f**2*atan(c + d*x)/(3*d**3) - 2*b**2*f*(c + d*x)*(-c*f + d*e)*atan(c + d*x)/d**3 + b**2*f*(-c*f + d*e)*log((c + d*x)**2 + 1)/d**3 + I*b**2*(-6*c*d*e*f + 3*d**2*e**2 - f**2*(1 - 3*c**2))*polylog(2, 1 - 2/(I*(c + d*x) + 1))/(3*d**3) - b*f**2*(a + b*atan(c + d*x))*(c + d*x)**2/(3*d**3) + 2*b*(a + b*atan(c + d*x))*(-6*c*d*e*f + 3*d**2*e**2 - f**2*(1 - 3*c**2))*log(2/(I*(c + d*x) + 1))/(3*d**3) + (a + b*atan(c + d*x))**2*(e + f*x)**3/(3*f) + I*(a + b*atan(c + d*x))**2*(-6*c*d*e*f + 3*d**2*e**2 - f**2*(1 - 3*c**2))/(3*d**3) - (a + b*atan(c + d*x))**2*(-c*f + d*e)*(-2*c*d*e*f + d**2*e**2 - f**2*(3 - c**2))/(3*d**3*f),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2*(e + f*x),
        variable=x,
        num_steps=13,
        integral=-a*b*f*x/d - b**2*f*(c + d*x)*atan(c + d*x)/d**2 + b**2*f*log((c + d*x)**2 + 1)/(2*d**2) + I*b**2*(-c*f + d*e)*polylog(2, 1 - 2/(I*(c + d*x) + 1))/d**2 + 2*b*(a + b*atan(c + d*x))*(-c*f + d*e)*log(2/(I*(c + d*x) + 1))/d**2 + (a + b*atan(c + d*x))**2*(e + f*x)**2/(2*f) + I*(a + b*atan(c + d*x))**2*(-c*f + d*e)/d**2 - (a + b*atan(c + d*x))**2*(d*e - f*(c + 1))*(-c*f + d*e + f)/(2*d**2*f),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2,
        variable=x,
        num_steps=6,
        integral=I*b**2*polylog(2, 1 - 2/(I*(c + d*x) + 1))/d + 2*b*(a + b*atan(c + d*x))*log(2/(I*(c + d*x) + 1))/d + (a + b*atan(c + d*x))**2*(c + d*x)/d + I*(a + b*atan(c + d*x))**2/d,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2/(e + f*x),
        variable=x,
        num_steps=2,
        integral=-b**2*polylog(3, 1 - 2/(-I*(c + d*x) + 1))/(2*f) + b**2*polylog(3, -2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)) + 1)/(2*f) + I*b*(a + b*atan(c + d*x))*polylog(2, 1 - 2/(-I*(c + d*x) + 1))/f - I*b*(a + b*atan(c + d*x))*polylog(2, -2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)) + 1)/f + (a + b*atan(c + d*x))**2*log(2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)))/f - (a + b*atan(c + d*x))**2*log(2/(-I*(c + d*x) + 1))/f,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2/(e + f*x)**2,
        variable=x,
        num_steps=25,
        integral=2*a*b*d*log(e + f*x)/(f**2 + (-c*f + d*e)**2) - a*b*d*log((c + d*x)**2 + 1)/(f**2 + (-c*f + d*e)**2) + 2*a*b*d*(-c*f + d*e)*atan(c + d*x)/(f*(f**2 + (-c*f + d*e)**2)) + 2*b**2*d*log(2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)))*atan(c + d*x)/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) - 2*b**2*d*log(2/(-I*(c + d*x) + 1))*atan(c + d*x)/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + 2*b**2*d*log(2/(I*(c + d*x) + 1))*atan(c + d*x)/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + I*b**2*d*atan(c + d*x)**2/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + I*b**2*d*polylog(2, 1 - 2/(-I*(c + d*x) + 1))/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + I*b**2*d*polylog(2, 1 - 2/(I*(c + d*x) + 1))/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) - I*b**2*d*polylog(2, -2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)) + 1)/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + b**2*d*(-c*f + d*e)*atan(c + d*x)**2/(f*(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) - (a + b*atan(c + d*x))**2/(f*(e + f*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**3*(e + f*x)**2,
        variable=x,
        num_steps=21,
        integral=a*b**2*f**2*x/d**2 + b**3*f**2*(c + d*x)*atan(c + d*x)/d**3 - b**3*f**2*log((c + d*x)**2 + 1)/(2*d**3) - 3*I*b**3*f*(-c*f + d*e)*polylog(2, 1 - 2/(I*(c + d*x) + 1))/d**3 + b**3*(-6*c*d*e*f + 3*d**2*e**2 - f**2*(1 - 3*c**2))*polylog(3, 1 - 2/(I*(c + d*x) + 1))/(2*d**3) - 6*b**2*f*(a + b*atan(c + d*x))*(-c*f + d*e)*log(2/(I*(c + d*x) + 1))/d**3 + I*b**2*(a + b*atan(c + d*x))*(-6*c*d*e*f + 3*d**2*e**2 - f**2*(1 - 3*c**2))*polylog(2, 1 - 2/(I*(c + d*x) + 1))/d**3 - b*f**2*(a + b*atan(c + d*x))**2*(c + d*x)**2/(2*d**3) - b*f**2*(a + b*atan(c + d*x))**2/(2*d**3) - 3*b*f*(a + b*atan(c + d*x))**2*(c + d*x)*(-c*f + d*e)/d**3 - 3*I*b*f*(a + b*atan(c + d*x))**2*(-c*f + d*e)/d**3 + b*(a + b*atan(c + d*x))**2*(-6*c*d*e*f + 3*d**2*e**2 - f**2*(1 - 3*c**2))*log(2/(I*(c + d*x) + 1))/d**3 + (a + b*atan(c + d*x))**3*(e + f*x)**3/(3*f) + I*(a + b*atan(c + d*x))**3*(-6*c*d*e*f + 3*d**2*e**2 - f**2*(1 - 3*c**2))/(3*d**3) - (a + b*atan(c + d*x))**3*(-c*f + d*e)*(-2*c*d*e*f + d**2*e**2 - f**2*(3 - c**2))/(3*d**3*f),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**3*(e + f*x),
        variable=x,
        num_steps=15,
        integral=-3*I*b**3*f*polylog(2, 1 - 2/(I*(c + d*x) + 1))/(2*d**2) + 3*b**3*(-c*f + d*e)*polylog(3, 1 - 2/(I*(c + d*x) + 1))/(2*d**2) - 3*b**2*f*(a + b*atan(c + d*x))*log(2/(I*(c + d*x) + 1))/d**2 + 3*I*b**2*(a + b*atan(c + d*x))*(-c*f + d*e)*polylog(2, 1 - 2/(I*(c + d*x) + 1))/d**2 - 3*b*f*(a + b*atan(c + d*x))**2*(c + d*x)/(2*d**2) - 3*I*b*f*(a + b*atan(c + d*x))**2/(2*d**2) + 3*b*(a + b*atan(c + d*x))**2*(-c*f + d*e)*log(2/(I*(c + d*x) + 1))/d**2 + (a + b*atan(c + d*x))**3*(e + f*x)**2/(2*f) + I*(a + b*atan(c + d*x))**3*(-c*f + d*e)/d**2 - (a + b*atan(c + d*x))**3*(d*e - f*(c + 1))*(-c*f + d*e + f)/(2*d**2*f),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**3,
        variable=x,
        num_steps=6,
        integral=3*b**3*polylog(3, 1 - 2/(I*(c + d*x) + 1))/(2*d) + 3*I*b**2*(a + b*atan(c + d*x))*polylog(2, 1 - 2/(I*(c + d*x) + 1))/d + 3*b*(a + b*atan(c + d*x))**2*log(2/(I*(c + d*x) + 1))/d + (a + b*atan(c + d*x))**3*(c + d*x)/d + I*(a + b*atan(c + d*x))**3/d,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**3/(e + f*x),
        variable=x,
        num_steps=2,
        integral=-3*I*b**3*polylog(4, 1 - 2/(-I*(c + d*x) + 1))/(4*f) + 3*I*b**3*polylog(4, -2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)) + 1)/(4*f) - 3*b**2*(a + b*atan(c + d*x))*polylog(3, 1 - 2/(-I*(c + d*x) + 1))/(2*f) + 3*b**2*(a + b*atan(c + d*x))*polylog(3, -2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)) + 1)/(2*f) + 3*I*b*(a + b*atan(c + d*x))**2*polylog(2, 1 - 2/(-I*(c + d*x) + 1))/(2*f) - 3*I*b*(a + b*atan(c + d*x))**2*polylog(2, -2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)) + 1)/(2*f) + (a + b*atan(c + d*x))**3*log(2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)))/f - (a + b*atan(c + d*x))**3*log(2/(-I*(c + d*x) + 1))/f,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**3/(e + f*x)**2,
        variable=x,
        num_steps=35,
        integral=-3*a**2*b*d*log((c + d*x)**2 + 1)/(2*f**2 + 2*(-c*f + d*e)**2) + 3*a**2*b*d*log(e + f*x)/(f**2 + (-c*f + d*e)**2) + 3*a**2*b*d*(-c*f + d*e)*atan(c + d*x)/(f*(f**2 + (-c*f + d*e)**2)) + 6*a*b**2*d*log(2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)))*atan(c + d*x)/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) - 6*a*b**2*d*log(2/(-I*(c + d*x) + 1))*atan(c + d*x)/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + 6*a*b**2*d*log(2/(I*(c + d*x) + 1))*atan(c + d*x)/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + 3*I*a*b**2*d*atan(c + d*x)**2/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + 3*I*a*b**2*d*polylog(2, 1 - 2/(-I*(c + d*x) + 1))/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + 3*I*a*b**2*d*polylog(2, 1 - 2/(I*(c + d*x) + 1))/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) - 3*I*a*b**2*d*polylog(2, -2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)) + 1)/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + 3*a*b**2*d*(-c*f + d*e)*atan(c + d*x)**2/(f*(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) + 3*b**3*d*log(2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)))*atan(c + d*x)**2/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) - 3*b**3*d*log(2/(-I*(c + d*x) + 1))*atan(c + d*x)**2/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + 3*b**3*d*log(2/(I*(c + d*x) + 1))*atan(c + d*x)**2/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + I*b**3*d*atan(c + d*x)**3/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + 3*I*b**3*d*atan(c + d*x)*polylog(2, 1 - 2/(-I*(c + d*x) + 1))/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) + 3*I*b**3*d*atan(c + d*x)*polylog(2, 1 - 2/(I*(c + d*x) + 1))/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) - 3*I*b**3*d*atan(c + d*x)*polylog(2, -2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)) + 1)/(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1)) - 3*b**3*d*polylog(3, 1 - 2/(-I*(c + d*x) + 1))/(-4*c*d*e*f + 2*d**2*e**2 + 2*f**2*(c**2 + 1)) + 3*b**3*d*polylog(3, 1 - 2/(I*(c + d*x) + 1))/(-4*c*d*e*f + 2*d**2*e**2 + 2*f**2*(c**2 + 1)) + 3*b**3*d*polylog(3, -2*d*(e + f*x)/((-I*(c + d*x) + 1)*(-c*f + d*e + I*f)) + 1)/(-4*c*d*e*f + 2*d**2*e**2 + 2*f**2*(c**2 + 1)) + b**3*d*(-c*f + d*e)*atan(c + d*x)**3/(f*(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) - (a + b*atan(c + d*x))**3/(f*(e + f*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))*(e + f*x)**m,
        variable=x,
        num_steps=6,
        integral=I*b*d*(e + f*x)**(m + 2)*hyper((1, m + 2), (m + 3,), d*(e + f*x)/(d*e - f*(c + I)))/(2*f*(m + 1)*(m + 2)*(d*e - f*(c + I))) - I*b*d*(e + f*x)**(m + 2)*hyper((1, m + 2), (m + 3,), d*(e + f*x)/(-c*f + d*e + I*f))/(2*f*(m + 1)*(m + 2)*(d*e + f*(-c + I))) + (a + b*atan(c + d*x))*(e + f*x)**(m + 1)/(f*(m + 1)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**2*(e + f*x)**m,
        variable=x,
        num_steps=1,
        integral=sympy.Function('Unintegrable')((a + b*atan(c + d*x))**2*(e + f*x)**m, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*atan(c + d*x))**3*(e + f*x)**m,
        variable=x,
        num_steps=1,
        integral=sympy.Function('Unintegrable')((a + b*atan(c + d*x))**3*(e + f*x)**m, x),
    ),
    RubiTestSuiteCase(
        integrand=x**3*atan(a + b*x),
        variable=x,
        num_steps=7,
        integral=-a*(1 - a**2)*log((a + b*x)**2 + 1)/(2*b**4) + a*(a + b*x)**2/(2*b**4) + x**4*atan(a + b*x)/4 + x*(1 - 6*a**2)/(4*b**3) - (a + b*x)**3/(12*b**4) - (a**4 - 6*a**2 + 1)*atan(a + b*x)/(4*b**4),
    ),
    RubiTestSuiteCase(
        integrand=x**2*atan(a + b*x),
        variable=x,
        num_steps=7,
        integral=a*x/b**2 - a*(3 - a**2)*atan(a + b*x)/(3*b**3) + x**3*atan(a + b*x)/3 + (1 - 3*a**2)*log((a + b*x)**2 + 1)/(6*b**3) - (a + b*x)**2/(6*b**3),
    ),
    RubiTestSuiteCase(
        integrand=x*atan(a + b*x),
        variable=x,
        num_steps=7,
        integral=a*log((a + b*x)**2 + 1)/(2*b**2) + x**2*atan(a + b*x)/2 - x/(2*b) + (1 - a**2)*atan(a + b*x)/(2*b**2),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x),
        variable=x,
        num_steps=3,
        integral=(a + b*x)*atan(a + b*x)/b - log((a + b*x)**2 + 1)/(2*b),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/x,
        variable=x,
        num_steps=5,
        integral=log(2*b*x/((-a + I)*(-I*(a + b*x) + 1)))*atan(a + b*x) - log(2/(-I*(a + b*x) + 1))*atan(a + b*x) + I*polylog(2, 1 - 2/(-I*(a + b*x) + 1))/2 - I*polylog(2, -2*b*x/((-a + I)*(-I*(a + b*x) + 1)) + 1)/2,
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/x**2,
        variable=x,
        num_steps=7,
        integral=-a*b*atan(a + b*x)/(a**2 + 1) - b*log((a + b*x)**2 + 1)/(2*a**2 + 2) + b*log(x)/(a**2 + 1) - atan(a + b*x)/x,
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/x**3,
        variable=x,
        num_steps=8,
        integral=-a*b**2*log(x)/(a**2 + 1)**2 + a*b**2*log((a + b*x)**2 + 1)/(2*(a**2 + 1)**2) - b**2*(1 - a**2)*atan(a + b*x)/(2*(a**2 + 1)**2) - b/(x*(2*a**2 + 2)) - atan(a + b*x)/(2*x**2),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/x**4,
        variable=x,
        num_steps=8,
        integral=a*b**3*(3 - a**2)*atan(a + b*x)/(3*(a**2 + 1)**3) + 2*a*b**2/(3*x*(a**2 + 1)**2) - b**3*(1 - 3*a**2)*log(x)/(3*(a**2 + 1)**3) + b**3*(1 - 3*a**2)*log((a + b*x)**2 + 1)/(6*(a**2 + 1)**3) - b/(x**2*(6*a**2 + 6)) - atan(a + b*x)/(3*x**3),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/(c + d*x**3),
        variable=x,
        num_steps=23,
        integral=-I*log(b*(c**(sympy.S(1)/3) + d**(sympy.S(1)/3)*x)/(b*c**(sympy.S(1)/3) + d**(sympy.S(1)/3)*(-a + I)))*log(I*a + I*b*x + 1)/(6*c**(sympy.S(2)/3)*d**(sympy.S(1)/3)) + I*log(b*(c**(sympy.S(1)/3) + d**(sympy.S(1)/3)*x)/(b*c**(sympy.S(1)/3) - d**(sympy.S(1)/3)*(a + I)))*log(-I*a - I*b*x + 1)/(6*c**(sympy.S(2)/3)*d**(sympy.S(1)/3)) + (-1)**(sympy.S(1)/6)*log(b*(c**(sympy.S(1)/3) - (-1)**(sympy.S(1)/3)*d**(sympy.S(1)/3)*x)/(b*c**(sympy.S(1)/3) - (-1)**(sympy.S(1)/3)*d**(sympy.S(1)/3)*(-a + I)))*log(I*a + I*b*x + 1)/(6*c**(sympy.S(2)/3)*d**(sympy.S(1)/3)) - (-1)**(sympy.S(1)/6)*log(b*(c**(sympy.S(1)/3) - (-1)**(sympy.S(1)/3)*d**(sympy.S(1)/3)*x)/(b*c**(sympy.S(1)/3) + (-1)**(sympy.S(1)/3)*d**(sympy.S(1)/3)*(a + I)))*log(-I*a - I*b*x + 1)/(6*c**(sympy.S(2)/3)*d**(sympy.S(1)/3)) - (-1)**(sympy.S(5)/6)*log(b*(c**(sympy.S(1)/3) + (-1)**(sympy.S(2)/3)*d**(sympy.S(1)/3)*x)/(b*c**(sympy.S(1)/3) + (-1)**(sympy.S(1)/6)*d**(sympy.S(1)/3)*(-I*a + 1)))*log(-I*a - I*b*x + 1)/(6*c**(sympy.S(2)/3)*d**(sympy.S(1)/3)) + (-1)**(sympy.S(5)/6)*log(b*(c**(sympy.S(1)/3) + (-1)**(sympy.S(2)/3)*d**(sympy.S(1)/3)*x)/(b*c**(sympy.S(1)/3) + (-1)**(sympy.S(2)/3)*d**(sympy.S(1)/3)*(-a + I)))*log(I*a + I*b*x + 1)/(6*c**(sympy.S(2)/3)*d**(sympy.S(1)/3)) - I*polylog(2, d**(sympy.S(1)/3)*(-a - b*x + I)/(b*c**(sympy.S(1)/3) + d**(sympy.S(1)/3)*(-a + I)))/(6*c**(sympy.S(2)/3)*d**(sympy.S(1)/3)) + I*polylog(2, -d**(sympy.S(1)/3)*(a + b*x + I)/(b*c**(sympy.S(1)/3) - d**(sympy.S(1)/3)*(a + I)))/(6*c**(sympy.S(2)/3)*d**(sympy.S(1)/3)) + (-1)**(sympy.S(5)/6)*polylog(2, -(-1)**(sympy.S(1)/6)*d**(sympy.S(1)/3)*(-a - b*x + I)/(I*b*c**(sympy.S(1)/3) - (-1)**(sympy.S(1)/6)*d**(sympy.S(1)/3)*(-a + I)))/(6*c**(sympy.S(2)/3)*d**(sympy.S(1)/3)) + (-1)**(sympy.S(1)/6)*polylog(2, -(-1)**(sympy.S(1)/3)*d**(sympy.S(1)/3)*(-a - b*x + I)/(b*c**(sympy.S(1)/3) - (-1)**(sympy.S(1)/3)*d**(sympy.S(1)/3)*(-a + I)))/(6*c**(sympy.S(2)/3)*d**(sympy.S(1)/3)) - (-1)**(sympy.S(1)/6)*polylog(2, (-1)**(sympy.S(1)/3)*d**(sympy.S(1)/3)*(a + b*x + I)/(b*c**(sympy.S(1)/3) + (-1)**(sympy.S(1)/3)*d**(sympy.S(1)/3)*(a + I)))/(6*c**(sympy.S(2)/3)*d**(sympy.S(1)/3)) - (-1)**(sympy.S(5)/6)*polylog(2, -(-1)**(sympy.S(2)/3)*d**(sympy.S(1)/3)*(a + b*x + I)/(b*c**(sympy.S(1)/3) - (-1)**(sympy.S(2)/3)*d**(sympy.S(1)/3)*(a + I)))/(6*c**(sympy.S(2)/3)*d**(sympy.S(1)/3)),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/(c + d*x**2),
        variable=x,
        num_steps=17,
        integral=-I*log(b*(-sqrt(d)*x + sqrt(-c))/(b*sqrt(-c) - sqrt(d)*(-a + I)))*log(I*a + I*b*x + 1)/(4*sqrt(d)*sqrt(-c)) + I*log(b*(sqrt(d)*x + sqrt(-c))/(b*sqrt(-c) + sqrt(d)*(-a + I)))*log(I*a + I*b*x + 1)/(4*sqrt(d)*sqrt(-c)) - I*log(b*(sqrt(d)*x + sqrt(-c))/(b*sqrt(-c) - sqrt(d)*(a + I)))*log(-I*a - I*b*x + 1)/(4*sqrt(d)*sqrt(-c)) + I*log(b*(-sqrt(d)*x + sqrt(-c))/(b*sqrt(-c) + sqrt(d)*(a + I)))*log(-I*a - I*b*x + 1)/(4*sqrt(d)*sqrt(-c)) - I*polylog(2, -sqrt(d)*(-a - b*x + I)/(b*sqrt(-c) - sqrt(d)*(-a + I)))/(4*sqrt(d)*sqrt(-c)) + I*polylog(2, sqrt(d)*(-a - b*x + I)/(b*sqrt(-c) + sqrt(d)*(-a + I)))/(4*sqrt(d)*sqrt(-c)) - I*polylog(2, -sqrt(d)*(a + b*x + I)/(b*sqrt(-c) - sqrt(d)*(a + I)))/(4*sqrt(d)*sqrt(-c)) + I*polylog(2, sqrt(d)*(a + b*x + I)/(b*sqrt(-c) + sqrt(d)*(a + I)))/(4*sqrt(d)*sqrt(-c)),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/(c + d*x),
        variable=x,
        num_steps=5,
        integral=log(2*b*(c + d*x)/((-I*(a + b*x) + 1)*(-a*d + b*c + I*d)))*atan(a + b*x)/d - log(2/(-I*(a + b*x) + 1))*atan(a + b*x)/d + I*polylog(2, 1 - 2/(-I*(a + b*x) + 1))/(2*d) - I*polylog(2, -2*b*(c + d*x)/((-I*(a + b*x) + 1)*(-a*d + b*c + I*d)) + 1)/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/(c + d/x),
        variable=x,
        num_steps=15,
        integral=-I*d*log(-b*(c*x + d)/(-b*d + c*(a + I)))*log(-I*a - I*b*x + 1)/(2*c**2) + I*d*log(b*(c*x + d)/(b*d + c*(-a + I)))*log(I*a + I*b*x + 1)/(2*c**2) - I*d*polylog(2, c*(a + b*x + I)/(-b*d + c*(a + I)))/(2*c**2) + I*d*polylog(2, c*(-a - b*x + I)/(-a*c + b*d + I*c))/(2*c**2) - (-I*a - I*b*x + 1)*log(-I*(a + b*x + I))/(2*b*c) - (I*a + I*b*x + 1)*log(I*a + I*b*x + 1)/(2*b*c),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/(c + d/x**2),
        variable=x,
        num_steps=25,
        integral=I*sqrt(d)*log(-b*(sqrt(d) - x*sqrt(-c))/(-a*sqrt(-c) - b*sqrt(d) + I*sqrt(-c)))*log(I*a + I*b*x + 1)/(4*(-c)**(sympy.S(3)/2)) - I*sqrt(d)*log(b*(sqrt(d) - x*sqrt(-c))/(a*sqrt(-c) + b*sqrt(d) + I*sqrt(-c)))*log(-I*a - I*b*x + 1)/(4*(-c)**(sympy.S(3)/2)) + I*sqrt(d)*log(-b*(sqrt(d) + x*sqrt(-c))/(-b*sqrt(d) + sqrt(-c)*(a + I)))*log(-I*a - I*b*x + 1)/(4*(-c)**(sympy.S(3)/2)) - I*sqrt(d)*log(b*(sqrt(d) + x*sqrt(-c))/(-a*sqrt(-c) + b*sqrt(d) + I*sqrt(-c)))*log(I*a + I*b*x + 1)/(4*(-c)**(sympy.S(3)/2)) - I*sqrt(d)*polylog(2, sqrt(-c)*(I*a + I*b*x + 1)/(-I*b*sqrt(d) + sqrt(-c)*(I*a + 1)))/(4*(-c)**(sympy.S(3)/2)) + I*sqrt(d)*polylog(2, sqrt(-c)*(-a - b*x + I)/(-a*sqrt(-c) - b*sqrt(d) + I*sqrt(-c)))/(4*(-c)**(sympy.S(3)/2)) + I*sqrt(d)*polylog(2, sqrt(-c)*(a + b*x + I)/(a*sqrt(-c) - b*sqrt(d) + I*sqrt(-c)))/(4*(-c)**(sympy.S(3)/2)) - I*sqrt(d)*polylog(2, sqrt(-c)*(a + b*x + I)/(a*sqrt(-c) + b*sqrt(d) + I*sqrt(-c)))/(4*(-c)**(sympy.S(3)/2)) - (-I*a - I*b*x + 1)*log(-I*(a + b*x + I))/(2*b*c) - (I*a + I*b*x + 1)*log(I*a + I*b*x + 1)/(2*b*c),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/(c + d/x**3),
        variable=x,
        num_steps=31,
        integral=-I*d**(sympy.S(1)/3)*log(-b*(c**(sympy.S(1)/3)*x + d**(sympy.S(1)/3))/(-b*d**(sympy.S(1)/3) + c**(sympy.S(1)/3)*(a + I)))*log(-I*a - I*b*x + 1)/(6*c**(sympy.S(4)/3)) - (-1)**(sympy.S(1)/6)*d**(sympy.S(1)/3)*log(-b*(-(-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3)*x + d**(sympy.S(1)/3))/(-b*d**(sympy.S(1)/3) + (-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3)*(-a + I)))*log(I*a + I*b*x + 1)/(6*c**(sympy.S(4)/3)) + I*d**(sympy.S(1)/3)*log(b*(c**(sympy.S(1)/3)*x + d**(sympy.S(1)/3))/(b*d**(sympy.S(1)/3) + c**(sympy.S(1)/3)*(-a + I)))*log(I*a + I*b*x + 1)/(6*c**(sympy.S(4)/3)) + (-1)**(sympy.S(5)/6)*d**(sympy.S(1)/3)*log(b*((-1)**(sympy.S(2)/3)*c**(sympy.S(1)/3)*x + d**(sympy.S(1)/3))/(b*d**(sympy.S(1)/3) + (-1)**(sympy.S(1)/6)*c**(sympy.S(1)/3)*(-I*a + 1)))*log(-I*a - I*b*x + 1)/(6*c**(sympy.S(4)/3)) + (-1)**(sympy.S(1)/6)*d**(sympy.S(1)/3)*log(b*(-(-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3)*x + d**(sympy.S(1)/3))/(b*d**(sympy.S(1)/3) + (-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3)*(a + I)))*log(-I*a - I*b*x + 1)/(6*c**(sympy.S(4)/3)) - (-1)**(sympy.S(5)/6)*d**(sympy.S(1)/3)*log(b*((-1)**(sympy.S(2)/3)*c**(sympy.S(1)/3)*x + d**(sympy.S(1)/3))/(b*d**(sympy.S(1)/3) + (-1)**(sympy.S(2)/3)*c**(sympy.S(1)/3)*(-a + I)))*log(I*a + I*b*x + 1)/(6*c**(sympy.S(4)/3)) - I*d**(sympy.S(1)/3)*polylog(2, c**(sympy.S(1)/3)*(a + b*x + I)/(-b*d**(sympy.S(1)/3) + c**(sympy.S(1)/3)*(a + I)))/(6*c**(sympy.S(4)/3)) + I*d**(sympy.S(1)/3)*polylog(2, c**(sympy.S(1)/3)*(-a - b*x + I)/(b*d**(sympy.S(1)/3) + c**(sympy.S(1)/3)*(-a + I)))/(6*c**(sympy.S(4)/3)) - (-1)**(sympy.S(5)/6)*d**(sympy.S(1)/3)*polylog(2, (-1)**(sympy.S(1)/6)*c**(sympy.S(1)/3)*(-a - b*x + I)/(-I*b*d**(sympy.S(1)/3) + (-1)**(sympy.S(1)/6)*c**(sympy.S(1)/3)*(-a + I)))/(6*c**(sympy.S(4)/3)) - (-1)**(sympy.S(1)/6)*d**(sympy.S(1)/3)*polylog(2, (-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3)*(-a - b*x + I)/(-b*d**(sympy.S(1)/3) + (-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3)*(-a + I)))/(6*c**(sympy.S(4)/3)) + (-1)**(sympy.S(1)/6)*d**(sympy.S(1)/3)*polylog(2, (-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3)*(a + b*x + I)/(b*d**(sympy.S(1)/3) + (-1)**(sympy.S(1)/3)*c**(sympy.S(1)/3)*(a + I)))/(6*c**(sympy.S(4)/3)) + (-1)**(sympy.S(5)/6)*d**(sympy.S(1)/3)*polylog(2, (-1)**(sympy.S(2)/3)*c**(sympy.S(1)/3)*(a + b*x + I)/(-b*d**(sympy.S(1)/3) + (-1)**(sympy.S(2)/3)*c**(sympy.S(1)/3)*(a + I)))/(6*c**(sympy.S(4)/3)) - (-I*a - I*b*x + 1)*log(-I*(a + b*x + I))/(2*b*c) - (I*a + I*b*x + 1)*log(I*a + I*b*x + 1)/(2*b*c),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/(c + d*sqrt(x)),
        variable=x,
        num_steps=31,
        integral=I*c*log(-d*(sqrt(b)*sqrt(x) + sqrt(-a - I))/(sqrt(b)*c - d*sqrt(-a - I)))*log(c + d*sqrt(x))/d**2 + I*c*log(d*(-sqrt(b)*sqrt(x) + sqrt(-a - I))/(sqrt(b)*c + d*sqrt(-a - I)))*log(c + d*sqrt(x))/d**2 - I*c*log(-d*(sqrt(b)*sqrt(x) + sqrt(-a + I))/(sqrt(b)*c - d*sqrt(-a + I)))*log(c + d*sqrt(x))/d**2 - I*c*log(d*(-sqrt(b)*sqrt(x) + sqrt(-a + I))/(sqrt(b)*c + d*sqrt(-a + I)))*log(c + d*sqrt(x))/d**2 - I*c*log(c + d*sqrt(x))*log(-I*a - I*b*x + 1)/d**2 + I*c*log(c + d*sqrt(x))*log(I*a + I*b*x + 1)/d**2 + I*c*polylog(2, sqrt(b)*(c + d*sqrt(x))/(sqrt(b)*c - d*sqrt(-a - I)))/d**2 + I*c*polylog(2, sqrt(b)*(c + d*sqrt(x))/(sqrt(b)*c + d*sqrt(-a - I)))/d**2 - I*c*polylog(2, sqrt(b)*(c + d*sqrt(x))/(sqrt(b)*c - d*sqrt(-a + I)))/d**2 - I*c*polylog(2, sqrt(b)*(c + d*sqrt(x))/(sqrt(b)*c + d*sqrt(-a + I)))/d**2 + I*sqrt(x)*log(-I*a - I*b*x + 1)/d - I*sqrt(x)*log(I*a + I*b*x + 1)/d - 2*I*sqrt(-a + I)*atanh(sqrt(b)*sqrt(x)/sqrt(-a + I))/(sqrt(b)*d) + 2*I*sqrt(a + I)*atan(sqrt(b)*sqrt(x)/sqrt(a + I))/(sqrt(b)*d),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/(c + d/sqrt(x)),
        variable=x,
        num_steps=37,
        integral=-I*d*sqrt(x)*log(-I*a - I*b*x + 1)/c**2 + I*d*sqrt(x)*log(I*a + I*b*x + 1)/c**2 - I*d**2*log(c*(sqrt(b)*sqrt(x) + sqrt(-a - I))/(-sqrt(b)*d + c*sqrt(-a - I)))*log(c*sqrt(x) + d)/c**3 + I*d**2*log(c*(sqrt(b)*sqrt(x) + sqrt(-a + I))/(-sqrt(b)*d + c*sqrt(-a + I)))*log(c*sqrt(x) + d)/c**3 - I*d**2*log(c*(-sqrt(b)*sqrt(x) + sqrt(-a - I))/(sqrt(b)*d + c*sqrt(-a - I)))*log(c*sqrt(x) + d)/c**3 + I*d**2*log(c*(-sqrt(b)*sqrt(x) + sqrt(-a + I))/(sqrt(b)*d + c*sqrt(-a + I)))*log(c*sqrt(x) + d)/c**3 + I*d**2*log(c*sqrt(x) + d)*log(-I*a - I*b*x + 1)/c**3 - I*d**2*log(c*sqrt(x) + d)*log(I*a + I*b*x + 1)/c**3 - I*d**2*polylog(2, -sqrt(b)*(c*sqrt(x) + d)/(-sqrt(b)*d + c*sqrt(-a - I)))/c**3 + I*d**2*polylog(2, -sqrt(b)*(c*sqrt(x) + d)/(-sqrt(b)*d + c*sqrt(-a + I)))/c**3 - I*d**2*polylog(2, sqrt(b)*(c*sqrt(x) + d)/(sqrt(b)*d + c*sqrt(-a - I)))/c**3 + I*d**2*polylog(2, sqrt(b)*(c*sqrt(x) + d)/(sqrt(b)*d + c*sqrt(-a + I)))/c**3 - (-I*a - I*b*x + 1)*log(-I*(a + b*x + I))/(2*b*c) - (I*a + I*b*x + 1)*log(I*a + I*b*x + 1)/(2*b*c) + 2*I*d*sqrt(-a + I)*atanh(sqrt(b)*sqrt(x)/sqrt(-a + I))/(sqrt(b)*c**2) - 2*I*d*sqrt(a + I)*atan(sqrt(b)*sqrt(x)/sqrt(a + I))/(sqrt(b)*c**2),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/(x**2 + 1),
        variable=x,
        num_steps=17,
        integral=-log(b*(-x + I)/(a - I*(1 - b)))*log(I*a + I*b*x + 1)/4 - log(-b*(x + I)/(a + I*(1 - b)))*log(-I*a - I*b*x + 1)/4 + log(-b*(x + I)/(a - I*(b + 1)))*log(I*a + I*b*x + 1)/4 + log(b*(-x + I)/(a + I*(b + 1)))*log(-I*a - I*b*x + 1)/4 - polylog(2, -(-a - b*x + I)/(a - I*(1 - b)))/4 + polylog(2, -(-a - b*x + I)/(a - I*(b + 1)))/4 + polylog(2, (a + b*x + I)/(a + I*(b + 1)))/4 - polylog(2, (a + b*x + I)/(a - I*b + I))/4,
    ),
    RubiTestSuiteCase(
        integrand=atan(d + e*x)/(a + b*x**2),
        variable=x,
        num_steps=17,
        integral=-I*log(-e*(-sqrt(b)*x + sqrt(-a))/(sqrt(b)*(-d + I) - e*sqrt(-a)))*log(I*d + I*e*x + 1)/(4*sqrt(b)*sqrt(-a)) + I*log(e*(-sqrt(b)*x + sqrt(-a))/(sqrt(b)*(d + I) + e*sqrt(-a)))*log(-I*d - I*e*x + 1)/(4*sqrt(b)*sqrt(-a)) + I*log(e*(sqrt(b)*x + sqrt(-a))/(sqrt(b)*(-d + I) + e*sqrt(-a)))*log(I*d + I*e*x + 1)/(4*sqrt(b)*sqrt(-a)) - I*log(-e*(sqrt(b)*x + sqrt(-a))/(sqrt(b)*(d + I) - e*sqrt(-a)))*log(-I*d - I*e*x + 1)/(4*sqrt(b)*sqrt(-a)) - I*polylog(2, sqrt(b)*(-d - e*x + I)/(sqrt(b)*(-d + I) - e*sqrt(-a)))/(4*sqrt(b)*sqrt(-a)) + I*polylog(2, sqrt(b)*(-d - e*x + I)/(sqrt(b)*(-d + I) + e*sqrt(-a)))/(4*sqrt(b)*sqrt(-a)) - I*polylog(2, sqrt(b)*(d + e*x + I)/(sqrt(b)*(d + I) - e*sqrt(-a)))/(4*sqrt(b)*sqrt(-a)) + I*polylog(2, sqrt(b)*(d + e*x + I)/(sqrt(b)*(d + I) + e*sqrt(-a)))/(4*sqrt(b)*sqrt(-a)),
    ),
    RubiTestSuiteCase(
        integrand=atan(d + e*x)/(a + b*x + c*x**2),
        variable=x,
        num_steps=12,
        integral=log(2*e*(b + 2*c*x - sqrt(-4*a*c + b**2))/((-I*(d + e*x) + 1)*(2*c*(-d + I) + e*(b - sqrt(-4*a*c + b**2)))))*atan(d + e*x)/sqrt(-4*a*c + b**2) - log(2*e*(b + 2*c*x + sqrt(-4*a*c + b**2))/((-I*(d + e*x) + 1)*(2*c*(-d + I) + e*(b + sqrt(-4*a*c + b**2)))))*atan(d + e*x)/sqrt(-4*a*c + b**2) + I*polylog(2, 1 + (4*c*d - 4*c*(d + e*x) - 2*e*(b + sqrt(-4*a*c + b**2)))/((-I*(d + e*x) + 1)*(2*c*(-d + I) + e*(b + sqrt(-4*a*c + b**2)))))/(2*sqrt(-4*a*c + b**2)) - I*polylog(2, 1 + (4*c*d - 4*c*(d + e*x) - 2*e*(b - sqrt(-4*a*c + b**2)))/((-I*(d + e*x) + 1)*(b*e - 2*c*d + 2*I*c - e*sqrt(-4*a*c + b**2))))/(2*sqrt(-4*a*c + b**2)),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/sqrt(a**2 + 2*a*b*x + b**2*x**2 + 1),
        variable=x,
        num_steps=2,
        integral=-2*I*atan(sqrt(I*(a + b*x) + 1)/sqrt(-I*(a + b*x) + 1))*atan(a + b*x)/b + I*polylog(2, -I*sqrt(I*(a + b*x) + 1)/sqrt(-I*(a + b*x) + 1))/b - I*polylog(2, I*sqrt(I*(a + b*x) + 1)/sqrt(-I*(a + b*x) + 1))/b,
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/sqrt(2*a*b*c*x + b**2*c*x**2 + c*(a**2 + 1)),
        variable=x,
        num_steps=3,
        integral=-2*I*sqrt((a + b*x)**2 + 1)*atan(sqrt(I*(a + b*x) + 1)/sqrt(-I*(a + b*x) + 1))*atan(a + b*x)/(b*sqrt(c*(a + b*x)**2 + c)) + I*sqrt((a + b*x)**2 + 1)*polylog(2, -I*sqrt(I*(a + b*x) + 1)/sqrt(-I*(a + b*x) + 1))/(b*sqrt(c*(a + b*x)**2 + c)) - I*sqrt((a + b*x)**2 + 1)*polylog(2, I*sqrt(I*(a + b*x) + 1)/sqrt(-I*(a + b*x) + 1))/(b*sqrt(c*(a + b*x)**2 + c)),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/(a**2 + 2*a*b*x + b**2*x**2 + 1)**(sympy.S(1)/3),
        variable=x,
        num_steps=1,
        integral=sympy.Function('Unintegrable')(atan(a + b*x)/((a + b*x)**2 + 1)**(sympy.S(1)/3), x),
    ),
    RubiTestSuiteCase(
        integrand=atan(a + b*x)/(2*a*b*c*x + b**2*c*x**2 + c*(a**2 + 1))**(sympy.S(1)/3),
        variable=x,
        num_steps=1,
        integral=sympy.Function('Unintegrable')(atan(a + b*x)/(c*(a + b*x)**2 + c)**(sympy.S(1)/3), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*x)**2*atan(a + b*x)/sqrt(a**2 + 2*a*b*x + b**2*x**2 + 1),
        variable=x,
        num_steps=4,
        integral=(a + b*x)*sqrt((a + b*x)**2 + 1)*atan(a + b*x)/(2*b) - sqrt((a + b*x)**2 + 1)/(2*b) + I*atan(sqrt(I*(a + b*x) + 1)/sqrt(-I*(a + b*x) + 1))*atan(a + b*x)/b - I*polylog(2, -I*sqrt(I*(a + b*x) + 1)/sqrt(-I*(a + b*x) + 1))/(2*b) + I*polylog(2, I*sqrt(I*(a + b*x) + 1)/sqrt(-I*(a + b*x) + 1))/(2*b),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*x)**2*atan(a + b*x)/sqrt(2*a*b*c*x + b**2*c*x**2 + c*(a**2 + 1)),
        variable=x,
        num_steps=5,
        integral=I*sqrt((a + b*x)**2 + 1)*atan(sqrt(I*(a + b*x) + 1)/sqrt(-I*(a + b*x) + 1))*atan(a + b*x)/(b*sqrt(c*(a + b*x)**2 + c)) - I*sqrt((a + b*x)**2 + 1)*polylog(2, -I*sqrt(I*(a + b*x) + 1)/sqrt(-I*(a + b*x) + 1))/(2*b*sqrt(c*(a + b*x)**2 + c)) + I*sqrt((a + b*x)**2 + 1)*polylog(2, I*sqrt(I*(a + b*x) + 1)/sqrt(-I*(a + b*x) + 1))/(2*b*sqrt(c*(a + b*x)**2 + c)) + (a + b*x)*sqrt(c*(a + b*x)**2 + c)*atan(a + b*x)/(2*b*c) - sqrt(c*(a + b*x)**2 + c)/(2*b*c),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*x)**2*atan(a + b*x)/(a**2 + 2*a*b*x + b**2*x**2 + 1)**(sympy.S(1)/3),
        variable=x,
        num_steps=1,
        integral=sympy.Function('Unintegrable')((a + b*x)**2*atan(a + b*x)/((a + b*x)**2 + 1)**(sympy.S(1)/3), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*x)**2*atan(a + b*x)/(2*a*b*c*x + b**2*c*x**2 + c*(a**2 + 1))**(sympy.S(1)/3),
        variable=x,
        num_steps=1,
        integral=sympy.Function('Unintegrable')((a + b*x)**2*atan(a + b*x)/(c*(a + b*x)**2 + c)**(sympy.S(1)/3), x),
    ),
]
