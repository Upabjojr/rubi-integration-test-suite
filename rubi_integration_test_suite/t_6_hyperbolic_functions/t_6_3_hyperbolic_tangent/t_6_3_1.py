# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 6 Hyperbolic functions/6.3 Hyperbolic tangent/6.3.1 (c+d x)^m (a+b tanh)^n.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '6 Hyperbolic functions/6.3 Hyperbolic tangent/6.3.1 (c+d x)^m (a+b tanh)^n.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e, f, m = symbols('a b c d e f m')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=(c + d*x)**3*tanh(e + f*x),
        variable=x,
        num_steps=6,
        integral=3*d**3*polylog(4, -exp(2*e + 2*f*x))/(4*f**4) - 3*d**2*(c + d*x)*polylog(3, -exp(2*e + 2*f*x))/(2*f**3) + 3*d*(c + d*x)**2*polylog(2, -exp(2*e + 2*f*x))/(2*f**2) + (c + d*x)**3*log(exp(2*e + 2*f*x) + 1)/f - (c + d*x)**4/(4*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2*tanh(e + f*x),
        variable=x,
        num_steps=5,
        integral=-d**2*polylog(3, -exp(2*e + 2*f*x))/(2*f**3) + d*(c + d*x)*polylog(2, -exp(2*e + 2*f*x))/f**2 + (c + d*x)**2*log(exp(2*e + 2*f*x) + 1)/f - (c + d*x)**3/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)*tanh(e + f*x),
        variable=x,
        num_steps=4,
        integral=d*polylog(2, -exp(2*e + 2*f*x))/(2*f**2) + (c + d*x)*log(exp(2*e + 2*f*x) + 1)/f - (c + d*x)**2/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=tanh(e + f*x)/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(tanh(e + f*x)/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=tanh(e + f*x)/(c + d*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(tanh(e + f*x)/(c + d*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3*tanh(e + f*x)**2,
        variable=x,
        num_steps=7,
        integral=-3*d**3*polylog(3, -exp(2*e + 2*f*x))/(2*f**4) + 3*d**2*(c + d*x)*polylog(2, -exp(2*e + 2*f*x))/f**3 + 3*d*(c + d*x)**2*log(exp(2*e + 2*f*x) + 1)/f**2 - (c + d*x)**3*tanh(e + f*x)/f - (c + d*x)**3/f + (c + d*x)**4/(4*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2*tanh(e + f*x)**2,
        variable=x,
        num_steps=6,
        integral=d**2*polylog(2, -exp(2*e + 2*f*x))/f**3 + 2*d*(c + d*x)*log(exp(2*e + 2*f*x) + 1)/f**2 - (c + d*x)**2*tanh(e + f*x)/f - (c + d*x)**2/f + (c + d*x)**3/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)*tanh(e + f*x)**2,
        variable=x,
        num_steps=3,
        integral=c*x + d*x**2/2 + d*log(cosh(e + f*x))/f**2 - (c + d*x)*tanh(e + f*x)/f,
    ),
    RubiTestSuiteCase(
        integrand=tanh(e + f*x)**2/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(tanh(e + f*x)**2/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=tanh(e + f*x)**2/(c + d*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(tanh(e + f*x)**2/(c + d*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3*tanh(e + f*x)**3,
        variable=x,
        num_steps=13,
        integral=3*d**3*polylog(2, -exp(2*e + 2*f*x))/(2*f**4) + 3*d**3*polylog(4, -exp(2*e + 2*f*x))/(4*f**4) + 3*d**2*(c + d*x)*log(exp(2*e + 2*f*x) + 1)/f**3 - 3*d**2*(c + d*x)*polylog(3, -exp(2*e + 2*f*x))/(2*f**3) - 3*d*(c + d*x)**2*tanh(e + f*x)/(2*f**2) + 3*d*(c + d*x)**2*polylog(2, -exp(2*e + 2*f*x))/(2*f**2) - 3*d*(c + d*x)**2/(2*f**2) + (c + d*x)**3*log(exp(2*e + 2*f*x) + 1)/f - (c + d*x)**3*tanh(e + f*x)**2/(2*f) + (c + d*x)**3/(2*f) - (c + d*x)**4/(4*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2*tanh(e + f*x)**3,
        variable=x,
        num_steps=9,
        integral=c*d*x/f + d**2*x**2/(2*f) + d**2*log(cosh(e + f*x))/f**3 - d**2*polylog(3, -exp(2*e + 2*f*x))/(2*f**3) - d*(c + d*x)*tanh(e + f*x)/f**2 + d*(c + d*x)*polylog(2, -exp(2*e + 2*f*x))/f**2 + (c + d*x)**2*log(exp(2*e + 2*f*x) + 1)/f - (c + d*x)**2*tanh(e + f*x)**2/(2*f) - (c + d*x)**3/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)*tanh(e + f*x)**3,
        variable=x,
        num_steps=7,
        integral=d*x/(2*f) - d*tanh(e + f*x)/(2*f**2) + d*polylog(2, -exp(2*e + 2*f*x))/(2*f**2) + (c + d*x)*log(exp(2*e + 2*f*x) + 1)/f - (c + d*x)*tanh(e + f*x)**2/(2*f) - (c + d*x)**2/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=tanh(e + f*x)**3/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(tanh(e + f*x)**3/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=tanh(e + f*x)**3/(c + d*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(tanh(e + f*x)**3/(c + d*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(b*tanh(e + f*x))**(sympy.S(5)/2)*(c + d*x),
        variable=x,
        num_steps=44,
        integral=-b**(sympy.S(5)/2)*d*log(2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f**2 + b**(sympy.S(5)/2)*d*log(2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f**2 - b**(sympy.S(5)/2)*d*log(2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(2*f**2) - b**(sympy.S(5)/2)*d*log(2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(2*f**2) + 2*b**(sympy.S(5)/2)*d*atan(sqrt(b*tanh(e + f*x))/sqrt(b))/(3*f**2) + b**(sympy.S(5)/2)*d*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))**2/(2*f**2) + 2*b**(sympy.S(5)/2)*d*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(3*f**2) - b**(sympy.S(5)/2)*d*polylog(2, -2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))) + 1)/(2*f**2) - b**(sympy.S(5)/2)*d*polylog(2, -2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))) + 1)/(2*f**2) + b**(sympy.S(5)/2)*d*polylog(2, -2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/(4*f**2) + b**(sympy.S(5)/2)*d*polylog(2, -2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/(4*f**2) + b**(sympy.S(5)/2)*(c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f - 4*b**2*d*sqrt(b*tanh(e + f*x))/(3*f**2) - 2*b*(b*tanh(e + f*x))**(sympy.S(3)/2)*(c + d*x)/(3*f) - d*(-b)**(sympy.S(5)/2)*log(-(2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(2*f**2) - d*(-b)**(sympy.S(5)/2)*log((2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(2*f**2) + d*(-b)**(sympy.S(5)/2)*log(2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f**2 - d*(-b)**(sympy.S(5)/2)*log(2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f**2 - d*(-b)**(sympy.S(5)/2)*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))**2/(2*f**2) - d*(-b)**(sympy.S(5)/2)*polylog(2, 1 + (2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))/(4*f**2) - d*(-b)**(sympy.S(5)/2)*polylog(2, 1 - (2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))/(4*f**2) + d*(-b)**(sympy.S(5)/2)*polylog(2, 1 - 2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))/(2*f**2) + d*(-b)**(sympy.S(5)/2)*polylog(2, 1 - 2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))/(2*f**2) - (-b)**(sympy.S(5)/2)*(c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f,
    ),
    RubiTestSuiteCase(
        integrand=(b*tanh(e + f*x))**(sympy.S(3)/2)*(c + d*x),
        variable=x,
        num_steps=43,
        integral=-b**(sympy.S(3)/2)*d*log(2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f**2 + b**(sympy.S(3)/2)*d*log(2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f**2 - b**(sympy.S(3)/2)*d*log(2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(2*f**2) - b**(sympy.S(3)/2)*d*log(2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(2*f**2) - 2*b**(sympy.S(3)/2)*d*atan(sqrt(b*tanh(e + f*x))/sqrt(b))/f**2 + b**(sympy.S(3)/2)*d*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))**2/(2*f**2) + 2*b**(sympy.S(3)/2)*d*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f**2 - b**(sympy.S(3)/2)*d*polylog(2, -2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))) + 1)/(2*f**2) - b**(sympy.S(3)/2)*d*polylog(2, -2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))) + 1)/(2*f**2) + b**(sympy.S(3)/2)*d*polylog(2, -2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/(4*f**2) + b**(sympy.S(3)/2)*d*polylog(2, -2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/(4*f**2) + b**(sympy.S(3)/2)*(c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f - 2*b*sqrt(b*tanh(e + f*x))*(c + d*x)/f - d*(-b)**(sympy.S(3)/2)*log(-(2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(2*f**2) - d*(-b)**(sympy.S(3)/2)*log((2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(2*f**2) + d*(-b)**(sympy.S(3)/2)*log(2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f**2 - d*(-b)**(sympy.S(3)/2)*log(2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f**2 - d*(-b)**(sympy.S(3)/2)*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))**2/(2*f**2) - d*(-b)**(sympy.S(3)/2)*polylog(2, 1 + (2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))/(4*f**2) - d*(-b)**(sympy.S(3)/2)*polylog(2, 1 - (2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))/(4*f**2) + d*(-b)**(sympy.S(3)/2)*polylog(2, 1 - 2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))/(2*f**2) + d*(-b)**(sympy.S(3)/2)*polylog(2, 1 - 2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))/(2*f**2) - (-b)**(sympy.S(3)/2)*(c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f,
    ),
    RubiTestSuiteCase(
        integrand=sqrt(b*tanh(e + f*x))*(c + d*x),
        variable=x,
        num_steps=37,
        integral=-sqrt(b)*d*log(2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f**2 + sqrt(b)*d*log(2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f**2 - sqrt(b)*d*log(2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(2*f**2) - sqrt(b)*d*log(2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(2*f**2) + sqrt(b)*d*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))**2/(2*f**2) - sqrt(b)*d*polylog(2, -2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))) + 1)/(2*f**2) - sqrt(b)*d*polylog(2, -2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))) + 1)/(2*f**2) + sqrt(b)*d*polylog(2, -2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/(4*f**2) + sqrt(b)*d*polylog(2, -2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/(4*f**2) + sqrt(b)*(c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f - d*sqrt(-b)*log(-(2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(2*f**2) - d*sqrt(-b)*log((2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(2*f**2) + d*sqrt(-b)*log(2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f**2 - d*sqrt(-b)*log(2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f**2 - d*sqrt(-b)*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))**2/(2*f**2) - d*sqrt(-b)*polylog(2, 1 + (2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))/(4*f**2) - d*sqrt(-b)*polylog(2, 1 - (2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))/(4*f**2) + d*sqrt(-b)*polylog(2, 1 - 2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))/(2*f**2) + d*sqrt(-b)*polylog(2, 1 - 2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))/(2*f**2) - sqrt(-b)*(c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f,
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)/sqrt(b*tanh(e + f*x)),
        variable=x,
        num_steps=37,
        integral=-d*log(-(2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(2*f**2*sqrt(-b)) - d*log((2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(2*f**2*sqrt(-b)) + d*log(2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(f**2*sqrt(-b)) - d*log(2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(f**2*sqrt(-b)) - d*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))**2/(2*f**2*sqrt(-b)) - d*polylog(2, 1 + (2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))/(4*f**2*sqrt(-b)) - d*polylog(2, 1 - (2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))/(4*f**2*sqrt(-b)) + d*polylog(2, 1 - 2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))/(2*f**2*sqrt(-b)) + d*polylog(2, 1 - 2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))/(2*f**2*sqrt(-b)) - (c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(f*sqrt(-b)) - d*log(2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(sqrt(b)*f**2) + d*log(2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(sqrt(b)*f**2) - d*log(2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(2*sqrt(b)*f**2) - d*log(2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(2*sqrt(b)*f**2) + d*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))**2/(2*sqrt(b)*f**2) - d*polylog(2, -2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))) + 1)/(2*sqrt(b)*f**2) - d*polylog(2, -2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))) + 1)/(2*sqrt(b)*f**2) + d*polylog(2, -2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/(4*sqrt(b)*f**2) + d*polylog(2, -2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/(4*sqrt(b)*f**2) + (c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(sqrt(b)*f),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)/(b*tanh(e + f*x))**(sympy.S(3)/2),
        variable=x,
        num_steps=43,
        integral=-d*log(-(2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(2*f**2*(-b)**(sympy.S(3)/2)) - d*log((2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(2*f**2*(-b)**(sympy.S(3)/2)) + d*log(2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(f**2*(-b)**(sympy.S(3)/2)) - d*log(2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(f**2*(-b)**(sympy.S(3)/2)) - d*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))**2/(2*f**2*(-b)**(sympy.S(3)/2)) - d*polylog(2, 1 + (2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))/(4*f**2*(-b)**(sympy.S(3)/2)) - d*polylog(2, 1 - (2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))/(4*f**2*(-b)**(sympy.S(3)/2)) + d*polylog(2, 1 - 2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))/(2*f**2*(-b)**(sympy.S(3)/2)) + d*polylog(2, 1 - 2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))/(2*f**2*(-b)**(sympy.S(3)/2)) - (c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(f*(-b)**(sympy.S(3)/2)) - (2*c + 2*d*x)/(b*f*sqrt(b*tanh(e + f*x))) - d*log(2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(b**(sympy.S(3)/2)*f**2) + d*log(2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(b**(sympy.S(3)/2)*f**2) - d*log(2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(2*b**(sympy.S(3)/2)*f**2) - d*log(2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(2*b**(sympy.S(3)/2)*f**2) + 2*d*atan(sqrt(b*tanh(e + f*x))/sqrt(b))/(b**(sympy.S(3)/2)*f**2) + d*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))**2/(2*b**(sympy.S(3)/2)*f**2) + 2*d*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(b**(sympy.S(3)/2)*f**2) - d*polylog(2, -2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))) + 1)/(2*b**(sympy.S(3)/2)*f**2) - d*polylog(2, -2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))) + 1)/(2*b**(sympy.S(3)/2)*f**2) + d*polylog(2, -2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/(4*b**(sympy.S(3)/2)*f**2) + d*polylog(2, -2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/(4*b**(sympy.S(3)/2)*f**2) + (c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(b**(sympy.S(3)/2)*f),
    ),
    RubiTestSuiteCase(
        integrand=(b*tanh(e + f*x))**(sympy.S(3)/2)*(c + d*x)**2,
        variable=x,
        num_steps=38,
        integral=-4*b**(sympy.S(3)/2)*d**2*log(2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f**3 + 4*b**(sympy.S(3)/2)*d**2*log(2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f**3 - 2*b**(sympy.S(3)/2)*d**2*log(2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f**3 - 2*b**(sympy.S(3)/2)*d**2*log(2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f**3 + 2*b**(sympy.S(3)/2)*d**2*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))**2/f**3 - 2*b**(sympy.S(3)/2)*d**2*polylog(2, -2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))) + 1)/f**3 - 2*b**(sympy.S(3)/2)*d**2*polylog(2, -2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))) + 1)/f**3 + b**(sympy.S(3)/2)*d**2*polylog(2, -2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/f**3 + b**(sympy.S(3)/2)*d**2*polylog(2, -2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/f**3 + 4*b**(sympy.S(3)/2)*d*(c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/f**2 + b**2*sympy.Function('Unintegrable')((c + d*x)**2/sqrt(b*tanh(e + f*x)), x) - 2*b*sqrt(b*tanh(e + f*x))*(c + d*x)**2/f + 2*d**2*(-b)**(sympy.S(3)/2)*log(-(2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f**3 + 2*d**2*(-b)**(sympy.S(3)/2)*log((2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f**3 - 4*d**2*(-b)**(sympy.S(3)/2)*log(2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f**3 + 4*d**2*(-b)**(sympy.S(3)/2)*log(2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f**3 + 2*d**2*(-b)**(sympy.S(3)/2)*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))**2/f**3 + d**2*(-b)**(sympy.S(3)/2)*polylog(2, 1 + (2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))/f**3 + d**2*(-b)**(sympy.S(3)/2)*polylog(2, 1 - (2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))/f**3 - 2*d**2*(-b)**(sympy.S(3)/2)*polylog(2, 1 - 2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))/f**3 - 2*d**2*(-b)**(sympy.S(3)/2)*polylog(2, 1 - 2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))/f**3 + 4*d*(-b)**(sympy.S(3)/2)*(c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/f**2,
    ),
    RubiTestSuiteCase(
        integrand=sqrt(b*tanh(e + f*x))*(c + d*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sqrt(b*tanh(e + f*x))*(c + d*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2/sqrt(b*tanh(e + f*x)),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((c + d*x)**2/sqrt(b*tanh(e + f*x)), x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2/(b*tanh(e + f*x))**(sympy.S(3)/2),
        variable=x,
        num_steps=38,
        integral=2*d**2*log(-(2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(f**3*(-b)**(sympy.S(3)/2)) + 2*d**2*log((2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(f**3*(-b)**(sympy.S(3)/2)) - 4*d**2*log(2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(f**3*(-b)**(sympy.S(3)/2)) + 4*d**2*log(2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(f**3*(-b)**(sympy.S(3)/2)) + 2*d**2*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))**2/(f**3*(-b)**(sympy.S(3)/2)) + d**2*polylog(2, 1 + (2*sqrt(b) + 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(-sqrt(b) + sqrt(-b))))/(f**3*(-b)**(sympy.S(3)/2)) + d**2*polylog(2, 1 - (2*sqrt(b) - 2*sqrt(b*tanh(e + f*x)))/((1 - sqrt(b*tanh(e + f*x))/sqrt(-b))*(sqrt(b) + sqrt(-b))))/(f**3*(-b)**(sympy.S(3)/2)) - 2*d**2*polylog(2, 1 - 2/(1 - sqrt(b*tanh(e + f*x))/sqrt(-b)))/(f**3*(-b)**(sympy.S(3)/2)) - 2*d**2*polylog(2, 1 - 2/(1 + sqrt(b*tanh(e + f*x))/sqrt(-b)))/(f**3*(-b)**(sympy.S(3)/2)) + 4*d*(c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(-b))/(f**2*(-b)**(sympy.S(3)/2)) - 2*(c + d*x)**2/(b*f*sqrt(b*tanh(e + f*x))) + sympy.Function('Unintegrable')(sqrt(b*tanh(e + f*x))*(c + d*x)**2, x)/b**2 - 4*d**2*log(2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(b**(sympy.S(3)/2)*f**3) + 4*d**2*log(2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(b**(sympy.S(3)/2)*f**3) - 2*d**2*log(2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(b**(sympy.S(3)/2)*f**3) - 2*d**2*log(2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))))*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(b**(sympy.S(3)/2)*f**3) + 2*d**2*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))**2/(b**(sympy.S(3)/2)*f**3) - 2*d**2*polylog(2, -2*sqrt(b)/(sqrt(b) - sqrt(b*tanh(e + f*x))) + 1)/(b**(sympy.S(3)/2)*f**3) - 2*d**2*polylog(2, -2*sqrt(b)/(sqrt(b) + sqrt(b*tanh(e + f*x))) + 1)/(b**(sympy.S(3)/2)*f**3) + d**2*polylog(2, -2*sqrt(b)*(sqrt(-b) - sqrt(b*tanh(e + f*x)))/((-sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/(b**(sympy.S(3)/2)*f**3) + d**2*polylog(2, -2*sqrt(b)*(sqrt(-b) + sqrt(b*tanh(e + f*x)))/((sqrt(b) + sqrt(-b))*(sqrt(b) + sqrt(b*tanh(e + f*x)))) + 1)/(b**(sympy.S(3)/2)*f**3) + 4*d*(c + d*x)*atanh(sqrt(b*tanh(e + f*x))/sqrt(b))/(b**(sympy.S(3)/2)*f**2),
    ),
    RubiTestSuiteCase(
        integrand=(b*tanh(e + f*x))**(sympy.S(3)/2)/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((b*tanh(e + f*x))**(sympy.S(3)/2)/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(b*tanh(e + f*x))/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(sqrt(b*tanh(e + f*x))/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(b*tanh(e + f*x))*(c + d*x)),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(sqrt(b*tanh(e + f*x))*(c + d*x)), x),
    ),
    RubiTestSuiteCase(
        integrand=1/((b*tanh(e + f*x))**(sympy.S(3)/2)*(c + d*x)),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/((b*tanh(e + f*x))**(sympy.S(3)/2)*(c + d*x)), x),
    ),
    RubiTestSuiteCase(
        integrand=x**m*tanh(a + b*x)**3,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(x**m*tanh(a + b*x)**3, x),
    ),
    RubiTestSuiteCase(
        integrand=x**m*tanh(a + b*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(x**m*tanh(a + b*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**m*tanh(a + b*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(x**m*tanh(a + b*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3/(a*tanh(e + f*x) + a),
        variable=x,
        num_steps=5,
        integral=-3*d**3/(8*f**4*(a*tanh(e + f*x) + a)) - 3*d**2*(c + d*x)/(4*f**3*(a*tanh(e + f*x) + a)) - 3*d*(c + d*x)**2/(4*f**2*(a*tanh(e + f*x) + a)) - (c + d*x)**3/(2*f*(a*tanh(e + f*x) + a)) + 3*d**3*x/(8*a*f**3) + 3*d*(c + d*x)**2/(8*a*f**2) + (c + d*x)**3/(4*a*f) + (c + d*x)**4/(8*a*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2/(a*tanh(e + f*x) + a),
        variable=x,
        num_steps=4,
        integral=-d**2/(4*f**3*(a*tanh(e + f*x) + a)) - d*(c + d*x)/(2*f**2*(a*tanh(e + f*x) + a)) - (c + d*x)**2/(2*f*(a*tanh(e + f*x) + a)) + d**2*x/(4*a*f**2) + (c + d*x)**2/(4*a*f) + (c + d*x)**3/(6*a*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)/(a*tanh(e + f*x) + a),
        variable=x,
        num_steps=3,
        integral=-d/(4*f**2*(a*tanh(e + f*x) + a)) - (c + d*x)/(2*f*(a*tanh(e + f*x) + a)) + d*x/(4*a*f) + (c + d*x)**2/(4*a*d),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)*(a*tanh(e + f*x) + a)),
        variable=x,
        num_steps=7,
        integral=log(c + d*x)/(2*a*d) + sinh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(2*a*d) - sinh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(2*a*d) + cosh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(2*a*d) - cosh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(2*a*d),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)**2*(a*tanh(e + f*x) + a)),
        variable=x,
        num_steps=7,
        integral=-1/(d*(c + d*x)*(a*tanh(e + f*x) + a)) - f*sinh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(a*d**2) + f*sinh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(a*d**2) - f*cosh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(a*d**2) + f*cosh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(a*d**2),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)**3*(a*tanh(e + f*x) + a)),
        variable=x,
        num_steps=8,
        integral=-1/(2*d*(c + d*x)**2*(a*tanh(e + f*x) + a)) + f/(d**2*(c + d*x)*(a*tanh(e + f*x) + a)) - f/(2*a*d**2*(c + d*x)) + f**2*sinh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(a*d**3) - f**2*sinh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(a*d**3) + f**2*cosh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(a*d**3) - f**2*cosh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(a*d**3),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3/(a*tanh(e + f*x) + a)**2,
        variable=x,
        num_steps=10,
        integral=-3*d**3*exp(-4*e - 4*f*x)/(512*a**2*f**4) - 3*d**3*exp(-2*e - 2*f*x)/(16*a**2*f**4) - 3*d**2*(c + d*x)*exp(-4*e - 4*f*x)/(128*a**2*f**3) - 3*d**2*(c + d*x)*exp(-2*e - 2*f*x)/(8*a**2*f**3) - 3*d*(c + d*x)**2*exp(-4*e - 4*f*x)/(64*a**2*f**2) - 3*d*(c + d*x)**2*exp(-2*e - 2*f*x)/(8*a**2*f**2) - (c + d*x)**3*exp(-4*e - 4*f*x)/(16*a**2*f) - (c + d*x)**3*exp(-2*e - 2*f*x)/(4*a**2*f) + (c + d*x)**4/(16*a**2*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2/(a*tanh(e + f*x) + a)**2,
        variable=x,
        num_steps=8,
        integral=-d**2*exp(-4*e - 4*f*x)/(128*a**2*f**3) - d**2*exp(-2*e - 2*f*x)/(8*a**2*f**3) - d*(c + d*x)*exp(-4*e - 4*f*x)/(32*a**2*f**2) - d*(c + d*x)*exp(-2*e - 2*f*x)/(4*a**2*f**2) - (c + d*x)**2*exp(-4*e - 4*f*x)/(16*a**2*f) - (c + d*x)**2*exp(-2*e - 2*f*x)/(4*a**2*f) + (c + d*x)**3/(12*a**2*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)/(a*tanh(e + f*x) + a)**2,
        variable=x,
        num_steps=7,
        integral=-3*d/(16*f**2*(a**2*tanh(e + f*x) + a**2)) - d/(16*f**2*(a*tanh(e + f*x) + a)**2) - (c + d*x)/(4*f*(a**2*tanh(e + f*x) + a**2)) - (c + d*x)/(4*f*(a*tanh(e + f*x) + a)**2) - d*x**2/(8*a**2) + 3*d*x/(16*a**2*f) + x*(c + d*x)/(4*a**2),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)*(a*tanh(e + f*x) + a)**2),
        variable=x,
        num_steps=21,
        integral=log(c + d*x)/(4*a**2*d) + sinh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(2*a**2*d) - sinh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(2*a**2*d) + sinh(4*c*f/d - 4*e)*Chi(4*c*f/d + 4*f*x)/(4*a**2*d) - sinh(4*c*f/d - 4*e)*Shi(4*c*f/d + 4*f*x)/(4*a**2*d) + cosh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(2*a**2*d) - cosh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(2*a**2*d) + cosh(4*c*f/d - 4*e)*Chi(4*c*f/d + 4*f*x)/(4*a**2*d) - cosh(4*c*f/d - 4*e)*Shi(4*c*f/d + 4*f*x)/(4*a**2*d),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)**2*(a*tanh(e + f*x) + a)**2),
        variable=x,
        num_steps=24,
        integral=-sinh(2*e + 2*f*x)**2/(4*a**2*d*(c + d*x)) + sinh(2*e + 2*f*x)/(2*a**2*d*(c + d*x)) + sinh(4*e + 4*f*x)/(4*a**2*d*(c + d*x)) - cosh(2*e + 2*f*x)**2/(4*a**2*d*(c + d*x)) - cosh(2*e + 2*f*x)/(2*a**2*d*(c + d*x)) - 1/(4*a**2*d*(c + d*x)) - f*sinh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(a**2*d**2) + f*sinh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(a**2*d**2) - f*sinh(4*c*f/d - 4*e)*Chi(4*c*f/d + 4*f*x)/(a**2*d**2) + f*sinh(4*c*f/d - 4*e)*Shi(4*c*f/d + 4*f*x)/(a**2*d**2) - f*cosh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(a**2*d**2) + f*cosh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(a**2*d**2) - f*cosh(4*c*f/d - 4*e)*Chi(4*c*f/d + 4*f*x)/(a**2*d**2) + f*cosh(4*c*f/d - 4*e)*Shi(4*c*f/d + 4*f*x)/(a**2*d**2),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3/(a*tanh(e + f*x) + a)**3,
        variable=x,
        num_steps=14,
        integral=-d**3*exp(-6*e - 6*f*x)/(1728*a**3*f**4) - 9*d**3*exp(-4*e - 4*f*x)/(1024*a**3*f**4) - 9*d**3*exp(-2*e - 2*f*x)/(64*a**3*f**4) - d**2*(c + d*x)*exp(-6*e - 6*f*x)/(288*a**3*f**3) - 9*d**2*(c + d*x)*exp(-4*e - 4*f*x)/(256*a**3*f**3) - 9*d**2*(c + d*x)*exp(-2*e - 2*f*x)/(32*a**3*f**3) - d*(c + d*x)**2*exp(-6*e - 6*f*x)/(96*a**3*f**2) - 9*d*(c + d*x)**2*exp(-4*e - 4*f*x)/(128*a**3*f**2) - 9*d*(c + d*x)**2*exp(-2*e - 2*f*x)/(32*a**3*f**2) - (c + d*x)**3*exp(-6*e - 6*f*x)/(48*a**3*f) - 3*(c + d*x)**3*exp(-4*e - 4*f*x)/(32*a**3*f) - 3*(c + d*x)**3*exp(-2*e - 2*f*x)/(16*a**3*f) + (c + d*x)**4/(32*a**3*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2/(a*tanh(e + f*x) + a)**3,
        variable=x,
        num_steps=11,
        integral=-d**2*exp(-6*e - 6*f*x)/(864*a**3*f**3) - 3*d**2*exp(-4*e - 4*f*x)/(256*a**3*f**3) - 3*d**2*exp(-2*e - 2*f*x)/(32*a**3*f**3) - d*(c + d*x)*exp(-6*e - 6*f*x)/(144*a**3*f**2) - 3*d*(c + d*x)*exp(-4*e - 4*f*x)/(64*a**3*f**2) - 3*d*(c + d*x)*exp(-2*e - 2*f*x)/(16*a**3*f**2) - (c + d*x)**2*exp(-6*e - 6*f*x)/(48*a**3*f) - 3*(c + d*x)**2*exp(-4*e - 4*f*x)/(32*a**3*f) - 3*(c + d*x)**2*exp(-2*e - 2*f*x)/(16*a**3*f) + (c + d*x)**3/(24*a**3*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)/(a*tanh(e + f*x) + a)**3,
        variable=x,
        num_steps=11,
        integral=-11*d/(96*f**2*(a**3*tanh(e + f*x) + a**3)) - d/(36*f**2*(a*tanh(e + f*x) + a)**3) - (c + d*x)/(8*f*(a**3*tanh(e + f*x) + a**3)) - (c + d*x)/(6*f*(a*tanh(e + f*x) + a)**3) - 5*d/(96*a*f**2*(a*tanh(e + f*x) + a)**2) - (c + d*x)/(8*a*f*(a*tanh(e + f*x) + a)**2) - d*x**2/(16*a**3) + 11*d*x/(96*a**3*f) + x*(c + d*x)/(8*a**3),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)*(a*tanh(e + f*x) + a)**3),
        variable=x,
        num_steps=53,
        integral=log(c + d*x)/(8*a**3*d) + 3*sinh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(8*a**3*d) - 3*sinh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(8*a**3*d) + 3*sinh(4*c*f/d - 4*e)*Chi(4*c*f/d + 4*f*x)/(8*a**3*d) - 3*sinh(4*c*f/d - 4*e)*Shi(4*c*f/d + 4*f*x)/(8*a**3*d) + sinh(6*c*f/d - 6*e)*Chi(6*c*f/d + 6*f*x)/(8*a**3*d) - sinh(6*c*f/d - 6*e)*Shi(6*c*f/d + 6*f*x)/(8*a**3*d) + 3*cosh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(8*a**3*d) - 3*cosh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(8*a**3*d) + 3*cosh(4*c*f/d - 4*e)*Chi(4*c*f/d + 4*f*x)/(8*a**3*d) - 3*cosh(4*c*f/d - 4*e)*Shi(4*c*f/d + 4*f*x)/(8*a**3*d) + cosh(6*c*f/d - 6*e)*Chi(6*c*f/d + 6*f*x)/(8*a**3*d) - cosh(6*c*f/d - 6*e)*Shi(6*c*f/d + 6*f*x)/(8*a**3*d),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)**2*(a*tanh(e + f*x) + a)**3),
        variable=x,
        num_steps=60,
        integral=sinh(2*e + 2*f*x)**3/(8*a**3*d*(c + d*x)) - 3*sinh(2*e + 2*f*x)**2/(8*a**3*d*(c + d*x)) + 15*sinh(2*e + 2*f*x)/(32*a**3*d*(c + d*x)) + 3*sinh(4*e + 4*f*x)/(8*a**3*d*(c + d*x)) + 3*sinh(6*e + 6*f*x)/(32*a**3*d*(c + d*x)) - cosh(2*e + 2*f*x)**3/(8*a**3*d*(c + d*x)) - 3*cosh(2*e + 2*f*x)**2/(8*a**3*d*(c + d*x)) - 9*cosh(2*e + 2*f*x)/(32*a**3*d*(c + d*x)) - 3*cosh(6*e + 6*f*x)/(32*a**3*d*(c + d*x)) - 1/(8*a**3*d*(c + d*x)) - 3*f*sinh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(4*a**3*d**2) + 3*f*sinh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(4*a**3*d**2) - 3*f*sinh(4*c*f/d - 4*e)*Chi(4*c*f/d + 4*f*x)/(2*a**3*d**2) + 3*f*sinh(4*c*f/d - 4*e)*Shi(4*c*f/d + 4*f*x)/(2*a**3*d**2) - 3*f*sinh(6*c*f/d - 6*e)*Chi(6*c*f/d + 6*f*x)/(4*a**3*d**2) + 3*f*sinh(6*c*f/d - 6*e)*Shi(6*c*f/d + 6*f*x)/(4*a**3*d**2) - 3*f*cosh(2*c*f/d - 2*e)*Chi(2*c*f/d + 2*f*x)/(4*a**3*d**2) + 3*f*cosh(2*c*f/d - 2*e)*Shi(2*c*f/d + 2*f*x)/(4*a**3*d**2) - 3*f*cosh(4*c*f/d - 4*e)*Chi(4*c*f/d + 4*f*x)/(2*a**3*d**2) + 3*f*cosh(4*c*f/d - 4*e)*Shi(4*c*f/d + 4*f*x)/(2*a**3*d**2) - 3*f*cosh(6*c*f/d - 6*e)*Chi(6*c*f/d + 6*f*x)/(4*a**3*d**2) + 3*f*cosh(6*c*f/d - 6*e)*Shi(6*c*f/d + 6*f*x)/(4*a**3*d**2),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**m*(a*tanh(e + f*x) + a)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((c + d*x)**m*(a*tanh(e + f*x) + a)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**m*(a*tanh(e + f*x) + a),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((c + d*x)**m*(a*tanh(e + f*x) + a), x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**m/(a*tanh(e + f*x) + a),
        variable=x,
        num_steps=2,
        integral=-2**(-m - 2)*(c + d*x)**m*exp(2*c*f/d - 2*e)*uppergamma(m + 1, 2*f*(c + d*x)/d)/(a*f*(f*(c + d*x)/d)**m) + (c + d*x)**(m + 1)/(2*a*d*(m + 1)),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**m/(a*tanh(e + f*x) + a)**2,
        variable=x,
        num_steps=4,
        integral=-2**(-m - 2)*(c + d*x)**m*exp(2*c*f/d - 2*e)*uppergamma(m + 1, 2*f*(c + d*x)/d)/(a**2*f*(f*(c + d*x)/d)**m) - 4**(-m - 2)*(c + d*x)**m*exp(4*c*f/d - 4*e)*uppergamma(m + 1, 4*f*(c + d*x)/d)/(a**2*f*(f*(c + d*x)/d)**m) + (c + d*x)**(m + 1)/(4*a**2*d*(m + 1)),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**m/(a*tanh(e + f*x) + a)**3,
        variable=x,
        num_steps=5,
        integral=-3*2**(-2*m - 5)*(c + d*x)**m*exp(4*c*f/d - 4*e)*uppergamma(m + 1, 4*f*(c + d*x)/d)/(a**3*f*(f*(c + d*x)/d)**m) - 2**(-m - 4)*3**(-m - 1)*(c + d*x)**m*exp(6*c*f/d - 6*e)*uppergamma(m + 1, 6*f*(c + d*x)/d)/(a**3*f*(f*(c + d*x)/d)**m) - 3*2**(-m - 4)*(c + d*x)**m*exp(2*c*f/d - 2*e)*uppergamma(m + 1, 2*f*(c + d*x)/d)/(a**3*f*(f*(c + d*x)/d)**m) + (c + d*x)**(m + 1)/(8*a**3*d*(m + 1)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))*(c + d*x)**3,
        variable=x,
        num_steps=8,
        integral=a*(c + d*x)**4/(4*d) + 3*b*d**3*polylog(4, -exp(2*e + 2*f*x))/(4*f**4) - 3*b*d**2*(c + d*x)*polylog(3, -exp(2*e + 2*f*x))/(2*f**3) + 3*b*d*(c + d*x)**2*polylog(2, -exp(2*e + 2*f*x))/(2*f**2) + b*(c + d*x)**3*log(exp(2*e + 2*f*x) + 1)/f - b*(c + d*x)**4/(4*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))*(c + d*x)**2,
        variable=x,
        num_steps=7,
        integral=a*(c + d*x)**3/(3*d) - b*d**2*polylog(3, -exp(2*e + 2*f*x))/(2*f**3) + b*d*(c + d*x)*polylog(2, -exp(2*e + 2*f*x))/f**2 + b*(c + d*x)**2*log(exp(2*e + 2*f*x) + 1)/f - b*(c + d*x)**3/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))*(c + d*x),
        variable=x,
        num_steps=6,
        integral=a*(c + d*x)**2/(2*d) + b*d*polylog(2, -exp(2*e + 2*f*x))/(2*f**2) + b*(c + d*x)*log(exp(2*e + 2*f*x) + 1)/f - b*(c + d*x)**2/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tanh(e + f*x))/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))/(c + d*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tanh(e + f*x))/(c + d*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))**2*(c + d*x)**3,
        variable=x,
        num_steps=15,
        integral=a**2*(c + d*x)**4/(4*d) + 3*a*b*d**3*polylog(4, -exp(2*e + 2*f*x))/(2*f**4) - 3*a*b*d**2*(c + d*x)*polylog(3, -exp(2*e + 2*f*x))/f**3 + 3*a*b*d*(c + d*x)**2*polylog(2, -exp(2*e + 2*f*x))/f**2 + 2*a*b*(c + d*x)**3*log(exp(2*e + 2*f*x) + 1)/f - a*b*(c + d*x)**4/(2*d) - 3*b**2*d**3*polylog(3, -exp(2*e + 2*f*x))/(2*f**4) + 3*b**2*d**2*(c + d*x)*polylog(2, -exp(2*e + 2*f*x))/f**3 + 3*b**2*d*(c + d*x)**2*log(exp(2*e + 2*f*x) + 1)/f**2 - b**2*(c + d*x)**3*tanh(e + f*x)/f - b**2*(c + d*x)**3/f + b**2*(c + d*x)**4/(4*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))**2*(c + d*x)**2,
        variable=x,
        num_steps=13,
        integral=a**2*(c + d*x)**3/(3*d) - a*b*d**2*polylog(3, -exp(2*e + 2*f*x))/f**3 + 2*a*b*d*(c + d*x)*polylog(2, -exp(2*e + 2*f*x))/f**2 + 2*a*b*(c + d*x)**2*log(exp(2*e + 2*f*x) + 1)/f - 2*a*b*(c + d*x)**3/(3*d) + b**2*d**2*polylog(2, -exp(2*e + 2*f*x))/f**3 + 2*b**2*d*(c + d*x)*log(exp(2*e + 2*f*x) + 1)/f**2 - b**2*(c + d*x)**2*tanh(e + f*x)/f - b**2*(c + d*x)**2/f + b**2*(c + d*x)**3/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))**2*(c + d*x),
        variable=x,
        num_steps=9,
        integral=a**2*(c + d*x)**2/(2*d) + a*b*d*polylog(2, -exp(2*e + 2*f*x))/f**2 + 2*a*b*(c + d*x)*log(exp(2*e + 2*f*x) + 1)/f - a*b*(c + d*x)**2/d + b**2*c*x + b**2*d*x**2/2 + b**2*d*log(cosh(e + f*x))/f**2 - b**2*(c + d*x)*tanh(e + f*x)/f,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))**2/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tanh(e + f*x))**2/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))**2/(c + d*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tanh(e + f*x))**2/(c + d*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))**3*(c + d*x)**3,
        variable=x,
        num_steps=28,
        integral=a**3*(c + d*x)**4/(4*d) + 9*a**2*b*d**3*polylog(4, -exp(2*e + 2*f*x))/(4*f**4) - 9*a**2*b*d**2*(c + d*x)*polylog(3, -exp(2*e + 2*f*x))/(2*f**3) + 9*a**2*b*d*(c + d*x)**2*polylog(2, -exp(2*e + 2*f*x))/(2*f**2) + 3*a**2*b*(c + d*x)**3*log(exp(2*e + 2*f*x) + 1)/f - 3*a**2*b*(c + d*x)**4/(4*d) - 9*a*b**2*d**3*polylog(3, -exp(2*e + 2*f*x))/(2*f**4) + 9*a*b**2*d**2*(c + d*x)*polylog(2, -exp(2*e + 2*f*x))/f**3 + 9*a*b**2*d*(c + d*x)**2*log(exp(2*e + 2*f*x) + 1)/f**2 - 3*a*b**2*(c + d*x)**3*tanh(e + f*x)/f - 3*a*b**2*(c + d*x)**3/f + 3*a*b**2*(c + d*x)**4/(4*d) + 3*b**3*d**3*polylog(2, -exp(2*e + 2*f*x))/(2*f**4) + 3*b**3*d**3*polylog(4, -exp(2*e + 2*f*x))/(4*f**4) + 3*b**3*d**2*(c + d*x)*log(exp(2*e + 2*f*x) + 1)/f**3 - 3*b**3*d**2*(c + d*x)*polylog(3, -exp(2*e + 2*f*x))/(2*f**3) - 3*b**3*d*(c + d*x)**2*tanh(e + f*x)/(2*f**2) + 3*b**3*d*(c + d*x)**2*polylog(2, -exp(2*e + 2*f*x))/(2*f**2) - 3*b**3*d*(c + d*x)**2/(2*f**2) + b**3*(c + d*x)**3*log(exp(2*e + 2*f*x) + 1)/f - b**3*(c + d*x)**3*tanh(e + f*x)**2/(2*f) + b**3*(c + d*x)**3/(2*f) - b**3*(c + d*x)**4/(4*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))**3*(c + d*x)**2,
        variable=x,
        num_steps=22,
        integral=a**3*(c + d*x)**3/(3*d) - 3*a**2*b*d**2*polylog(3, -exp(2*e + 2*f*x))/(2*f**3) + 3*a**2*b*d*(c + d*x)*polylog(2, -exp(2*e + 2*f*x))/f**2 + 3*a**2*b*(c + d*x)**2*log(exp(2*e + 2*f*x) + 1)/f - a**2*b*(c + d*x)**3/d + 3*a*b**2*d**2*polylog(2, -exp(2*e + 2*f*x))/f**3 + 6*a*b**2*d*(c + d*x)*log(exp(2*e + 2*f*x) + 1)/f**2 - 3*a*b**2*(c + d*x)**2*tanh(e + f*x)/f - 3*a*b**2*(c + d*x)**2/f + a*b**2*(c + d*x)**3/d + b**3*c*d*x/f + b**3*d**2*x**2/(2*f) + b**3*d**2*log(cosh(e + f*x))/f**3 - b**3*d**2*polylog(3, -exp(2*e + 2*f*x))/(2*f**3) - b**3*d*(c + d*x)*tanh(e + f*x)/f**2 + b**3*d*(c + d*x)*polylog(2, -exp(2*e + 2*f*x))/f**2 + b**3*(c + d*x)**2*log(exp(2*e + 2*f*x) + 1)/f - b**3*(c + d*x)**2*tanh(e + f*x)**2/(2*f) - b**3*(c + d*x)**3/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))**3*(c + d*x),
        variable=x,
        num_steps=16,
        integral=a**3*(c + d*x)**2/(2*d) + 3*a**2*b*d*polylog(2, -exp(2*e + 2*f*x))/(2*f**2) + 3*a**2*b*(c + d*x)*log(exp(2*e + 2*f*x) + 1)/f - 3*a**2*b*(c + d*x)**2/(2*d) + 3*a*b**2*c*x + 3*a*b**2*d*x**2/2 + 3*a*b**2*d*log(cosh(e + f*x))/f**2 - 3*a*b**2*(c + d*x)*tanh(e + f*x)/f + b**3*d*x/(2*f) - b**3*d*tanh(e + f*x)/(2*f**2) + b**3*d*polylog(2, -exp(2*e + 2*f*x))/(2*f**2) + b**3*(c + d*x)*log(exp(2*e + 2*f*x) + 1)/f - b**3*(c + d*x)*tanh(e + f*x)**2/(2*f) - b**3*(c + d*x)**2/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))**3/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tanh(e + f*x))**3/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tanh(e + f*x))**3/(c + d*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tanh(e + f*x))**3/(c + d*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3/(a + b*tanh(e + f*x)),
        variable=x,
        num_steps=6,
        integral=3*b*d**3*polylog(4, -(a - b)*exp(-2*e - 2*f*x)/(a + b))/(f**4*(4*a**2 - 4*b**2)) + 3*b*d**2*(c + d*x)*polylog(3, -(a - b)*exp(-2*e - 2*f*x)/(a + b))/(f**3*(2*a**2 - 2*b**2)) + 3*b*d*(c + d*x)**2*polylog(2, -(a - b)*exp(-2*e - 2*f*x)/(a + b))/(f**2*(2*a**2 - 2*b**2)) - b*(c + d*x)**3*log((a - b)*exp(-2*e - 2*f*x)/(a + b) + 1)/(f*(a**2 - b**2)) + (c + d*x)**4/(d*(4*a + 4*b)),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2/(a + b*tanh(e + f*x)),
        variable=x,
        num_steps=5,
        integral=b*d**2*polylog(3, -(a - b)*exp(-2*e - 2*f*x)/(a + b))/(f**3*(2*a**2 - 2*b**2)) + b*d*(c + d*x)*polylog(2, -(a - b)*exp(-2*e - 2*f*x)/(a + b))/(f**2*(a**2 - b**2)) - b*(c + d*x)**2*log((a - b)*exp(-2*e - 2*f*x)/(a + b) + 1)/(f*(a**2 - b**2)) + (c + d*x)**3/(d*(3*a + 3*b)),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)/(a + b*tanh(e + f*x)),
        variable=x,
        num_steps=4,
        integral=b*d*polylog(2, -(a - b)*exp(-2*e - 2*f*x)/(a + b))/(f**2*(2*a**2 - 2*b**2)) - b*(c + d*x)*log((a - b)*exp(-2*e - 2*f*x)/(a + b) + 1)/(f*(a**2 - b**2)) + (c + d*x)**2/(d*(2*a + 2*b)),
    ),
    RubiTestSuiteCase(
        integrand=1/((a + b*tanh(e + f*x))*(c + d*x)),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/((a + b*tanh(e + f*x))*(c + d*x)), x),
    ),
    RubiTestSuiteCase(
        integrand=1/((a + b*tanh(e + f*x))*(c + d*x)**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/((a + b*tanh(e + f*x))*(c + d*x)**2), x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3/(a + b*tanh(e + f*x))**2,
        variable=x,
        num_steps=28,
        integral=-3*b**2*d**3*polylog(3, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(2*f**4*(a**2 - b**2)**2) + 3*b**2*d**3*polylog(4, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(2*f**4*(a**2 - b**2)**2) + 3*b**2*d**2*(c + d*x)*polylog(2, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(f**3*(a**2 - b**2)**2) - 3*b**2*d**2*(c + d*x)*polylog(3, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(f**3*(a**2 - b**2)**2) + 3*b**2*d*(c + d*x)**2*log(1 + (a + b)*exp(2*e + 2*f*x)/(a - b))/(f**2*(a**2 - b**2)**2) + 3*b**2*d*(c + d*x)**2*polylog(2, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(f**2*(a**2 - b**2)**2) + 2*b**2*(c + d*x)**3*log(1 + (a + b)*exp(2*e + 2*f*x)/(a - b))/(f*(a**2 - b**2)**2) - 2*b**2*(c + d*x)**3/(f*(a**2 - b**2)**2) + 2*b**2*(c + d*x)**3/(f*(a - b)*(a + b)**2*(a - b + (a + b)*exp(2*e + 2*f*x))) - 3*b*d**3*polylog(4, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(2*f**4*(a - b)**2*(a + b)) + 3*b*d**2*(c + d*x)*polylog(3, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(f**3*(a - b)**2*(a + b)) - 3*b*d*(c + d*x)**2*polylog(2, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(f**2*(a - b)**2*(a + b)) - 2*b*(c + d*x)**3*log(1 + (a + b)*exp(2*e + 2*f*x)/(a - b))/(f*(a - b)**2*(a + b)) + (c + d*x)**4/(4*d*(a - b)**2),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2/(a + b*tanh(e + f*x))**2,
        variable=x,
        num_steps=24,
        integral=b**2*d**2*polylog(2, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(f**3*(a**2 - b**2)**2) - b**2*d**2*polylog(3, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(f**3*(a**2 - b**2)**2) + 2*b**2*d*(c + d*x)*log(1 + (a + b)*exp(2*e + 2*f*x)/(a - b))/(f**2*(a**2 - b**2)**2) + 2*b**2*d*(c + d*x)*polylog(2, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(f**2*(a**2 - b**2)**2) + 2*b**2*(c + d*x)**2*log(1 + (a + b)*exp(2*e + 2*f*x)/(a - b))/(f*(a**2 - b**2)**2) - 2*b**2*(c + d*x)**2/(f*(a**2 - b**2)**2) + 2*b**2*(c + d*x)**2/(f*(a - b)*(a + b)**2*(a - b + (a + b)*exp(2*e + 2*f*x))) + b*d**2*polylog(3, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(f**3*(a - b)**2*(a + b)) - 2*b*d*(c + d*x)*polylog(2, -(a + b)*exp(2*e + 2*f*x)/(a - b))/(f**2*(a - b)**2*(a + b)) - 2*b*(c + d*x)**2*log(1 + (a + b)*exp(2*e + 2*f*x)/(a - b))/(f*(a - b)**2*(a + b)) + (c + d*x)**3/(3*d*(a - b)**2),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)/(a + b*tanh(e + f*x))**2,
        variable=x,
        num_steps=5,
        integral=a*b*d*polylog(2, -(a - b)*exp(-2*e - 2*f*x)/(a + b))/(f**2*(a**2 - b**2)**2) + b*(c + d*x)/(f*(a + b*tanh(e + f*x))*(a**2 - b**2)) + b*(-2*a*c*f - 2*a*d*f*x + b*d)*log((a - b)*exp(-2*e - 2*f*x)/(a + b) + 1)/(f**2*(a**2 - b**2)**2) - (c + d*x)**2/(d*(2*a**2 - 2*b**2)) + (-2*a*c*f - 2*a*d*f*x + b*d)**2/(4*a*d*f**2*(a - b)*(a + b)**2),
    ),
    RubiTestSuiteCase(
        integrand=1/((a + b*tanh(e + f*x))**2*(c + d*x)),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/((a + b*tanh(e + f*x))**2*(c + d*x)), x),
    ),
    RubiTestSuiteCase(
        integrand=1/((a + b*tanh(e + f*x))**2*(c + d*x)**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/((a + b*tanh(e + f*x))**2*(c + d*x)**2), x),
    ),
]
