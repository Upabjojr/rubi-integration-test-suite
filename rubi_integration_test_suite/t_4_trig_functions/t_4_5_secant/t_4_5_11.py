# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 4 Trig functions/4.5 Secant/4.5.11 (e x)^m (a+b sec(c+d x^n))^p.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '4 Trig functions/4.5 Secant/4.5.11 (e x)^m (a+b sec(c+d x^n))^p.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e, m, n, p = symbols('a b c d e m n p')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=x**5*(a + b*sec(c + d*x**2)),
        variable=x,
        num_steps=10,
        integral=a*x**6/6 - I*b*x**4*atan(exp(I*(c + d*x**2)))/d + I*b*x**2*polylog(2, -I*exp(I*(c + d*x**2)))/d**2 - I*b*x**2*polylog(2, I*exp(I*(c + d*x**2)))/d**2 - b*polylog(3, -I*exp(I*(c + d*x**2)))/d**3 + b*polylog(3, I*exp(I*(c + d*x**2)))/d**3,
    ),
    RubiTestSuiteCase(
        integrand=x**4*(a + b*sec(c + d*x**2)),
        variable=x,
        num_steps=2,
        integral=a*x**5/5 + b*sympy.Function('Unintegrable')(x**4*sec(c + d*x**2), x),
    ),
    RubiTestSuiteCase(
        integrand=x**3*(a + b*sec(c + d*x**2)),
        variable=x,
        num_steps=8,
        integral=a*x**4/4 - I*b*x**2*atan(exp(I*(c + d*x**2)))/d + I*b*polylog(2, -I*exp(I*(c + d*x**2)))/(2*d**2) - I*b*polylog(2, I*exp(I*(c + d*x**2)))/(2*d**2),
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*sec(c + d*x**2)),
        variable=x,
        num_steps=2,
        integral=a*x**3/3 + b*sympy.Function('Unintegrable')(x**2*sec(c + d*x**2), x),
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*sec(c + d*x**2)),
        variable=x,
        num_steps=4,
        integral=a*x**2/2 + b*atanh(sin(c + d*x**2))/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*x**2))/x,
        variable=x,
        num_steps=2,
        integral=a*log(x) + b*sympy.Function('Unintegrable')(sec(c + d*x**2)/x, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*x**2))/x**2,
        variable=x,
        num_steps=2,
        integral=-a/x + b*sympy.Function('Unintegrable')(sec(c + d*x**2)/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**5*(a + b*sec(c + d*x**2))**2,
        variable=x,
        num_steps=15,
        integral=a**2*x**6/6 - 2*I*a*b*x**4*atan(exp(I*(c + d*x**2)))/d + 2*I*a*b*x**2*polylog(2, -I*exp(I*(c + d*x**2)))/d**2 - 2*I*a*b*x**2*polylog(2, I*exp(I*(c + d*x**2)))/d**2 - 2*a*b*polylog(3, -I*exp(I*(c + d*x**2)))/d**3 + 2*a*b*polylog(3, I*exp(I*(c + d*x**2)))/d**3 + b**2*x**4*tan(c + d*x**2)/(2*d) - I*b**2*x**4/(2*d) + b**2*x**2*log(exp(2*I*(c + d*x**2)) + 1)/d**2 - I*b**2*polylog(2, -exp(2*I*(c + d*x**2)))/(2*d**3),
    ),
    RubiTestSuiteCase(
        integrand=x**4*(a + b*sec(c + d*x**2))**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(x**4*(a + b*sec(c + d*x**2))**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**3*(a + b*sec(c + d*x**2))**2,
        variable=x,
        num_steps=10,
        integral=a**2*x**4/4 - 2*I*a*b*x**2*atan(exp(I*(c + d*x**2)))/d + I*a*b*polylog(2, -I*exp(I*(c + d*x**2)))/d**2 - I*a*b*polylog(2, I*exp(I*(c + d*x**2)))/d**2 + b**2*x**2*tan(c + d*x**2)/(2*d) + b**2*log(cos(c + d*x**2))/(2*d**2),
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*sec(c + d*x**2))**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(x**2*(a + b*sec(c + d*x**2))**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*sec(c + d*x**2))**2,
        variable=x,
        num_steps=5,
        integral=a**2*x**2/2 + a*b*atanh(sin(c + d*x**2))/d + b**2*tan(c + d*x**2)/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*x**2))**2/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*sec(c + d*x**2))**2/x, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*x**2))**2/x**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*sec(c + d*x**2))**2/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x*sec(a + b*x**2)**7,
        variable=x,
        num_steps=5,
        integral=tan(a + b*x**2)*sec(a + b*x**2)**5/(12*b) + 5*tan(a + b*x**2)*sec(a + b*x**2)**3/(48*b) + 5*tan(a + b*x**2)*sec(a + b*x**2)/(32*b) + 5*atanh(sin(a + b*x**2))/(32*b),
    ),
    RubiTestSuiteCase(
        integrand=x**5/(a + b*sec(c + d*x**2)),
        variable=x,
        num_steps=13,
        integral=I*b*x**4*log(a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)) + 1)/(2*a*d*sqrt(-a**2 + b**2)) - I*b*x**4*log(a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)) + 1)/(2*a*d*sqrt(-a**2 + b**2)) + b*x**2*polylog(2, -a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)))/(a*d**2*sqrt(-a**2 + b**2)) - b*x**2*polylog(2, -a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)))/(a*d**2*sqrt(-a**2 + b**2)) + I*b*polylog(3, -a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)))/(a*d**3*sqrt(-a**2 + b**2)) - I*b*polylog(3, -a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)))/(a*d**3*sqrt(-a**2 + b**2)) + x**6/(6*a),
    ),
    RubiTestSuiteCase(
        integrand=x**4/(a + b*sec(c + d*x**2)),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(x**4/(a + b*sec(c + d*x**2)), x),
    ),
    RubiTestSuiteCase(
        integrand=x**3/(a + b*sec(c + d*x**2)),
        variable=x,
        num_steps=11,
        integral=I*b*x**2*log(a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)) + 1)/(2*a*d*sqrt(-a**2 + b**2)) - I*b*x**2*log(a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)) + 1)/(2*a*d*sqrt(-a**2 + b**2)) + b*polylog(2, -a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)))/(2*a*d**2*sqrt(-a**2 + b**2)) - b*polylog(2, -a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)))/(2*a*d**2*sqrt(-a**2 + b**2)) + x**4/(4*a),
    ),
    RubiTestSuiteCase(
        integrand=x**2/(a + b*sec(c + d*x**2)),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(x**2/(a + b*sec(c + d*x**2)), x),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*sec(c + d*x**2)),
        variable=x,
        num_steps=4,
        integral=-b*atanh(sqrt(a - b)*tan(c/2 + d*x**2/2)/sqrt(a + b))/(a*d*sqrt(a - b)*sqrt(a + b)) + x**2/(2*a),
    ),
    RubiTestSuiteCase(
        integrand=1/(x*(a + b*sec(c + d*x**2))),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x*(a + b*sec(c + d*x**2))), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*x**2))/x**2,
        variable=x,
        num_steps=2,
        integral=-a/x + b*sympy.Function('Unintegrable')(sec(c + d*x**2)/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**5/(a + b*sec(c + d*x**2))**2,
        variable=x,
        num_steps=31,
        integral=b**2*x**4*sin(c + d*x**2)/(2*a*d*(a**2 - b**2)*(a*cos(c + d*x**2) + b)) - I*b**3*x**4*log(a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)) + 1)/(2*a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) + I*b**3*x**4*log(a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)) + 1)/(2*a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) - b**3*x**2*polylog(2, -a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) + b**3*x**2*polylog(2, -a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) - I*b**3*polylog(3, -a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*(-a**2 + b**2)**(sympy.S(3)/2)) + I*b**3*polylog(3, -a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*(-a**2 + b**2)**(sympy.S(3)/2)) - I*b**2*x**4/(2*a**2*d*(a**2 - b**2)) + b**2*x**2*log(a*exp(I*(c + d*x**2))/(b - I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*(a**2 - b**2)) + b**2*x**2*log(a*exp(I*(c + d*x**2))/(b + I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*(a**2 - b**2)) - I*b**2*polylog(2, -a*exp(I*(c + d*x**2))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**3*(a**2 - b**2)) - I*b**2*polylog(2, -a*exp(I*(c + d*x**2))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**3*(a**2 - b**2)) + I*b*x**4*log(a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) - I*b*x**4*log(a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) + 2*b*x**2*polylog(2, -a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) - 2*b*x**2*polylog(2, -a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) + 2*I*b*polylog(3, -a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*sqrt(-a**2 + b**2)) - 2*I*b*polylog(3, -a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*sqrt(-a**2 + b**2)) + x**6/(6*a**2),
    ),
    RubiTestSuiteCase(
        integrand=x**4/(a + b*sec(c + d*x**2))**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(x**4/(a + b*sec(c + d*x**2))**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**3/(a + b*sec(c + d*x**2))**2,
        variable=x,
        num_steps=22,
        integral=b**2*x**2*sin(c + d*x**2)/(2*a*d*(a**2 - b**2)*(a*cos(c + d*x**2) + b)) - I*b**3*x**2*log(a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)) + 1)/(2*a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) + I*b**3*x**2*log(a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)) + 1)/(2*a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) - b**3*polylog(2, -a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)))/(2*a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) + b**3*polylog(2, -a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)))/(2*a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) + b**2*log(a*cos(c + d*x**2) + b)/(2*a**2*d**2*(a**2 - b**2)) + I*b*x**2*log(a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) - I*b*x**2*log(a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) + b*polylog(2, -a*exp(I*(c + d*x**2))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) - b*polylog(2, -a*exp(I*(c + d*x**2))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) + x**4/(4*a**2),
    ),
    RubiTestSuiteCase(
        integrand=x**2/(a + b*sec(c + d*x**2))**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(x**2/(a + b*sec(c + d*x**2))**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*sec(c + d*x**2))**2,
        variable=x,
        num_steps=6,
        integral=b**2*tan(c + d*x**2)/(2*a*d*(a + b*sec(c + d*x**2))*(a**2 - b**2)) - b*(2*a**2 - b**2)*atanh(sqrt(a - b)*tan(c/2 + d*x**2/2)/sqrt(a + b))/(a**2*d*(a - b)**(sympy.S(3)/2)*(a + b)**(sympy.S(3)/2)) + x**2/(2*a**2),
    ),
    RubiTestSuiteCase(
        integrand=1/(x*(a + b*sec(c + d*x**2))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x*(a + b*sec(c + d*x**2))**2), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x**2*(a + b*sec(c + d*x**2))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**2*(a + b*sec(c + d*x**2))**2), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x**3*(a + b*sec(c + d*x**2))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**3*(a + b*sec(c + d*x**2))**2), x),
    ),
    RubiTestSuiteCase(
        integrand=x**3*(a + b*sec(c + d*sqrt(x))),
        variable=x,
        num_steps=20,
        integral=a*x**4/4 - 4*I*b*x**(sympy.S(7)/2)*atan(exp(I*(c + d*sqrt(x))))/d + 14*I*b*x**3*polylog(2, -I*exp(I*(c + d*sqrt(x))))/d**2 - 14*I*b*x**3*polylog(2, I*exp(I*(c + d*sqrt(x))))/d**2 - 84*b*x**(sympy.S(5)/2)*polylog(3, -I*exp(I*(c + d*sqrt(x))))/d**3 + 84*b*x**(sympy.S(5)/2)*polylog(3, I*exp(I*(c + d*sqrt(x))))/d**3 - 420*I*b*x**2*polylog(4, -I*exp(I*(c + d*sqrt(x))))/d**4 + 420*I*b*x**2*polylog(4, I*exp(I*(c + d*sqrt(x))))/d**4 + 1680*b*x**(sympy.S(3)/2)*polylog(5, -I*exp(I*(c + d*sqrt(x))))/d**5 - 1680*b*x**(sympy.S(3)/2)*polylog(5, I*exp(I*(c + d*sqrt(x))))/d**5 + 5040*I*b*x*polylog(6, -I*exp(I*(c + d*sqrt(x))))/d**6 - 5040*I*b*x*polylog(6, I*exp(I*(c + d*sqrt(x))))/d**6 - 10080*b*sqrt(x)*polylog(7, -I*exp(I*(c + d*sqrt(x))))/d**7 + 10080*b*sqrt(x)*polylog(7, I*exp(I*(c + d*sqrt(x))))/d**7 - 10080*I*b*polylog(8, -I*exp(I*(c + d*sqrt(x))))/d**8 + 10080*I*b*polylog(8, I*exp(I*(c + d*sqrt(x))))/d**8,
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*sec(c + d*sqrt(x))),
        variable=x,
        num_steps=16,
        integral=a*x**3/3 - 4*I*b*x**(sympy.S(5)/2)*atan(exp(I*(c + d*sqrt(x))))/d + 10*I*b*x**2*polylog(2, -I*exp(I*(c + d*sqrt(x))))/d**2 - 10*I*b*x**2*polylog(2, I*exp(I*(c + d*sqrt(x))))/d**2 - 40*b*x**(sympy.S(3)/2)*polylog(3, -I*exp(I*(c + d*sqrt(x))))/d**3 + 40*b*x**(sympy.S(3)/2)*polylog(3, I*exp(I*(c + d*sqrt(x))))/d**3 - 120*I*b*x*polylog(4, -I*exp(I*(c + d*sqrt(x))))/d**4 + 120*I*b*x*polylog(4, I*exp(I*(c + d*sqrt(x))))/d**4 + 240*b*sqrt(x)*polylog(5, -I*exp(I*(c + d*sqrt(x))))/d**5 - 240*b*sqrt(x)*polylog(5, I*exp(I*(c + d*sqrt(x))))/d**5 + 240*I*b*polylog(6, -I*exp(I*(c + d*sqrt(x))))/d**6 - 240*I*b*polylog(6, I*exp(I*(c + d*sqrt(x))))/d**6,
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*sec(c + d*sqrt(x))),
        variable=x,
        num_steps=12,
        integral=a*x**2/2 - 4*I*b*x**(sympy.S(3)/2)*atan(exp(I*(c + d*sqrt(x))))/d + 6*I*b*x*polylog(2, -I*exp(I*(c + d*sqrt(x))))/d**2 - 6*I*b*x*polylog(2, I*exp(I*(c + d*sqrt(x))))/d**2 - 12*b*sqrt(x)*polylog(3, -I*exp(I*(c + d*sqrt(x))))/d**3 + 12*b*sqrt(x)*polylog(3, I*exp(I*(c + d*sqrt(x))))/d**3 - 12*I*b*polylog(4, -I*exp(I*(c + d*sqrt(x))))/d**4 + 12*I*b*polylog(4, I*exp(I*(c + d*sqrt(x))))/d**4,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*sqrt(x)))/x,
        variable=x,
        num_steps=2,
        integral=a*log(x) + b*sympy.Function('Unintegrable')(sec(c + d*sqrt(x))/x, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*sqrt(x)))/x**2,
        variable=x,
        num_steps=2,
        integral=-a/x + b*sympy.Function('Unintegrable')(sec(c + d*sqrt(x))/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**3*(a + b*sec(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=30,
        integral=a**2*x**4/4 - 8*I*a*b*x**(sympy.S(7)/2)*atan(exp(I*(c + d*sqrt(x))))/d + 28*I*a*b*x**3*polylog(2, -I*exp(I*(c + d*sqrt(x))))/d**2 - 28*I*a*b*x**3*polylog(2, I*exp(I*(c + d*sqrt(x))))/d**2 - 168*a*b*x**(sympy.S(5)/2)*polylog(3, -I*exp(I*(c + d*sqrt(x))))/d**3 + 168*a*b*x**(sympy.S(5)/2)*polylog(3, I*exp(I*(c + d*sqrt(x))))/d**3 - 840*I*a*b*x**2*polylog(4, -I*exp(I*(c + d*sqrt(x))))/d**4 + 840*I*a*b*x**2*polylog(4, I*exp(I*(c + d*sqrt(x))))/d**4 + 3360*a*b*x**(sympy.S(3)/2)*polylog(5, -I*exp(I*(c + d*sqrt(x))))/d**5 - 3360*a*b*x**(sympy.S(3)/2)*polylog(5, I*exp(I*(c + d*sqrt(x))))/d**5 + 10080*I*a*b*x*polylog(6, -I*exp(I*(c + d*sqrt(x))))/d**6 - 10080*I*a*b*x*polylog(6, I*exp(I*(c + d*sqrt(x))))/d**6 - 20160*a*b*sqrt(x)*polylog(7, -I*exp(I*(c + d*sqrt(x))))/d**7 + 20160*a*b*sqrt(x)*polylog(7, I*exp(I*(c + d*sqrt(x))))/d**7 - 20160*I*a*b*polylog(8, -I*exp(I*(c + d*sqrt(x))))/d**8 + 20160*I*a*b*polylog(8, I*exp(I*(c + d*sqrt(x))))/d**8 + 2*b**2*x**(sympy.S(7)/2)*tan(c + d*sqrt(x))/d - 2*I*b**2*x**(sympy.S(7)/2)/d + 14*b**2*x**3*log(exp(2*I*(c + d*sqrt(x))) + 1)/d**2 - 42*I*b**2*x**(sympy.S(5)/2)*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**3 + 105*b**2*x**2*polylog(3, -exp(2*I*(c + d*sqrt(x))))/d**4 + 210*I*b**2*x**(sympy.S(3)/2)*polylog(4, -exp(2*I*(c + d*sqrt(x))))/d**5 - 315*b**2*x*polylog(5, -exp(2*I*(c + d*sqrt(x))))/d**6 - 315*I*b**2*sqrt(x)*polylog(6, -exp(2*I*(c + d*sqrt(x))))/d**7 + 315*b**2*polylog(7, -exp(2*I*(c + d*sqrt(x))))/(2*d**8),
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*sec(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=24,
        integral=a**2*x**3/3 - 8*I*a*b*x**(sympy.S(5)/2)*atan(exp(I*(c + d*sqrt(x))))/d + 20*I*a*b*x**2*polylog(2, -I*exp(I*(c + d*sqrt(x))))/d**2 - 20*I*a*b*x**2*polylog(2, I*exp(I*(c + d*sqrt(x))))/d**2 - 80*a*b*x**(sympy.S(3)/2)*polylog(3, -I*exp(I*(c + d*sqrt(x))))/d**3 + 80*a*b*x**(sympy.S(3)/2)*polylog(3, I*exp(I*(c + d*sqrt(x))))/d**3 - 240*I*a*b*x*polylog(4, -I*exp(I*(c + d*sqrt(x))))/d**4 + 240*I*a*b*x*polylog(4, I*exp(I*(c + d*sqrt(x))))/d**4 + 480*a*b*sqrt(x)*polylog(5, -I*exp(I*(c + d*sqrt(x))))/d**5 - 480*a*b*sqrt(x)*polylog(5, I*exp(I*(c + d*sqrt(x))))/d**5 + 480*I*a*b*polylog(6, -I*exp(I*(c + d*sqrt(x))))/d**6 - 480*I*a*b*polylog(6, I*exp(I*(c + d*sqrt(x))))/d**6 + 2*b**2*x**(sympy.S(5)/2)*tan(c + d*sqrt(x))/d - 2*I*b**2*x**(sympy.S(5)/2)/d + 10*b**2*x**2*log(exp(2*I*(c + d*sqrt(x))) + 1)/d**2 - 20*I*b**2*x**(sympy.S(3)/2)*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**3 + 30*b**2*x*polylog(3, -exp(2*I*(c + d*sqrt(x))))/d**4 + 30*I*b**2*sqrt(x)*polylog(4, -exp(2*I*(c + d*sqrt(x))))/d**5 - 15*b**2*polylog(5, -exp(2*I*(c + d*sqrt(x))))/d**6,
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*sec(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=18,
        integral=a**2*x**2/2 - 8*I*a*b*x**(sympy.S(3)/2)*atan(exp(I*(c + d*sqrt(x))))/d + 12*I*a*b*x*polylog(2, -I*exp(I*(c + d*sqrt(x))))/d**2 - 12*I*a*b*x*polylog(2, I*exp(I*(c + d*sqrt(x))))/d**2 - 24*a*b*sqrt(x)*polylog(3, -I*exp(I*(c + d*sqrt(x))))/d**3 + 24*a*b*sqrt(x)*polylog(3, I*exp(I*(c + d*sqrt(x))))/d**3 - 24*I*a*b*polylog(4, -I*exp(I*(c + d*sqrt(x))))/d**4 + 24*I*a*b*polylog(4, I*exp(I*(c + d*sqrt(x))))/d**4 + 2*b**2*x**(sympy.S(3)/2)*tan(c + d*sqrt(x))/d - 2*I*b**2*x**(sympy.S(3)/2)/d + 6*b**2*x*log(exp(2*I*(c + d*sqrt(x))) + 1)/d**2 - 6*I*b**2*sqrt(x)*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**3 + 3*b**2*polylog(3, -exp(2*I*(c + d*sqrt(x))))/d**4,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*sqrt(x)))**2/x,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*sec(c + d*sqrt(x)))**2/x, x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*sqrt(x)))**2/x**2,
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*sec(c + d*sqrt(x)))**2/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**3/(a + b*sec(c + d*sqrt(x))),
        variable=x,
        num_steps=23,
        integral=2*I*b*x**(sympy.S(7)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a*d*sqrt(-a**2 + b**2)) - 2*I*b*x**(sympy.S(7)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a*d*sqrt(-a**2 + b**2)) + 14*b*x**3*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**2*sqrt(-a**2 + b**2)) - 14*b*x**3*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**2*sqrt(-a**2 + b**2)) + 84*I*b*x**(sympy.S(5)/2)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**3*sqrt(-a**2 + b**2)) - 84*I*b*x**(sympy.S(5)/2)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**3*sqrt(-a**2 + b**2)) - 420*b*x**2*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**4*sqrt(-a**2 + b**2)) + 420*b*x**2*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**4*sqrt(-a**2 + b**2)) - 1680*I*b*x**(sympy.S(3)/2)*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**5*sqrt(-a**2 + b**2)) + 1680*I*b*x**(sympy.S(3)/2)*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**5*sqrt(-a**2 + b**2)) + 5040*b*x*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**6*sqrt(-a**2 + b**2)) - 5040*b*x*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**6*sqrt(-a**2 + b**2)) + 10080*I*b*sqrt(x)*polylog(7, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**7*sqrt(-a**2 + b**2)) - 10080*I*b*sqrt(x)*polylog(7, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**7*sqrt(-a**2 + b**2)) - 10080*b*polylog(8, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**8*sqrt(-a**2 + b**2)) + 10080*b*polylog(8, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**8*sqrt(-a**2 + b**2)) + x**4/(4*a),
    ),
    RubiTestSuiteCase(
        integrand=x**2/(a + b*sec(c + d*sqrt(x))),
        variable=x,
        num_steps=19,
        integral=2*I*b*x**(sympy.S(5)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a*d*sqrt(-a**2 + b**2)) - 2*I*b*x**(sympy.S(5)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a*d*sqrt(-a**2 + b**2)) + 10*b*x**2*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**2*sqrt(-a**2 + b**2)) - 10*b*x**2*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**2*sqrt(-a**2 + b**2)) + 40*I*b*x**(sympy.S(3)/2)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**3*sqrt(-a**2 + b**2)) - 40*I*b*x**(sympy.S(3)/2)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**3*sqrt(-a**2 + b**2)) - 120*b*x*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**4*sqrt(-a**2 + b**2)) + 120*b*x*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**4*sqrt(-a**2 + b**2)) - 240*I*b*sqrt(x)*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**5*sqrt(-a**2 + b**2)) + 240*I*b*sqrt(x)*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**5*sqrt(-a**2 + b**2)) + 240*b*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**6*sqrt(-a**2 + b**2)) - 240*b*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**6*sqrt(-a**2 + b**2)) + x**3/(3*a),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*sec(c + d*sqrt(x))),
        variable=x,
        num_steps=15,
        integral=2*I*b*x**(sympy.S(3)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a*d*sqrt(-a**2 + b**2)) - 2*I*b*x**(sympy.S(3)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a*d*sqrt(-a**2 + b**2)) + 6*b*x*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**2*sqrt(-a**2 + b**2)) - 6*b*x*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**2*sqrt(-a**2 + b**2)) + 12*I*b*sqrt(x)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**3*sqrt(-a**2 + b**2)) - 12*I*b*sqrt(x)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**3*sqrt(-a**2 + b**2)) - 12*b*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**4*sqrt(-a**2 + b**2)) + 12*b*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**4*sqrt(-a**2 + b**2)) + x**2/(2*a),
    ),
    RubiTestSuiteCase(
        integrand=1/(x*(a + b*sec(c + d*sqrt(x)))),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x*(a + b*sec(c + d*sqrt(x)))), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*sqrt(x)))/x**2,
        variable=x,
        num_steps=2,
        integral=-a/x + b*sympy.Function('Unintegrable')(sec(c + d*sqrt(x))/x**2, x),
    ),
    RubiTestSuiteCase(
        integrand=x**3/(a + b*sec(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=61,
        integral=2*b**2*x**(sympy.S(7)/2)*sin(c + d*sqrt(x))/(a*d*(a**2 - b**2)*(a*cos(c + d*sqrt(x)) + b)) - 2*I*b**3*x**(sympy.S(7)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) + 2*I*b**3*x**(sympy.S(7)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) - 14*b**3*x**3*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) + 14*b**3*x**3*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) - 84*I*b**3*x**(sympy.S(5)/2)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*(-a**2 + b**2)**(sympy.S(3)/2)) + 84*I*b**3*x**(sympy.S(5)/2)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*(-a**2 + b**2)**(sympy.S(3)/2)) + 420*b**3*x**2*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**4*(-a**2 + b**2)**(sympy.S(3)/2)) - 420*b**3*x**2*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**4*(-a**2 + b**2)**(sympy.S(3)/2)) + 1680*I*b**3*x**(sympy.S(3)/2)*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**5*(-a**2 + b**2)**(sympy.S(3)/2)) - 1680*I*b**3*x**(sympy.S(3)/2)*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**5*(-a**2 + b**2)**(sympy.S(3)/2)) - 5040*b**3*x*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**6*(-a**2 + b**2)**(sympy.S(3)/2)) + 5040*b**3*x*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**6*(-a**2 + b**2)**(sympy.S(3)/2)) - 10080*I*b**3*sqrt(x)*polylog(7, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**7*(-a**2 + b**2)**(sympy.S(3)/2)) + 10080*I*b**3*sqrt(x)*polylog(7, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**7*(-a**2 + b**2)**(sympy.S(3)/2)) + 10080*b**3*polylog(8, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**8*(-a**2 + b**2)**(sympy.S(3)/2)) - 10080*b**3*polylog(8, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**8*(-a**2 + b**2)**(sympy.S(3)/2)) - 2*I*b**2*x**(sympy.S(7)/2)/(a**2*d*(a**2 - b**2)) + 14*b**2*x**3*log(a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*(a**2 - b**2)) + 14*b**2*x**3*log(a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*(a**2 - b**2)) - 84*I*b**2*x**(sympy.S(5)/2)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**3*(a**2 - b**2)) - 84*I*b**2*x**(sympy.S(5)/2)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**3*(a**2 - b**2)) + 420*b**2*x**2*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**4*(a**2 - b**2)) + 420*b**2*x**2*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**4*(a**2 - b**2)) + 1680*I*b**2*x**(sympy.S(3)/2)*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**5*(a**2 - b**2)) + 1680*I*b**2*x**(sympy.S(3)/2)*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**5*(a**2 - b**2)) - 5040*b**2*x*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**6*(a**2 - b**2)) - 5040*b**2*x*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**6*(a**2 - b**2)) - 10080*I*b**2*sqrt(x)*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**7*(a**2 - b**2)) - 10080*I*b**2*sqrt(x)*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**7*(a**2 - b**2)) + 10080*b**2*polylog(7, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**8*(a**2 - b**2)) + 10080*b**2*polylog(7, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**8*(a**2 - b**2)) + 4*I*b*x**(sympy.S(7)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) - 4*I*b*x**(sympy.S(7)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) + 28*b*x**3*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) - 28*b*x**3*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) + 168*I*b*x**(sympy.S(5)/2)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*sqrt(-a**2 + b**2)) - 168*I*b*x**(sympy.S(5)/2)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*sqrt(-a**2 + b**2)) - 840*b*x**2*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**4*sqrt(-a**2 + b**2)) + 840*b*x**2*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**4*sqrt(-a**2 + b**2)) - 3360*I*b*x**(sympy.S(3)/2)*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**5*sqrt(-a**2 + b**2)) + 3360*I*b*x**(sympy.S(3)/2)*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**5*sqrt(-a**2 + b**2)) + 10080*b*x*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**6*sqrt(-a**2 + b**2)) - 10080*b*x*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**6*sqrt(-a**2 + b**2)) + 20160*I*b*sqrt(x)*polylog(7, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**7*sqrt(-a**2 + b**2)) - 20160*I*b*sqrt(x)*polylog(7, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**7*sqrt(-a**2 + b**2)) - 20160*b*polylog(8, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**8*sqrt(-a**2 + b**2)) + 20160*b*polylog(8, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**8*sqrt(-a**2 + b**2)) + x**4/(4*a**2),
    ),
    RubiTestSuiteCase(
        integrand=x**2/(a + b*sec(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=49,
        integral=2*b**2*x**(sympy.S(5)/2)*sin(c + d*sqrt(x))/(a*d*(a**2 - b**2)*(a*cos(c + d*sqrt(x)) + b)) - 2*I*b**3*x**(sympy.S(5)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) + 2*I*b**3*x**(sympy.S(5)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) - 10*b**3*x**2*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) + 10*b**3*x**2*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) - 40*I*b**3*x**(sympy.S(3)/2)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*(-a**2 + b**2)**(sympy.S(3)/2)) + 40*I*b**3*x**(sympy.S(3)/2)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*(-a**2 + b**2)**(sympy.S(3)/2)) + 120*b**3*x*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**4*(-a**2 + b**2)**(sympy.S(3)/2)) - 120*b**3*x*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**4*(-a**2 + b**2)**(sympy.S(3)/2)) + 240*I*b**3*sqrt(x)*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**5*(-a**2 + b**2)**(sympy.S(3)/2)) - 240*I*b**3*sqrt(x)*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**5*(-a**2 + b**2)**(sympy.S(3)/2)) - 240*b**3*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**6*(-a**2 + b**2)**(sympy.S(3)/2)) + 240*b**3*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**6*(-a**2 + b**2)**(sympy.S(3)/2)) - 2*I*b**2*x**(sympy.S(5)/2)/(a**2*d*(a**2 - b**2)) + 10*b**2*x**2*log(a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*(a**2 - b**2)) + 10*b**2*x**2*log(a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*(a**2 - b**2)) - 40*I*b**2*x**(sympy.S(3)/2)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**3*(a**2 - b**2)) - 40*I*b**2*x**(sympy.S(3)/2)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**3*(a**2 - b**2)) + 120*b**2*x*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**4*(a**2 - b**2)) + 120*b**2*x*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**4*(a**2 - b**2)) + 240*I*b**2*sqrt(x)*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**5*(a**2 - b**2)) + 240*I*b**2*sqrt(x)*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**5*(a**2 - b**2)) - 240*b**2*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**6*(a**2 - b**2)) - 240*b**2*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**6*(a**2 - b**2)) + 4*I*b*x**(sympy.S(5)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) - 4*I*b*x**(sympy.S(5)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) + 20*b*x**2*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) - 20*b*x**2*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) + 80*I*b*x**(sympy.S(3)/2)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*sqrt(-a**2 + b**2)) - 80*I*b*x**(sympy.S(3)/2)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*sqrt(-a**2 + b**2)) - 240*b*x*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**4*sqrt(-a**2 + b**2)) + 240*b*x*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**4*sqrt(-a**2 + b**2)) - 480*I*b*sqrt(x)*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**5*sqrt(-a**2 + b**2)) + 480*I*b*sqrt(x)*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**5*sqrt(-a**2 + b**2)) + 480*b*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**6*sqrt(-a**2 + b**2)) - 480*b*polylog(6, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**6*sqrt(-a**2 + b**2)) + x**3/(3*a**2),
    ),
    RubiTestSuiteCase(
        integrand=x/(a + b*sec(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=37,
        integral=2*b**2*x**(sympy.S(3)/2)*sin(c + d*sqrt(x))/(a*d*(a**2 - b**2)*(a*cos(c + d*sqrt(x)) + b)) - 2*I*b**3*x**(sympy.S(3)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) + 2*I*b**3*x**(sympy.S(3)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) - 6*b**3*x*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) + 6*b**3*x*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) - 12*I*b**3*sqrt(x)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*(-a**2 + b**2)**(sympy.S(3)/2)) + 12*I*b**3*sqrt(x)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*(-a**2 + b**2)**(sympy.S(3)/2)) + 12*b**3*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**4*(-a**2 + b**2)**(sympy.S(3)/2)) - 12*b**3*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**4*(-a**2 + b**2)**(sympy.S(3)/2)) - 2*I*b**2*x**(sympy.S(3)/2)/(a**2*d*(a**2 - b**2)) + 6*b**2*x*log(a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*(a**2 - b**2)) + 6*b**2*x*log(a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*(a**2 - b**2)) - 12*I*b**2*sqrt(x)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**3*(a**2 - b**2)) - 12*I*b**2*sqrt(x)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**3*(a**2 - b**2)) + 12*b**2*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**4*(a**2 - b**2)) + 12*b**2*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**4*(a**2 - b**2)) + 4*I*b*x**(sympy.S(3)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) - 4*I*b*x**(sympy.S(3)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) + 12*b*x*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) - 12*b*x*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) + 24*I*b*sqrt(x)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*sqrt(-a**2 + b**2)) - 24*I*b*sqrt(x)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*sqrt(-a**2 + b**2)) - 24*b*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**4*sqrt(-a**2 + b**2)) + 24*b*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**4*sqrt(-a**2 + b**2)) + x**2/(2*a**2),
    ),
    RubiTestSuiteCase(
        integrand=1/(x*(a + b*sec(c + d*sqrt(x)))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x*(a + b*sec(c + d*sqrt(x)))**2), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x**2*(a + b*sec(c + d*sqrt(x)))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**2*(a + b*sec(c + d*sqrt(x)))**2), x),
    ),
    RubiTestSuiteCase(
        integrand=x**(sympy.S(3)/2)*(a + b*sec(c + d*sqrt(x))),
        variable=x,
        num_steps=14,
        integral=2*a*x**(sympy.S(5)/2)/5 - 4*I*b*x**2*atan(exp(I*(c + d*sqrt(x))))/d + 8*I*b*x**(sympy.S(3)/2)*polylog(2, -I*exp(I*(c + d*sqrt(x))))/d**2 - 8*I*b*x**(sympy.S(3)/2)*polylog(2, I*exp(I*(c + d*sqrt(x))))/d**2 - 24*b*x*polylog(3, -I*exp(I*(c + d*sqrt(x))))/d**3 + 24*b*x*polylog(3, I*exp(I*(c + d*sqrt(x))))/d**3 - 48*I*b*sqrt(x)*polylog(4, -I*exp(I*(c + d*sqrt(x))))/d**4 + 48*I*b*sqrt(x)*polylog(4, I*exp(I*(c + d*sqrt(x))))/d**4 + 48*b*polylog(5, -I*exp(I*(c + d*sqrt(x))))/d**5 - 48*b*polylog(5, I*exp(I*(c + d*sqrt(x))))/d**5,
    ),
    RubiTestSuiteCase(
        integrand=sqrt(x)*(a + b*sec(c + d*sqrt(x))),
        variable=x,
        num_steps=10,
        integral=2*a*x**(sympy.S(3)/2)/3 - 4*I*b*x*atan(exp(I*(c + d*sqrt(x))))/d + 4*I*b*sqrt(x)*polylog(2, -I*exp(I*(c + d*sqrt(x))))/d**2 - 4*I*b*sqrt(x)*polylog(2, I*exp(I*(c + d*sqrt(x))))/d**2 - 4*b*polylog(3, -I*exp(I*(c + d*sqrt(x))))/d**3 + 4*b*polylog(3, I*exp(I*(c + d*sqrt(x))))/d**3,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*sqrt(x)))/sqrt(x),
        variable=x,
        num_steps=4,
        integral=2*a*sqrt(x) + 2*b*atanh(sin(c + d*sqrt(x)))/d,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*sqrt(x)))/x**(sympy.S(3)/2),
        variable=x,
        num_steps=2,
        integral=-2*a/sqrt(x) + b*sympy.Function('Unintegrable')(sec(c + d*sqrt(x))/x**(sympy.S(3)/2), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*sqrt(x)))/x**(sympy.S(5)/2),
        variable=x,
        num_steps=2,
        integral=-2*a/(3*x**(sympy.S(3)/2)) + b*sympy.Function('Unintegrable')(sec(c + d*sqrt(x))/x**(sympy.S(5)/2), x),
    ),
    RubiTestSuiteCase(
        integrand=x**(sympy.S(3)/2)*(a + b*sec(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=21,
        integral=2*a**2*x**(sympy.S(5)/2)/5 - 8*I*a*b*x**2*atan(exp(I*(c + d*sqrt(x))))/d + 16*I*a*b*x**(sympy.S(3)/2)*polylog(2, -I*exp(I*(c + d*sqrt(x))))/d**2 - 16*I*a*b*x**(sympy.S(3)/2)*polylog(2, I*exp(I*(c + d*sqrt(x))))/d**2 - 48*a*b*x*polylog(3, -I*exp(I*(c + d*sqrt(x))))/d**3 + 48*a*b*x*polylog(3, I*exp(I*(c + d*sqrt(x))))/d**3 - 96*I*a*b*sqrt(x)*polylog(4, -I*exp(I*(c + d*sqrt(x))))/d**4 + 96*I*a*b*sqrt(x)*polylog(4, I*exp(I*(c + d*sqrt(x))))/d**4 + 96*a*b*polylog(5, -I*exp(I*(c + d*sqrt(x))))/d**5 - 96*a*b*polylog(5, I*exp(I*(c + d*sqrt(x))))/d**5 + 2*b**2*x**2*tan(c + d*sqrt(x))/d - 2*I*b**2*x**2/d + 8*b**2*x**(sympy.S(3)/2)*log(exp(2*I*(c + d*sqrt(x))) + 1)/d**2 - 12*I*b**2*x*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**3 + 12*b**2*sqrt(x)*polylog(3, -exp(2*I*(c + d*sqrt(x))))/d**4 + 6*I*b**2*polylog(4, -exp(2*I*(c + d*sqrt(x))))/d**5,
    ),
    RubiTestSuiteCase(
        integrand=sqrt(x)*(a + b*sec(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=15,
        integral=2*a**2*x**(sympy.S(3)/2)/3 - 8*I*a*b*x*atan(exp(I*(c + d*sqrt(x))))/d + 8*I*a*b*sqrt(x)*polylog(2, -I*exp(I*(c + d*sqrt(x))))/d**2 - 8*I*a*b*sqrt(x)*polylog(2, I*exp(I*(c + d*sqrt(x))))/d**2 - 8*a*b*polylog(3, -I*exp(I*(c + d*sqrt(x))))/d**3 + 8*a*b*polylog(3, I*exp(I*(c + d*sqrt(x))))/d**3 + 2*b**2*x*tan(c + d*sqrt(x))/d - 2*I*b**2*x/d + 4*b**2*sqrt(x)*log(exp(2*I*(c + d*sqrt(x))) + 1)/d**2 - 2*I*b**2*polylog(2, -exp(2*I*(c + d*sqrt(x))))/d**3,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*sqrt(x)))**2/sqrt(x),
        variable=x,
        num_steps=5,
        integral=2*a**2*sqrt(x) + 4*a*b*atanh(sin(c + d*sqrt(x)))/d + 2*b**2*tan(c + d*sqrt(x))/d,
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*sqrt(x)))**2/x**(sympy.S(3)/2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*sec(c + d*sqrt(x)))**2/x**(sympy.S(3)/2), x),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*sec(c + d*sqrt(x)))**2/x**(sympy.S(5)/2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')((a + b*sec(c + d*sqrt(x)))**2/x**(sympy.S(5)/2), x),
    ),
    RubiTestSuiteCase(
        integrand=x**(sympy.S(3)/2)/(a + b*sec(c + d*sqrt(x))),
        variable=x,
        num_steps=17,
        integral=2*I*b*x**2*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a*d*sqrt(-a**2 + b**2)) - 2*I*b*x**2*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a*d*sqrt(-a**2 + b**2)) + 8*b*x**(sympy.S(3)/2)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**2*sqrt(-a**2 + b**2)) - 8*b*x**(sympy.S(3)/2)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**2*sqrt(-a**2 + b**2)) + 24*I*b*x*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**3*sqrt(-a**2 + b**2)) - 24*I*b*x*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**3*sqrt(-a**2 + b**2)) - 48*b*sqrt(x)*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**4*sqrt(-a**2 + b**2)) + 48*b*sqrt(x)*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**4*sqrt(-a**2 + b**2)) - 48*I*b*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**5*sqrt(-a**2 + b**2)) + 48*I*b*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**5*sqrt(-a**2 + b**2)) + 2*x**(sympy.S(5)/2)/(5*a),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(x)/(a + b*sec(c + d*sqrt(x))),
        variable=x,
        num_steps=13,
        integral=2*I*b*x*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a*d*sqrt(-a**2 + b**2)) - 2*I*b*x*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a*d*sqrt(-a**2 + b**2)) + 4*b*sqrt(x)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**2*sqrt(-a**2 + b**2)) - 4*b*sqrt(x)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**2*sqrt(-a**2 + b**2)) + 4*I*b*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a*d**3*sqrt(-a**2 + b**2)) - 4*I*b*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a*d**3*sqrt(-a**2 + b**2)) + 2*x**(sympy.S(3)/2)/(3*a),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(x)*(a + b*sec(c + d*sqrt(x)))),
        variable=x,
        num_steps=4,
        integral=-4*b*atanh(sqrt(a - b)*tan(c/2 + d*sqrt(x)/2)/sqrt(a + b))/(a*d*sqrt(a - b)*sqrt(a + b)) + 2*sqrt(x)/a,
    ),
    RubiTestSuiteCase(
        integrand=1/(x**(sympy.S(3)/2)*(a + b*sec(c + d*sqrt(x)))),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**(sympy.S(3)/2)*(a + b*sec(c + d*sqrt(x)))), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x**(sympy.S(5)/2)*(a + b*sec(c + d*sqrt(x)))),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**(sympy.S(5)/2)*(a + b*sec(c + d*sqrt(x)))), x),
    ),
    RubiTestSuiteCase(
        integrand=x**(sympy.S(3)/2)/(a + b*sec(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=43,
        integral=2*b**2*x**2*sin(c + d*sqrt(x))/(a*d*(a**2 - b**2)*(a*cos(c + d*sqrt(x)) + b)) - 2*I*b**3*x**2*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) + 2*I*b**3*x**2*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) - 8*b**3*x**(sympy.S(3)/2)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) + 8*b**3*x**(sympy.S(3)/2)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) - 24*I*b**3*x*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*(-a**2 + b**2)**(sympy.S(3)/2)) + 24*I*b**3*x*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*(-a**2 + b**2)**(sympy.S(3)/2)) + 48*b**3*sqrt(x)*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**4*(-a**2 + b**2)**(sympy.S(3)/2)) - 48*b**3*sqrt(x)*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**4*(-a**2 + b**2)**(sympy.S(3)/2)) + 48*I*b**3*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**5*(-a**2 + b**2)**(sympy.S(3)/2)) - 48*I*b**3*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**5*(-a**2 + b**2)**(sympy.S(3)/2)) - 2*I*b**2*x**2/(a**2*d*(a**2 - b**2)) + 8*b**2*x**(sympy.S(3)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*(a**2 - b**2)) + 8*b**2*x**(sympy.S(3)/2)*log(a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*(a**2 - b**2)) - 24*I*b**2*x*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**3*(a**2 - b**2)) - 24*I*b**2*x*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**3*(a**2 - b**2)) + 48*b**2*sqrt(x)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**4*(a**2 - b**2)) + 48*b**2*sqrt(x)*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**4*(a**2 - b**2)) + 48*I*b**2*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**5*(a**2 - b**2)) + 48*I*b**2*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**5*(a**2 - b**2)) + 4*I*b*x**2*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) - 4*I*b*x**2*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) + 16*b*x**(sympy.S(3)/2)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) - 16*b*x**(sympy.S(3)/2)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) + 48*I*b*x*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*sqrt(-a**2 + b**2)) - 48*I*b*x*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*sqrt(-a**2 + b**2)) - 96*b*sqrt(x)*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**4*sqrt(-a**2 + b**2)) + 96*b*sqrt(x)*polylog(4, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**4*sqrt(-a**2 + b**2)) - 96*I*b*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**5*sqrt(-a**2 + b**2)) + 96*I*b*polylog(5, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**5*sqrt(-a**2 + b**2)) + 2*x**(sympy.S(5)/2)/(5*a**2),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(x)/(a + b*sec(c + d*sqrt(x)))**2,
        variable=x,
        num_steps=31,
        integral=2*b**2*x*sin(c + d*sqrt(x))/(a*d*(a**2 - b**2)*(a*cos(c + d*sqrt(x)) + b)) - 2*I*b**3*x*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) + 2*I*b**3*x*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*(-a**2 + b**2)**(sympy.S(3)/2)) - 4*b**3*sqrt(x)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) + 4*b**3*sqrt(x)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*(-a**2 + b**2)**(sympy.S(3)/2)) - 4*I*b**3*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*(-a**2 + b**2)**(sympy.S(3)/2)) + 4*I*b**3*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*(-a**2 + b**2)**(sympy.S(3)/2)) - 2*I*b**2*x/(a**2*d*(a**2 - b**2)) + 4*b**2*sqrt(x)*log(a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*(a**2 - b**2)) + 4*b**2*sqrt(x)*log(a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*(a**2 - b**2)) - 4*I*b**2*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**3*(a**2 - b**2)) - 4*I*b**2*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**3*(a**2 - b**2)) + 4*I*b*x*log(a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) - 4*I*b*x*log(a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*sqrt(-a**2 + b**2)) + 8*b*sqrt(x)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) - 8*b*sqrt(x)*polylog(2, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*sqrt(-a**2 + b**2)) + 8*I*b*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*sqrt(-a**2 + b**2)) - 8*I*b*polylog(3, -a*exp(I*(c + d*sqrt(x)))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*sqrt(-a**2 + b**2)) + 2*x**(sympy.S(3)/2)/(3*a**2),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(x)*(a + b*sec(c + d*sqrt(x)))**2),
        variable=x,
        num_steps=6,
        integral=2*b**2*tan(c + d*sqrt(x))/(a*d*(a + b*sec(c + d*sqrt(x)))*(a**2 - b**2)) - 4*b*(2*a**2 - b**2)*atanh(sqrt(a - b)*tan(c/2 + d*sqrt(x)/2)/sqrt(a + b))/(a**2*d*(a - b)**(sympy.S(3)/2)*(a + b)**(sympy.S(3)/2)) + 2*sqrt(x)/a**2,
    ),
    RubiTestSuiteCase(
        integrand=1/(x**(sympy.S(3)/2)*(a + b*sec(c + d*sqrt(x)))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**(sympy.S(3)/2)*(a + b*sec(c + d*sqrt(x)))**2), x),
    ),
    RubiTestSuiteCase(
        integrand=1/(x**(sympy.S(5)/2)*(a + b*sec(c + d*sqrt(x)))**2),
        variable=x,
        num_steps=0,
        integral=sympy.Function('Unintegrable')(1/(x**(sympy.S(5)/2)*(a + b*sec(c + d*sqrt(x)))**2), x),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**m*(a + b*sec(c + d*x**n))**p,
        variable=x,
        num_steps=1,
        integral=(e*x)**m*sympy.Function('Unintegrable')(x**m*(a + b*sec(c + d*x**n))**p, x)/x**m,
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(n - 1)*(a + b*sec(c + d*x**n)),
        variable=x,
        num_steps=5,
        integral=a*(e*x)**n/(e*n) + b*(e*x)**n*atanh(sin(c + d*x**n))/(d*e*n*x**n),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(2*n - 1)*(a + b*sec(c + d*x**n)),
        variable=x,
        num_steps=9,
        integral=a*(e*x)**(2*n)/(2*e*n) - 2*I*b*(e*x)**(2*n)*atan(exp(I*(c + d*x**n)))/(d*e*n*x**n) + I*b*(e*x)**(2*n)*polylog(2, -I*exp(I*(c + d*x**n)))/(d**2*e*n*x**(2*n)) - I*b*(e*x)**(2*n)*polylog(2, I*exp(I*(c + d*x**n)))/(d**2*e*n*x**(2*n)),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(3*n - 1)*(a + b*sec(c + d*x**n)),
        variable=x,
        num_steps=11,
        integral=a*(e*x)**(3*n)/(3*e*n) - 2*I*b*(e*x)**(3*n)*atan(exp(I*(c + d*x**n)))/(d*e*n*x**n) + 2*I*b*(e*x)**(3*n)*polylog(2, -I*exp(I*(c + d*x**n)))/(d**2*e*n*x**(2*n)) - 2*I*b*(e*x)**(3*n)*polylog(2, I*exp(I*(c + d*x**n)))/(d**2*e*n*x**(2*n)) - 2*b*(e*x)**(3*n)*polylog(3, -I*exp(I*(c + d*x**n)))/(d**3*e*n*x**(3*n)) + 2*b*(e*x)**(3*n)*polylog(3, I*exp(I*(c + d*x**n)))/(d**3*e*n*x**(3*n)),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(n - 1)*(a + b*sec(c + d*x**n))**2,
        variable=x,
        num_steps=6,
        integral=a**2*(e*x)**n/(e*n) + 2*a*b*(e*x)**n*atanh(sin(c + d*x**n))/(d*e*n*x**n) + b**2*(e*x)**n*tan(c + d*x**n)/(d*e*n*x**n),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(2*n - 1)*(a + b*sec(c + d*x**n))**2,
        variable=x,
        num_steps=11,
        integral=a**2*(e*x)**(2*n)/(2*e*n) - 4*I*a*b*(e*x)**(2*n)*atan(exp(I*(c + d*x**n)))/(d*e*n*x**n) + 2*I*a*b*(e*x)**(2*n)*polylog(2, -I*exp(I*(c + d*x**n)))/(d**2*e*n*x**(2*n)) - 2*I*a*b*(e*x)**(2*n)*polylog(2, I*exp(I*(c + d*x**n)))/(d**2*e*n*x**(2*n)) + b**2*(e*x)**(2*n)*tan(c + d*x**n)/(d*e*n*x**n) + b**2*(e*x)**(2*n)*log(cos(c + d*x**n))/(d**2*e*n*x**(2*n)),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(3*n - 1)*(a + b*sec(c + d*x**n))**2,
        variable=x,
        num_steps=16,
        integral=a**2*(e*x)**(3*n)/(3*e*n) - 4*I*a*b*(e*x)**(3*n)*atan(exp(I*(c + d*x**n)))/(d*e*n*x**n) + 4*I*a*b*(e*x)**(3*n)*polylog(2, -I*exp(I*(c + d*x**n)))/(d**2*e*n*x**(2*n)) - 4*I*a*b*(e*x)**(3*n)*polylog(2, I*exp(I*(c + d*x**n)))/(d**2*e*n*x**(2*n)) - 4*a*b*(e*x)**(3*n)*polylog(3, -I*exp(I*(c + d*x**n)))/(d**3*e*n*x**(3*n)) + 4*a*b*(e*x)**(3*n)*polylog(3, I*exp(I*(c + d*x**n)))/(d**3*e*n*x**(3*n)) + b**2*(e*x)**(3*n)*tan(c + d*x**n)/(d*e*n*x**n) - I*b**2*(e*x)**(3*n)/(d*e*n*x**n) + 2*b**2*(e*x)**(3*n)*log(exp(2*I*(c + d*x**n)) + 1)/(d**2*e*n*x**(2*n)) - I*b**2*(e*x)**(3*n)*polylog(2, -exp(2*I*(c + d*x**n)))/(d**3*e*n*x**(3*n)),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(n - 1)/(a + b*sec(c + d*x**n)),
        variable=x,
        num_steps=5,
        integral=-2*b*(e*x)**n*atanh(sqrt(a - b)*tan(c/2 + d*x**n/2)/sqrt(a + b))/(a*d*e*n*x**n*sqrt(a - b)*sqrt(a + b)) + (e*x)**n/(a*e*n),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(2*n - 1)/(a + b*sec(c + d*x**n)),
        variable=x,
        num_steps=12,
        integral=I*b*(e*x)**(2*n)*log(a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)) + 1)/(a*d*e*n*x**n*sqrt(-a**2 + b**2)) - I*b*(e*x)**(2*n)*log(a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)) + 1)/(a*d*e*n*x**n*sqrt(-a**2 + b**2)) + b*(e*x)**(2*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)))/(a*d**2*e*n*x**(2*n)*sqrt(-a**2 + b**2)) - b*(e*x)**(2*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)))/(a*d**2*e*n*x**(2*n)*sqrt(-a**2 + b**2)) + (e*x)**(2*n)/(2*a*e*n),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(3*n - 1)/(a + b*sec(c + d*x**n)),
        variable=x,
        num_steps=14,
        integral=I*b*(e*x)**(3*n)*log(a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)) + 1)/(a*d*e*n*x**n*sqrt(-a**2 + b**2)) - I*b*(e*x)**(3*n)*log(a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)) + 1)/(a*d*e*n*x**n*sqrt(-a**2 + b**2)) + 2*b*(e*x)**(3*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)))/(a*d**2*e*n*x**(2*n)*sqrt(-a**2 + b**2)) - 2*b*(e*x)**(3*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)))/(a*d**2*e*n*x**(2*n)*sqrt(-a**2 + b**2)) + 2*I*b*(e*x)**(3*n)*polylog(3, -a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)))/(a*d**3*e*n*x**(3*n)*sqrt(-a**2 + b**2)) - 2*I*b*(e*x)**(3*n)*polylog(3, -a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)))/(a*d**3*e*n*x**(3*n)*sqrt(-a**2 + b**2)) + (e*x)**(3*n)/(3*a*e*n),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(n - 1)/(a + b*sec(c + d*x**n))**2,
        variable=x,
        num_steps=7,
        integral=b**2*(e*x)**n*tan(c + d*x**n)/(a*d*e*n*x**n*(a + b*sec(c + d*x**n))*(a**2 - b**2)) - 2*b*(e*x)**n*(2*a**2 - b**2)*atanh(sqrt(a - b)*tan(c/2 + d*x**n/2)/sqrt(a + b))/(a**2*d*e*n*x**n*(a - b)**(sympy.S(3)/2)*(a + b)**(sympy.S(3)/2)) + (e*x)**n/(a**2*e*n),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(2*n - 1)/(a + b*sec(c + d*x**n))**2,
        variable=x,
        num_steps=23,
        integral=b**2*(e*x)**(2*n)*sin(c + d*x**n)/(a*d*e*n*x**n*(a**2 - b**2)*(a*cos(c + d*x**n) + b)) - I*b**3*(e*x)**(2*n)*log(a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*e*n*x**n*(-a**2 + b**2)**(sympy.S(3)/2)) + I*b**3*(e*x)**(2*n)*log(a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*e*n*x**n*(-a**2 + b**2)**(sympy.S(3)/2)) - b**3*(e*x)**(2*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*e*n*x**(2*n)*(-a**2 + b**2)**(sympy.S(3)/2)) + b**3*(e*x)**(2*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*e*n*x**(2*n)*(-a**2 + b**2)**(sympy.S(3)/2)) + b**2*(e*x)**(2*n)*log(a*cos(c + d*x**n) + b)/(a**2*d**2*e*n*x**(2*n)*(a**2 - b**2)) + 2*I*b*(e*x)**(2*n)*log(a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*e*n*x**n*sqrt(-a**2 + b**2)) - 2*I*b*(e*x)**(2*n)*log(a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*e*n*x**n*sqrt(-a**2 + b**2)) + 2*b*(e*x)**(2*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*e*n*x**(2*n)*sqrt(-a**2 + b**2)) - 2*b*(e*x)**(2*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*e*n*x**(2*n)*sqrt(-a**2 + b**2)) + (e*x)**(2*n)/(2*a**2*e*n),
    ),
    RubiTestSuiteCase(
        integrand=(e*x)**(3*n - 1)/(a + b*sec(c + d*x**n))**2,
        variable=x,
        num_steps=32,
        integral=b**2*(e*x)**(3*n)*sin(c + d*x**n)/(a*d*e*n*x**n*(a**2 - b**2)*(a*cos(c + d*x**n) + b)) - I*b**3*(e*x)**(3*n)*log(a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*e*n*x**n*(-a**2 + b**2)**(sympy.S(3)/2)) + I*b**3*(e*x)**(3*n)*log(a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*e*n*x**n*(-a**2 + b**2)**(sympy.S(3)/2)) - 2*b**3*(e*x)**(3*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*e*n*x**(2*n)*(-a**2 + b**2)**(sympy.S(3)/2)) + 2*b**3*(e*x)**(3*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*e*n*x**(2*n)*(-a**2 + b**2)**(sympy.S(3)/2)) - 2*I*b**3*(e*x)**(3*n)*polylog(3, -a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*e*n*x**(3*n)*(-a**2 + b**2)**(sympy.S(3)/2)) + 2*I*b**3*(e*x)**(3*n)*polylog(3, -a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*e*n*x**(3*n)*(-a**2 + b**2)**(sympy.S(3)/2)) - I*b**2*(e*x)**(3*n)/(a**2*d*e*n*x**n*(a**2 - b**2)) + 2*b**2*(e*x)**(3*n)*log(a*exp(I*(c + d*x**n))/(b - I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*e*n*x**(2*n)*(a**2 - b**2)) + 2*b**2*(e*x)**(3*n)*log(a*exp(I*(c + d*x**n))/(b + I*sqrt(a**2 - b**2)) + 1)/(a**2*d**2*e*n*x**(2*n)*(a**2 - b**2)) - 2*I*b**2*(e*x)**(3*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b - I*sqrt(a**2 - b**2)))/(a**2*d**3*e*n*x**(3*n)*(a**2 - b**2)) - 2*I*b**2*(e*x)**(3*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b + I*sqrt(a**2 - b**2)))/(a**2*d**3*e*n*x**(3*n)*(a**2 - b**2)) + 2*I*b*(e*x)**(3*n)*log(a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)) + 1)/(a**2*d*e*n*x**n*sqrt(-a**2 + b**2)) - 2*I*b*(e*x)**(3*n)*log(a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)) + 1)/(a**2*d*e*n*x**n*sqrt(-a**2 + b**2)) + 4*b*(e*x)**(3*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)))/(a**2*d**2*e*n*x**(2*n)*sqrt(-a**2 + b**2)) - 4*b*(e*x)**(3*n)*polylog(2, -a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)))/(a**2*d**2*e*n*x**(2*n)*sqrt(-a**2 + b**2)) + 4*I*b*(e*x)**(3*n)*polylog(3, -a*exp(I*(c + d*x**n))/(b - sqrt(-a**2 + b**2)))/(a**2*d**3*e*n*x**(3*n)*sqrt(-a**2 + b**2)) - 4*I*b*(e*x)**(3*n)*polylog(3, -a*exp(I*(c + d*x**n))/(b + sqrt(-a**2 + b**2)))/(a**2*d**3*e*n*x**(3*n)*sqrt(-a**2 + b**2)) + (e*x)**(3*n)/(3*a**2*e*n),
    ),
]
