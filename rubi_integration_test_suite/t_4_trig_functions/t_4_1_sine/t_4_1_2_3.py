# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 4 Trig functions/4.1 Sine/4.1.2.3 (g sin)^p (a+b sin)^m (c+d sin)^n.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '4 Trig functions/4.1 Sine/4.1.2.3 (g sin)^p (a+b sin)^m (c+d sin)^n.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
A, B, a, b, c, d, e, f, g, m, n, p = symbols('A B a b c d e f g m n p')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=(a*sin(e + f*x) + a)**2*(-c*sin(e + f*x) + c)*sin(e + f*x)**3,
        variable=x,
        num_steps=13,
        integral=a**2*c*x/16 + a**2*c*sin(e + f*x)**5*cos(e + f*x)/(6*f) - a**2*c*sin(e + f*x)**3*cos(e + f*x)/(24*f) - a**2*c*sin(e + f*x)*cos(e + f*x)/(16*f) + a**2*c*cos(e + f*x)**5/(5*f) - a**2*c*cos(e + f*x)**3/(3*f),
    ),
    RubiTestSuiteCase(
        integrand=(a*sin(e + f*x) + a)**2*(-c*sin(e + f*x) + c)*sin(e + f*x)**2,
        variable=x,
        num_steps=11,
        integral=a**2*c*x/8 + a**2*c*sin(e + f*x)**3*cos(e + f*x)/(4*f) - a**2*c*sin(e + f*x)*cos(e + f*x)/(8*f) + a**2*c*cos(e + f*x)**5/(5*f) - a**2*c*cos(e + f*x)**3/(3*f),
    ),
    RubiTestSuiteCase(
        integrand=(a*sin(e + f*x) + a)**2*(-c*sin(e + f*x) + c)*sin(e + f*x),
        variable=x,
        num_steps=10,
        integral=a**2*c*x/8 + a**2*c*sin(e + f*x)**3*cos(e + f*x)/(4*f) - a**2*c*sin(e + f*x)*cos(e + f*x)/(8*f) - a**2*c*cos(e + f*x)**3/(3*f),
    ),
    RubiTestSuiteCase(
        integrand=(a*sin(e + f*x) + a)**2*(-c*sin(e + f*x) + c),
        variable=x,
        num_steps=4,
        integral=a**2*c*x/2 + a**2*c*sin(e + f*x)*cos(e + f*x)/(2*f) - a**2*c*cos(e + f*x)**3/(3*f),
    ),
    RubiTestSuiteCase(
        integrand=(a*sin(e + f*x) + a)**2*(-c*sin(e + f*x) + c)*csc(e + f*x),
        variable=x,
        num_steps=6,
        integral=a**2*c*x/2 + a**2*c*sin(e + f*x)*cos(e + f*x)/(2*f) + a**2*c*cos(e + f*x)/f - a**2*c*atanh(cos(e + f*x))/f,
    ),
    RubiTestSuiteCase(
        integrand=(a*sin(e + f*x) + a)**2*(-c*sin(e + f*x) + c)*csc(e + f*x)**2,
        variable=x,
        num_steps=8,
        integral=-a**2*c*x + a**2*c*cos(e + f*x)/f - a**2*c*cot(e + f*x)/f - a**2*c*atanh(cos(e + f*x))/f,
    ),
    RubiTestSuiteCase(
        integrand=(a*sin(e + f*x) + a)**2*(-c*sin(e + f*x) + c)*csc(e + f*x)**3,
        variable=x,
        num_steps=7,
        integral=-a**2*c*x - a**2*c*cot(e + f*x)*csc(e + f*x)/(2*f) - a**2*c*cot(e + f*x)/f + a**2*c*atanh(cos(e + f*x))/(2*f),
    ),
    RubiTestSuiteCase(
        integrand=(a*sin(e + f*x) + a)**2*(-c*sin(e + f*x) + c)*csc(e + f*x)**4,
        variable=x,
        num_steps=6,
        integral=-a**2*c*cot(e + f*x)**3/(3*f) - a**2*c*cot(e + f*x)*csc(e + f*x)/(2*f) + a**2*c*atanh(cos(e + f*x))/(2*f),
    ),
    RubiTestSuiteCase(
        integrand=(a*sin(e + f*x) + a)**2*(-c*sin(e + f*x) + c)*csc(e + f*x)**5,
        variable=x,
        num_steps=11,
        integral=-a**2*c*cot(e + f*x)**3/(3*f) - a**2*c*cot(e + f*x)*csc(e + f*x)**3/(4*f) + a**2*c*cot(e + f*x)*csc(e + f*x)/(8*f) + a**2*c*atanh(cos(e + f*x))/(8*f),
    ),
    RubiTestSuiteCase(
        integrand=(a*sin(e + f*x) + a)**2*(-c*sin(e + f*x) + c)*csc(e + f*x)**6,
        variable=x,
        num_steps=11,
        integral=-a**2*c*cot(e + f*x)**5/(5*f) - a**2*c*cot(e + f*x)**3/(3*f) - a**2*c*cot(e + f*x)*csc(e + f*x)**3/(4*f) + a**2*c*cot(e + f*x)*csc(e + f*x)/(8*f) + a**2*c*atanh(cos(e + f*x))/(8*f),
    ),
    RubiTestSuiteCase(
        integrand=(a*sin(e + f*x) + a)**2*(-c*sin(e + f*x) + c)*csc(e + f*x)**7,
        variable=x,
        num_steps=13,
        integral=-a**2*c*cot(e + f*x)**5/(5*f) - a**2*c*cot(e + f*x)**3/(3*f) - a**2*c*cot(e + f*x)*csc(e + f*x)**5/(6*f) + a**2*c*cot(e + f*x)*csc(e + f*x)**3/(24*f) + a**2*c*cot(e + f*x)*csc(e + f*x)/(16*f) + a**2*c*atanh(cos(e + f*x))/(16*f),
    ),
    RubiTestSuiteCase(
        integrand=(a*sin(c + d*x) + a)**(sympy.S(3)/2)*(-c*sin(c + d*x) + c)*sin(c + d*x)**2,
        variable=x,
        num_steps=5,
        integral=-8*a**3*c*cos(c + d*x)**3/(63*d*(a*sin(c + d*x) + a)**(sympy.S(3)/2)) - 2*a**2*c*cos(c + d*x)**3/(21*d*sqrt(a*sin(c + d*x) + a)) + 4*a*c*sqrt(a*sin(c + d*x) + a)*cos(c + d*x)**3/(21*d) - 2*c*(a*sin(c + d*x) + a)**(sympy.S(3)/2)*cos(c + d*x)**3/(9*d),
        alternative_integral=2*a**2*c*sin(c + d*x)**3*cos(c + d*x)/(63*d*sqrt(a*sin(c + d*x) + a)) - 2*a**2*c*cos(c + d*x)/(9*d*sqrt(a*sin(c + d*x) + a)) + 2*a*c*sqrt(a*sin(c + d*x) + a)*sin(c + d*x)**3*cos(c + d*x)/(9*d) + 4*a*c*sqrt(a*sin(c + d*x) + a)*cos(c + d*x)/(63*d) - 2*c*(a*sin(c + d*x) + a)**(sympy.S(3)/2)*cos(c + d*x)/(21*d),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(a*sin(e + f*x) + a)/((-c*sin(e + f*x) + c)*sin(e + f*x)),
        variable=x,
        num_steps=5,
        integral=-2*sqrt(a)*atanh(sqrt(a)*cos(e + f*x)/sqrt(a*sin(e + f*x) + a))/(c*f) + 2*sqrt(a*sin(e + f*x) + a)*sec(e + f*x)/(c*f),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(a*sin(e + f*x) + a)*(-c*sin(e + f*x) + c)*sin(e + f*x)),
        variable=x,
        num_steps=8,
        integral=sqrt(a*sin(e + f*x) + a)*sec(e + f*x)/(a*c*f) - 2*atanh(sqrt(a)*cos(e + f*x)/sqrt(a*sin(e + f*x) + a))/(sqrt(a)*c*f) + sqrt(2)*atanh(sqrt(2)*sqrt(a)*cos(e + f*x)/(2*sqrt(a*sin(e + f*x) + a)))/(2*sqrt(a)*c*f),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)/(-c*sin(e + f*x) + c),
        variable=x,
        num_steps=6,
        integral=2*sqrt(a)*sqrt(g)*atan(sqrt(a)*sqrt(g)*cos(e + f*x)/(sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/(c*f) + 2*sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)*sec(e + f*x)/(c*f),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(a*sin(e + f*x) + a)/(sqrt(g*sin(e + f*x))*(-c*sin(e + f*x) + c)),
        variable=x,
        num_steps=3,
        integral=2*sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)*sec(e + f*x)/(c*f*g),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(g*sin(e + f*x))/(sqrt(a*sin(e + f*x) + a)*(-c*sin(e + f*x) + c)),
        variable=x,
        num_steps=6,
        integral=sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)*sec(e + f*x)/(a*c*f) + sqrt(2)*sqrt(g)*atan(sqrt(2)*sqrt(a)*sqrt(g)*cos(e + f*x)/(2*sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/(2*sqrt(a)*c*f),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)*(-c*sin(e + f*x) + c)),
        variable=x,
        num_steps=6,
        integral=sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)*sec(e + f*x)/(a*c*f*g) - sqrt(2)*atan(sqrt(2)*sqrt(a)*sqrt(g)*cos(e + f*x)/(2*sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/(2*sqrt(a)*c*f*sqrt(g)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(a*sin(e + f*x) + a)*sqrt(-c*sin(e + f*x) + c)/sin(e + f*x),
        variable=x,
        num_steps=2,
        integral=sqrt(a*sin(e + f*x) + a)*sqrt(-c*sin(e + f*x) + c)*log(sin(e + f*x))*sec(e + f*x)/f,
    ),
    RubiTestSuiteCase(
        integrand=sqrt(a*sin(e + f*x) + a)/(sqrt(-c*sin(e + f*x) + c)*sin(e + f*x)),
        variable=x,
        num_steps=6,
        integral=-a*log(1 - sin(e + f*x))*cos(e + f*x)/(f*sqrt(a*sin(e + f*x) + a)*sqrt(-c*sin(e + f*x) + c)) + sqrt(a*sin(e + f*x) + a)*sqrt(-c*sin(e + f*x) + c)*log(sin(e + f*x))*sec(e + f*x)/(c*f),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(-c*sin(e + f*x) + c)/(sqrt(a*sin(e + f*x) + a)*sin(e + f*x)),
        variable=x,
        num_steps=6,
        integral=-c*log(sin(e + f*x) + 1)*cos(e + f*x)/(f*sqrt(a*sin(e + f*x) + a)*sqrt(-c*sin(e + f*x) + c)) + sqrt(a*sin(e + f*x) + a)*sqrt(-c*sin(e + f*x) + c)*log(sin(e + f*x))*sec(e + f*x)/(a*f),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(a*sin(e + f*x) + a)*sqrt(-c*sin(e + f*x) + c)*sin(e + f*x)),
        variable=x,
        num_steps=3,
        integral=log(tan(e + f*x))*cos(e + f*x)/(f*sqrt(a*sin(e + f*x) + a)*sqrt(-c*sin(e + f*x) + c)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(a*sin(e + f*x) + a)/((c + d*sin(e + f*x))*sin(e + f*x)),
        variable=x,
        num_steps=5,
        integral=2*sqrt(a)*sqrt(d)*atanh(sqrt(a)*sqrt(d)*cos(e + f*x)/(sqrt(c + d)*sqrt(a*sin(e + f*x) + a)))/(c*f*sqrt(c + d)) - 2*sqrt(a)*atanh(sqrt(a)*cos(e + f*x)/sqrt(a*sin(e + f*x) + a))/(c*f),
    ),
    RubiTestSuiteCase(
        integrand=1/((c + d*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)*sin(e + f*x)),
        variable=x,
        num_steps=8,
        integral=sqrt(2)*atanh(sqrt(2)*sqrt(a)*cos(e + f*x)/(2*sqrt(a*sin(e + f*x) + a)))/(sqrt(a)*f*(c - d)) - 2*d**(sympy.S(3)/2)*atanh(sqrt(a)*sqrt(d)*cos(e + f*x)/(sqrt(c + d)*sqrt(a*sin(e + f*x) + a)))/(sqrt(a)*c*f*(c - d)*sqrt(c + d)) - 2*atanh(sqrt(a)*cos(e + f*x)/sqrt(a*sin(e + f*x) + a))/(sqrt(a)*c*f),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)/(c + d*sin(e + f*x)),
        variable=x,
        num_steps=5,
        integral=2*sqrt(a)*sqrt(c)*sqrt(g)*atan(sqrt(a)*sqrt(c)*sqrt(g)*cos(e + f*x)/(sqrt(g*sin(e + f*x))*sqrt(c + d)*sqrt(a*sin(e + f*x) + a)))/(d*f*sqrt(c + d)) - 2*sqrt(a)*sqrt(g)*atan(sqrt(a)*sqrt(g)*cos(e + f*x)/(sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/(d*f),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(a*sin(e + f*x) + a)/(sqrt(g*sin(e + f*x))*(c + d*sin(e + f*x))),
        variable=x,
        num_steps=2,
        integral=-2*sqrt(a)*atan(sqrt(a)*sqrt(c)*sqrt(g)*cos(e + f*x)/(sqrt(g*sin(e + f*x))*sqrt(c + d)*sqrt(a*sin(e + f*x) + a)))/(sqrt(c)*f*sqrt(g)*sqrt(c + d)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(g*sin(e + f*x))/((c + d*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)),
        variable=x,
        num_steps=5,
        integral=-2*sqrt(c)*sqrt(g)*atan(sqrt(a)*sqrt(c)*sqrt(g)*cos(e + f*x)/(sqrt(g*sin(e + f*x))*sqrt(c + d)*sqrt(a*sin(e + f*x) + a)))/(sqrt(a)*f*(c - d)*sqrt(c + d)) + sqrt(2)*sqrt(g)*atan(sqrt(2)*sqrt(a)*sqrt(g)*cos(e + f*x)/(2*sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/(sqrt(a)*f*(c - d)),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(g*sin(e + f*x))*(c + d*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)),
        variable=x,
        num_steps=5,
        integral=-sqrt(2)*atan(sqrt(2)*sqrt(a)*sqrt(g)*cos(e + f*x)/(2*sqrt(g*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/(sqrt(a)*f*sqrt(g)*(c - d)) + 2*d*atan(sqrt(a)*sqrt(c)*sqrt(g)*cos(e + f*x)/(sqrt(g*sin(e + f*x))*sqrt(c + d)*sqrt(a*sin(e + f*x) + a)))/(sqrt(a)*sqrt(c)*f*sqrt(g)*(c - d)*sqrt(c + d)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(a + b*sin(e + f*x))/((c*sin(e + f*x) + c)*sin(e + f*x)),
        variable=x,
        num_steps=9,
        integral=2*a*sqrt((a + b*sin(e + f*x))/(a + b))*elliptic_pi(2, e/2 + f*x/2 - pi/4, 2*b/(a + b))/(c*f*sqrt(a + b*sin(e + f*x))) + sqrt(a + b*sin(e + f*x))*cos(e + f*x)/(f*(c*sin(e + f*x) + c)) - sqrt((a + b*sin(e + f*x))/(a + b))*(a - b)*elliptic_f(e/2 + f*x/2 - pi/4, 2*b/(a + b))/(c*f*sqrt(a + b*sin(e + f*x))) + sqrt(a + b*sin(e + f*x))*elliptic_e(e/2 + f*x/2 - pi/4, 2*b/(a + b))/(c*f*sqrt((a + b*sin(e + f*x))/(a + b))),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(a + b*sin(e + f*x))*(c*sin(e + f*x) + c)*sin(e + f*x)),
        variable=x,
        num_steps=9,
        integral=sqrt(a + b*sin(e + f*x))*cos(e + f*x)/(f*(a - b)*(c*sin(e + f*x) + c)) - sqrt((a + b*sin(e + f*x))/(a + b))*elliptic_f(e/2 + f*x/2 - pi/4, 2*b/(a + b))/(c*f*sqrt(a + b*sin(e + f*x))) + 2*sqrt((a + b*sin(e + f*x))/(a + b))*elliptic_pi(2, e/2 + f*x/2 - pi/4, 2*b/(a + b))/(c*f*sqrt(a + b*sin(e + f*x))) + sqrt(a + b*sin(e + f*x))*elliptic_e(e/2 + f*x/2 - pi/4, 2*b/(a + b))/(c*f*sqrt((a + b*sin(e + f*x))/(a + b))*(a - b)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(g*sin(e + f*x))*sqrt(a + b*sin(e + f*x))/(c*sin(e + f*x) + c),
        variable=x,
        num_steps=3,
        integral=2*sqrt(g)*sqrt(a*(1 - sin(e + f*x))/(a + b*sin(e + f*x)))*sqrt(a*(sin(e + f*x) + 1)/(a + b*sin(e + f*x)))*(a + b*sin(e + f*x))*elliptic_pi(b/(a + b), asin(sqrt(g*sin(e + f*x))*sqrt(a + b)/(sqrt(g)*sqrt(a + b*sin(e + f*x)))), -(a - b)/(a + b))*sec(e + f*x)/(c*f*sqrt(a + b)) + g*sqrt(sin(e + f*x)/(sin(e + f*x) + 1))*sqrt(a + b*sin(e + f*x))*elliptic_e(asin(cos(e + f*x)/(sin(e + f*x) + 1)), -(a - b)/(a + b))/(c*f*sqrt(g*sin(e + f*x))*sqrt((a + b*sin(e + f*x))/((a + b)*(sin(e + f*x) + 1)))),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(a + b*sin(e + f*x))/(sqrt(g*sin(e + f*x))*(c*sin(e + f*x) + c)),
        variable=x,
        num_steps=1,
        integral=-sqrt(sin(e + f*x)/(sin(e + f*x) + 1))*sqrt(a + b*sin(e + f*x))*elliptic_e(asin(cos(e + f*x)/(sin(e + f*x) + 1)), -(a - b)/(a + b))/(c*f*sqrt(g*sin(e + f*x))*sqrt((a + b*sin(e + f*x))/((a + b)*(sin(e + f*x) + 1)))),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(g*sin(e + f*x))/(sqrt(a + b*sin(e + f*x))*(c*sin(e + f*x) + c)),
        variable=x,
        num_steps=3,
        integral=-2*sqrt(g)*sqrt(a*(1 - csc(e + f*x))/(a + b))*sqrt(a*(csc(e + f*x) + 1)/(a - b))*sqrt(a + b)*tan(e + f*x)*elliptic_f(asin(sqrt(g)*sqrt(a + b*sin(e + f*x))/(sqrt(g*sin(e + f*x))*sqrt(a + b))), -(a + b)/(a - b))/(c*f*(a - b)) + g*sqrt(sin(e + f*x)/(sin(e + f*x) + 1))*sqrt(a + b*sin(e + f*x))*elliptic_e(asin(cos(e + f*x)/(sin(e + f*x) + 1)), -(a - b)/(a + b))/(c*f*sqrt(g*sin(e + f*x))*sqrt((a + b*sin(e + f*x))/((a + b)*(sin(e + f*x) + 1)))*(a - b)),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(g*sin(e + f*x))*sqrt(a + b*sin(e + f*x))*(c*sin(e + f*x) + c)),
        variable=x,
        num_steps=3,
        integral=-sqrt(sin(e + f*x)/(sin(e + f*x) + 1))*sqrt(a + b*sin(e + f*x))*elliptic_e(asin(cos(e + f*x)/(sin(e + f*x) + 1)), -(a - b)/(a + b))/(c*f*sqrt(g*sin(e + f*x))*sqrt((a + b*sin(e + f*x))/((a + b)*(sin(e + f*x) + 1)))*(a - b)) + 2*b*sqrt(a*(1 - csc(e + f*x))/(a + b))*sqrt(a*(csc(e + f*x) + 1)/(a - b))*sqrt(a + b)*tan(e + f*x)*elliptic_f(asin(sqrt(g)*sqrt(a + b*sin(e + f*x))/(sqrt(g*sin(e + f*x))*sqrt(a + b))), -(a + b)/(a - b))/(a*c*f*sqrt(g)*(a - b)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(c + d*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)/sin(e + f*x),
        variable=x,
        num_steps=5,
        integral=-2*sqrt(a)*sqrt(c)*atanh(sqrt(a)*sqrt(c)*cos(e + f*x)/(sqrt(c + d*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/f - 2*sqrt(a)*sqrt(d)*atan(sqrt(a)*sqrt(d)*cos(e + f*x)/(sqrt(c + d*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/f,
    ),
    RubiTestSuiteCase(
        integrand=sqrt(a*sin(e + f*x) + a)/(sqrt(c + d*sin(e + f*x))*sin(e + f*x)),
        variable=x,
        num_steps=2,
        integral=-2*sqrt(a)*atanh(sqrt(a)*sqrt(c)*cos(e + f*x)/(sqrt(c + d*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/(sqrt(c)*f),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(c + d*sin(e + f*x))/(sqrt(a*sin(e + f*x) + a)*sin(e + f*x)),
        variable=x,
        num_steps=5,
        integral=-2*sqrt(c)*atanh(sqrt(a)*sqrt(c)*cos(e + f*x)/(sqrt(c + d*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/(sqrt(a)*f) + sqrt(2)*sqrt(c - d)*atanh(sqrt(2)*sqrt(a)*sqrt(c - d)*cos(e + f*x)/(2*sqrt(c + d*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/(sqrt(a)*f),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(c + d*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)*sin(e + f*x)),
        variable=x,
        num_steps=5,
        integral=sqrt(2)*atanh(sqrt(2)*sqrt(a)*sqrt(c - d)*cos(e + f*x)/(2*sqrt(c + d*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/(sqrt(a)*f*sqrt(c - d)) - 2*atanh(sqrt(a)*sqrt(c)*cos(e + f*x)/(sqrt(c + d*sin(e + f*x))*sqrt(a*sin(e + f*x) + a)))/(sqrt(a)*sqrt(c)*f),
    ),
    RubiTestSuiteCase(
        integrand=sin(e + f*x)**2/((a + b*sin(e + f*x))**2*(c + d*sin(e + f*x))),
        variable=x,
        num_steps=8,
        integral=a**2*cos(e + f*x)/(f*(a + b*sin(e + f*x))*(a**2 - b**2)*(-a*d + b*c)) - 2*a*(a**2*c + a*b*d - 2*b**2*c)*atan((a*tan(e/2 + f*x/2) + b)/sqrt(a**2 - b**2))/(f*(a**2 - b**2)**(sympy.S(3)/2)*(-a*d + b*c)**2) + 2*c**2*atan((c*tan(e/2 + f*x/2) + d)/sqrt(c**2 - d**2))/(f*sqrt(c**2 - d**2)*(-a*d + b*c)**2),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(c + d*sin(e + f*x))/((a + b*sin(e + f*x))*sin(e + f*x)),
        variable=x,
        num_steps=5,
        integral=2*c*sqrt((c + d*sin(e + f*x))/(c + d))*elliptic_pi(2, e/2 + f*x/2 - pi/4, 2*d/(c + d))/(a*f*sqrt(c + d*sin(e + f*x))) - sqrt((c + d*sin(e + f*x))/(c + d))*(-2*a*d + 2*b*c)*elliptic_pi(2*b/(a + b), e/2 + f*x/2 - pi/4, 2*d/(c + d))/(a*f*(a + b)*sqrt(c + d*sin(e + f*x))),
    ),
    RubiTestSuiteCase(
        integrand=1/((a + b*sin(e + f*x))*sqrt(c + d*sin(e + f*x))*sin(e + f*x)),
        variable=x,
        num_steps=5,
        integral=-2*b*sqrt((c + d*sin(e + f*x))/(c + d))*elliptic_pi(2*b/(a + b), e/2 + f*x/2 - pi/4, 2*d/(c + d))/(a*f*(a + b)*sqrt(c + d*sin(e + f*x))) + 2*sqrt((c + d*sin(e + f*x))/(c + d))*elliptic_pi(2, e/2 + f*x/2 - pi/4, 2*d/(c + d))/(a*f*sqrt(c + d*sin(e + f*x))),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(g*sin(e + f*x))*sqrt(a + b*sin(e + f*x))/(c + d*sin(e + f*x)),
        variable=x,
        num_steps=3,
        integral=2*sqrt(g)*sqrt(a*(1 - csc(e + f*x))/(a + b))*sqrt(a*(csc(e + f*x) + 1)/(a - b))*sqrt(a + b)*tan(e + f*x)*elliptic_pi((a + b)/b, asin(sqrt(g)*sqrt(a + b*sin(e + f*x))/(sqrt(g*sin(e + f*x))*sqrt(a + b))), -(a + b)/(a - b))/(d*f) - sqrt(-cot(e + f*x)**2)*sqrt(g*sin(e + f*x))*sqrt((a*csc(e + f*x) + b)/(a + b))*(-2*a*d + 2*b*c)*tan(e + f*x)*elliptic_pi(2*c/(c + d), asin(sqrt(2)*sqrt(1 - csc(e + f*x))/2), 2*a/(a + b))/(d*f*sqrt(a + b*sin(e + f*x))*(c + d)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(a + b*sin(e + f*x))/(sqrt(g*sin(e + f*x))*(c + d*sin(e + f*x))),
        variable=x,
        num_steps=3,
        integral=sqrt(-cot(e + f*x)**2)*sqrt(g*sin(e + f*x))*sqrt((a*csc(e + f*x) + b)/(a + b))*(-2*a*d + 2*b*c)*tan(e + f*x)*elliptic_pi(2*c/(c + d), asin(sqrt(2)*sqrt(1 - csc(e + f*x))/2), 2*a/(a + b))/(c*f*g*sqrt(a + b*sin(e + f*x))*(c + d)) - 2*sqrt(a*(1 - csc(e + f*x))/(a + b))*sqrt(a*(csc(e + f*x) + 1)/(a - b))*sqrt(a + b)*tan(e + f*x)*elliptic_f(asin(sqrt(g)*sqrt(a + b*sin(e + f*x))/(sqrt(g*sin(e + f*x))*sqrt(a + b))), -(a + b)/(a - b))/(c*f*sqrt(g)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(g*sin(e + f*x))/(sqrt(a + b*sin(e + f*x))*(c + d*sin(e + f*x))),
        variable=x,
        num_steps=1,
        integral=2*sqrt(-cot(e + f*x)**2)*sqrt(g*sin(e + f*x))*sqrt((a*csc(e + f*x) + b)/(a + b))*tan(e + f*x)*elliptic_pi(2*c/(c + d), asin(sqrt(2)*sqrt(1 - csc(e + f*x))/2), 2*a/(a + b))/(f*sqrt(a + b*sin(e + f*x))*(c + d)),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(g*sin(e + f*x))*sqrt(a + b*sin(e + f*x))*(c + d*sin(e + f*x))),
        variable=x,
        num_steps=3,
        integral=-2*d*sqrt(-cot(e + f*x)**2)*sqrt(g*sin(e + f*x))*sqrt((a*csc(e + f*x) + b)/(a + b))*tan(e + f*x)*elliptic_pi(2*c/(c + d), asin(sqrt(2)*sqrt(1 - csc(e + f*x))/2), 2*a/(a + b))/(c*f*g*sqrt(a + b*sin(e + f*x))*(c + d)) - 2*sqrt(a*(1 - csc(e + f*x))/(a + b))*sqrt(a*(csc(e + f*x) + 1)/(a - b))*sqrt(a + b)*tan(e + f*x)*elliptic_f(asin(sqrt(g)*sqrt(a + b*sin(e + f*x))/(sqrt(g*sin(e + f*x))*sqrt(a + b))), -(a + b)/(a - b))/(a*c*f*sqrt(g)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(g*sin(e + f*x))*sqrt(c + d*sin(e + f*x))/(a + b*sin(e + f*x)),
        variable=x,
        num_steps=3,
        integral=2*sqrt(g)*sqrt(c*(1 - csc(e + f*x))/(c + d))*sqrt(c*(csc(e + f*x) + 1)/(c - d))*sqrt(c + d)*tan(e + f*x)*elliptic_pi((c + d)/d, asin(sqrt(g)*sqrt(c + d*sin(e + f*x))/(sqrt(g*sin(e + f*x))*sqrt(c + d))), -(c + d)/(c - d))/(b*f) + sqrt(-cot(e + f*x)**2)*sqrt(g*sin(e + f*x))*sqrt((c*csc(e + f*x) + d)/(c + d))*(-2*a*d + 2*b*c)*tan(e + f*x)*elliptic_pi(2*a/(a + b), asin(sqrt(2)*sqrt(1 - csc(e + f*x))/2), 2*c/(c + d))/(b*f*(a + b)*sqrt(c + d*sin(e + f*x))),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(g*sin(e + f*x))/((a + b*sin(e + f*x))*sqrt(c + d*sin(e + f*x))),
        variable=x,
        num_steps=1,
        integral=2*sqrt(-cot(e + f*x)**2)*sqrt(g*sin(e + f*x))*sqrt((c*csc(e + f*x) + d)/(c + d))*tan(e + f*x)*elliptic_pi(2*a/(a + b), asin(sqrt(2)*sqrt(1 - csc(e + f*x))/2), 2*c/(c + d))/(f*(a + b)*sqrt(c + d*sin(e + f*x))),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(a + b*sin(e + f*x))*sqrt(c + d*sin(e + f*x))/sin(e + f*x),
        variable=x,
        num_steps=3,
        integral=-2*sqrt((-a*d + b*c)*(sin(e + f*x) + 1)/((a + b*sin(e + f*x))*(c - d)))*sqrt(-(1 - sin(e + f*x))*(-a*d + b*c)/((a + b*sin(e + f*x))*(c + d)))*(a + b*sin(e + f*x))*sqrt(c + d)*elliptic_pi(a*(c + d)/(c*(a + b)), asin(sqrt(a + b)*sqrt(c + d*sin(e + f*x))/(sqrt(a + b*sin(e + f*x))*sqrt(c + d))), (a - b)*(c + d)/((a + b)*(c - d)))*sec(e + f*x)/(f*sqrt(a + b)) + 2*sqrt((-a*d + b*c)*(sin(e + f*x) + 1)/((a + b*sin(e + f*x))*(c - d)))*sqrt(-(1 - sin(e + f*x))*(-a*d + b*c)/((a + b*sin(e + f*x))*(c + d)))*(a + b*sin(e + f*x))*sqrt(c + d)*elliptic_pi(b*(c + d)/(d*(a + b)), asin(sqrt(a + b)*sqrt(c + d*sin(e + f*x))/(sqrt(a + b*sin(e + f*x))*sqrt(c + d))), (a - b)*(c + d)/((a + b)*(c - d)))*sec(e + f*x)/(f*sqrt(a + b)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(a + b*sin(e + f*x))/(sqrt(c + d*sin(e + f*x))*sin(e + f*x)),
        variable=x,
        num_steps=1,
        integral=-2*sqrt((-a*d + b*c)*(sin(e + f*x) + 1)/((a + b*sin(e + f*x))*(c - d)))*sqrt(-(1 - sin(e + f*x))*(-a*d + b*c)/((a + b*sin(e + f*x))*(c + d)))*(a + b*sin(e + f*x))*sqrt(c + d)*elliptic_pi(a*(c + d)/(c*(a + b)), asin(sqrt(a + b)*sqrt(c + d*sin(e + f*x))/(sqrt(a + b*sin(e + f*x))*sqrt(c + d))), (a - b)*(c + d)/((a + b)*(c - d)))*sec(e + f*x)/(c*f*sqrt(a + b)),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(a + b*sin(e + f*x))*sqrt(c + d*sin(e + f*x))*sin(e + f*x)),
        variable=x,
        num_steps=3,
        integral=-2*b*sqrt((1 - sin(e + f*x))*(-a*d + b*c)/((a + b)*(c + d*sin(e + f*x))))*sqrt(-(-a*d + b*c)*(sin(e + f*x) + 1)/((a - b)*(c + d*sin(e + f*x))))*sqrt(a + b)*(c + d*sin(e + f*x))*elliptic_f(asin(sqrt(a + b*sin(e + f*x))*sqrt(c + d)/(sqrt(a + b)*sqrt(c + d*sin(e + f*x)))), (a + b)*(c - d)/((a - b)*(c + d)))*sec(e + f*x)/(a*f*sqrt(c + d)*(-a*d + b*c)) - 2*sqrt((-a*d + b*c)*(sin(e + f*x) + 1)/((a + b*sin(e + f*x))*(c - d)))*sqrt(-(1 - sin(e + f*x))*(-a*d + b*c)/((a + b*sin(e + f*x))*(c + d)))*(a + b*sin(e + f*x))*sqrt(c + d)*elliptic_pi(a*(c + d)/(c*(a + b)), asin(sqrt(a + b)*sqrt(c + d*sin(e + f*x))/(sqrt(a + b*sin(e + f*x))*sqrt(c + d))), (a - b)*(c + d)/((a + b)*(c - d)))*sec(e + f*x)/(a*c*f*sqrt(a + b)),
    ),
    RubiTestSuiteCase(
        integrand=(A + B*sin(e + f*x))**p*(a*sin(e + f*x) + a)**m*(-c*sin(e + f*x) + c)**n,
        variable=x,
        num_steps=4,
        integral=2**(n + sympy.S.Half)*(1 - sin(e + f*x))**(sympy.S.Half - n)*(A + B*sin(e + f*x))**p*(a*sin(e + f*x) + a)**(m + 1)*(-c*sin(e + f*x) + c)**n*appellf1(m + sympy.S.Half, -p, sympy.S.Half - n, m + sympy.S(3)/2, -B*(sin(e + f*x) + 1)/(A - B), sin(e + f*x)/2 + sympy.S.Half)*sec(e + f*x)/(a*f*((A + B*sin(e + f*x))/(A - B))**p*(2*m + 1)),
    ),
]
