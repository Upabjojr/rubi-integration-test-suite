# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 7 Inverse hyperbolic functions/7.6 Inverse hyperbolic cosecant/7.6.2 Inverse hyperbolic cosecant functions.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '7 Inverse hyperbolic functions/7.6 Inverse hyperbolic cosecant/7.6.2 Inverse hyperbolic cosecant functions.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e, f, m, n = symbols('a b c d e f m n')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=x**3*acsch(a + b*x),
        variable=x,
        num_steps=8,
        integral=-a**4*acsch(a + b*x)/(4*b**4) + a*(1 - 2*a**2)*atanh(sqrt(1 + (a + b*x)**(-2)))/(2*b**4) - a*sqrt(1 + (a + b*x)**(-2))*(a + b*x)**2/(3*b**4) + x**4*acsch(a + b*x)/4 + x**2*sqrt(1 + (a + b*x)**(-2))*(a + b*x)/(12*b**2) - sqrt(1 + (a + b*x)**(-2))*(2 - 17*a**2)*(a + b*x)/(12*b**4),
    ),
    RubiTestSuiteCase(
        integrand=x**2*acsch(a + b*x),
        variable=x,
        num_steps=7,
        integral=a**3*acsch(a + b*x)/(3*b**3) - 5*a*sqrt(1 + (a + b*x)**(-2))*(a + b*x)/(6*b**3) + x**3*acsch(a + b*x)/3 + x*sqrt(1 + (a + b*x)**(-2))*(a + b*x)/(6*b**2) - (1 - 6*a**2)*atanh(sqrt(1 + (a + b*x)**(-2)))/(6*b**3),
    ),
    RubiTestSuiteCase(
        integrand=x*acsch(a + b*x),
        variable=x,
        num_steps=6,
        integral=-a**2*acsch(a + b*x)/(2*b**2) - a*atanh(sqrt(1 + (a + b*x)**(-2)))/b**2 + x**2*acsch(a + b*x)/2 + sqrt(1 + (a + b*x)**(-2))*(a + b*x)/(2*b**2),
    ),
    RubiTestSuiteCase(
        integrand=acsch(a + b*x)/x,
        variable=x,
        num_steps=14,
        integral=-log(1 - exp(2*acsch(a + b*x)))*acsch(a + b*x) + log(-a*exp(acsch(a + b*x))/(1 - sqrt(a**2 + 1)) + 1)*acsch(a + b*x) + log(-a*exp(acsch(a + b*x))/(sqrt(a**2 + 1) + 1) + 1)*acsch(a + b*x) + polylog(2, a*exp(acsch(a + b*x))/(1 - sqrt(a**2 + 1))) + polylog(2, a*exp(acsch(a + b*x))/(sqrt(a**2 + 1) + 1)) - polylog(2, exp(2*acsch(a + b*x)))/2,
    ),
    RubiTestSuiteCase(
        integrand=acsch(a + b*x)/x**2,
        variable=x,
        num_steps=6,
        integral=-acsch(a + b*x)/x - b*acsch(a + b*x)/a + 2*b*atanh((a + tanh(acsch(a + b*x)/2))/sqrt(a**2 + 1))/(a*sqrt(a**2 + 1)),
    ),
    RubiTestSuiteCase(
        integrand=acsch(a + b*x)/x**3,
        variable=x,
        num_steps=8,
        integral=-acsch(a + b*x)/(2*x**2) + b*sqrt(1 + (a + b*x)**(-2))*(a + b*x)/(2*a*x*(a**2 + 1)) + b**2*acsch(a + b*x)/(2*a**2) - b**2*(2*a**2 + 1)*atanh((a + tanh(acsch(a + b*x)/2))/sqrt(a**2 + 1))/(a**2*(a**2 + 1)**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*acsch(c + d*x))**2*(e + f*x)**3,
        variable=x,
        num_steps=20,
        integral=b**2*f**2*x*(-c*f + d*e)/d**3 + b**2*f**3*(c + d*x)**2/(12*d**4) - b**2*f**3*log(c + d*x)/(3*d**4) - b**2*f**2*(-c*f + d*e)*polylog(2, -exp(acsch(c + d*x)))/d**4 + b**2*f**2*(-c*f + d*e)*polylog(2, exp(acsch(c + d*x)))/d**4 + 3*b**2*f*(-c*f + d*e)**2*log(c + d*x)/d**4 + 2*b**2*(-c*f + d*e)**3*polylog(2, -exp(acsch(c + d*x)))/d**4 - 2*b**2*(-c*f + d*e)**3*polylog(2, exp(acsch(c + d*x)))/d**4 + b*f**3*sqrt(1 + (c + d*x)**(-2))*(a + b*acsch(c + d*x))*(c + d*x)**3/(6*d**4) - b*f**3*sqrt(1 + (c + d*x)**(-2))*(a + b*acsch(c + d*x))*(c + d*x)/(3*d**4) + b*f**2*sqrt(1 + (c + d*x)**(-2))*(a + b*acsch(c + d*x))*(c + d*x)**2*(-c*f + d*e)/d**4 - 2*b*f**2*(a + b*acsch(c + d*x))*(-c*f + d*e)*atanh(exp(acsch(c + d*x)))/d**4 + 3*b*f*sqrt(1 + (c + d*x)**(-2))*(a + b*acsch(c + d*x))*(c + d*x)*(-c*f + d*e)**2/d**4 + 4*b*(a + b*acsch(c + d*x))*(-c*f + d*e)**3*atanh(exp(acsch(c + d*x)))/d**4 + (a + b*acsch(c + d*x))**2*(e + f*x)**4/(4*f) - (a + b*acsch(c + d*x))**2*(-c*f + d*e)**4/(4*d**4*f),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*acsch(c + d*x))**2*(e + f*x)**2,
        variable=x,
        num_steps=17,
        integral=b**2*f**2*x/(3*d**2) - b**2*f**2*polylog(2, -exp(acsch(c + d*x)))/(3*d**3) + b**2*f**2*polylog(2, exp(acsch(c + d*x)))/(3*d**3) + 2*b**2*f*(-c*f + d*e)*log(c + d*x)/d**3 + 2*b**2*(-c*f + d*e)**2*polylog(2, -exp(acsch(c + d*x)))/d**3 - 2*b**2*(-c*f + d*e)**2*polylog(2, exp(acsch(c + d*x)))/d**3 + b*f**2*sqrt(1 + (c + d*x)**(-2))*(a + b*acsch(c + d*x))*(c + d*x)**2/(3*d**3) - 2*b*f**2*(a + b*acsch(c + d*x))*atanh(exp(acsch(c + d*x)))/(3*d**3) + 2*b*f*sqrt(1 + (c + d*x)**(-2))*(a + b*acsch(c + d*x))*(c + d*x)*(-c*f + d*e)/d**3 + 4*b*(a + b*acsch(c + d*x))*(-c*f + d*e)**2*atanh(exp(acsch(c + d*x)))/d**3 + (a + b*acsch(c + d*x))**2*(e + f*x)**3/(3*f) - (a + b*acsch(c + d*x))**2*(-c*f + d*e)**3/(3*d**3*f),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*acsch(c + d*x))**2*(e + f*x),
        variable=x,
        num_steps=11,
        integral=b**2*f*log(c + d*x)/d**2 + 2*b**2*(-c*f + d*e)*polylog(2, -exp(acsch(c + d*x)))/d**2 - 2*b**2*(-c*f + d*e)*polylog(2, exp(acsch(c + d*x)))/d**2 + b*f*sqrt(1 + (c + d*x)**(-2))*(a + b*acsch(c + d*x))*(c + d*x)/d**2 + 4*b*(a + b*acsch(c + d*x))*(-c*f + d*e)*atanh(exp(acsch(c + d*x)))/d**2 + (a + b*acsch(c + d*x))**2*(e + f*x)**2/(2*f) - (a + b*acsch(c + d*x))**2*(-c*f + d*e)**2/(2*d**2*f),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*acsch(c + d*x))**2,
        variable=x,
        num_steps=8,
        integral=2*b**2*polylog(2, -exp(acsch(c + d*x)))/d - 2*b**2*polylog(2, exp(acsch(c + d*x)))/d + 4*b*(a + b*acsch(c + d*x))*atanh(exp(acsch(c + d*x)))/d + (a + b*acsch(c + d*x))**2*(c + d*x)/d,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*acsch(c + d*x))**2/(e + f*x),
        variable=x,
        num_steps=17,
        integral=-2*b**2*polylog(3, -(-c*f + d*e)*exp(acsch(c + d*x))/(f - sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/f - 2*b**2*polylog(3, -(-c*f + d*e)*exp(acsch(c + d*x))/(f + sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/f + b**2*polylog(3, exp(2*acsch(c + d*x)))/(2*f) + 2*b*(a + b*acsch(c + d*x))*polylog(2, -(-c*f + d*e)*exp(acsch(c + d*x))/(f - sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/f + 2*b*(a + b*acsch(c + d*x))*polylog(2, -(-c*f + d*e)*exp(acsch(c + d*x))/(f + sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/f - b*(a + b*acsch(c + d*x))*polylog(2, exp(2*acsch(c + d*x)))/f + (a + b*acsch(c + d*x))**2*log(1 + (-c*f + d*e)*exp(acsch(c + d*x))/(f - sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/f + (a + b*acsch(c + d*x))**2*log(1 + (-c*f + d*e)*exp(acsch(c + d*x))/(f + sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/f - (a + b*acsch(c + d*x))**2*log(1 - exp(2*acsch(c + d*x)))/f,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*acsch(c + d*x))**2/(e + f*x)**2,
        variable=x,
        num_steps=12,
        integral=-2*b**2*d*polylog(2, -(-c*f + d*e)*exp(acsch(c + d*x))/(f - sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/((-c*f + d*e)*sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) + 2*b**2*d*polylog(2, -(-c*f + d*e)*exp(acsch(c + d*x))/(f + sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/((-c*f + d*e)*sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) - 2*b*d*(a + b*acsch(c + d*x))*log(1 + (-c*f + d*e)*exp(acsch(c + d*x))/(f - sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/((-c*f + d*e)*sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) + 2*b*d*(a + b*acsch(c + d*x))*log(1 + (-c*f + d*e)*exp(acsch(c + d*x))/(f + sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/((-c*f + d*e)*sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) + d*(a + b*acsch(c + d*x))**2/(f*(-c*f + d*e)) - (a + b*acsch(c + d*x))**2/(f*(e + f*x)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*acsch(c + d*x))**2/(e + f*x)**3,
        variable=x,
        num_steps=23,
        integral=b**2*d**2*f**2*polylog(2, -(-c*f + d*e)*exp(acsch(c + d*x))/(f - sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/((-c*f + d*e)**2*(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))**(sympy.S(3)/2)) - b**2*d**2*f**2*polylog(2, -(-c*f + d*e)*exp(acsch(c + d*x))/(f + sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/((-c*f + d*e)**2*(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))**(sympy.S(3)/2)) + b**2*d**2*f*log(f + (-c*f + d*e)/(c + d*x))/((-c*f + d*e)**2*(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) - 2*b**2*d**2*polylog(2, -(-c*f + d*e)*exp(acsch(c + d*x))/(f - sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/((-c*f + d*e)**2*sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) + 2*b**2*d**2*polylog(2, -(-c*f + d*e)*exp(acsch(c + d*x))/(f + sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/((-c*f + d*e)**2*sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) + b*d**2*f**2*(a + b*acsch(c + d*x))*log(1 + (-c*f + d*e)*exp(acsch(c + d*x))/(f - sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/((-c*f + d*e)**2*(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))**(sympy.S(3)/2)) - b*d**2*f**2*(a + b*acsch(c + d*x))*log(1 + (-c*f + d*e)*exp(acsch(c + d*x))/(f + sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/((-c*f + d*e)**2*(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))**(sympy.S(3)/2)) - b*d**2*f*sqrt(1 + (c + d*x)**(-2))*(a + b*acsch(c + d*x))/((f + (-c*f + d*e)/(c + d*x))*(-c*f + d*e)*(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) - 2*b*d**2*(a + b*acsch(c + d*x))*log(1 + (-c*f + d*e)*exp(acsch(c + d*x))/(f - sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/((-c*f + d*e)**2*sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) + 2*b*d**2*(a + b*acsch(c + d*x))*log(1 + (-c*f + d*e)*exp(acsch(c + d*x))/(f + sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))))/((-c*f + d*e)**2*sqrt(-2*c*d*e*f + d**2*e**2 + f**2*(c**2 + 1))) + d**2*(a + b*acsch(c + d*x))**2/(2*f*(-c*f + d*e)**2) - (a + b*acsch(c + d*x))**2/(2*f*(e + f*x)**2),
    ),
    RubiTestSuiteCase(
        integrand=x**3*acsch(sqrt(x)),
        variable=x,
        num_steps=4,
        integral=-sqrt(x)*(-x - 1)**(sympy.S(7)/2)/(28*sqrt(-x)) - 3*sqrt(x)*(-x - 1)**(sympy.S(5)/2)/(20*sqrt(-x)) - sqrt(x)*(-x - 1)**(sympy.S(3)/2)/(4*sqrt(-x)) - sqrt(x)*sqrt(-x - 1)/(4*sqrt(-x)) + x**4*acsch(sqrt(x))/4,
    ),
    RubiTestSuiteCase(
        integrand=x**2*acsch(sqrt(x)),
        variable=x,
        num_steps=4,
        integral=sqrt(x)*(-x - 1)**(sympy.S(5)/2)/(15*sqrt(-x)) + 2*sqrt(x)*(-x - 1)**(sympy.S(3)/2)/(9*sqrt(-x)) + sqrt(x)*sqrt(-x - 1)/(3*sqrt(-x)) + x**3*acsch(sqrt(x))/3,
    ),
    RubiTestSuiteCase(
        integrand=x*acsch(sqrt(x)),
        variable=x,
        num_steps=4,
        integral=-sqrt(x)*(-x - 1)**(sympy.S(3)/2)/(6*sqrt(-x)) - sqrt(x)*sqrt(-x - 1)/(2*sqrt(-x)) + x**2*acsch(sqrt(x))/2,
    ),
    RubiTestSuiteCase(
        integrand=acsch(sqrt(x)),
        variable=x,
        num_steps=3,
        integral=sqrt(x)*sqrt(-x - 1)/sqrt(-x) + x*acsch(sqrt(x)),
    ),
    RubiTestSuiteCase(
        integrand=acsch(sqrt(x))/x,
        variable=x,
        num_steps=7,
        integral=-2*log(1 - exp(2*acsch(sqrt(x))))*acsch(sqrt(x)) + acsch(sqrt(x))**2 - polylog(2, exp(2*acsch(sqrt(x)))),
    ),
    RubiTestSuiteCase(
        integrand=acsch(sqrt(x))/x**2,
        variable=x,
        num_steps=5,
        integral=-sqrt(x)*atan(sqrt(-x - 1))/(2*sqrt(-x)) - acsch(sqrt(x))/x + sqrt(-x - 1)/(2*sqrt(x)*sqrt(-x)),
    ),
    RubiTestSuiteCase(
        integrand=acsch(sqrt(x))/x**3,
        variable=x,
        num_steps=6,
        integral=3*sqrt(x)*atan(sqrt(-x - 1))/(16*sqrt(-x)) - acsch(sqrt(x))/(2*x**2) - 3*sqrt(-x - 1)/(16*sqrt(x)*sqrt(-x)) + sqrt(-x - 1)/(8*x**(sympy.S(3)/2)*sqrt(-x)),
    ),
    RubiTestSuiteCase(
        integrand=acsch(sqrt(x))/x**4,
        variable=x,
        num_steps=7,
        integral=-5*sqrt(x)*atan(sqrt(-x - 1))/(48*sqrt(-x)) - acsch(sqrt(x))/(3*x**3) + 5*sqrt(-x - 1)/(48*sqrt(x)*sqrt(-x)) - 5*sqrt(-x - 1)/(72*x**(sympy.S(3)/2)*sqrt(-x)) + sqrt(-x - 1)/(18*x**(sympy.S(5)/2)*sqrt(-x)),
    ),
    RubiTestSuiteCase(
        integrand=acsch(1/x),
        variable=x,
        num_steps=3,
        integral=x*asinh(x) - sqrt(x**2 + 1),
    ),
    RubiTestSuiteCase(
        integrand=acsch(a*x**n)/x,
        variable=x,
        num_steps=7,
        integral=-log(1 - exp(2*acsch(a*x**n)))*acsch(a*x**n)/n + acsch(a*x**n)**2/(2*n) - polylog(2, exp(2*acsch(a*x**n)))/(2*n),
    ),
    RubiTestSuiteCase(
        integrand=acsch(a*x**5)/x,
        variable=x,
        num_steps=7,
        integral=-log(1 - exp(2*acsch(a*x**5)))*acsch(a*x**5)/5 + acsch(a*x**5)**2/10 - polylog(2, exp(2*acsch(a*x**5)))/10,
    ),
    RubiTestSuiteCase(
        integrand=acsch(c*exp(a + b*x)),
        variable=x,
        num_steps=7,
        integral=-log(1 - exp(2*acsch(c*exp(a + b*x))))*acsch(c*exp(a + b*x))/b + acsch(c*exp(a + b*x))**2/(2*b) - polylog(2, exp(2*acsch(c*exp(a + b*x))))/(2*b),
    ),
    RubiTestSuiteCase(
        integrand=x**m*exp(acsch(a*x)),
        variable=x,
        num_steps=4,
        integral=x**(m + 1)*hyper((sympy.S(-1)/2, -m/2 + sympy.S(-1)/2), (sympy.S.Half - m/2,), -1/(a**2*x**2))/(m + 1) + x**m/(a*m),
    ),
    RubiTestSuiteCase(
        integrand=x**4*exp(acsch(a*x)),
        variable=x,
        num_steps=4,
        integral=x**5*(1 + 1/(a**2*x**2))**(sympy.S(3)/2)/5 + x**4/(4*a) - 2*x**3*(1 + 1/(a**2*x**2))**(sympy.S(3)/2)/(15*a**2),
    ),
    RubiTestSuiteCase(
        integrand=x**3*exp(acsch(a*x)),
        variable=x,
        num_steps=7,
        integral=x**4*sqrt(1 + 1/(a**2*x**2))/4 + x**3/(3*a) + x**2*sqrt(1 + 1/(a**2*x**2))/(8*a**2) - atanh(sqrt(1 + 1/(a**2*x**2)))/(8*a**4),
    ),
    RubiTestSuiteCase(
        integrand=x**2*exp(acsch(a*x)),
        variable=x,
        num_steps=3,
        integral=x**3*(1 + 1/(a**2*x**2))**(sympy.S(3)/2)/3 + x**2/(2*a),
    ),
    RubiTestSuiteCase(
        integrand=x*exp(acsch(a*x)),
        variable=x,
        num_steps=6,
        integral=x**2*sqrt(1 + 1/(a**2*x**2))/2 + x/a + atanh(sqrt(1 + 1/(a**2*x**2)))/(2*a**2),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(a*x)),
        variable=x,
        num_steps=5,
        integral=x*exp(acsch(a*x)) + log(x)/a - acsch(a*x)/a,
        alternative_integral=x*sqrt(1 + 1/(a**2*x**2)) + log(x)/a - acsch(a*x)/a,
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(a*x))/x,
        variable=x,
        num_steps=6,
        integral=-sqrt(1 + 1/(a**2*x**2)) + atanh(sqrt(1 + 1/(a**2*x**2))) - 1/(a*x),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(a*x))/x**2,
        variable=x,
        num_steps=5,
        integral=-a*acsch(a*x)/2 - sqrt(1 + 1/(a**2*x**2))/(2*x) - 1/(2*a*x**2),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(a*x))/x**3,
        variable=x,
        num_steps=3,
        integral=-a**2*(1 + 1/(a**2*x**2))**(sympy.S(3)/2)/3 - 1/(3*a*x**3),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(a*x))/x**4,
        variable=x,
        num_steps=6,
        integral=a**3*acsch(a*x)/8 - a**2*sqrt(1 + 1/(a**2*x**2))/(8*x) - sqrt(1 + 1/(a**2*x**2))/(4*x**3) - 1/(4*a*x**4),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(a*x))/x**5,
        variable=x,
        num_steps=5,
        integral=-a**4*(1 + 1/(a**2*x**2))**(sympy.S(5)/2)/5 + a**4*(1 + 1/(a**2*x**2))**(sympy.S(3)/2)/3 - 1/(5*a*x**5),
    ),
    RubiTestSuiteCase(
        integrand=x**m*exp(acsch(a*x**2)),
        variable=x,
        num_steps=4,
        integral=x**(m + 1)*hyper((sympy.S(-1)/2, -m/4 + sympy.S(-1)/4), (sympy.S(3)/4 - m/4,), -1/(a**2*x**4))/(m + 1) - x**(m - 1)/(a*(1 - m)),
    ),
    RubiTestSuiteCase(
        integrand=x**4*exp(acsch(a*x**2)),
        variable=x,
        num_steps=8,
        integral=x**5*sqrt(1 + 1/(a**2*x**4))/5 + x**3/(3*a) + 2*x*sqrt(1 + 1/(a**2*x**4))/(5*a**2) - 2*sqrt(1 + 1/(a**2*x**4))/(5*a**2*x*(a + x**(-2))) + 2*sqrt((a**2 + x**(-4))/(a + x**(-2))**2)*(a + x**(-2))*elliptic_e(2*acot(sqrt(a)*x), sympy.S.Half)/(5*a**(sympy.S(7)/2)*sqrt(1 + 1/(a**2*x**4))) - sqrt((a**2 + x**(-4))/(a + x**(-2))**2)*(a + x**(-2))*elliptic_f(2*acot(sqrt(a)*x), sympy.S.Half)/(5*a**(sympy.S(7)/2)*sqrt(1 + 1/(a**2*x**4))),
    ),
    RubiTestSuiteCase(
        integrand=x**3*exp(acsch(a*x**2)),
        variable=x,
        num_steps=6,
        integral=x**4*sqrt(1 + 1/(a**2*x**4))/4 + x**2/(2*a) + atanh(sqrt(1 + 1/(a**2*x**4)))/(4*a**2),
    ),
    RubiTestSuiteCase(
        integrand=x**2*exp(acsch(a*x**2)),
        variable=x,
        num_steps=5,
        integral=x**3*sqrt(1 + 1/(a**2*x**4))/3 + x/a - sqrt((a**2 + x**(-4))/(a + x**(-2))**2)*(a + x**(-2))*elliptic_f(2*acot(sqrt(a)*x), sympy.S.Half)/(3*a**(sympy.S(5)/2)*sqrt(1 + 1/(a**2*x**4))),
    ),
    RubiTestSuiteCase(
        integrand=x*exp(acsch(a*x**2)),
        variable=x,
        num_steps=6,
        integral=x**2*sqrt(1 + 1/(a**2*x**4))/2 + log(x)/a - acsch(a*x**2)/(2*a),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(a*x**2)),
        variable=x,
        num_steps=7,
        integral=x*sqrt(1 + 1/(a**2*x**4)) - 2*sqrt(1 + 1/(a**2*x**4))/(x*(a + x**(-2))) - 1/(a*x) + 2*sqrt((a**2 + x**(-4))/(a + x**(-2))**2)*(a + x**(-2))*elliptic_e(2*acot(sqrt(a)*x), sympy.S.Half)/(a**(sympy.S(3)/2)*sqrt(1 + 1/(a**2*x**4))) - sqrt((a**2 + x**(-4))/(a + x**(-2))**2)*(a + x**(-2))*elliptic_f(2*acot(sqrt(a)*x), sympy.S.Half)/(a**(sympy.S(3)/2)*sqrt(1 + 1/(a**2*x**4))),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(a*x**2))/x,
        variable=x,
        num_steps=6,
        integral=-sqrt(1 + 1/(a**2*x**4))/2 + atanh(sqrt(1 + 1/(a**2*x**4)))/2 - 1/(2*a*x**2),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(a*x**2))/x**2,
        variable=x,
        num_steps=5,
        integral=-sqrt(1 + 1/(a**2*x**4))/(3*x) - 1/(3*a*x**3) - sqrt((a**2 + x**(-4))/(a + x**(-2))**2)*(a + x**(-2))*elliptic_f(2*acot(sqrt(a)*x), sympy.S.Half)/(3*sqrt(a)*sqrt(1 + 1/(a**2*x**4))),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(a*x**2))/x**3,
        variable=x,
        num_steps=6,
        integral=-a*acsch(a*x**2)/4 - sqrt(1 + 1/(a**2*x**4))/(4*x**2) - 1/(4*a*x**4),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(a*x**2))/x**4,
        variable=x,
        num_steps=7,
        integral=2*sqrt(a)*sqrt((a**2 + x**(-4))/(a + x**(-2))**2)*(a + x**(-2))*elliptic_e(2*acot(sqrt(a)*x), sympy.S.Half)/(5*sqrt(1 + 1/(a**2*x**4))) - sqrt(a)*sqrt((a**2 + x**(-4))/(a + x**(-2))**2)*(a + x**(-2))*elliptic_f(2*acot(sqrt(a)*x), sympy.S.Half)/(5*sqrt(1 + 1/(a**2*x**4))) - 2*a**2*sqrt(1 + 1/(a**2*x**4))/(x*(5*a + 5/x**2)) - sqrt(1 + 1/(a**2*x**4))/(5*x**3) - 1/(5*a*x**5),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(a*x**2))/x**5,
        variable=x,
        num_steps=3,
        integral=-a**2*(1 + 1/(a**2*x**4))**(sympy.S(3)/2)/6 - 1/(6*a*x**6),
    ),
    RubiTestSuiteCase(
        integrand=x**m*exp(2*acsch(a*x)),
        variable=x,
        num_steps=5,
        integral=x**(m + 1)/(m + 1) + 2*x**m*hyper((sympy.S(-1)/2, -m/2), (1 - m/2,), -1/(a**2*x**2))/(a*m) - 2*x**(m - 1)/(a**2*(1 - m)),
    ),
    RubiTestSuiteCase(
        integrand=x**4*exp(2*acsch(a*x)),
        variable=x,
        num_steps=8,
        integral=x**5/5 + x**4*sqrt(1 + 1/(a**2*x**2))/(2*a) + 2*x**3/(3*a**2) + x**2*sqrt(1 + 1/(a**2*x**2))/(4*a**3) - atanh(sqrt(1 + 1/(a**2*x**2)))/(4*a**5),
    ),
    RubiTestSuiteCase(
        integrand=x**3*exp(2*acsch(a*x)),
        variable=x,
        num_steps=4,
        integral=x**4/4 + 2*x**3*(1 + 1/(a**2*x**2))**(sympy.S(3)/2)/(3*a) + x**2/a**2,
    ),
    RubiTestSuiteCase(
        integrand=x**2*exp(2*acsch(a*x)),
        variable=x,
        num_steps=7,
        integral=x**3/3 + x**2*sqrt(1 + 1/(a**2*x**2))/a + 2*x/a**2 + atanh(sqrt(1 + 1/(a**2*x**2)))/a**3,
    ),
    RubiTestSuiteCase(
        integrand=x*exp(2*acsch(a*x)),
        variable=x,
        num_steps=6,
        integral=x**2/2 + 2*x*sqrt(1 + 1/(a**2*x**2))/a + 2*log(x)/a**2 - 2*acsch(a*x)/a**2,
    ),
    RubiTestSuiteCase(
        integrand=exp(2*acsch(a*x)),
        variable=x,
        num_steps=7,
        integral=x - 2*sqrt(1 + 1/(a**2*x**2))/a + 2*atanh(sqrt(1 + 1/(a**2*x**2)))/a - 2/(a**2*x),
    ),
    RubiTestSuiteCase(
        integrand=exp(2*acsch(a*x))/x,
        variable=x,
        num_steps=6,
        integral=log(x) - acsch(a*x) - sqrt(1 + 1/(a**2*x**2))/(a*x) - 1/(a**2*x**2),
    ),
    RubiTestSuiteCase(
        integrand=exp(2*acsch(a*x))/x**2,
        variable=x,
        num_steps=4,
        integral=-2*a*(1 + 1/(a**2*x**2))**(sympy.S(3)/2)/3 - 1/x - 2/(3*a**2*x**3),
        alternative_integral=-a*sqrt(1 + 1/(a**2*x**2))/2 - a*(sqrt(1 + 1/(a**2*x**2)) + 1/(a*x))**3/6 - 1/(2*x),
    ),
    RubiTestSuiteCase(
        integrand=exp(2*acsch(a*x))/x**3,
        variable=x,
        num_steps=7,
        integral=a**2*acsch(a*x)/4 - a*sqrt(1 + 1/(a**2*x**2))/(4*x) - 1/(2*x**2) - sqrt(1 + 1/(a**2*x**2))/(2*a*x**3) - 1/(2*a**2*x**4),
    ),
    RubiTestSuiteCase(
        integrand=exp(2*acsch(a*x))/x**4,
        variable=x,
        num_steps=6,
        integral=-2*a**3*(1 + 1/(a**2*x**2))**(sympy.S(5)/2)/5 + 2*a**3*(1 + 1/(a**2*x**2))**(sympy.S(3)/2)/3 - 1/(3*x**3) - 2/(5*a**2*x**5),
    ),
    RubiTestSuiteCase(
        integrand=exp(2*acsch(a*x))/x**5,
        variable=x,
        num_steps=8,
        integral=-a**4*acsch(a*x)/8 + a**3*sqrt(1 + 1/(a**2*x**2))/(8*x) - a*sqrt(1 + 1/(a**2*x**2))/(12*x**3) - 1/(4*x**4) - sqrt(1 + 1/(a**2*x**2))/(3*a*x**5) - 1/(3*a**2*x**6),
    ),
    RubiTestSuiteCase(
        integrand=(d*x)**m*exp(acsch(c*x))/(c**2*x**2 + 1),
        variable=x,
        num_steps=4,
        integral=(d*x)**m*hyper((1, m/2), (m/2 + 1,), -c**2*x**2)/(c*m) - d*(d*x)**(m - 1)*hyper((sympy.S.Half, sympy.S.Half - m/2), (sympy.S(3)/2 - m/2,), -1/(c**2*x**2))/(c**2*(1 - m)),
    ),
    RubiTestSuiteCase(
        integrand=x**5*exp(acsch(c*x))/(c**2*x**2 + 1),
        variable=x,
        num_steps=9,
        integral=x**4*sqrt(1 + 1/(c**2*x**2))/(4*c**2) + x**3/(3*c**3) - 3*x**2*sqrt(1 + 1/(c**2*x**2))/(8*c**4) - x/c**5 + atan(c*x)/c**6 + 3*atanh(sqrt(1 + 1/(c**2*x**2)))/(8*c**6),
    ),
    RubiTestSuiteCase(
        integrand=x**4*exp(acsch(c*x))/(c**2*x**2 + 1),
        variable=x,
        num_steps=6,
        integral=x**3*sqrt(1 + 1/(c**2*x**2))/(3*c**2) + x**2/(2*c**3) - 2*x*sqrt(1 + 1/(c**2*x**2))/(3*c**4) - log(c**2*x**2 + 1)/(2*c**5),
    ),
    RubiTestSuiteCase(
        integrand=x**3*exp(acsch(c*x))/(c**2*x**2 + 1),
        variable=x,
        num_steps=7,
        integral=x**2*sqrt(1 + 1/(c**2*x**2))/(2*c**2) + x/c**3 - atan(c*x)/c**4 - atanh(sqrt(1 + 1/(c**2*x**2)))/(2*c**4),
    ),
    RubiTestSuiteCase(
        integrand=x**2*exp(acsch(c*x))/(c**2*x**2 + 1),
        variable=x,
        num_steps=3,
        integral=x*sqrt(1 + 1/(c**2*x**2))/c**2 + log(c**2*x**2 + 1)/(2*c**3),
    ),
    RubiTestSuiteCase(
        integrand=x*exp(acsch(c*x))/(c**2*x**2 + 1),
        variable=x,
        num_steps=5,
        integral=atan(c*x)/c**2 + atanh(sqrt(1 + 1/(c**2*x**2)))/c**2,
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(c*x))/(c**2*x**2 + 1),
        variable=x,
        num_steps=7,
        integral=log(x)/c - log(c**2*x**2 + 1)/(2*c) - acsch(c*x)/c,
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(c*x))/(x*(c**2*x**2 + 1)),
        variable=x,
        num_steps=4,
        integral=-sqrt(1 + 1/(c**2*x**2)) - atan(c*x) - 1/(c*x),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(c*x))/(x**2*(c**2*x**2 + 1)),
        variable=x,
        num_steps=7,
        integral=-c*log(x) + c*log(c**2*x**2 + 1)/2 + c*acsch(c*x)/2 - sqrt(1 + 1/(c**2*x**2))/(2*x) - 1/(2*c*x**2),
    ),
    RubiTestSuiteCase(
        integrand=exp(acsch(c*x))/(x**3*(c**2*x**2 + 1)),
        variable=x,
        num_steps=7,
        integral=-c**2*(1 + 1/(c**2*x**2))**(sympy.S(3)/2)/3 + c**2*sqrt(1 + 1/(c**2*x**2)) + c**2*atan(c*x) + c/x - 1/(3*c*x**3),
    ),
    RubiTestSuiteCase(
        integrand=acsch(a + b*x)/(a*d/b + d*x),
        variable=x,
        num_steps=8,
        integral=-log(1 - exp(2*acsch(a + b*x)))*acsch(a + b*x)/d + acsch(a + b*x)**2/(2*d) - polylog(2, exp(2*acsch(a + b*x)))/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=x**3*acsch(a + b*x**4),
        variable=x,
        num_steps=6,
        integral=(a + b*x**4)*acsch(a + b*x**4)/(4*b) + atanh(sqrt(1 + (a + b*x**4)**(-2)))/(4*b),
    ),
    RubiTestSuiteCase(
        integrand=x**(n - 1)*acsch(a + b*x**n),
        variable=x,
        num_steps=6,
        integral=(a + b*x**n)*acsch(a + b*x**n)/(b*n) + atanh(sqrt(1 + (a + b*x**n)**(-2)))/(b*n),
    ),
]
