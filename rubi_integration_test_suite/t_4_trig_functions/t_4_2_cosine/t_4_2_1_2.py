# -*- coding: utf-8 -*-
"""Generated from MathematicaSyntaxTestSuite.

Source: 4 Trig functions/4.2 Cosine/4.2.1.2 (g sin)^p (a+b cos)^m.m
"""

from sympy import *
import sympy

from rubi_integration_test_suite.base_test_objects import RubiTestSuiteCase

SOURCE_FILE = '4 Trig functions/4.2 Cosine/4.2.1.2 (g sin)^p (a+b cos)^m.m'

# Free symbols used by round-trippable string expressions.
x = symbols('x')

# Free symbols used by round-trippable string expressions.
a, b, c, d, e = symbols('a b c d e')

# Third tuple element: number of Rubi integration steps used.
TEST_CASES = [
    RubiTestSuiteCase(
        integrand=sin(x)**4/(a*cos(x) + a),
        variable=x,
        num_steps=3,
        integral=x/(2*a) - sin(x)**3/(3*a) - sin(x)*cos(x)/(2*a),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**3/(a*cos(x) + a),
        variable=x,
        num_steps=2,
        integral=cos(x)**2/(2*a) - cos(x)/a,
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**2/(a*cos(x) + a),
        variable=x,
        num_steps=2,
        integral=x/a - sin(x)/a,
    ),
    RubiTestSuiteCase(
        integrand=sin(x)/(a*cos(x) + a),
        variable=x,
        num_steps=2,
        integral=-log(cos(x) + 1)/a,
    ),
    RubiTestSuiteCase(
        integrand=1/(a*cos(x) + a),
        variable=x,
        num_steps=1,
        integral=sin(x)/(a*cos(x) + a),
    ),
    RubiTestSuiteCase(
        integrand=csc(x)/(a*cos(x) + a),
        variable=x,
        num_steps=4,
        integral=1/(2*a*cos(x) + 2*a) - atanh(cos(x))/(2*a),
    ),
    RubiTestSuiteCase(
        integrand=csc(x)**2/(a*cos(x) + a),
        variable=x,
        num_steps=3,
        integral=csc(x)/(3*a*cos(x) + 3*a) - 2*cot(x)/(3*a),
    ),
    RubiTestSuiteCase(
        integrand=csc(x)**3/(a*cos(x) + a),
        variable=x,
        num_steps=4,
        integral=a/(8*(a*cos(x) + a)**2) + 1/(4*a*cos(x) + 4*a) - 1/(-8*a*cos(x) + 8*a) - 3*atanh(cos(x))/(8*a),
    ),
    RubiTestSuiteCase(
        integrand=csc(x)**4/(a*cos(x) + a),
        variable=x,
        num_steps=3,
        integral=csc(x)**3/(5*a*cos(x) + 5*a) - 4*cot(x)**3/(15*a) - 4*cot(x)/(5*a),
    ),
    RubiTestSuiteCase(
        integrand=sin(2*x)/(cos(2*x) + 1),
        variable=x,
        num_steps=2,
        integral=-log(cos(x)),
        alternative_integral=-log(cos(2*x) + 1)/2,
    ),
    RubiTestSuiteCase(
        integrand=sin(2*x)/(1 - cos(2*x)),
        variable=x,
        num_steps=2,
        integral=log(sin(x)),
        alternative_integral=log(1 - cos(2*x))/2,
    ),
    RubiTestSuiteCase(
        integrand=sin(x)/(cos(x) + 1)**2,
        variable=x,
        num_steps=2,
        integral=1/(cos(x) + 1),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)/(1 - cos(x))**2,
        variable=x,
        num_steps=2,
        integral=-1/(1 - cos(x)),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**2/(cos(x) + 1)**2,
        variable=x,
        num_steps=2,
        integral=-x + 2*sin(x)/(cos(x) + 1),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**2/(1 - cos(x))**2,
        variable=x,
        num_steps=2,
        integral=-x - 2*sin(x)/(1 - cos(x)),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**3/(cos(x) + 1)**2,
        variable=x,
        num_steps=3,
        integral=-2*log(cos(x) + 1) + cos(x),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**3/(1 - cos(x))**2,
        variable=x,
        num_steps=3,
        integral=2*log(1 - cos(x)) + cos(x),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)/(cos(x) + 1)**3,
        variable=x,
        num_steps=2,
        integral=1/(2*(cos(x) + 1)**2),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)/(1 - cos(x))**3,
        variable=x,
        num_steps=2,
        integral=-1/(2*(1 - cos(x))**2),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**2/(cos(x) + 1)**3,
        variable=x,
        num_steps=1,
        integral=sin(x)**3/(3*(cos(x) + 1)**3),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**2/(1 - cos(x))**3,
        variable=x,
        num_steps=1,
        integral=-sin(x)**3/(3*(1 - cos(x))**3),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**3/(cos(x) + 1)**3,
        variable=x,
        num_steps=3,
        integral=log(cos(x) + 1) + 2/(cos(x) + 1),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**3/(1 - cos(x))**3,
        variable=x,
        num_steps=3,
        integral=-log(1 - cos(x)) - 2/(1 - cos(x)),
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**4/(a + b*cos(x)),
        variable=x,
        num_steps=5,
        integral=-a*x*(2*a**2 - 3*b**2)/(2*b**4) - sin(x)**3/(3*b) + (2*a**2 - a*b*cos(x) - 2*b**2)*sin(x)/(2*b**3) + 2*(a - b)**(sympy.S(3)/2)*(a + b)**(sympy.S(3)/2)*atan(sqrt(a - b)*tan(x/2)/sqrt(a + b))/b**4,
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**3/(a + b*cos(x)),
        variable=x,
        num_steps=3,
        integral=-a*cos(x)/b**2 + cos(x)**2/(2*b) + (a**2 - b**2)*log(a + b*cos(x))/b**3,
    ),
    RubiTestSuiteCase(
        integrand=sin(x)**2/(a + b*cos(x)),
        variable=x,
        num_steps=4,
        integral=a*x/b**2 - sin(x)/b - 2*sqrt(a - b)*sqrt(a + b)*atan(sqrt(a - b)*tan(x/2)/sqrt(a + b))/b**2,
    ),
    RubiTestSuiteCase(
        integrand=sin(x)/(a + b*cos(x)),
        variable=x,
        num_steps=2,
        integral=-log(a + b*cos(x))/b,
    ),
    RubiTestSuiteCase(
        integrand=1/(a + b*cos(x)),
        variable=x,
        num_steps=2,
        integral=2*atan(sqrt(a - b)*tan(x/2)/sqrt(a + b))/(sqrt(a - b)*sqrt(a + b)),
    ),
    RubiTestSuiteCase(
        integrand=csc(x)/(a + b*cos(x)),
        variable=x,
        num_steps=6,
        integral=b*log(a + b*cos(x))/(a**2 - b**2) + log(1 - cos(x))/(2*a + 2*b) - log(cos(x) + 1)/(2*a - 2*b),
    ),
    RubiTestSuiteCase(
        integrand=csc(x)**2/(a + b*cos(x)),
        variable=x,
        num_steps=4,
        integral=-2*b**2*atan(sqrt(a - b)*tan(x/2)/sqrt(a + b))/((a - b)**(sympy.S(3)/2)*(a + b)**(sympy.S(3)/2)) + (-a*cos(x) + b)*csc(x)/(a**2 - b**2),
    ),
    RubiTestSuiteCase(
        integrand=csc(x)**3/(a + b*cos(x)),
        variable=x,
        num_steps=4,
        integral=-b**3*log(a + b*cos(x))/(a**2 - b**2)**2 - (a - 2*b)*log(cos(x) + 1)/(4*(a - b)**2) + (-a*cos(x) + b)*csc(x)**2/(2*a**2 - 2*b**2) + (a + 2*b)*log(1 - cos(x))/(4*(a + b)**2),
    ),
    RubiTestSuiteCase(
        integrand=csc(x)**4/(a + b*cos(x)),
        variable=x,
        num_steps=5,
        integral=2*b**4*atan(sqrt(a - b)*tan(x/2)/sqrt(a + b))/((a - b)**(sympy.S(5)/2)*(a + b)**(sympy.S(5)/2)) + (-a*cos(x) + b)*csc(x)**3/(3*a**2 - 3*b**2) - (a*(2*a**2 - 5*b**2)*cos(x) + 3*b**3)*csc(x)/(3*(a**2 - b**2)**2),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(7)/2)*(a + b*cos(c + d*x)),
        variable=x,
        num_steps=5,
        integral=10*a*e**4*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(21*d*sqrt(e*sin(c + d*x))) - 10*a*e**3*sqrt(e*sin(c + d*x))*cos(c + d*x)/(21*d) - 2*a*e*(e*sin(c + d*x))**(sympy.S(5)/2)*cos(c + d*x)/(7*d) + 2*b*(e*sin(c + d*x))**(sympy.S(9)/2)/(9*d*e),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(5)/2)*(a + b*cos(c + d*x)),
        variable=x,
        num_steps=4,
        integral=6*a*e**2*sqrt(e*sin(c + d*x))*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(5*d*sqrt(sin(c + d*x))) - 2*a*e*(e*sin(c + d*x))**(sympy.S(3)/2)*cos(c + d*x)/(5*d) + 2*b*(e*sin(c + d*x))**(sympy.S(7)/2)/(7*d*e),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x)),
        variable=x,
        num_steps=4,
        integral=2*a*e**2*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(3*d*sqrt(e*sin(c + d*x))) - 2*a*e*sqrt(e*sin(c + d*x))*cos(c + d*x)/(3*d) + 2*b*(e*sin(c + d*x))**(sympy.S(5)/2)/(5*d*e),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x)),
        variable=x,
        num_steps=3,
        integral=2*a*sqrt(e*sin(c + d*x))*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(d*sqrt(sin(c + d*x))) + 2*b*(e*sin(c + d*x))**(sympy.S(3)/2)/(3*d*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))/sqrt(e*sin(c + d*x)),
        variable=x,
        num_steps=3,
        integral=2*a*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(d*sqrt(e*sin(c + d*x))) + 2*b*sqrt(e*sin(c + d*x))/(d*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))/(e*sin(c + d*x))**(sympy.S(3)/2),
        variable=x,
        num_steps=4,
        integral=-2*a*cos(c + d*x)/(d*e*sqrt(e*sin(c + d*x))) - 2*a*sqrt(e*sin(c + d*x))*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(d*e**2*sqrt(sin(c + d*x))) - 2*b/(d*e*sqrt(e*sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))/(e*sin(c + d*x))**(sympy.S(5)/2),
        variable=x,
        num_steps=4,
        integral=-2*a*cos(c + d*x)/(3*d*e*(e*sin(c + d*x))**(sympy.S(3)/2)) + 2*a*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(3*d*e**2*sqrt(e*sin(c + d*x))) - 2*b/(3*d*e*(e*sin(c + d*x))**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))/(e*sin(c + d*x))**(sympy.S(7)/2),
        variable=x,
        num_steps=5,
        integral=-2*a*cos(c + d*x)/(5*d*e*(e*sin(c + d*x))**(sympy.S(5)/2)) - 6*a*cos(c + d*x)/(5*d*e**3*sqrt(e*sin(c + d*x))) - 6*a*sqrt(e*sin(c + d*x))*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(5*d*e**4*sqrt(sin(c + d*x))) - 2*b/(5*d*e*(e*sin(c + d*x))**(sympy.S(5)/2)),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(7)/2)*(a + b*cos(c + d*x))**2,
        variable=x,
        num_steps=6,
        integral=26*a*b*(e*sin(c + d*x))**(sympy.S(9)/2)/(99*d*e) + 2*b*(e*sin(c + d*x))**(sympy.S(9)/2)*(a + b*cos(c + d*x))/(11*d*e) + e**4*(110*a**2 + 20*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(231*d*sqrt(e*sin(c + d*x))) - e**3*sqrt(e*sin(c + d*x))*(110*a**2 + 20*b**2)*cos(c + d*x)/(231*d) - e*(e*sin(c + d*x))**(sympy.S(5)/2)*(22*a**2 + 4*b**2)*cos(c + d*x)/(77*d),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(5)/2)*(a + b*cos(c + d*x))**2,
        variable=x,
        num_steps=5,
        integral=22*a*b*(e*sin(c + d*x))**(sympy.S(7)/2)/(63*d*e) + 2*b*(e*sin(c + d*x))**(sympy.S(7)/2)*(a + b*cos(c + d*x))/(9*d*e) + e**2*sqrt(e*sin(c + d*x))*(18*a**2 + 4*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(15*d*sqrt(sin(c + d*x))) - e*(e*sin(c + d*x))**(sympy.S(3)/2)*(18*a**2 + 4*b**2)*cos(c + d*x)/(45*d),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x))**2,
        variable=x,
        num_steps=5,
        integral=18*a*b*(e*sin(c + d*x))**(sympy.S(5)/2)/(35*d*e) + 2*b*(e*sin(c + d*x))**(sympy.S(5)/2)*(a + b*cos(c + d*x))/(7*d*e) + e**2*(14*a**2 + 4*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(21*d*sqrt(e*sin(c + d*x))) - e*sqrt(e*sin(c + d*x))*(14*a**2 + 4*b**2)*cos(c + d*x)/(21*d),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x))**2,
        variable=x,
        num_steps=4,
        integral=14*a*b*(e*sin(c + d*x))**(sympy.S(3)/2)/(15*d*e) + 2*b*(e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x))/(5*d*e) + sqrt(e*sin(c + d*x))*(10*a**2 + 4*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(5*d*sqrt(sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))**2/sqrt(e*sin(c + d*x)),
        variable=x,
        num_steps=4,
        integral=10*a*b*sqrt(e*sin(c + d*x))/(3*d*e) + 2*b*sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x))/(3*d*e) + (6*a**2 + 4*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(3*d*sqrt(e*sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))**2/(e*sin(c + d*x))**(sympy.S(3)/2),
        variable=x,
        num_steps=4,
        integral=-2*a*b*(e*sin(c + d*x))**(sympy.S(3)/2)/(d*e**3) + (a + b*cos(c + d*x))*(-2*a*cos(c + d*x) - 2*b)/(d*e*sqrt(e*sin(c + d*x))) - sqrt(e*sin(c + d*x))*(2*a**2 + 4*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(d*e**2*sqrt(sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))**2/(e*sin(c + d*x))**(sympy.S(5)/2),
        variable=x,
        num_steps=4,
        integral=-2*a*b*sqrt(e*sin(c + d*x))/(3*d*e**3) + (a + b*cos(c + d*x))*(-2*a*cos(c + d*x) - 2*b)/(3*d*e*(e*sin(c + d*x))**(sympy.S(3)/2)) + (2*a**2 - 4*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(3*d*e**2*sqrt(e*sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))**2/(e*sin(c + d*x))**(sympy.S(7)/2),
        variable=x,
        num_steps=5,
        integral=-2*a*b/(5*d*e**3*sqrt(e*sin(c + d*x))) + (a + b*cos(c + d*x))*(-2*a*cos(c + d*x) - 2*b)/(5*d*e*(e*sin(c + d*x))**(sympy.S(5)/2)) - (6*a**2 - 4*b**2)*cos(c + d*x)/(5*d*e**3*sqrt(e*sin(c + d*x))) - sqrt(e*sin(c + d*x))*(6*a**2 - 4*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(5*d*e**4*sqrt(sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(7)/2)*(a + b*cos(c + d*x))**3,
        variable=x,
        num_steps=7,
        integral=34*a*b*(e*sin(c + d*x))**(sympy.S(9)/2)*(a + b*cos(c + d*x))/(143*d*e) + 10*a*e**4*(11*a**2 + 6*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(231*d*sqrt(e*sin(c + d*x))) - 10*a*e**3*sqrt(e*sin(c + d*x))*(11*a**2 + 6*b**2)*cos(c + d*x)/(231*d) - 2*a*e*(e*sin(c + d*x))**(sympy.S(5)/2)*(11*a**2 + 6*b**2)*cos(c + d*x)/(77*d) + 2*b*(e*sin(c + d*x))**(sympy.S(9)/2)*(a + b*cos(c + d*x))**2/(13*d*e) + 2*b*(e*sin(c + d*x))**(sympy.S(9)/2)*(177*a**2 + 44*b**2)/(1287*d*e),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(5)/2)*(a + b*cos(c + d*x))**3,
        variable=x,
        num_steps=6,
        integral=10*a*b*(e*sin(c + d*x))**(sympy.S(7)/2)*(a + b*cos(c + d*x))/(33*d*e) + 2*a*e**2*sqrt(e*sin(c + d*x))*(3*a**2 + 2*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(5*d*sqrt(sin(c + d*x))) - 2*a*e*(e*sin(c + d*x))**(sympy.S(3)/2)*(3*a**2 + 2*b**2)*cos(c + d*x)/(15*d) + 2*b*(e*sin(c + d*x))**(sympy.S(7)/2)*(a + b*cos(c + d*x))**2/(11*d*e) + 2*b*(e*sin(c + d*x))**(sympy.S(7)/2)*(43*a**2 + 12*b**2)/(231*d*e),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x))**3,
        variable=x,
        num_steps=6,
        integral=26*a*b*(e*sin(c + d*x))**(sympy.S(5)/2)*(a + b*cos(c + d*x))/(63*d*e) + 2*a*e**2*(7*a**2 + 6*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(21*d*sqrt(e*sin(c + d*x))) - 2*a*e*sqrt(e*sin(c + d*x))*(7*a**2 + 6*b**2)*cos(c + d*x)/(21*d) + 2*b*(e*sin(c + d*x))**(sympy.S(5)/2)*(a + b*cos(c + d*x))**2/(9*d*e) + 2*b*(e*sin(c + d*x))**(sympy.S(5)/2)*(89*a**2 + 28*b**2)/(315*d*e),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x))**3,
        variable=x,
        num_steps=5,
        integral=22*a*b*(e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x))/(35*d*e) + 2*a*sqrt(e*sin(c + d*x))*(5*a**2 + 6*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(5*d*sqrt(sin(c + d*x))) + 2*b*(e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x))**2/(7*d*e) + 2*b*(e*sin(c + d*x))**(sympy.S(3)/2)*(57*a**2 + 20*b**2)/(105*d*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))**3/sqrt(e*sin(c + d*x)),
        variable=x,
        num_steps=5,
        integral=6*a*b*sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x))/(5*d*e) + 2*a*(a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(d*sqrt(e*sin(c + d*x))) + 2*b*sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x))**2/(5*d*e) + 2*b*sqrt(e*sin(c + d*x))*(11*a**2 + 4*b**2)/(5*d*e),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))**3/(e*sin(c + d*x))**(sympy.S(3)/2),
        variable=x,
        num_steps=5,
        integral=-2*a*b*(e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x))/(d*e**3) - 2*a*sqrt(e*sin(c + d*x))*(a**2 + 6*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(d*e**2*sqrt(sin(c + d*x))) - 2*b*(e*sin(c + d*x))**(sympy.S(3)/2)*(3*a**2 + 4*b**2)/(3*d*e**3) - (a + b*cos(c + d*x))**2*(2*a*cos(c + d*x) + 2*b)/(d*e*sqrt(e*sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))**3/(e*sin(c + d*x))**(sympy.S(5)/2),
        variable=x,
        num_steps=5,
        integral=-2*a*b*sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x))/(3*d*e**3) + 2*a*(a**2 - 6*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(3*d*e**2*sqrt(e*sin(c + d*x))) - 2*b*sqrt(e*sin(c + d*x))*(a**2 + 4*b**2)/(3*d*e**3) - (a + b*cos(c + d*x))**2*(2*a*cos(c + d*x) + 2*b)/(3*d*e*(e*sin(c + d*x))**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))**3/(e*sin(c + d*x))**(sympy.S(7)/2),
        variable=x,
        num_steps=5,
        integral=-6*a*sqrt(e*sin(c + d*x))*(a**2 - 2*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(5*d*e**4*sqrt(sin(c + d*x))) - 2*b*(e*sin(c + d*x))**(sympy.S(3)/2)*(3*a**2 - 4*b**2)/(5*d*e**5) - (a + b*cos(c + d*x))**2*(2*a*cos(c + d*x) + 2*b)/(5*d*e*(e*sin(c + d*x))**(sympy.S(5)/2)) + (2*a + 2*b*cos(c + d*x))*(a*b - (3*a**2 - 4*b**2)*cos(c + d*x))/(5*d*e**3*sqrt(e*sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(a + b*cos(c + d*x))**3/(e*sin(c + d*x))**(sympy.S(9)/2),
        variable=x,
        num_steps=5,
        integral=2*a*(5*a**2 - 6*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(21*d*e**4*sqrt(e*sin(c + d*x))) - 2*b*sqrt(e*sin(c + d*x))*(5*a**2 - 4*b**2)/(21*d*e**5) - (a + b*cos(c + d*x))**2*(2*a*cos(c + d*x) + 2*b)/(7*d*e*(e*sin(c + d*x))**(sympy.S(7)/2)) - (2*a + 2*b*cos(c + d*x))*(a*b + (5*a**2 - 4*b**2)*cos(c + d*x))/(21*d*e**3*(e*sin(c + d*x))**(sympy.S(3)/2)),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(11)/2)/(a + b*cos(c + d*x)),
        variable=x,
        num_steps=15,
        integral=-a*e**6*(a**2 - b**2)**3*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(b**6*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b + sqrt(-a**2 + b**2)))) - a*e**6*(a**2 - b**2)**3*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(b**6*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b - sqrt(-a**2 + b**2)))) + 2*a*e**6*(21*a**4 - 49*a**2*b**2 + 33*b**4)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(21*b**6*d*sqrt(e*sin(c + d*x))) - 2*e*(e*sin(c + d*x))**(sympy.S(9)/2)/(9*b*d) + 2*e**3*(e*sin(c + d*x))**(sympy.S(5)/2)*(7*a**2 - 5*a*b*cos(c + d*x) - 7*b**2)/(35*b**3*d) - 2*e**5*sqrt(e*sin(c + d*x))*(-a*b*(7*a**2 - 12*b**2)*cos(c + d*x) + 21*(a**2 - b**2)**2)/(21*b**5*d) + e**(sympy.S(11)/2)*(-a**2 + b**2)**(sympy.S(9)/4)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(b**(sympy.S(11)/2)*d) + e**(sympy.S(11)/2)*(-a**2 + b**2)**(sympy.S(9)/4)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(b**(sympy.S(11)/2)*d),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(9)/2)/(a + b*cos(c + d*x)),
        variable=x,
        num_steps=14,
        integral=-2*a*e**4*sqrt(e*sin(c + d*x))*(5*a**2 - 8*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(5*b**4*d*sqrt(sin(c + d*x))) + a*e**5*(a**2 - b**2)**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(b**5*d*sqrt(e*sin(c + d*x))*(b + sqrt(-a**2 + b**2))) + a*e**5*(a**2 - b**2)**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(b**5*d*sqrt(e*sin(c + d*x))*(b - sqrt(-a**2 + b**2))) - 2*e*(e*sin(c + d*x))**(sympy.S(7)/2)/(7*b*d) + 2*e**3*(e*sin(c + d*x))**(sympy.S(3)/2)*(5*a**2 - 3*a*b*cos(c + d*x) - 5*b**2)/(15*b**3*d) - e**(sympy.S(9)/2)*(-a**2 + b**2)**(sympy.S(7)/4)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(b**(sympy.S(9)/2)*d) + e**(sympy.S(9)/2)*(-a**2 + b**2)**(sympy.S(7)/4)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(b**(sympy.S(9)/2)*d),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(7)/2)/(a + b*cos(c + d*x)),
        variable=x,
        num_steps=14,
        integral=a*e**4*(a**2 - b**2)**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(b**4*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b + sqrt(-a**2 + b**2)))) + a*e**4*(a**2 - b**2)**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(b**4*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b - sqrt(-a**2 + b**2)))) - 2*a*e**4*(3*a**2 - 4*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(3*b**4*d*sqrt(e*sin(c + d*x))) - 2*e*(e*sin(c + d*x))**(sympy.S(5)/2)/(5*b*d) + 2*e**3*sqrt(e*sin(c + d*x))*(3*a**2 - a*b*cos(c + d*x) - 3*b**2)/(3*b**3*d) + e**(sympy.S(7)/2)*(-a**2 + b**2)**(sympy.S(5)/4)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(b**(sympy.S(7)/2)*d) + e**(sympy.S(7)/2)*(-a**2 + b**2)**(sympy.S(5)/4)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(b**(sympy.S(7)/2)*d),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(5)/2)/(a + b*cos(c + d*x)),
        variable=x,
        num_steps=13,
        integral=2*a*e**2*sqrt(e*sin(c + d*x))*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(b**2*d*sqrt(sin(c + d*x))) - a*e**3*(a**2 - b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(b**3*d*sqrt(e*sin(c + d*x))*(b + sqrt(-a**2 + b**2))) - a*e**3*(a**2 - b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(b**3*d*sqrt(e*sin(c + d*x))*(b - sqrt(-a**2 + b**2))) - 2*e*(e*sin(c + d*x))**(sympy.S(3)/2)/(3*b*d) - e**(sympy.S(5)/2)*(-a**2 + b**2)**(sympy.S(3)/4)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(b**(sympy.S(5)/2)*d) + e**(sympy.S(5)/2)*(-a**2 + b**2)**(sympy.S(3)/4)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(b**(sympy.S(5)/2)*d),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(3)/2)/(a + b*cos(c + d*x)),
        variable=x,
        num_steps=13,
        integral=-a*e**2*(a**2 - b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(b**2*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b + sqrt(-a**2 + b**2)))) - a*e**2*(a**2 - b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(b**2*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b - sqrt(-a**2 + b**2)))) + 2*a*e**2*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(b**2*d*sqrt(e*sin(c + d*x))) - 2*e*sqrt(e*sin(c + d*x))/(b*d) + e**(sympy.S(3)/2)*(-a**2 + b**2)**(sympy.S(1)/4)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(b**(sympy.S(3)/2)*d) + e**(sympy.S(3)/2)*(-a**2 + b**2)**(sympy.S(1)/4)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(b**(sympy.S(3)/2)*d),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(e*sin(c + d*x))/(a + b*cos(c + d*x)),
        variable=x,
        num_steps=9,
        integral=a*e*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(b*d*sqrt(e*sin(c + d*x))*(b + sqrt(-a**2 + b**2))) + a*e*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(b*d*sqrt(e*sin(c + d*x))*(b - sqrt(-a**2 + b**2))) - sqrt(e)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(sqrt(b)*d*(-a**2 + b**2)**(sympy.S(1)/4)) + sqrt(e)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(sqrt(b)*d*(-a**2 + b**2)**(sympy.S(1)/4)),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x))),
        variable=x,
        num_steps=9,
        integral=a*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(d*sqrt(e*sin(c + d*x))*(a**2 - b*(b + sqrt(-a**2 + b**2)))) + a*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(d*sqrt(e*sin(c + d*x))*(a**2 - b*(b - sqrt(-a**2 + b**2)))) + sqrt(b)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(d*sqrt(e)*(-a**2 + b**2)**(sympy.S(3)/4)) + sqrt(b)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(d*sqrt(e)*(-a**2 + b**2)**(sympy.S(3)/4)),
    ),
    RubiTestSuiteCase(
        integrand=1/((e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x))),
        variable=x,
        num_steps=13,
        integral=-a*b*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(d*e*sqrt(e*sin(c + d*x))*(a**2 - b**2)*(b + sqrt(-a**2 + b**2))) - a*b*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(d*e*sqrt(e*sin(c + d*x))*(a**2 - b**2)*(b - sqrt(-a**2 + b**2))) - 2*a*sqrt(e*sin(c + d*x))*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(d*e**2*(a**2 - b**2)*sqrt(sin(c + d*x))) - b**(sympy.S(3)/2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(d*e**(sympy.S(3)/2)*(-a**2 + b**2)**(sympy.S(5)/4)) + b**(sympy.S(3)/2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(d*e**(sympy.S(3)/2)*(-a**2 + b**2)**(sympy.S(5)/4)) + (-2*a*cos(c + d*x) + 2*b)/(d*e*sqrt(e*sin(c + d*x))*(a**2 - b**2)),
    ),
    RubiTestSuiteCase(
        integrand=1/((e*sin(c + d*x))**(sympy.S(5)/2)*(a + b*cos(c + d*x))),
        variable=x,
        num_steps=13,
        integral=-a*b**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(d*e**2*sqrt(e*sin(c + d*x))*(a**2 - b**2)*(a**2 - b*(b + sqrt(-a**2 + b**2)))) - a*b**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(d*e**2*sqrt(e*sin(c + d*x))*(a**2 - b**2)*(a**2 - b*(b - sqrt(-a**2 + b**2)))) + 2*a*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(d*e**2*sqrt(e*sin(c + d*x))*(3*a**2 - 3*b**2)) + b**(sympy.S(5)/2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(d*e**(sympy.S(5)/2)*(-a**2 + b**2)**(sympy.S(7)/4)) + b**(sympy.S(5)/2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(d*e**(sympy.S(5)/2)*(-a**2 + b**2)**(sympy.S(7)/4)) + (-2*a*cos(c + d*x) + 2*b)/(d*e*(e*sin(c + d*x))**(sympy.S(3)/2)*(3*a**2 - 3*b**2)),
    ),
    RubiTestSuiteCase(
        integrand=1/((e*sin(c + d*x))**(sympy.S(7)/2)*(a + b*cos(c + d*x))),
        variable=x,
        num_steps=14,
        integral=a*b**3*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(d*e**3*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2*(b + sqrt(-a**2 + b**2))) + a*b**3*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(d*e**3*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2*(b - sqrt(-a**2 + b**2))) - 2*a*sqrt(e*sin(c + d*x))*(3*a**2 - 8*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(5*d*e**4*(a**2 - b**2)**2*sqrt(sin(c + d*x))) - b**(sympy.S(7)/2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(d*e**(sympy.S(7)/2)*(-a**2 + b**2)**(sympy.S(9)/4)) + b**(sympy.S(7)/2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(d*e**(sympy.S(7)/2)*(-a**2 + b**2)**(sympy.S(9)/4)) + (-2*a*cos(c + d*x) + 2*b)/(d*e*(e*sin(c + d*x))**(sympy.S(5)/2)*(5*a**2 - 5*b**2)) - (2*a*(3*a**2 - 8*b**2)*cos(c + d*x) + 10*b**3)/(5*d*e**3*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(11)/2)/(a + b*cos(c + d*x))**2,
        variable=x,
        num_steps=15,
        integral=9*a**2*e**6*(a**2 - b**2)**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*b**6*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b + sqrt(-a**2 + b**2)))) + 9*a**2*e**6*(a**2 - b**2)**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*b**6*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b - sqrt(-a**2 + b**2)))) + 9*a*e**(sympy.S(11)/2)*(-a**2 + b**2)**(sympy.S(5)/4)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*b**(sympy.S(11)/2)*d) + 9*a*e**(sympy.S(11)/2)*(-a**2 + b**2)**(sympy.S(5)/4)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*b**(sympy.S(11)/2)*d) + e*(e*sin(c + d*x))**(sympy.S(9)/2)/(b*d*(a + b*cos(c + d*x))) - 9*e**3*(e*sin(c + d*x))**(sympy.S(5)/2)*(7*a - 5*b*cos(c + d*x))/(35*b**3*d) + 3*e**5*sqrt(e*sin(c + d*x))*(21*a*(a**2 - b**2) - b*(7*a**2 - 5*b**2)*cos(c + d*x))/(7*b**5*d) - e**6*(63*a**4 - 84*a**2*b**2 + 15*b**4)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(7*b**6*d*sqrt(e*sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(9)/2)/(a + b*cos(c + d*x))**2,
        variable=x,
        num_steps=14,
        integral=-7*a**2*e**5*(a**2 - b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*b**5*d*sqrt(e*sin(c + d*x))*(b + sqrt(-a**2 + b**2))) - 7*a**2*e**5*(a**2 - b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*b**5*d*sqrt(e*sin(c + d*x))*(b - sqrt(-a**2 + b**2))) - 7*a*e**(sympy.S(9)/2)*(-a**2 + b**2)**(sympy.S(3)/4)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*b**(sympy.S(9)/2)*d) + 7*a*e**(sympy.S(9)/2)*(-a**2 + b**2)**(sympy.S(3)/4)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*b**(sympy.S(9)/2)*d) + e*(e*sin(c + d*x))**(sympy.S(7)/2)/(b*d*(a + b*cos(c + d*x))) - 7*e**3*(e*sin(c + d*x))**(sympy.S(3)/2)*(5*a - 3*b*cos(c + d*x))/(15*b**3*d) + e**4*sqrt(e*sin(c + d*x))*(35*a**2 - 21*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(5*b**4*d*sqrt(sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(7)/2)/(a + b*cos(c + d*x))**2,
        variable=x,
        num_steps=14,
        integral=-5*a**2*e**4*(a**2 - b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*b**4*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b + sqrt(-a**2 + b**2)))) - 5*a**2*e**4*(a**2 - b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*b**4*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b - sqrt(-a**2 + b**2)))) + 5*a*e**(sympy.S(7)/2)*(-a**2 + b**2)**(sympy.S(1)/4)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*b**(sympy.S(7)/2)*d) + 5*a*e**(sympy.S(7)/2)*(-a**2 + b**2)**(sympy.S(1)/4)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*b**(sympy.S(7)/2)*d) + e*(e*sin(c + d*x))**(sympy.S(5)/2)/(b*d*(a + b*cos(c + d*x))) - 5*e**3*sqrt(e*sin(c + d*x))*(3*a - b*cos(c + d*x))/(3*b**3*d) + e**4*(15*a**2 - 5*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(3*b**4*d*sqrt(e*sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(5)/2)/(a + b*cos(c + d*x))**2,
        variable=x,
        num_steps=13,
        integral=3*a**2*e**3*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*b**3*d*sqrt(e*sin(c + d*x))*(b + sqrt(-a**2 + b**2))) + 3*a**2*e**3*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*b**3*d*sqrt(e*sin(c + d*x))*(b - sqrt(-a**2 + b**2))) - 3*a*e**(sympy.S(5)/2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*b**(sympy.S(5)/2)*d*(-a**2 + b**2)**(sympy.S(1)/4)) + 3*a*e**(sympy.S(5)/2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*b**(sympy.S(5)/2)*d*(-a**2 + b**2)**(sympy.S(1)/4)) + e*(e*sin(c + d*x))**(sympy.S(3)/2)/(b*d*(a + b*cos(c + d*x))) - 3*e**2*sqrt(e*sin(c + d*x))*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(b**2*d*sqrt(sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(3)/2)/(a + b*cos(c + d*x))**2,
        variable=x,
        num_steps=13,
        integral=a**2*e**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*b**2*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b + sqrt(-a**2 + b**2)))) + a**2*e**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*b**2*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b - sqrt(-a**2 + b**2)))) + a*e**(sympy.S(3)/2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*b**(sympy.S(3)/2)*d*(-a**2 + b**2)**(sympy.S(3)/4)) + a*e**(sympy.S(3)/2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*b**(sympy.S(3)/2)*d*(-a**2 + b**2)**(sympy.S(3)/4)) + e*sqrt(e*sin(c + d*x))/(b*d*(a + b*cos(c + d*x))) - e**2*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(b**2*d*sqrt(e*sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(e*sin(c + d*x))/(a + b*cos(c + d*x))**2,
        variable=x,
        num_steps=13,
        integral=a**2*e*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*b*d*sqrt(e*sin(c + d*x))*(a**2 - b**2)*(b + sqrt(-a**2 + b**2))) + a**2*e*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*b*d*sqrt(e*sin(c + d*x))*(a**2 - b**2)*(b - sqrt(-a**2 + b**2))) + a*sqrt(e)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*sqrt(b)*d*(-a**2 + b**2)**(sympy.S(5)/4)) - a*sqrt(e)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*sqrt(b)*d*(-a**2 + b**2)**(sympy.S(5)/4)) - b*(e*sin(c + d*x))**(sympy.S(3)/2)/(d*e*(a + b*cos(c + d*x))*(a**2 - b**2)) + sqrt(e*sin(c + d*x))*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(d*(a**2 - b**2)*sqrt(sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x))**2),
        variable=x,
        num_steps=13,
        integral=3*a**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(d*sqrt(e*sin(c + d*x))*(a**2 - b*(b + sqrt(-a**2 + b**2)))*(2*a**2 - 2*b**2)) + 3*a**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(d*sqrt(e*sin(c + d*x))*(a**2 - b*(b - sqrt(-a**2 + b**2)))*(2*a**2 - 2*b**2)) - 3*a*sqrt(b)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*d*sqrt(e)*(-a**2 + b**2)**(sympy.S(7)/4)) - 3*a*sqrt(b)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*d*sqrt(e)*(-a**2 + b**2)**(sympy.S(7)/4)) - b*sqrt(e*sin(c + d*x))/(d*e*(a + b*cos(c + d*x))*(a**2 - b**2)) - sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(d*sqrt(e*sin(c + d*x))*(a**2 - b**2)),
    ),
    RubiTestSuiteCase(
        integrand=1/((e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x))**2),
        variable=x,
        num_steps=14,
        integral=-5*a**2*b*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*d*e*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2*(b + sqrt(-a**2 + b**2))) - 5*a**2*b*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*d*e*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2*(b - sqrt(-a**2 + b**2))) + 5*a*b**(sympy.S(3)/2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*d*e**(sympy.S(3)/2)*(-a**2 + b**2)**(sympy.S(9)/4)) - 5*a*b**(sympy.S(3)/2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*d*e**(sympy.S(3)/2)*(-a**2 + b**2)**(sympy.S(9)/4)) - b/(d*e*sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x))*(a**2 - b**2)) + (5*a*b - (2*a**2 + 3*b**2)*cos(c + d*x))/(d*e*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2) - sqrt(e*sin(c + d*x))*(2*a**2 + 3*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(d*e**2*(a**2 - b**2)**2*sqrt(sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=1/((e*sin(c + d*x))**(sympy.S(5)/2)*(a + b*cos(c + d*x))**2),
        variable=x,
        num_steps=14,
        integral=-7*a**2*b**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*d*e**2*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2*(a**2 - b*(b + sqrt(-a**2 + b**2)))) - 7*a**2*b**2*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*d*e**2*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2*(a**2 - b*(b - sqrt(-a**2 + b**2)))) - 7*a*b**(sympy.S(5)/2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*d*e**(sympy.S(5)/2)*(-a**2 + b**2)**(sympy.S(11)/4)) - 7*a*b**(sympy.S(5)/2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*d*e**(sympy.S(5)/2)*(-a**2 + b**2)**(sympy.S(11)/4)) - b/(d*e*(e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x))*(a**2 - b**2)) + (7*a*b - (2*a**2 + 5*b**2)*cos(c + d*x))/(3*d*e*(e*sin(c + d*x))**(sympy.S(3)/2)*(a**2 - b**2)**2) + (2*a**2 + 5*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(3*d*e**2*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2),
    ),
    RubiTestSuiteCase(
        integrand=1/((e*sin(c + d*x))**(sympy.S(7)/2)*(a + b*cos(c + d*x))**2),
        variable=x,
        num_steps=15,
        integral=9*a**2*b**3*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*d*e**3*sqrt(e*sin(c + d*x))*(a**2 - b**2)**3*(b + sqrt(-a**2 + b**2))) + 9*a**2*b**3*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(2*d*e**3*sqrt(e*sin(c + d*x))*(a**2 - b**2)**3*(b - sqrt(-a**2 + b**2))) + 9*a*b**(sympy.S(7)/2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*d*e**(sympy.S(7)/2)*(-a**2 + b**2)**(sympy.S(13)/4)) - 9*a*b**(sympy.S(7)/2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(2*d*e**(sympy.S(7)/2)*(-a**2 + b**2)**(sympy.S(13)/4)) - b/(d*e*(e*sin(c + d*x))**(sympy.S(5)/2)*(a + b*cos(c + d*x))*(a**2 - b**2)) + (9*a*b - (2*a**2 + 7*b**2)*cos(c + d*x))/(5*d*e*(e*sin(c + d*x))**(sympy.S(5)/2)*(a**2 - b**2)**2) - (45*a*b**3 + 3*(2*a**4 - 10*a**2*b**2 - 7*b**4)*cos(c + d*x))/(5*d*e**3*sqrt(e*sin(c + d*x))*(a**2 - b**2)**3) - sqrt(e*sin(c + d*x))*(6*a**4 - 30*a**2*b**2 - 21*b**4)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(5*d*e**4*(a**2 - b**2)**3*sqrt(sin(c + d*x))),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(13)/2)/(a + b*cos(c + d*x))**3,
        variable=x,
        num_steps=15,
        integral=11*a*e**6*sqrt(e*sin(c + d*x))*(45*a**2 - 37*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(20*b**6*d*sqrt(sin(c + d*x))) - 11*a*e**7*(9*a**4 - 11*a**2*b**2 + 2*b**4)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b**7*d*sqrt(e*sin(c + d*x))*(b + sqrt(-a**2 + b**2))) - 11*a*e**7*(9*a**4 - 11*a**2*b**2 + 2*b**4)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b**7*d*sqrt(e*sin(c + d*x))*(b - sqrt(-a**2 + b**2))) + e*(e*sin(c + d*x))**(sympy.S(11)/2)/(2*b*d*(a + b*cos(c + d*x))**2) + 11*e**3*(e*sin(c + d*x))**(sympy.S(7)/2)*(9*a + 2*b*cos(c + d*x))/(28*b**3*d*(a + b*cos(c + d*x))) - 11*e**5*(e*sin(c + d*x))**(sympy.S(3)/2)*(45*a**2 - 27*a*b*cos(c + d*x) - 10*b**2)/(60*b**5*d) + e**(sympy.S(13)/2)*(99*a**4 - 121*a**2*b**2 + 22*b**4)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*b**(sympy.S(13)/2)*d*(-a**2 + b**2)**(sympy.S(1)/4)) - e**(sympy.S(13)/2)*(99*a**4 - 121*a**2*b**2 + 22*b**4)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*b**(sympy.S(13)/2)*d*(-a**2 + b**2)**(sympy.S(1)/4)),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(11)/2)/(a + b*cos(c + d*x))**3,
        variable=x,
        num_steps=15,
        integral=3*a*e**6*(21*a**2 - 13*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(4*b**6*d*sqrt(e*sin(c + d*x))) - 9*a*e**6*(7*a**4 - 9*a**2*b**2 + 2*b**4)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b**6*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b + sqrt(-a**2 + b**2)))) - 9*a*e**6*(7*a**4 - 9*a**2*b**2 + 2*b**4)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b**6*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b - sqrt(-a**2 + b**2)))) + e*(e*sin(c + d*x))**(sympy.S(9)/2)/(2*b*d*(a + b*cos(c + d*x))**2) + 9*e**3*(e*sin(c + d*x))**(sympy.S(5)/2)*(7*a + 2*b*cos(c + d*x))/(20*b**3*d*(a + b*cos(c + d*x))) - 3*e**5*sqrt(e*sin(c + d*x))*(21*a**2 - 7*a*b*cos(c + d*x) - 6*b**2)/(4*b**5*d) + e**(sympy.S(11)/2)*(-63*a**4 + 81*a**2*b**2 - 18*b**4)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*b**(sympy.S(11)/2)*d*(-a**2 + b**2)**(sympy.S(3)/4)) - e**(sympy.S(11)/2)*(63*a**4 - 81*a**2*b**2 + 18*b**4)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*b**(sympy.S(11)/2)*d*(-a**2 + b**2)**(sympy.S(3)/4)),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(9)/2)/(a + b*cos(c + d*x))**3,
        variable=x,
        num_steps=14,
        integral=-35*a*e**4*sqrt(e*sin(c + d*x))*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(4*b**4*d*sqrt(sin(c + d*x))) + 7*a*e**5*(5*a**2 - 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b**5*d*sqrt(e*sin(c + d*x))*(b + sqrt(-a**2 + b**2))) + 7*a*e**5*(5*a**2 - 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b**5*d*sqrt(e*sin(c + d*x))*(b - sqrt(-a**2 + b**2))) + e*(e*sin(c + d*x))**(sympy.S(7)/2)/(2*b*d*(a + b*cos(c + d*x))**2) + 7*e**3*(e*sin(c + d*x))**(sympy.S(3)/2)*(5*a + 2*b*cos(c + d*x))/(12*b**3*d*(a + b*cos(c + d*x))) + e**(sympy.S(9)/2)*(-35*a**2 + 14*b**2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*b**(sympy.S(9)/2)*d*(-a**2 + b**2)**(sympy.S(1)/4)) + e**(sympy.S(9)/2)*(35*a**2 - 14*b**2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*b**(sympy.S(9)/2)*d*(-a**2 + b**2)**(sympy.S(1)/4)),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(7)/2)/(a + b*cos(c + d*x))**3,
        variable=x,
        num_steps=14,
        integral=-15*a*e**4*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(4*b**4*d*sqrt(e*sin(c + d*x))) + 5*a*e**4*(3*a**2 - 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b**4*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b + sqrt(-a**2 + b**2)))) + 5*a*e**4*(3*a**2 - 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b**4*d*sqrt(e*sin(c + d*x))*(a**2 - b*(b - sqrt(-a**2 + b**2)))) + e*(e*sin(c + d*x))**(sympy.S(5)/2)/(2*b*d*(a + b*cos(c + d*x))**2) + 5*e**3*sqrt(e*sin(c + d*x))*(3*a + 2*b*cos(c + d*x))/(4*b**3*d*(a + b*cos(c + d*x))) + e**(sympy.S(7)/2)*(15*a**2 - 10*b**2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*b**(sympy.S(7)/2)*d*(-a**2 + b**2)**(sympy.S(3)/4)) + e**(sympy.S(7)/2)*(15*a**2 - 10*b**2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*b**(sympy.S(7)/2)*d*(-a**2 + b**2)**(sympy.S(3)/4)),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(5)/2)/(a + b*cos(c + d*x))**3,
        variable=x,
        num_steps=14,
        integral=-3*a*e*(e*sin(c + d*x))**(sympy.S(3)/2)/(4*b*d*(a + b*cos(c + d*x))*(a**2 - b**2)) + 3*a*e**2*sqrt(e*sin(c + d*x))*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(4*b**2*d*(a**2 - b**2)*sqrt(sin(c + d*x))) - 3*a*e**3*(a**2 - 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b**3*d*sqrt(e*sin(c + d*x))*(a**2 - b**2)*(b + sqrt(-a**2 + b**2))) - 3*a*e**3*(a**2 - 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b**3*d*sqrt(e*sin(c + d*x))*(a**2 - b**2)*(b - sqrt(-a**2 + b**2))) + e*(e*sin(c + d*x))**(sympy.S(3)/2)/(2*b*d*(a + b*cos(c + d*x))**2) + e**(sympy.S(5)/2)*(-3*a**2 + 6*b**2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*b**(sympy.S(5)/2)*d*(-a**2 + b**2)**(sympy.S(5)/4)) + e**(sympy.S(5)/2)*(3*a**2 - 6*b**2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*b**(sympy.S(5)/2)*d*(-a**2 + b**2)**(sympy.S(5)/4)),
    ),
    RubiTestSuiteCase(
        integrand=(e*sin(c + d*x))**(sympy.S(3)/2)/(a + b*cos(c + d*x))**3,
        variable=x,
        num_steps=14,
        integral=-a*e*sqrt(e*sin(c + d*x))/(4*b*d*(a + b*cos(c + d*x))*(a**2 - b**2)) + a*e**2*(a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b**2*d*sqrt(e*sin(c + d*x))*(a**2 - b**2)*(a**2 - b*(b + sqrt(-a**2 + b**2)))) + a*e**2*(a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b**2*d*sqrt(e*sin(c + d*x))*(a**2 - b**2)*(a**2 - b*(b - sqrt(-a**2 + b**2)))) - a*e**2*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(4*b**2*d*sqrt(e*sin(c + d*x))*(a**2 - b**2)) + e*sqrt(e*sin(c + d*x))/(2*b*d*(a + b*cos(c + d*x))**2) - e**(sympy.S(3)/2)*(a**2 + 2*b**2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*b**(sympy.S(3)/2)*d*(-a**2 + b**2)**(sympy.S(7)/4)) - e**(sympy.S(3)/2)*(a**2 + 2*b**2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*b**(sympy.S(3)/2)*d*(-a**2 + b**2)**(sympy.S(7)/4)),
    ),
    RubiTestSuiteCase(
        integrand=sqrt(e*sin(c + d*x))/(a + b*cos(c + d*x))**3,
        variable=x,
        num_steps=14,
        integral=-5*a*b*(e*sin(c + d*x))**(sympy.S(3)/2)/(4*d*e*(a + b*cos(c + d*x))*(a**2 - b**2)**2) + 5*a*sqrt(e*sin(c + d*x))*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(4*d*(a**2 - b**2)**2*sqrt(sin(c + d*x))) + a*e*(3*a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b*d*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2*(b + sqrt(-a**2 + b**2))) + a*e*(3*a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*b*d*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2*(b - sqrt(-a**2 + b**2))) - b*(e*sin(c + d*x))**(sympy.S(3)/2)/(d*e*(a + b*cos(c + d*x))**2*(2*a**2 - 2*b**2)) - sqrt(e)*(3*a**2 + 2*b**2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*sqrt(b)*d*(-a**2 + b**2)**(sympy.S(9)/4)) + sqrt(e)*(3*a**2 + 2*b**2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*sqrt(b)*d*(-a**2 + b**2)**(sympy.S(9)/4)),
    ),
    RubiTestSuiteCase(
        integrand=1/(sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x))**3),
        variable=x,
        num_steps=14,
        integral=-7*a*b*sqrt(e*sin(c + d*x))/(4*d*e*(a + b*cos(c + d*x))*(a**2 - b**2)**2) - 7*a*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(4*d*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2) + 3*a*(5*a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*d*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2*(a**2 - b*(b + sqrt(-a**2 + b**2)))) + 3*a*(5*a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*d*sqrt(e*sin(c + d*x))*(a**2 - b**2)**2*(a**2 - b*(b - sqrt(-a**2 + b**2)))) + 3*sqrt(b)*(5*a**2 + 2*b**2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*d*sqrt(e)*(-a**2 + b**2)**(sympy.S(11)/4)) + 3*sqrt(b)*(5*a**2 + 2*b**2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*d*sqrt(e)*(-a**2 + b**2)**(sympy.S(11)/4)) - b*sqrt(e*sin(c + d*x))/(d*e*(a + b*cos(c + d*x))**2*(2*a**2 - 2*b**2)),
    ),
    RubiTestSuiteCase(
        integrand=1/((e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x))**3),
        variable=x,
        num_steps=15,
        integral=-5*a*b*(7*a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*d*e*sqrt(e*sin(c + d*x))*(a**2 - b**2)**3*(b + sqrt(-a**2 + b**2))) - 5*a*b*(7*a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*d*e*sqrt(e*sin(c + d*x))*(a**2 - b**2)**3*(b - sqrt(-a**2 + b**2))) - 9*a*b/(4*d*e*sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x))*(a**2 - b**2)**2) - a*sqrt(e*sin(c + d*x))*(8*a**2 + 37*b**2)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(4*d*e**2*(a**2 - b**2)**3*sqrt(sin(c + d*x))) - 5*b**(sympy.S(3)/2)*(7*a**2 + 2*b**2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*d*e**(sympy.S(3)/2)*(-a**2 + b**2)**(sympy.S(13)/4)) + 5*b**(sympy.S(3)/2)*(7*a**2 + 2*b**2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*d*e**(sympy.S(3)/2)*(-a**2 + b**2)**(sympy.S(13)/4)) - b/(d*e*sqrt(e*sin(c + d*x))*(a + b*cos(c + d*x))**2*(2*a**2 - 2*b**2)) + (-a*(8*a**2 + 37*b**2)*cos(c + d*x) + 5*b*(7*a**2 + 2*b**2))/(4*d*e*sqrt(e*sin(c + d*x))*(a**2 - b**2)**3),
    ),
    RubiTestSuiteCase(
        integrand=1/((e*sin(c + d*x))**(sympy.S(5)/2)*(a + b*cos(c + d*x))**3),
        variable=x,
        num_steps=15,
        integral=-7*a*b**2*(9*a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*d*e**2*sqrt(e*sin(c + d*x))*(a**2 - b**2)**3*(a**2 - b*(b + sqrt(-a**2 + b**2)))) - 7*a*b**2*(9*a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*d*e**2*sqrt(e*sin(c + d*x))*(a**2 - b**2)**3*(a**2 - b*(b - sqrt(-a**2 + b**2)))) - 11*a*b/(4*d*e*(e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x))*(a**2 - b**2)**2) + a*(8*a**2 + 69*b**2)*sqrt(sin(c + d*x))*elliptic_f(c/2 + d*x/2 - pi/4, 2)/(12*d*e**2*sqrt(e*sin(c + d*x))*(a**2 - b**2)**3) + 7*b**(sympy.S(5)/2)*(9*a**2 + 2*b**2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*d*e**(sympy.S(5)/2)*(-a**2 + b**2)**(sympy.S(15)/4)) + 7*b**(sympy.S(5)/2)*(9*a**2 + 2*b**2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*d*e**(sympy.S(5)/2)*(-a**2 + b**2)**(sympy.S(15)/4)) - b/(d*e*(e*sin(c + d*x))**(sympy.S(3)/2)*(a + b*cos(c + d*x))**2*(2*a**2 - 2*b**2)) + (-a*(8*a**2 + 69*b**2)*cos(c + d*x) + 7*b*(9*a**2 + 2*b**2))/(12*d*e*(e*sin(c + d*x))**(sympy.S(3)/2)*(a**2 - b**2)**3),
    ),
    RubiTestSuiteCase(
        integrand=1/((e*sin(c + d*x))**(sympy.S(7)/2)*(a + b*cos(c + d*x))**3),
        variable=x,
        num_steps=16,
        integral=9*a*b**3*(11*a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b + sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*d*e**3*sqrt(e*sin(c + d*x))*(a**2 - b**2)**4*(b + sqrt(-a**2 + b**2))) + 9*a*b**3*(11*a**2 + 2*b**2)*sqrt(sin(c + d*x))*elliptic_pi(2*b/(b - sqrt(-a**2 + b**2)), c/2 + d*x/2 - pi/4, 2)/(8*d*e**3*sqrt(e*sin(c + d*x))*(a**2 - b**2)**4*(b - sqrt(-a**2 + b**2))) - 13*a*b/(4*d*e*(e*sin(c + d*x))**(sympy.S(5)/2)*(a + b*cos(c + d*x))*(a**2 - b**2)**2) - 3*a*sqrt(e*sin(c + d*x))*(8*a**4 - 64*a**2*b**2 - 139*b**4)*elliptic_e(c/2 + d*x/2 - pi/4, 2)/(20*d*e**4*(a**2 - b**2)**4*sqrt(sin(c + d*x))) - 9*b**(sympy.S(7)/2)*(11*a**2 + 2*b**2)*atan(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*d*e**(sympy.S(7)/2)*(-a**2 + b**2)**(sympy.S(17)/4)) + 9*b**(sympy.S(7)/2)*(11*a**2 + 2*b**2)*atanh(sqrt(b)*sqrt(e*sin(c + d*x))/(sqrt(e)*(-a**2 + b**2)**(sympy.S(1)/4)))/(8*d*e**(sympy.S(7)/2)*(-a**2 + b**2)**(sympy.S(17)/4)) - b/(d*e*(e*sin(c + d*x))**(sympy.S(5)/2)*(a + b*cos(c + d*x))**2*(2*a**2 - 2*b**2)) + (-a*(8*a**2 + 109*b**2)*cos(c + d*x) + 9*b*(11*a**2 + 2*b**2))/(20*d*e*(e*sin(c + d*x))**(sympy.S(5)/2)*(a**2 - b**2)**3) - (3*a*(8*a**4 - 64*a**2*b**2 - 139*b**4)*cos(c + d*x) + 45*b**3*(11*a**2 + 2*b**2))/(20*d*e**3*sqrt(e*sin(c + d*x))*(a**2 - b**2)**4),
    ),
]
