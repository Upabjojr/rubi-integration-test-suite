# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 4 Trig functions/4.3 Tangent/4.3.10 (c+d x)^m (a+b tan)^n.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '4 Trig functions/4.3 Tangent/4.3.10 (c+d x)^m (a+b tan)^n.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e, f, m = symbols('a b c d e f m')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=x**3*tan(a + b*x),
        variable=x,
        num_steps=6,
        integral=I*x**4/4 - x**3*log(exp(2*I*(a + b*x)) + 1)/b + 3*I*x**2*polylog(2, -exp(2*I*(a + b*x)))/(2*b**2) - 3*x*polylog(3, -exp(2*I*(a + b*x)))/(2*b**3) - 3*I*polylog(4, -exp(2*I*(a + b*x)))/(4*b**4),
    ),
    RubiTestSuiteCase(
        integrand=x**2*tan(a + b*x),
        variable=x,
        num_steps=5,
        integral=I*x**3/3 - x**2*log(exp(2*I*(a + b*x)) + 1)/b + I*x*polylog(2, -exp(2*I*(a + b*x)))/b**2 - polylog(3, -exp(2*I*(a + b*x)))/(2*b**3),
    ),
    RubiTestSuiteCase(
        integrand=x*tan(a + b*x),
        variable=x,
        num_steps=4,
        integral=I*x**2/2 - x*log(exp(2*I*(a + b*x)) + 1)/b + I*polylog(2, -exp(2*I*(a + b*x)))/(2*b**2),
    ),
    RubiTestSuiteCase(
        integrand=tan(a + b*x)/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(tan(a + b*x)/x, x),
    ),
    RubiTestSuiteCase(
        integrand=tan(a + b*x)/x**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(tan(a + b*x)/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**3*tan(a + b*x)**2,
        variable=x,
        num_steps=7,
        integral=-x**4/4 + x**3*tan(a + b*x)/b - I*x**3/b + 3*x**2*log(exp(2*I*(a + b*x)) + 1)/b**2 - 3*I*x*polylog(2, -exp(2*I*(a + b*x)))/b**3 + 3*polylog(3, -exp(2*I*(a + b*x)))/(2*b**4),
    ),
    RubiTestSuiteCase(
        integrand=x**2*tan(a + b*x)**2,
        variable=x,
        num_steps=6,
        integral=-x**3/3 + x**2*tan(a + b*x)/b - I*x**2/b + 2*x*log(exp(2*I*(a + b*x)) + 1)/b**2 - I*polylog(2, -exp(2*I*(a + b*x)))/b**3,
    ),
    RubiTestSuiteCase(
        integrand=x*tan(a + b*x)**2,
        variable=x,
        num_steps=3,
        integral=-x**2/2 + x*tan(a + b*x)/b + log(cos(a + b*x))/b**2,
    ),
    RubiTestSuiteCase(
        integrand=tan(a + b*x)**2/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(tan(a + b*x)**2/x, x),
    ),
    RubiTestSuiteCase(
        integrand=tan(a + b*x)**2/x**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(tan(a + b*x)**2/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**3*tan(a + b*x)**3,
        variable=x,
        num_steps=13,
        integral=-I*x**4/4 + x**3*log(exp(2*I*(a + b*x)) + 1)/b + x**3*tan(a + b*x)**2/(2*b) + x**3/(2*b) - 3*x**2*tan(a + b*x)/(2*b**2) - 3*I*x**2*polylog(2, -exp(2*I*(a + b*x)))/(2*b**2) + 3*I*x**2/(2*b**2) - 3*x*log(exp(2*I*(a + b*x)) + 1)/b**3 + 3*x*polylog(3, -exp(2*I*(a + b*x)))/(2*b**3) + 3*I*polylog(2, -exp(2*I*(a + b*x)))/(2*b**4) + 3*I*polylog(4, -exp(2*I*(a + b*x)))/(4*b**4),
    ),
    RubiTestSuiteCase(
        integrand=x**2*tan(a + b*x)**3,
        variable=x,
        num_steps=9,
        integral=-I*x**3/3 + x**2*log(exp(2*I*(a + b*x)) + 1)/b + x**2*tan(a + b*x)**2/(2*b) + x**2/(2*b) - x*tan(a + b*x)/b**2 - I*x*polylog(2, -exp(2*I*(a + b*x)))/b**2 - log(cos(a + b*x))/b**3 + polylog(3, -exp(2*I*(a + b*x)))/(2*b**3),
    ),
    RubiTestSuiteCase(
        integrand=x*tan(a + b*x)**3,
        variable=x,
        num_steps=7,
        integral=-I*x**2/2 + x*log(exp(2*I*(a + b*x)) + 1)/b + x*tan(a + b*x)**2/(2*b) + x/(2*b) - tan(a + b*x)/(2*b**2) - I*polylog(2, -exp(2*I*(a + b*x)))/(2*b**2),
    ),
    RubiTestSuiteCase(
        integrand=tan(a + b*x)**3/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(tan(a + b*x)**3/x, x),
    ),
    RubiTestSuiteCase(
        integrand=tan(a + b*x)**3/x**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(tan(a + b*x)**3/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**2*sqrt(tan(a + b*x)) + x**2/tan(a + b*x)**(sympy.S(3)/2) - 4*x/(b*sqrt(tan(a + b*x))),
        variable=x,
        num_steps=76,
        integral=-2*x**2/(b*sqrt(tan(a + b*x))),
    ),
    RubiTestSuiteCase(
        integrand=x**2*tan(a + b*x**2)**(sympy.S(3)/2) + x**2/sqrt(tan(a + b*x**2)) + sqrt(tan(a + b*x**2))/b,
        variable=x,
        num_steps=-1,
        integral=x*sqrt(tan(a + b*x**2))/b,
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3/(I*a*tan(e + f*x) + a),
        variable=x,
        num_steps=5,
        integral=-3*d**3/(8*f**4*(I*a*tan(e + f*x) + a)) - 3*I*d**2*(c + d*x)/(4*f**3*(I*a*tan(e + f*x) + a)) + 3*d*(c + d*x)**2/(4*f**2*(I*a*tan(e + f*x) + a)) + I*(c + d*x)**3/(2*f*(I*a*tan(e + f*x) + a)) + 3*I*d**3*x/(8*a*f**3) - 3*d*(c + d*x)**2/(8*a*f**2) - I*(c + d*x)**3/(4*a*f) + (c + d*x)**4/(8*a*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2/(I*a*tan(e + f*x) + a),
        variable=x,
        num_steps=4,
        integral=-I*d**2/(4*f**3*(I*a*tan(e + f*x) + a)) + d*(c + d*x)/(2*f**2*(I*a*tan(e + f*x) + a)) + I*(c + d*x)**2/(2*f*(I*a*tan(e + f*x) + a)) - d**2*x/(4*a*f**2) - I*(c + d*x)**2/(4*a*f) + (c + d*x)**3/(6*a*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)/(I*a*tan(e + f*x) + a),
        variable=x,
        num_steps=3,
        integral=d/(4*f**2*(I*a*tan(e + f*x) + a)) + I*(c + d*x)/(2*f*(I*a*tan(e + f*x) + a)) - I*d*x/(4*a*f) + (c + d*x)**2/(4*a*d),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)*(I*a*tan(e + f*x) + a)),
        variable=x,
        num_steps=7,
        integral=log(c + d*x)/(2*a*d) + I*sin(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(2*a*d) + sin(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(2*a*d) + cos(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(2*a*d) - I*cos(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(2*a*d),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)**2*(I*a*tan(e + f*x) + a)),
        variable=x,
        num_steps=7,
        integral=-1/(d*(c + d*x)*(I*a*tan(e + f*x) + a)) + f*sin(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(a*d**2) - I*f*sin(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(a*d**2) - I*f*cos(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(a*d**2) - f*cos(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(a*d**2),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)**3*(I*a*tan(e + f*x) + a)),
        variable=x,
        num_steps=8,
        integral=-1/(2*d*(c + d*x)**2*(I*a*tan(e + f*x) + a)) + I*f/(d**2*(c + d*x)*(I*a*tan(e + f*x) + a)) - I*f/(2*a*d**2*(c + d*x)) - I*f**2*sin(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(a*d**3) - f**2*sin(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(a*d**3) - f**2*cos(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(a*d**3) + I*f**2*cos(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(a*d**3),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3/(I*a*tan(e + f*x) + a)**2,
        variable=x,
        num_steps=10,
        integral=-3*d**3*exp(-4*I*e - 4*I*f*x)/(512*a**2*f**4) - 3*d**3*exp(-2*I*e - 2*I*f*x)/(16*a**2*f**4) - 3*I*d**2*(c + d*x)*exp(-4*I*e - 4*I*f*x)/(128*a**2*f**3) - 3*I*d**2*(c + d*x)*exp(-2*I*e - 2*I*f*x)/(8*a**2*f**3) + 3*d*(c + d*x)**2*exp(-4*I*e - 4*I*f*x)/(64*a**2*f**2) + 3*d*(c + d*x)**2*exp(-2*I*e - 2*I*f*x)/(8*a**2*f**2) + I*(c + d*x)**3*exp(-4*I*e - 4*I*f*x)/(16*a**2*f) + I*(c + d*x)**3*exp(-2*I*e - 2*I*f*x)/(4*a**2*f) + (c + d*x)**4/(16*a**2*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2/(I*a*tan(e + f*x) + a)**2,
        variable=x,
        num_steps=8,
        integral=-I*d**2*exp(-4*I*e - 4*I*f*x)/(128*a**2*f**3) - I*d**2*exp(-2*I*e - 2*I*f*x)/(8*a**2*f**3) + d*(c + d*x)*exp(-4*I*e - 4*I*f*x)/(32*a**2*f**2) + d*(c + d*x)*exp(-2*I*e - 2*I*f*x)/(4*a**2*f**2) + I*(c + d*x)**2*exp(-4*I*e - 4*I*f*x)/(16*a**2*f) + I*(c + d*x)**2*exp(-2*I*e - 2*I*f*x)/(4*a**2*f) + (c + d*x)**3/(12*a**2*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)/(I*a*tan(e + f*x) + a)**2,
        variable=x,
        num_steps=7,
        integral=3*d/(16*f**2*(I*a**2*tan(e + f*x) + a**2)) + d/(16*f**2*(I*a*tan(e + f*x) + a)**2) + I*(c + d*x)/(4*f*(I*a**2*tan(e + f*x) + a**2)) + I*(c + d*x)/(4*f*(I*a*tan(e + f*x) + a)**2) - d*x**2/(8*a**2) - 3*I*d*x/(16*a**2*f) + x*(c + d*x)/(4*a**2),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)*(I*a*tan(e + f*x) + a)**2),
        variable=x,
        num_steps=21,
        integral=log(c + d*x)/(4*a**2*d) + I*sin(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(2*a**2*d) + sin(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(2*a**2*d) + I*sin(4*c*f/d - 4*e)*Ci(4*c*f/d + 4*f*x)/(4*a**2*d) + sin(4*c*f/d - 4*e)*Si(4*c*f/d + 4*f*x)/(4*a**2*d) + cos(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(2*a**2*d) - I*cos(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(2*a**2*d) + cos(4*c*f/d - 4*e)*Ci(4*c*f/d + 4*f*x)/(4*a**2*d) - I*cos(4*c*f/d - 4*e)*Si(4*c*f/d + 4*f*x)/(4*a**2*d),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)**2*(I*a*tan(e + f*x) + a)**2),
        variable=x,
        num_steps=24,
        integral=sin(2*e + 2*f*x)**2/(4*a**2*d*(c + d*x)) + I*sin(2*e + 2*f*x)/(2*a**2*d*(c + d*x)) + I*sin(4*e + 4*f*x)/(4*a**2*d*(c + d*x)) - cos(2*e + 2*f*x)**2/(4*a**2*d*(c + d*x)) - cos(2*e + 2*f*x)/(2*a**2*d*(c + d*x)) - 1/(4*a**2*d*(c + d*x)) + f*sin(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(a**2*d**2) - I*f*sin(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(a**2*d**2) + f*sin(4*c*f/d - 4*e)*Ci(4*c*f/d + 4*f*x)/(a**2*d**2) - I*f*sin(4*c*f/d - 4*e)*Si(4*c*f/d + 4*f*x)/(a**2*d**2) - I*f*cos(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(a**2*d**2) - f*cos(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(a**2*d**2) - I*f*cos(4*c*f/d - 4*e)*Ci(4*c*f/d + 4*f*x)/(a**2*d**2) - f*cos(4*c*f/d - 4*e)*Si(4*c*f/d + 4*f*x)/(a**2*d**2),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3/(I*a*tan(e + f*x) + a)**3,
        variable=x,
        num_steps=14,
        integral=-d**3*exp(-6*I*e - 6*I*f*x)/(1728*a**3*f**4) - 9*d**3*exp(-4*I*e - 4*I*f*x)/(1024*a**3*f**4) - 9*d**3*exp(-2*I*e - 2*I*f*x)/(64*a**3*f**4) - I*d**2*(c + d*x)*exp(-6*I*e - 6*I*f*x)/(288*a**3*f**3) - 9*I*d**2*(c + d*x)*exp(-4*I*e - 4*I*f*x)/(256*a**3*f**3) - 9*I*d**2*(c + d*x)*exp(-2*I*e - 2*I*f*x)/(32*a**3*f**3) + d*(c + d*x)**2*exp(-6*I*e - 6*I*f*x)/(96*a**3*f**2) + 9*d*(c + d*x)**2*exp(-4*I*e - 4*I*f*x)/(128*a**3*f**2) + 9*d*(c + d*x)**2*exp(-2*I*e - 2*I*f*x)/(32*a**3*f**2) + I*(c + d*x)**3*exp(-6*I*e - 6*I*f*x)/(48*a**3*f) + 3*I*(c + d*x)**3*exp(-4*I*e - 4*I*f*x)/(32*a**3*f) + 3*I*(c + d*x)**3*exp(-2*I*e - 2*I*f*x)/(16*a**3*f) + (c + d*x)**4/(32*a**3*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2/(I*a*tan(e + f*x) + a)**3,
        variable=x,
        num_steps=11,
        integral=-I*d**2*exp(-6*I*e - 6*I*f*x)/(864*a**3*f**3) - 3*I*d**2*exp(-4*I*e - 4*I*f*x)/(256*a**3*f**3) - 3*I*d**2*exp(-2*I*e - 2*I*f*x)/(32*a**3*f**3) + d*(c + d*x)*exp(-6*I*e - 6*I*f*x)/(144*a**3*f**2) + 3*d*(c + d*x)*exp(-4*I*e - 4*I*f*x)/(64*a**3*f**2) + 3*d*(c + d*x)*exp(-2*I*e - 2*I*f*x)/(16*a**3*f**2) + I*(c + d*x)**2*exp(-6*I*e - 6*I*f*x)/(48*a**3*f) + 3*I*(c + d*x)**2*exp(-4*I*e - 4*I*f*x)/(32*a**3*f) + 3*I*(c + d*x)**2*exp(-2*I*e - 2*I*f*x)/(16*a**3*f) + (c + d*x)**3/(24*a**3*d),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)/(I*a*tan(e + f*x) + a)**3,
        variable=x,
        num_steps=11,
        integral=11*d/(96*f**2*(I*a**3*tan(e + f*x) + a**3)) + d/(36*f**2*(I*a*tan(e + f*x) + a)**3) + I*(c + d*x)/(8*f*(I*a**3*tan(e + f*x) + a**3)) + I*(c + d*x)/(6*f*(I*a*tan(e + f*x) + a)**3) + 5*d/(96*a*f**2*(I*a*tan(e + f*x) + a)**2) + I*(c + d*x)/(8*a*f*(I*a*tan(e + f*x) + a)**2) - d*x**2/(16*a**3) - 11*I*d*x/(96*a**3*f) + x*(c + d*x)/(8*a**3),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)*(I*a*tan(e + f*x) + a)**3),
        variable=x,
        num_steps=53,
        integral=log(c + d*x)/(8*a**3*d) + 3*I*sin(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(8*a**3*d) + 3*sin(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(8*a**3*d) + 3*I*sin(4*c*f/d - 4*e)*Ci(4*c*f/d + 4*f*x)/(8*a**3*d) + 3*sin(4*c*f/d - 4*e)*Si(4*c*f/d + 4*f*x)/(8*a**3*d) + I*sin(6*c*f/d - 6*e)*Ci(6*c*f/d + 6*f*x)/(8*a**3*d) + sin(6*c*f/d - 6*e)*Si(6*c*f/d + 6*f*x)/(8*a**3*d) + 3*cos(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(8*a**3*d) - 3*I*cos(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(8*a**3*d) + 3*cos(4*c*f/d - 4*e)*Ci(4*c*f/d + 4*f*x)/(8*a**3*d) - 3*I*cos(4*c*f/d - 4*e)*Si(4*c*f/d + 4*f*x)/(8*a**3*d) + cos(6*c*f/d - 6*e)*Ci(6*c*f/d + 6*f*x)/(8*a**3*d) - I*cos(6*c*f/d - 6*e)*Si(6*c*f/d + 6*f*x)/(8*a**3*d),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*x)**2*(I*a*tan(e + f*x) + a)**3),
        variable=x,
        num_steps=60,
        integral=-I*sin(2*e + 2*f*x)**3/(8*a**3*d*(c + d*x)) + 3*sin(2*e + 2*f*x)**2/(8*a**3*d*(c + d*x)) + 15*I*sin(2*e + 2*f*x)/(32*a**3*d*(c + d*x)) + 3*I*sin(4*e + 4*f*x)/(8*a**3*d*(c + d*x)) + 3*I*sin(6*e + 6*f*x)/(32*a**3*d*(c + d*x)) - cos(2*e + 2*f*x)**3/(8*a**3*d*(c + d*x)) - 3*cos(2*e + 2*f*x)**2/(8*a**3*d*(c + d*x)) - 9*cos(2*e + 2*f*x)/(32*a**3*d*(c + d*x)) - 3*cos(6*e + 6*f*x)/(32*a**3*d*(c + d*x)) - 1/(8*a**3*d*(c + d*x)) + 3*f*sin(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(4*a**3*d**2) - 3*I*f*sin(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(4*a**3*d**2) + 3*f*sin(4*c*f/d - 4*e)*Ci(4*c*f/d + 4*f*x)/(2*a**3*d**2) - 3*I*f*sin(4*c*f/d - 4*e)*Si(4*c*f/d + 4*f*x)/(2*a**3*d**2) + 3*f*sin(6*c*f/d - 6*e)*Ci(6*c*f/d + 6*f*x)/(4*a**3*d**2) - 3*I*f*sin(6*c*f/d - 6*e)*Si(6*c*f/d + 6*f*x)/(4*a**3*d**2) - 3*I*f*cos(2*c*f/d - 2*e)*Ci(2*c*f/d + 2*f*x)/(4*a**3*d**2) - 3*f*cos(2*c*f/d - 2*e)*Si(2*c*f/d + 2*f*x)/(4*a**3*d**2) - 3*I*f*cos(4*c*f/d - 4*e)*Ci(4*c*f/d + 4*f*x)/(2*a**3*d**2) - 3*f*cos(4*c*f/d - 4*e)*Si(4*c*f/d + 4*f*x)/(2*a**3*d**2) - 3*I*f*cos(6*c*f/d - 6*e)*Ci(6*c*f/d + 6*f*x)/(4*a**3*d**2) - 3*f*cos(6*c*f/d - 6*e)*Si(6*c*f/d + 6*f*x)/(4*a**3*d**2),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**m*(I*a*tan(e + f*x) + a)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((c + d*x)**m*(I*a*tan(e + f*x) + a)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**m*(I*a*tan(e + f*x) + a),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((c + d*x)**m*(I*a*tan(e + f*x) + a), x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**m/(I*a*tan(e + f*x) + a),
        variable=x,
        num_steps=2,
        integral=2**(-m - 2)*I*(c + d*x)**m*exp(-2*I*(-c*f/d + e))*uppergamma(m + 1, 2*I*f*(c + d*x)/d)/(a*f*(I*f*(c + d*x)/d)**m) + (c + d*x)**(m + 1)/(2*a*d*(m + 1)),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**m/(I*a*tan(e + f*x) + a)**2,
        variable=x,
        num_steps=4,
        integral=2**(-m - 2)*I*(c + d*x)**m*exp(-2*I*(-c*f/d + e))*uppergamma(m + 1, 2*I*f*(c + d*x)/d)/(a**2*f*(I*f*(c + d*x)/d)**m) + 4**(-m - 2)*I*(c + d*x)**m*exp(-4*I*(-c*f/d + e))*uppergamma(m + 1, 4*I*f*(c + d*x)/d)/(a**2*f*(I*f*(c + d*x)/d)**m) + (c + d*x)**(m + 1)/(4*a**2*d*(m + 1)),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**m/(I*a*tan(e + f*x) + a)**3,
        variable=x,
        num_steps=5,
        integral=3*2**(-2*m - 5)*I*(c + d*x)**m*exp(-4*I*(-c*f/d + e))*uppergamma(m + 1, 4*I*f*(c + d*x)/d)/(a**3*f*(I*f*(c + d*x)/d)**m) + 2**(-m - 4)*3**(-m - 1)*I*(c + d*x)**m*exp(-6*I*(-c*f/d + e))*uppergamma(m + 1, 6*I*f*(c + d*x)/d)/(a**3*f*(I*f*(c + d*x)/d)**m) + 3*2**(-m - 4)*I*(c + d*x)**m*exp(-2*I*(-c*f/d + e))*uppergamma(m + 1, 2*I*f*(c + d*x)/d)/(a**3*f*(I*f*(c + d*x)/d)**m) + (c + d*x)**(m + 1)/(8*a**3*d*(m + 1)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))*(c + d*x)**3,
        variable=x,
        num_steps=8,
        integral=a*(c + d*x)**4/(4*d) - 3*I*b*d**3*polylog(4, -exp(2*I*(e + f*x)))/(4*f**4) - 3*b*d**2*(c + d*x)*polylog(3, -exp(2*I*(e + f*x)))/(2*f**3) + 3*I*b*d*(c + d*x)**2*polylog(2, -exp(2*I*(e + f*x)))/(2*f**2) - b*(c + d*x)**3*log(exp(2*I*(e + f*x)) + 1)/f + I*b*(c + d*x)**4/(4*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))*(c + d*x)**2,
        variable=x,
        num_steps=7,
        integral=a*(c + d*x)**3/(3*d) - b*d**2*polylog(3, -exp(2*I*(e + f*x)))/(2*f**3) + I*b*d*(c + d*x)*polylog(2, -exp(2*I*(e + f*x)))/f**2 - b*(c + d*x)**2*log(exp(2*I*(e + f*x)) + 1)/f + I*b*(c + d*x)**3/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))*(c + d*x),
        variable=x,
        num_steps=6,
        integral=a*(c + d*x)**2/(2*d) + I*b*d*polylog(2, -exp(2*I*(e + f*x)))/(2*f**2) - b*(c + d*x)*log(exp(2*I*(e + f*x)) + 1)/f + I*b*(c + d*x)**2/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(e + f*x))/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))/(c + d*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(e + f*x))/(c + d*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))**2*(c + d*x)**3,
        variable=x,
        num_steps=15,
        integral=a**2*(c + d*x)**4/(4*d) - 3*I*a*b*d**3*polylog(4, -exp(2*I*(e + f*x)))/(2*f**4) - 3*a*b*d**2*(c + d*x)*polylog(3, -exp(2*I*(e + f*x)))/f**3 + 3*I*a*b*d*(c + d*x)**2*polylog(2, -exp(2*I*(e + f*x)))/f**2 - 2*a*b*(c + d*x)**3*log(exp(2*I*(e + f*x)) + 1)/f + I*a*b*(c + d*x)**4/(2*d) + 3*b**2*d**3*polylog(3, -exp(2*I*(e + f*x)))/(2*f**4) - 3*I*b**2*d**2*(c + d*x)*polylog(2, -exp(2*I*(e + f*x)))/f**3 + 3*b**2*d*(c + d*x)**2*log(exp(2*I*(e + f*x)) + 1)/f**2 + b**2*(c + d*x)**3*tan(e + f*x)/f - I*b**2*(c + d*x)**3/f - b**2*(c + d*x)**4/(4*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))**2*(c + d*x)**2,
        variable=x,
        num_steps=13,
        integral=a**2*(c + d*x)**3/(3*d) - a*b*d**2*polylog(3, -exp(2*I*(e + f*x)))/f**3 + 2*I*a*b*d*(c + d*x)*polylog(2, -exp(2*I*(e + f*x)))/f**2 - 2*a*b*(c + d*x)**2*log(exp(2*I*(e + f*x)) + 1)/f + 2*I*a*b*(c + d*x)**3/(3*d) - I*b**2*d**2*polylog(2, -exp(2*I*(e + f*x)))/f**3 + 2*b**2*d*(c + d*x)*log(exp(2*I*(e + f*x)) + 1)/f**2 + b**2*(c + d*x)**2*tan(e + f*x)/f - I*b**2*(c + d*x)**2/f - b**2*(c + d*x)**3/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))**2*(c + d*x),
        variable=x,
        num_steps=9,
        integral=a**2*(c + d*x)**2/(2*d) + I*a*b*d*polylog(2, -exp(2*I*(e + f*x)))/f**2 - 2*a*b*(c + d*x)*log(exp(2*I*(e + f*x)) + 1)/f + I*a*b*(c + d*x)**2/d - b**2*c*x - b**2*d*x**2/2 + b**2*d*log(cos(e + f*x))/f**2 + b**2*(c + d*x)*tan(e + f*x)/f,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))**2/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(e + f*x))**2/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))**2/(c + d*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(e + f*x))**2/(c + d*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))**3*(c + d*x)**3,
        variable=x,
        num_steps=28,
        integral=a**3*(c + d*x)**4/(4*d) - 9*I*a**2*b*d**3*polylog(4, -exp(2*I*(e + f*x)))/(4*f**4) - 9*a**2*b*d**2*(c + d*x)*polylog(3, -exp(2*I*(e + f*x)))/(2*f**3) + 9*I*a**2*b*d*(c + d*x)**2*polylog(2, -exp(2*I*(e + f*x)))/(2*f**2) - 3*a**2*b*(c + d*x)**3*log(exp(2*I*(e + f*x)) + 1)/f + 3*I*a**2*b*(c + d*x)**4/(4*d) + 9*a*b**2*d**3*polylog(3, -exp(2*I*(e + f*x)))/(2*f**4) - 9*I*a*b**2*d**2*(c + d*x)*polylog(2, -exp(2*I*(e + f*x)))/f**3 + 9*a*b**2*d*(c + d*x)**2*log(exp(2*I*(e + f*x)) + 1)/f**2 + 3*a*b**2*(c + d*x)**3*tan(e + f*x)/f - 3*I*a*b**2*(c + d*x)**3/f - 3*a*b**2*(c + d*x)**4/(4*d) + 3*I*b**3*d**3*polylog(2, -exp(2*I*(e + f*x)))/(2*f**4) + 3*I*b**3*d**3*polylog(4, -exp(2*I*(e + f*x)))/(4*f**4) - 3*b**3*d**2*(c + d*x)*log(exp(2*I*(e + f*x)) + 1)/f**3 + 3*b**3*d**2*(c + d*x)*polylog(3, -exp(2*I*(e + f*x)))/(2*f**3) - 3*b**3*d*(c + d*x)**2*tan(e + f*x)/(2*f**2) - 3*I*b**3*d*(c + d*x)**2*polylog(2, -exp(2*I*(e + f*x)))/(2*f**2) + 3*I*b**3*d*(c + d*x)**2/(2*f**2) + b**3*(c + d*x)**3*log(exp(2*I*(e + f*x)) + 1)/f + b**3*(c + d*x)**3*tan(e + f*x)**2/(2*f) + b**3*(c + d*x)**3/(2*f) - I*b**3*(c + d*x)**4/(4*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))**3*(c + d*x)**2,
        variable=x,
        num_steps=22,
        integral=a**3*(c + d*x)**3/(3*d) - 3*a**2*b*d**2*polylog(3, -exp(2*I*(e + f*x)))/(2*f**3) + 3*I*a**2*b*d*(c + d*x)*polylog(2, -exp(2*I*(e + f*x)))/f**2 - 3*a**2*b*(c + d*x)**2*log(exp(2*I*(e + f*x)) + 1)/f + I*a**2*b*(c + d*x)**3/d - 3*I*a*b**2*d**2*polylog(2, -exp(2*I*(e + f*x)))/f**3 + 6*a*b**2*d*(c + d*x)*log(exp(2*I*(e + f*x)) + 1)/f**2 + 3*a*b**2*(c + d*x)**2*tan(e + f*x)/f - 3*I*a*b**2*(c + d*x)**2/f - a*b**2*(c + d*x)**3/d + b**3*c*d*x/f + b**3*d**2*x**2/(2*f) - b**3*d**2*log(cos(e + f*x))/f**3 + b**3*d**2*polylog(3, -exp(2*I*(e + f*x)))/(2*f**3) - b**3*d*(c + d*x)*tan(e + f*x)/f**2 - I*b**3*d*(c + d*x)*polylog(2, -exp(2*I*(e + f*x)))/f**2 + b**3*(c + d*x)**2*log(exp(2*I*(e + f*x)) + 1)/f + b**3*(c + d*x)**2*tan(e + f*x)**2/(2*f) - I*b**3*(c + d*x)**3/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))**3*(c + d*x),
        variable=x,
        num_steps=16,
        integral=a**3*(c + d*x)**2/(2*d) + 3*I*a**2*b*d*polylog(2, -exp(2*I*(e + f*x)))/(2*f**2) - 3*a**2*b*(c + d*x)*log(exp(2*I*(e + f*x)) + 1)/f + 3*I*a**2*b*(c + d*x)**2/(2*d) - 3*a*b**2*c*x - 3*a*b**2*d*x**2/2 + 3*a*b**2*d*log(cos(e + f*x))/f**2 + 3*a*b**2*(c + d*x)*tan(e + f*x)/f + b**3*d*x/(2*f) - b**3*d*tan(e + f*x)/(2*f**2) - I*b**3*d*polylog(2, -exp(2*I*(e + f*x)))/(2*f**2) + b**3*(c + d*x)*log(exp(2*I*(e + f*x)) + 1)/f + b**3*(c + d*x)*tan(e + f*x)**2/(2*f) - I*b**3*(c + d*x)**2/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))**3/(c + d*x),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(e + f*x))**3/(c + d*x), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*tan(e + f*x))**3/(c + d*x)**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*tan(e + f*x))**3/(c + d*x)**2, x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3/(a + b*tan(e + f*x)),
        variable=x,
        num_steps=6,
        integral=3*I*b*d**3*polylog(4, -(a**2 + b**2)*exp(2*I*(e + f*x))/(a + I*b)**2)/(f**4*(4*a**2 + 4*b**2)) + 3*b*d**2*(c + d*x)*polylog(3, -(a**2 + b**2)*exp(2*I*(e + f*x))/(a + I*b)**2)/(f**3*(2*a**2 + 2*b**2)) - 3*I*b*d*(c + d*x)**2*polylog(2, -(a**2 + b**2)*exp(2*I*(e + f*x))/(a + I*b)**2)/(f**2*(2*a**2 + 2*b**2)) + b*(c + d*x)**3*log(1 + (a**2 + b**2)*exp(2*I*(e + f*x))/(a + I*b)**2)/(f*(a**2 + b**2)) + (c + d*x)**4/(d*(4*a + 4*I*b)),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2/(a + b*tan(e + f*x)),
        variable=x,
        num_steps=5,
        integral=b*d**2*polylog(3, -(a**2 + b**2)*exp(2*I*(e + f*x))/(a + I*b)**2)/(f**3*(2*a**2 + 2*b**2)) - I*b*d*(c + d*x)*polylog(2, -(a**2 + b**2)*exp(2*I*(e + f*x))/(a + I*b)**2)/(f**2*(a**2 + b**2)) + b*(c + d*x)**2*log(1 + (a**2 + b**2)*exp(2*I*(e + f*x))/(a + I*b)**2)/(f*(a**2 + b**2)) + (c + d*x)**3/(d*(3*a + 3*I*b)),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)/(a + b*tan(e + f*x)),
        variable=x,
        num_steps=4,
        integral=-I*b*d*polylog(2, -(a**2 + b**2)*exp(2*I*(e + f*x))/(a + I*b)**2)/(f**2*(2*a**2 + 2*b**2)) + b*(c + d*x)*log(1 + (a**2 + b**2)*exp(2*I*(e + f*x))/(a + I*b)**2)/(f*(a**2 + b**2)) + (c + d*x)**2/(d*(2*a + 2*I*b)),
    ),
    RubiTestSuiteCase(
        integrand=1/((a + b*tan(e + f*x))*(c + d*x)),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/((a + b*tan(e + f*x))*(c + d*x)), x),
    ),
    RubiTestSuiteCase(
        integrand=1/((a + b*tan(e + f*x))*(c + d*x)**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/((a + b*tan(e + f*x))*(c + d*x)**2), x),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**3/(a + b*tan(e + f*x))**2,
        variable=x,
        num_steps=21,
        integral=3*b**2*d**3*polylog(3, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(2*f**4*(a**2 + b**2)**2) + 3*b**2*d**3*polylog(4, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(2*f**4*(a**2 + b**2)**2) - 3*I*b**2*d**2*(c + d*x)*polylog(2, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(f**3*(a**2 + b**2)**2) - 3*I*b**2*d**2*(c + d*x)*polylog(3, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(f**3*(a**2 + b**2)**2) + 3*b**2*d*(c + d*x)**2*log((a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b) + 1)/(f**2*(a**2 + b**2)**2) - 3*b**2*d*(c + d*x)**2*polylog(2, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(f**2*(a**2 + b**2)**2) - 2*I*b**2*(c + d*x)**3*log((a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b) + 1)/(f*(a**2 + b**2)**2) - 2*I*b**2*(c + d*x)**3/(f*(a**2 + b**2)**2) + 2*b**2*(c + d*x)**3/(f*(a + I*b)*(I*a + b)**2*(I*a - b + (I*a + b)*exp(2*I*e + 2*I*f*x))) - b**2*(c + d*x)**4/(d*(a**2 + b**2)**2) - 3*b*d**3*polylog(4, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(f**4*(a - I*b)**2*(2*I*a - 2*b)) + 3*b*d**2*(c + d*x)*polylog(3, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(f**3*(a - I*b)**2*(a + I*b)) + 3*b*d*(c + d*x)**2*polylog(2, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(f**2*(a - I*b)**2*(I*a - b)) + 2*b*(c + d*x)**3*log((a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b) + 1)/(f*(a - I*b)**2*(a + I*b)) + b*(c + d*x)**4/(d*(a - I*b)**2*(I*a - b)) + (c + d*x)**4/(4*d*(a - I*b)**2),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)**2/(a + b*tan(e + f*x))**2,
        variable=x,
        num_steps=18,
        integral=-I*b**2*d**2*polylog(2, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(f**3*(a**2 + b**2)**2) - I*b**2*d**2*polylog(3, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(f**3*(a**2 + b**2)**2) + 2*b**2*d*(c + d*x)*log((a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b) + 1)/(f**2*(a**2 + b**2)**2) - 2*b**2*d*(c + d*x)*polylog(2, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(f**2*(a**2 + b**2)**2) - 2*I*b**2*(c + d*x)**2*log((a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b) + 1)/(f*(a**2 + b**2)**2) - 2*I*b**2*(c + d*x)**2/(f*(a**2 + b**2)**2) + 2*b**2*(c + d*x)**2/(f*(a + I*b)*(I*a + b)**2*(I*a - b + (I*a + b)*exp(2*I*e + 2*I*f*x))) - 4*b**2*(c + d*x)**3/(3*d*(a**2 + b**2)**2) + b*d**2*polylog(3, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(f**3*(a - I*b)**2*(a + I*b)) + 2*b*d*(c + d*x)*polylog(2, -(a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b))/(f**2*(a - I*b)**2*(I*a - b)) + 2*b*(c + d*x)**2*log((a - I*b)*exp(2*I*e + 2*I*f*x)/(a + I*b) + 1)/(f*(a - I*b)**2*(a + I*b)) + 4*b*(c + d*x)**3/(d*(a - I*b)**2*(3*I*a - 3*b)) + (c + d*x)**3/(3*d*(a - I*b)**2),
    ),
    RubiTestSuiteCase(
        integrand=(c + d*x)/(a + b*tan(e + f*x))**2,
        variable=x,
        num_steps=5,
        integral=-I*a*b*d*polylog(2, -(a**2 + b**2)*exp(2*I*(e + f*x))/(a + I*b)**2)/(f**2*(a**2 + b**2)**2) - b*(c + d*x)/(f*(a + b*tan(e + f*x))*(a**2 + b**2)) + b*(2*a*c*f + 2*a*d*f*x + b*d)*log(1 + (a**2 + b**2)*exp(2*I*(e + f*x))/(a + I*b)**2)/(f**2*(a**2 + b**2)**2) - (c + d*x)**2/(d*(2*a**2 + 2*b**2)) + (2*a*c*f + 2*a*d*f*x + b*d)**2/(4*a*d*f**2*(a + I*b)*(a**2 + b**2)),
    ),
    RubiTestSuiteCase(
        integrand=1/((a + b*tan(e + f*x))**2*(c + d*x)),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/((a + b*tan(e + f*x))**2*(c + d*x)), x),
    ),
    RubiTestSuiteCase(
        integrand=1/((a + b*tan(e + f*x))**2*(c + d*x)**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/((a + b*tan(e + f*x))**2*(c + d*x)**2), x),
    ),
]
