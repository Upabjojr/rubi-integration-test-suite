# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 5 Inverse trig functions/5.5 Inverse secant/5.5.2 Inverse secant functions.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '5 Inverse trig functions/5.5 Inverse secant/5.5.2 Inverse secant functions.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, n = symbols('a b c d n')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=asec(a*x**5)/x,
        variable=x,
        num_steps=7,
        integral=-log(exp(2*I*asec(a*x**5)) + 1)*asec(a*x**5)/5 + I*asec(a*x**5)**2/10 + I*polylog(2, -exp(2*I*asec(a*x**5)))/10,
    ),
    RubiTestSuiteCase(
        integrand=x**3*asec(sqrt(x)),
        variable=x,
        num_steps=4,
        integral=x**4*asec(sqrt(x))/4 - (x - 1)**(sympy.S(7)/2)/28 - 3*(x - 1)**(sympy.S(5)/2)/20 - (x - 1)**(sympy.S(3)/2)/4 - sqrt(x - 1)/4,
    ),
    RubiTestSuiteCase(
        integrand=x**2*asec(sqrt(x)),
        variable=x,
        num_steps=4,
        integral=x**3*asec(sqrt(x))/3 - (x - 1)**(sympy.S(5)/2)/15 - 2*(x - 1)**(sympy.S(3)/2)/9 - sqrt(x - 1)/3,
    ),
    RubiTestSuiteCase(
        integrand=x*asec(sqrt(x)),
        variable=x,
        num_steps=4,
        integral=x**2*asec(sqrt(x))/2 - (x - 1)**(sympy.S(3)/2)/6 - sqrt(x - 1)/2,
    ),
    RubiTestSuiteCase(
        integrand=asec(sqrt(x)),
        variable=x,
        num_steps=3,
        integral=x*asec(sqrt(x)) - sqrt(x - 1),
    ),
    RubiTestSuiteCase(
        integrand=asec(sqrt(x))/x,
        variable=x,
        num_steps=7,
        integral=-2*log(exp(2*I*asec(sqrt(x))) + 1)*asec(sqrt(x)) + I*asec(sqrt(x))**2 + I*polylog(2, -exp(2*I*asec(sqrt(x)))),
    ),
    RubiTestSuiteCase(
        integrand=asec(sqrt(x))/x**2,
        variable=x,
        num_steps=5,
        integral=atan(sqrt(x - 1))/2 + sqrt(x - 1)/(2*x) - asec(sqrt(x))/x,
    ),
    RubiTestSuiteCase(
        integrand=asec(sqrt(x))/x**3,
        variable=x,
        num_steps=6,
        integral=3*atan(sqrt(x - 1))/16 + 3*sqrt(x - 1)/(16*x) + sqrt(x - 1)/(8*x**2) - asec(sqrt(x))/(2*x**2),
    ),
    RubiTestSuiteCase(
        integrand=asec(sqrt(x))/x**4,
        variable=x,
        num_steps=7,
        integral=5*atan(sqrt(x - 1))/48 + 5*sqrt(x - 1)/(48*x) + 5*sqrt(x - 1)/(72*x**2) + sqrt(x - 1)/(18*x**3) - asec(sqrt(x))/(3*x**3),
    ),
    RubiTestSuiteCase(
        integrand=x**2*asec(a/x),
        variable=x,
        num_steps=5,
        integral=a**3*(1 - x**2/a**2)**(sympy.S(3)/2)/9 - a**3*sqrt(1 - x**2/a**2)/3 + x**3*acos(x/a)/3,
    ),
    RubiTestSuiteCase(
        integrand=x*asec(a/x),
        variable=x,
        num_steps=4,
        integral=a**2*asin(x/a)/4 - a*x*sqrt(1 - x**2/a**2)/4 + x**2*acos(x/a)/2,
    ),
    RubiTestSuiteCase(
        integrand=asec(a/x),
        variable=x,
        num_steps=3,
        integral=-a*sqrt(1 - x**2/a**2) + x*acos(x/a),
    ),
    RubiTestSuiteCase(
        integrand=asec(a/x)/x,
        variable=x,
        num_steps=6,
        integral=log(exp(2*I*acos(x/a)) + 1)*acos(x/a) - I*acos(x/a)**2/2 - I*polylog(2, -exp(2*I*acos(x/a)))/2,
    ),
    RubiTestSuiteCase(
        integrand=asec(a/x)/x**2,
        variable=x,
        num_steps=5,
        integral=-acos(x/a)/x + atanh(sqrt(1 - x**2/a**2))/a,
    ),
    RubiTestSuiteCase(
        integrand=asec(a/x)/x**3,
        variable=x,
        num_steps=3,
        integral=-acos(x/a)/(2*x**2) + sqrt(1 - x**2/a**2)/(2*a*x),
    ),
    RubiTestSuiteCase(
        integrand=asec(a/x)/x**4,
        variable=x,
        num_steps=6,
        integral=-acos(x/a)/(3*x**3) + sqrt(1 - x**2/a**2)/(6*a*x**2) + atanh(sqrt(1 - x**2/a**2))/(6*a**3),
    ),
    RubiTestSuiteCase(
        integrand=asec(a*x**n)/x,
        variable=x,
        num_steps=7,
        integral=-log(exp(2*I*asec(a*x**n)) + 1)*asec(a*x**n)/n + I*asec(a*x**n)**2/(2*n) + I*polylog(2, -exp(2*I*asec(a*x**n)))/(2*n),
    ),
    RubiTestSuiteCase(
        integrand=x**4*asec(a + b*x),
        variable=x,
        num_steps=9,
        integral=a**5*asec(a + b*x)/(5*b**5) + 11*a*x**2*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)/(60*b**3) + a*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)*(53*a**2 + 20)/(30*b**5) + x**5*asec(a + b*x)/5 - x**3*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)/(20*b**2) - sqrt(1 - 1/(a + b*x)**2)*(a + b*x)**2*(58*a**2 + 9)/(120*b**5) - (40*a**4 + 40*a**2 + 3)*atanh(sqrt(1 - 1/(a + b*x)**2))/(40*b**5),
    ),
    RubiTestSuiteCase(
        integrand=x**3*asec(a + b*x),
        variable=x,
        num_steps=8,
        integral=-a**4*asec(a + b*x)/(4*b**4) + a*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)**2/(3*b**4) + a*(2*a**2 + 1)*atanh(sqrt(1 - 1/(a + b*x)**2))/(2*b**4) + x**4*asec(a + b*x)/4 - x**2*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)/(12*b**2) - sqrt(1 - 1/(a + b*x)**2)*(a + b*x)*(17*a**2 + 2)/(12*b**4),
    ),
    RubiTestSuiteCase(
        integrand=x**2*asec(a + b*x),
        variable=x,
        num_steps=7,
        integral=a**3*asec(a + b*x)/(3*b**3) + 5*a*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)/(6*b**3) + x**3*asec(a + b*x)/3 - x*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)/(6*b**2) - (6*a**2 + 1)*atanh(sqrt(1 - 1/(a + b*x)**2))/(6*b**3),
    ),
    RubiTestSuiteCase(
        integrand=x*asec(a + b*x),
        variable=x,
        num_steps=6,
        integral=-a**2*asec(a + b*x)/(2*b**2) + a*atanh(sqrt(1 - 1/(a + b*x)**2))/b**2 + x**2*asec(a + b*x)/2 - sqrt(1 - 1/(a + b*x)**2)*(a + b*x)/(2*b**2),
    ),
    RubiTestSuiteCase(
        integrand=asec(a + b*x),
        variable=x,
        num_steps=5,
        integral=(a + b*x)*asec(a + b*x)/b - atanh(sqrt(1 - 1/(a + b*x)**2))/b,
    ),
    RubiTestSuiteCase(
        integrand=asec(a + b*x)/x,
        variable=x,
        num_steps=14,
        integral=log(-a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2)) + 1)*asec(a + b*x) + log(-a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1) + 1)*asec(a + b*x) - log(exp(2*I*asec(a + b*x)) + 1)*asec(a + b*x) - I*polylog(2, a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2))) - I*polylog(2, a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1)) + I*polylog(2, -exp(2*I*asec(a + b*x)))/2,
    ),
    RubiTestSuiteCase(
        integrand=asec(a + b*x)/x**2,
        variable=x,
        num_steps=5,
        integral=-asec(a + b*x)/x - b*asec(a + b*x)/a + 2*b*atan(sqrt(a + 1)*tan(asec(a + b*x)/2)/sqrt(1 - a))/(a*sqrt(1 - a**2)),
    ),
    RubiTestSuiteCase(
        integrand=asec(a + b*x)/x**3,
        variable=x,
        num_steps=7,
        integral=-asec(a + b*x)/(2*x**2) + b*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)/(2*a*x*(1 - a**2)) - b**2*(1 - 2*a**2)*atan(sqrt(a + 1)*tan(asec(a + b*x)/2)/sqrt(1 - a))/(a**2*(1 - a**2)**(sympy.S(3)/2)) + b**2*asec(a + b*x)/(2*a**2),
    ),
    RubiTestSuiteCase(
        integrand=asec(a + b*x)/x**4,
        variable=x,
        num_steps=8,
        integral=-asec(a + b*x)/(3*x**3) + b*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)/(6*a*x**2*(1 - a**2)) - b**2*sqrt(1 - 1/(a + b*x)**2)*(2 - 5*a**2)*(a + b*x)/(6*a**2*x*(1 - a**2)**2) - b**3*asec(a + b*x)/(3*a**3) + b**3*(6*a**4 - 5*a**2 + 2)*atan(sqrt(a + 1)*tan(asec(a + b*x)/2)/sqrt(1 - a))/(3*a**3*(1 - a**2)**(sympy.S(5)/2)),
    ),
    RubiTestSuiteCase(
        integrand=x**3*asec(a + b*x)**2,
        variable=x,
        num_steps=20,
        integral=-a**4*asec(a + b*x)**2/(4*b**4) - 4*I*a**3*asec(a + b*x)*atan(exp(I*asec(a + b*x)))/b**4 + 2*I*a**3*polylog(2, -I*exp(I*asec(a + b*x)))/b**4 - 2*I*a**3*polylog(2, I*exp(I*asec(a + b*x)))/b**4 - 3*a**2*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)*asec(a + b*x)/b**4 + 3*a**2*log(a + b*x)/b**4 - a*x/b**3 + a*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)**2*asec(a + b*x)/b**4 - 2*I*a*asec(a + b*x)*atan(exp(I*asec(a + b*x)))/b**4 + I*a*polylog(2, -I*exp(I*asec(a + b*x)))/b**4 - I*a*polylog(2, I*exp(I*asec(a + b*x)))/b**4 + x**4*asec(a + b*x)**2/4 - sqrt(1 - 1/(a + b*x)**2)*(a + b*x)**3*asec(a + b*x)/(6*b**4) - sqrt(1 - 1/(a + b*x)**2)*(a + b*x)*asec(a + b*x)/(3*b**4) + (a + b*x)**2/(12*b**4) + log(a + b*x)/(3*b**4),
    ),
    RubiTestSuiteCase(
        integrand=x**2*asec(a + b*x)**2,
        variable=x,
        num_steps=17,
        integral=a**3*asec(a + b*x)**2/(3*b**3) + 4*I*a**2*asec(a + b*x)*atan(exp(I*asec(a + b*x)))/b**3 - 2*I*a**2*polylog(2, -I*exp(I*asec(a + b*x)))/b**3 + 2*I*a**2*polylog(2, I*exp(I*asec(a + b*x)))/b**3 + 2*a*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)*asec(a + b*x)/b**3 - 2*a*log(a + b*x)/b**3 + x**3*asec(a + b*x)**2/3 + x/(3*b**2) - sqrt(1 - 1/(a + b*x)**2)*(a + b*x)**2*asec(a + b*x)/(3*b**3) + 2*I*asec(a + b*x)*atan(exp(I*asec(a + b*x)))/(3*b**3) - I*polylog(2, -I*exp(I*asec(a + b*x)))/(3*b**3) + I*polylog(2, I*exp(I*asec(a + b*x)))/(3*b**3),
    ),
    RubiTestSuiteCase(
        integrand=x*asec(a + b*x)**2,
        variable=x,
        num_steps=11,
        integral=-a**2*asec(a + b*x)**2/(2*b**2) - 4*I*a*asec(a + b*x)*atan(exp(I*asec(a + b*x)))/b**2 + 2*I*a*polylog(2, -I*exp(I*asec(a + b*x)))/b**2 - 2*I*a*polylog(2, I*exp(I*asec(a + b*x)))/b**2 + x**2*asec(a + b*x)**2/2 - sqrt(1 - 1/(a + b*x)**2)*(a + b*x)*asec(a + b*x)/b**2 + log(a + b*x)/b**2,
    ),
    RubiTestSuiteCase(
        integrand=asec(a + b*x)**2,
        variable=x,
        num_steps=8,
        integral=(a + b*x)*asec(a + b*x)**2/b + 4*I*asec(a + b*x)*atan(exp(I*asec(a + b*x)))/b - 2*I*polylog(2, -I*exp(I*asec(a + b*x)))/b + 2*I*polylog(2, I*exp(I*asec(a + b*x)))/b,
    ),
    RubiTestSuiteCase(
        integrand=asec(a + b*x)**2/x,
        variable=x,
        num_steps=17,
        integral=log(-a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2)) + 1)*asec(a + b*x)**2 + log(-a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1) + 1)*asec(a + b*x)**2 - log(exp(2*I*asec(a + b*x)) + 1)*asec(a + b*x)**2 - 2*I*asec(a + b*x)*polylog(2, a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2))) - 2*I*asec(a + b*x)*polylog(2, a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1)) + I*asec(a + b*x)*polylog(2, -exp(2*I*asec(a + b*x))) + 2*polylog(3, a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2))) + 2*polylog(3, a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1)) - polylog(3, -exp(2*I*asec(a + b*x)))/2,
    ),
    RubiTestSuiteCase(
        integrand=asec(a + b*x)**2/x**2,
        variable=x,
        num_steps=12,
        integral=-asec(a + b*x)**2/x - b*asec(a + b*x)**2/a - 2*I*b*log(-a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2)) + 1)*asec(a + b*x)/(a*sqrt(1 - a**2)) + 2*I*b*log(-a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1) + 1)*asec(a + b*x)/(a*sqrt(1 - a**2)) - 2*b*polylog(2, a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2)))/(a*sqrt(1 - a**2)) + 2*b*polylog(2, a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1))/(a*sqrt(1 - a**2)),
    ),
    RubiTestSuiteCase(
        integrand=x**2*asec(a + b*x)**3,
        variable=x,
        num_steps=25,
        integral=a**3*asec(a + b*x)**3/(3*b**3) + 6*I*a**2*asec(a + b*x)**2*atan(exp(I*asec(a + b*x)))/b**3 - 6*I*a**2*asec(a + b*x)*polylog(2, -I*exp(I*asec(a + b*x)))/b**3 + 6*I*a**2*asec(a + b*x)*polylog(2, I*exp(I*asec(a + b*x)))/b**3 + 6*a**2*polylog(3, -I*exp(I*asec(a + b*x)))/b**3 - 6*a**2*polylog(3, I*exp(I*asec(a + b*x)))/b**3 + 3*a*sqrt(1 - 1/(a + b*x)**2)*(a + b*x)*asec(a + b*x)**2/b**3 + 6*a*log(exp(2*I*asec(a + b*x)) + 1)*asec(a + b*x)/b**3 - 3*I*a*asec(a + b*x)**2/b**3 - 3*I*a*polylog(2, -exp(2*I*asec(a + b*x)))/b**3 + x**3*asec(a + b*x)**3/3 - sqrt(1 - 1/(a + b*x)**2)*(a + b*x)**2*asec(a + b*x)**2/(2*b**3) + (a + b*x)*asec(a + b*x)/b**3 + I*asec(a + b*x)**2*atan(exp(I*asec(a + b*x)))/b**3 - I*asec(a + b*x)*polylog(2, -I*exp(I*asec(a + b*x)))/b**3 + I*asec(a + b*x)*polylog(2, I*exp(I*asec(a + b*x)))/b**3 - atanh(sqrt(1 - 1/(a + b*x)**2))/b**3 + polylog(3, -I*exp(I*asec(a + b*x)))/b**3 - polylog(3, I*exp(I*asec(a + b*x)))/b**3,
    ),
    RubiTestSuiteCase(
        integrand=x*asec(a + b*x)**3,
        variable=x,
        num_steps=16,
        integral=-a**2*asec(a + b*x)**3/(2*b**2) - 6*I*a*asec(a + b*x)**2*atan(exp(I*asec(a + b*x)))/b**2 + 6*I*a*asec(a + b*x)*polylog(2, -I*exp(I*asec(a + b*x)))/b**2 - 6*I*a*asec(a + b*x)*polylog(2, I*exp(I*asec(a + b*x)))/b**2 - 6*a*polylog(3, -I*exp(I*asec(a + b*x)))/b**2 + 6*a*polylog(3, I*exp(I*asec(a + b*x)))/b**2 + x**2*asec(a + b*x)**3/2 - sqrt(1 - 1/(a + b*x)**2)*(3*a + 3*b*x)*asec(a + b*x)**2/(2*b**2) - 3*log(exp(2*I*asec(a + b*x)) + 1)*asec(a + b*x)/b**2 + 3*I*asec(a + b*x)**2/(2*b**2) + 3*I*polylog(2, -exp(2*I*asec(a + b*x)))/(2*b**2),
    ),
    RubiTestSuiteCase(
        integrand=asec(a + b*x)**3,
        variable=x,
        num_steps=10,
        integral=(a + b*x)*asec(a + b*x)**3/b + 6*I*asec(a + b*x)**2*atan(exp(I*asec(a + b*x)))/b - 6*I*asec(a + b*x)*polylog(2, -I*exp(I*asec(a + b*x)))/b + 6*I*asec(a + b*x)*polylog(2, I*exp(I*asec(a + b*x)))/b + 6*polylog(3, -I*exp(I*asec(a + b*x)))/b - 6*polylog(3, I*exp(I*asec(a + b*x)))/b,
    ),
    RubiTestSuiteCase(
        integrand=asec(a + b*x)**3/x,
        variable=x,
        num_steps=20,
        integral=log(-a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2)) + 1)*asec(a + b*x)**3 + log(-a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1) + 1)*asec(a + b*x)**3 - log(exp(2*I*asec(a + b*x)) + 1)*asec(a + b*x)**3 - 3*I*asec(a + b*x)**2*polylog(2, a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2))) - 3*I*asec(a + b*x)**2*polylog(2, a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1)) + 3*I*asec(a + b*x)**2*polylog(2, -exp(2*I*asec(a + b*x)))/2 + 6*asec(a + b*x)*polylog(3, a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2))) + 6*asec(a + b*x)*polylog(3, a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1)) - 3*asec(a + b*x)*polylog(3, -exp(2*I*asec(a + b*x)))/2 + 6*I*polylog(4, a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2))) + 6*I*polylog(4, a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1)) - 3*I*polylog(4, -exp(2*I*asec(a + b*x)))/4,
    ),
    RubiTestSuiteCase(
        integrand=asec(a + b*x)**3/x**2,
        variable=x,
        num_steps=14,
        integral=-asec(a + b*x)**3/x - b*asec(a + b*x)**3/a - 3*I*b*log(-a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2)) + 1)*asec(a + b*x)**2/(a*sqrt(1 - a**2)) + 3*I*b*log(-a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1) + 1)*asec(a + b*x)**2/(a*sqrt(1 - a**2)) - 6*b*asec(a + b*x)*polylog(2, a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2)))/(a*sqrt(1 - a**2)) + 6*b*asec(a + b*x)*polylog(2, a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1))/(a*sqrt(1 - a**2)) - 6*I*b*polylog(3, a*exp(I*asec(a + b*x))/(1 - sqrt(1 - a**2)))/(a*sqrt(1 - a**2)) + 6*I*b*polylog(3, a*exp(I*asec(a + b*x))/(sqrt(1 - a**2) + 1))/(a*sqrt(1 - a**2)),
    ),
    RubiTestSuiteCase(
        integrand=x*(a + b*asec(c + d*x**2)),
        variable=x,
        num_steps=7,
        integral=a*x**2/2 + b*(c + d*x**2)*asec(c + d*x**2)/(2*d) - b*atanh(sqrt(1 - 1/(c + d*x**2)**2))/(2*d),
    ),
    RubiTestSuiteCase(
        integrand=x**2*(a + b*asec(c + d*x**3)),
        variable=x,
        num_steps=7,
        integral=a*x**3/3 + b*(c + d*x**3)*asec(c + d*x**3)/(3*d) - b*atanh(sqrt(1 - 1/(c + d*x**3)**2))/(3*d),
    ),
    RubiTestSuiteCase(
        integrand=x**3*(a + b*asec(c + d*x**4)),
        variable=x,
        num_steps=7,
        integral=a*x**4/4 + b*(c + d*x**4)*asec(c + d*x**4)/(4*d) - b*atanh(sqrt(1 - 1/(c + d*x**4)**2))/(4*d),
    ),
    RubiTestSuiteCase(
        integrand=x**(n - 1)*asec(a + b*x**n),
        variable=x,
        num_steps=6,
        integral=(a + b*x**n)*asec(a + b*x**n)/(b*n) - atanh(sqrt(1 - 1/(a + b*x**n)**2))/(b*n),
    ),
    RubiTestSuiteCase(
        integrand=asec(c*exp(a + b*x)),
        variable=x,
        num_steps=7,
        integral=-log(exp(2*I*asec(c*exp(a + b*x))) + 1)*asec(c*exp(a + b*x))/b + I*asec(c*exp(a + b*x))**2/(2*b) + I*polylog(2, -exp(2*I*asec(c*exp(a + b*x))))/(2*b),
    ),
    RubiTestSuiteCase(
        integrand=x**2*exp(asec(a*x)),
        variable=x,
        num_steps=6,
        integral=-(sympy.S(12)/5 + 4*I/5)*exp((1 + 3*I)*asec(a*x))*hyper((3, sympy.S(3)/2 - I/2), (sympy.S(5)/2 - I/2,), -exp(2*I*asec(a*x)))/a**3 + (sympy.S(24)/5 + 8*I/5)*exp((1 + 3*I)*asec(a*x))*hyper((4, sympy.S(3)/2 - I/2), (sympy.S(5)/2 - I/2,), -exp(2*I*asec(a*x)))/a**3,
    ),
    RubiTestSuiteCase(
        integrand=x*exp(asec(a*x)),
        variable=x,
        num_steps=6,
        integral=-(sympy.S(8)/5 + 4*I/5)*exp((1 + 2*I)*asec(a*x))*hyper((2, 1 - I/2), (2 - I/2,), -exp(2*I*asec(a*x)))/a**2 + (sympy.S(16)/5 + 8*I/5)*exp((1 + 2*I)*asec(a*x))*hyper((3, 1 - I/2), (2 - I/2,), -exp(2*I*asec(a*x)))/a**2,
    ),
    RubiTestSuiteCase(
        integrand=exp(asec(a*x)),
        variable=x,
        num_steps=5,
        integral=-(1 + I)*exp((1 + I)*asec(a*x))*hyper((1, sympy.S.Half - I/2), (sympy.S(3)/2 - I/2,), -exp(2*I*asec(a*x)))/a + (2 + 2*I)*exp((1 + I)*asec(a*x))*hyper((2, sympy.S.Half - I/2), (sympy.S(3)/2 - I/2,), -exp(2*I*asec(a*x)))/a,
    ),
    RubiTestSuiteCase(
        integrand=exp(asec(a*x))/x,
        variable=x,
        num_steps=6,
        integral=2*I*exp(asec(a*x))*hyper((1, -I/2), (1 - I/2,), -exp(2*I*asec(a*x))) - I*exp(asec(a*x)),
    ),
    RubiTestSuiteCase(
        integrand=exp(asec(a*x))/x**2,
        variable=x,
        num_steps=3,
        integral=a*sqrt(1 - 1/(a**2*x**2))*exp(asec(a*x))/2 - exp(asec(a*x))/(2*x),
    ),
    RubiTestSuiteCase(
        integrand=exp(asec(a*x))/x**3,
        variable=x,
        num_steps=5,
        integral=a**2*exp(asec(a*x))*sin(2*asec(a*x))/10 - a**2*exp(asec(a*x))*cos(2*asec(a*x))/5,
    ),
    RubiTestSuiteCase(
        integrand=exp(asec(a*x))/x**4,
        variable=x,
        num_steps=6,
        integral=a**3*sqrt(1 - 1/(a**2*x**2))*exp(asec(a*x))/8 + a**3*exp(asec(a*x))*sin(3*asec(a*x))/40 - 3*a**3*exp(asec(a*x))*cos(3*asec(a*x))/40 - a**2*exp(asec(a*x))/(8*x),
    ),
    RubiTestSuiteCase(
        integrand=asec(a + b*x)/(a*d/b + d*x),
        variable=x,
        num_steps=8,
        integral=-log(exp(2*I*asec(a + b*x)) + 1)*asec(a + b*x)/d + I*asec(a + b*x)**2/(2*d) + I*polylog(2, -exp(2*I*asec(a + b*x)))/(2*d),
    ),
]
